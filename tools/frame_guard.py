#!/usr/bin/env python3
"""FRAME GUARD — cari "frame sesat" (kamera hayun, tangan tutup kamera, kabur, kilat 1–3 frame) di tepi setiap cut.

Dua mod:
  1) Sebelum render — semak titik potong pada fail SUMBER:
       python3 -I tools/frame_guard.py cuts <cuts.json> [--win 0.5] [--sheet guard.jpg] [--json guard.json]
     cuts.json = [{"id": 3, "src": "raw/IMG_1924.mov", "a": 3.10, "b": 6.42}, ...]   (saat sumber)
     → setiap cut: frame bermasalah dalam 0.5 s pertama/terakhir + CADANGAN a/b baharu yang mengelaknya.
  2) Selepas render — semak video SIAP (tak perlu senarai cut):
       python3 -I tools/frame_guard.py render <final.mp4> [--sheet qc.jpg] [--json qc.json]
     → kesan semua pertukaran shot; tanda shot yang hanya 1–3 frame (frame sesat), dan hayun/kabur/gelap
       dalam 0.3 s di kiri-kanan setiap pertukaran.

Metrik setiap frame (dinyahkod kecil 180 px, kelabu — laju):
  geser  = anjakan global antara frame (cv2.phaseCorrelate), % lebar frame   → HAYUN jika > --swing (lalai 2.5%)
  tajam  = varians Laplacian, nisbah kepada median klip                       → KABUR jika < 0.35
  cerah  = purata kecerahan, nisbah kepada median klip                        → TERTUTUP jika < 0.55 (tangan/objek depan lensa)
  beza   = purata beza piksel dengan frame sebelum                            → pertukaran shot jika > --cut (lalai 40)
Nilai ambang ialah titik mula — lihat contact sheet (--sheet) sebelum percaya 100%. Keluar kod 1 jika ada isu.
"""
import argparse, json, subprocess, sys
import numpy as np
import cv2

W = 180


def probe(src):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate:format=duration", "-of", "json", src],
                       capture_output=True, text=True, check=True).stdout
    j = json.loads(o); s = j["streams"][0]; n, d = s["r_frame_rate"].split("/")
    return float(n) / float(d), float(j["format"]["duration"]), s["width"], s["height"]


def frames(src, t0, dur, fps):
    """Nyahkod [t0, t0+dur) sebagai kelabu W px. -ss sebelum -i tepat-frame bila menyahkod."""
    _, _, w, h = probe(src)
    H = int(round(W * h / w / 2) * 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-ss", f"{max(0, t0):.4f}", "-i", src, "-t", f"{dur:.4f}",
                          "-an", "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8)
    n = len(a) // (W * H)
    return a[:n * W * H].reshape(n, H, W)


def metrics(fr):
    out = []
    prev = None
    win = cv2.createHanningWindow((fr.shape[2], fr.shape[1]), cv2.CV_32F) if len(fr) else None
    for f in fr:
        g = f.astype(np.float32)
        sharp = float(cv2.Laplacian(f, cv2.CV_64F).var())
        bright = float(g.mean())
        if prev is None:
            shift, diff = 0.0, 0.0
        else:
            (dx, dy), resp = cv2.phaseCorrelate(prev, g, win)
            shift = float(np.hypot(dx, dy)) / fr.shape[2] * 100
            if resp < 0.05:  # korelasi lemah = gerakan besar/kabur gerak
                shift = max(shift, 5.0)
            diff = float(np.abs(g - prev).mean())
        out.append(dict(shift=shift, sharp=sharp, bright=bright, diff=diff))
        prev = g
    return out


def flag(m, ref, a):
    f = []
    # hayun = anjakan global besar DAN beza piksel jauh atas biasa (objek bergerak sahaja tak dikira)
    if m["shift"] > a.swing and m["diff"] > max(6.0, 2.5 * ref.get("diff", 0)): f.append("HAYUN")
    if ref["sharp"] > 0 and m["sharp"] / ref["sharp"] < 0.35: f.append("KABUR")
    if ref["bright"] > 0 and m["bright"] / ref["bright"] < 0.55: f.append("TERTUTUP")
    return f


def ref_of(ms):
    return dict(sharp=float(np.median([m["sharp"] for m in ms])) if ms else 0,
                bright=float(np.median([m["bright"] for m in ms])) if ms else 0,
                diff=float(np.median([m["diff"] for m in ms[1:]])) if len(ms) > 1 else 0)


def sheet(rows, path):
    """rows = [(label, [(img_gray, txt, bad), ...])]"""
    if not rows: return
    th = rows[0][1][0][0].shape
    cw, ch = th[1] + 4, th[0] + 22
    ncol = max(len(r[1]) for r in rows)
    S = np.full((len(rows) * ch, 150 + ncol * cw, 3), 40, np.uint8)
    for i, (lab, cells) in enumerate(rows):
        cv2.putText(S, str(lab)[:18], (4, i * ch + ch // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 0), 1)
        for j, (im, txt, bad) in enumerate(cells):
            x, y = 150 + j * cw, i * ch
            c = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
            S[y + 2:y + 2 + th[0], x + 2:x + 2 + th[1]] = c
            if bad: cv2.rectangle(S, (x, y), (x + cw - 1, y + th[0] + 3), (0, 0, 255), 2)
            cv2.putText(S, txt[:22], (x + 2, y + th[0] + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.36,
                        (0, 0, 255) if bad else (220, 220, 220), 1)
    cv2.imwrite(path, S, [cv2.IMWRITE_JPEG_QUALITY, 85])


def run_cuts(a):
    cuts = json.load(open(a.cuts))
    rep, rows, bad_any = [], [], False
    for c in cuts:
        fps, dur, _, _ = probe(c["src"])
        A, B = float(c["a"]), float(c["b"])
        allf = frames(c["src"], A, B - A, fps); ms = metrics(allf)
        if ms: ms[0]["shift"] = ms[0]["diff"] = 0  # frame pertama tiada "sebelum" dalam shot ini
        ref = ref_of(ms)
        fl = [flag(m, ref, a) for m in ms]
        n, w = len(ms), int(round(a.win * fps))
        # cadangan: anjak a ke depan / b ke belakang sehingga 'win' saat pertama & terakhir bersih
        i0, i1 = 0, n
        for _ in range(n):
            bad = [i for i in range(i0, min(i1, i0 + w)) if fl[i]]
            if not bad: break
            i0 = bad[-1] + 1
        for _ in range(n):
            bad = [i for i in range(max(i0, i1 - w), i1) if fl[i]]
            if not bad: break
            i1 = bad[0]
        newA, newB = A + i0 / fps, A + i1 / fps
        head, hf = allf[:w], fl[:w]
        tail, tf = allf[max(0, n - w):], fl[max(0, n - w):]
        issues = [f"kepala +{i / fps:.2f}s {'/'.join(f)}" for i, f in enumerate(fl[:max(w, i0 + 1)]) if f] + \
                 [f"ekor -{(n - i) / fps:.2f}s {'/'.join(f)}" for i, f in enumerate(fl) if f and i >= min(n - w, i1)]
        note = ""
        if newB - newA < 0.6 * (B - A):
            note = "⚠ terlalu banyak frame rosak — pertimbang take/sudut lain"
        bad = bool(issues); bad_any |= bad
        r = dict(id=c.get("id"), src=c["src"], a=A, b=B, new_a=round(newA, 3), new_b=round(newB, 3),
                 issues=issues, note=note)
        rep.append(r)
        st = "❌" if bad else "✅"
        print(f"{st} #{r['id']} {A:.2f}–{B:.2f}" + (f"  → cadang {newA:.3f}–{newB:.3f}  ({len(issues)} frame) {note}" if bad else ""))
        for s in issues[:6]: print("     ", s)
        if a.sheet:
            cells = []
            for i in (0, 1, 2):
                if i < len(head): cells.append((head[i], f"a+{i}f {'/'.join(hf[i])}", bool(hf[i])))
            for i in (-3, -2, -1):
                if len(tail) >= -i: cells.append((tail[i], f"b{i}f {'/'.join(tf[i])}", bool(tf[i])))
            rows.append((f"#{r['id']} {A:.1f}-{B:.1f}", cells))
    if a.sheet: sheet(rows, a.sheet); print("sheet:", a.sheet)
    if a.json: json.dump(rep, open(a.json, "w"), ensure_ascii=False, indent=1)
    print(f"\n{sum(1 for r in rep if r['issues'])}/{len(rep)} cut ada frame bermasalah.")
    return 1 if bad_any else 0


def run_render(a):
    fps, dur, _, _ = probe(a.video)
    fr = frames(a.video, 0, dur + 1, fps)
    ms = metrics(fr)
    ref = ref_of(ms)
    cuts = [i for i, m in enumerate(ms) if i and m["diff"] > a.cut]
    issues, rows = [], []
    for k, i in enumerate(cuts):
        if k + 1 < len(cuts) and cuts[k + 1] - i <= 3:
            issues.append(dict(t=round(i / fps, 3), kind="FRAME SESAT",
                               msg=f"shot {cuts[k + 1] - i} frame sahaja pada {i / fps:.2f}s ({i}–{cuts[k + 1] - 1})"))
        n = int(0.3 * fps)
        for j in list(range(max(1, i - n), i)) + list(range(i + 1, min(len(ms), i + n))):
            if j in cuts: continue
            f = flag(ms[j], ref, a)
            if f: issues.append(dict(t=round(j / fps, 3), kind="/".join(f), msg=f"{j / fps:.2f}s (cut di {i / fps:.2f}s)"))
        if a.sheet:
            cells = [(fr[j], f"{j / fps:.2f} {'/'.join(flag(ms[j], ref, a))}",
                      bool(flag(ms[j], ref, a)) or (j == i and any(x['t'] == round(i / fps, 3) and x['kind'] == 'FRAME SESAT' for x in issues)))
                     for j in range(max(0, i - 3), min(len(fr), i + 3))]
            rows.append((f"cut {i / fps:.2f}s", cells))
    # gabung isu berturut supaya laporan pendek
    print(f"{len(cuts)} pertukaran shot dikesan dalam {dur:.1f}s ({fps:.0f} fps).")
    last = None
    for x in issues:
        key = (x["kind"], round(x["t"]))
        if key == last: continue
        last = key; print("❌", x["kind"], "—", x["msg"])
    if not issues: print("✅ tiada frame sesat / hayun / kabur / tertutup di tepi cut.")
    if a.sheet: sheet(rows, a.sheet); print("sheet:", a.sheet)
    if a.json: json.dump(dict(cuts=[round(i / fps, 3) for i in cuts], issues=issues), open(a.json, "w"), indent=1)
    return 1 if issues else 0


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = p.add_subparsers(dest="mode", required=True)
c = sp.add_parser("cuts"); c.add_argument("cuts"); c.add_argument("--win", type=float, default=0.5)
r = sp.add_parser("render"); r.add_argument("video"); r.add_argument("--cut", type=float, default=40)
for q in (c, r):
    q.add_argument("--swing", type=float, default=2.5); q.add_argument("--sheet"); q.add_argument("--json")
a = p.parse_args()
sys.exit(run_cuts(a) if a.mode == "cuts" else run_render(a))
