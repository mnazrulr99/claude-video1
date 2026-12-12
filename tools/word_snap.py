#!/usr/bin/env python3
"""WORD SNAP — potong TEPAT pada perkataan: snap titik potong ke lembah tenaga audio, kesan perkataan terpotong.

Whisper (faster-whisper) beri masa perkataan ±50–200 ms tersasar — cukup untuk "ringgit" jadi "ringgi"
atau "haa" terbawa masuk "tau". Tool ini guna masa Whisper sebagai panduan kasar, kemudian ukur TENAGA AUDIO
sebenar (RMS 5 ms) untuk letak titik potong dalam senyap paling dalam antara dua perkataan.

Guna:
  # 1) cari masa tepat satu ayat/perkataan (cth. mula shot tepat pada ayat)
  python3 -I tools/word_snap.py find <video|wav> <transcript.json> "baru tahu kelantan"
  # 2) semak & betulkan senarai potongan (saat sumber) — cuts.json = [{"id":1,"src":..., "a":3.1,"b":6.4}, ...]
  python3 -I tools/word_snap.py cuts <transcript.json> <cuts.json> [--out cuts_snapped.json] [--fps 30]
     (audio diambil dari "asrc" atau "src" setiap cut; "aa" = mula audio jika berbeza dari video)
  # 3) buang SATU perkataan di tengah (cth. "haa" sebelum "tau", atau perkataan berganda "aku aku")
  python3 -I tools/word_snap.py drop <video|wav> <transcript.json> <masa_kira-kira_perkataan>

Output setiap cut: perkataan pertama/terakhir yang termasuk, a/b baharu (dalam jeda SEBENAR: ±60 ms sebelum bunyi
pertama, ±80 ms selepas bunyi terakhir, pada sempadan frame bila jeda >= 1 frame), dan amaran:
  TERPOTONG-HUJUNG  tenaga masih tinggi dalam 40 ms terakhir (perkataan dipancung — cth. "ringgit")
  TERPOTONG-AWAL    tenaga tinggi pada 20 ms pertama (suku kata awal hilang)
  BOCOR             ada bunyi perkataan jiran dalam potongan (cth. "haa" terbawa)
  ULANG             perkataan sama berturut dalam potongan ("aku aku")
  RAPAT             jeda < 60 ms dengan perkataan jiran — potongan mungkin kedengaran; dengar semula / pilih take lain
Keluar kod 1 jika ada amaran yang belum boleh dibetulkan automatik.
"""
import argparse, json, re, subprocess, sys, math
import numpy as np

SR = 16000
HOP = 80  # 5 ms


def load_audio(src, t0=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-ss", f"{max(0, t0):.4f}", "-i", src]
    if dur: cmd += ["-t", f"{dur:.4f}"]
    # iPhone: trek audio ke-2 (spatial 4-ch) tak boleh dinyahkod → pilih trek audio pertama
    cmd += ["-map", "0:a:0", "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def env_db(x):
    n = len(x) // HOP
    r = np.sqrt(np.mean(x[:n * HOP].reshape(n, HOP) ** 2, axis=1) + 1e-12)
    return 20 * np.log10(r + 1e-9)


def words(tr):
    t = json.load(open(tr))
    ws = [dict(w=x["word"].strip(), k=re.sub(r"[^\w-]", "", x["word"].lower()), s=x["start"], e=x["end"])
          for seg in t for x in seg.get("words", [])]
    return [w for w in ws if w["k"]]


class Snapper:
    def __init__(self, src):
        self.src = src; self.x = load_audio(src); self.db = env_db(self.x)
        self.floor = float(np.percentile(self.db, 10))  # paras senyap/bising latar
        self.speech = float(np.percentile(self.db, 90))  # paras ucapan

    def i(self, t): return int(np.clip(round(t * SR / HOP), 0, len(self.db) - 1))
    def t(self, i): return i * HOP / SR

    def valley(self, t0, t1):
        """titik paling senyap dalam [t0,t1] (purata 15 ms supaya tak tersangkut pada sifar tunggal)"""
        a, b = self.i(min(t0, t1)), self.i(max(t0, t1)) + 1
        if b - a < 2: return (t0 + t1) / 2
        seg = np.convolve(self.db[a:b], np.ones(3) / 3, mode="same")
        return self.t(a + int(np.argmin(seg)))

    def level(self, t0, t1):
        a, b = self.i(t0), max(self.i(t0) + 1, self.i(t1))
        return float(np.max(self.db[a:b]))

    def loud(self, lv):  # 'ada ucapan' jika > floor + 40% jarak floor→speech
        return lv > self.floor + 0.4 * (self.speech - self.floor)

    def tail_end(self, t, limit):
        """lanjut t sehingga tenaga jatuh ke paras senyap (untuk hujung perkataan yang Whisper pendekkan)"""
        thr = self.floor + 0.25 * (self.speech - self.floor)
        i, j = self.i(t), self.i(limit)
        while i < j and self.db[i] > thr: i += 1
        return self.t(i)

    def head_start(self, t, limit):
        thr = self.floor + 0.25 * (self.speech - self.floor)
        i, j = self.i(t), self.i(limit)
        while i > j and self.db[i] > thr: i -= 1
        return self.t(i)


PRE, POST = 0.06, 0.08  # pre-roll sebelum bunyi pertama / ekor selepas bunyi terakhir (saat)


def pick_frame(t, lo, hi, fps, prefer):
    """sempadan frame dalam [lo,hi] paling dekat t; jika tiada (jeda < 1 frame) pulang t tepat-sampel."""
    c = [n / fps for n in range(math.ceil(lo * fps - 1e-6), math.floor(hi * fps + 1e-6) + 1)]
    if not c: return round(t, 4)
    return round(min(c, key=lambda x: (abs(x - t), -x if prefer == "up" else x)), 4)


def snap_in(S, ws, a, fps):
    """a = mula potongan. Perkataan pertama yang bermula >= a-0.15 -> titik potong dalam jeda SEBENAR sebelum
    bunyinya, ±60 ms sebelum bunyi, pada sempadan frame jika jeda membenarkan."""
    k = next((j for j, w in enumerate(ws) if w["s"] >= a - 0.15), None)
    if k is None: return a, None, []
    prev_e = ws[k - 1]["e"] if k else max(0, ws[k]["s"] - 0.5)
    start = S.head_start(ws[k]["s"], max(prev_e - 0.05, ws[k]["s"] - 0.35))  # Whisper selalu lewat sikit
    gap0 = S.tail_end(prev_e - 0.03, start) if k else max(0, start - 0.5)   # hujung SEBENAR perkataan sebelum
    na = pick_frame(max(gap0 + 0.01, start - PRE), gap0 + 0.01, start - 0.005, fps, "down")
    warn = []
    if S.loud(S.level(na, na + 0.015)): warn.append("TERPOTONG-AWAL")
    if k and start - gap0 < 0.06: warn.append(f"RAPAT ({(start - gap0) * 1000:.0f} ms jeda dgn \"{ws[k-1]['w']}\")")
    return na, ws[k], warn


def snap_out(S, ws, b, fps):
    """b = tamat potongan. Perkataan terakhir yang tamat <= b+0.15 -> lanjut ke hujung bunyi sebenar (+80 ms),
    tanpa masuk bunyi perkataan seterusnya."""
    ks = [j for j, w in enumerate(ws) if w["e"] <= b + 0.15]
    if not ks: return b, None, []
    k = ks[-1]
    nxt = ws[k + 1]["s"] if k + 1 < len(ws) else ws[k]["e"] + 0.6
    end = S.tail_end(ws[k]["e"] - 0.03, nxt + 0.05)   # hujung bunyi sebenar ("ringgit": t lembut sering dipancung)
    gap1 = S.head_start(nxt, end) if k + 1 < len(ws) else end + 0.6   # mula SEBENAR perkataan seterusnya
    nb = pick_frame(min(end + POST, gap1 - 0.01), end + 0.005, gap1 - 0.01, fps, "up")
    warn = []
    if S.loud(S.level(nb - 0.015, nb)): warn.append("TERPOTONG-HUJUNG")
    if k + 1 < len(ws) and nb > gap1 + 0.01: warn.append(f"BOCOR (masuk \"{ws[k+1]['w']}\")")
    if k + 1 < len(ws) and gap1 - end < 0.06: warn.append(f"RAPAT ({(gap1 - end) * 1000:.0f} ms jeda dgn \"{ws[k+1]['w']}\")")
    return nb, ws[k], warn


def cmd_find(a):
    ws = words(a.transcript); S = Snapper(a.src)
    q = [re.sub(r"[^\w-]", "", x.lower()) for x in a.text.split()]
    hits = [i for i in range(len(ws) - len(q) + 1) if all(ws[i + j]["k"] == q[j] for j in range(len(q)))]
    if not hits:
        # padanan longgar: perkataan pertama sahaja
        hits = [i for i, w in enumerate(ws) if w["k"] == q[0]]
        if hits: print(f"(tiada padanan penuh — tunjuk '{q[0]}' sahaja)")
    for i in hits:
        st, w0, wa = snap_in(S, ws, ws[i]["s"], 30)
        en, w1, wb = snap_out(S, ws, ws[i + len(q) - 1]["e"], 30)
        ctx = " ".join(w["w"] for w in ws[max(0, i - 3):i + len(q) + 3])
        print(f"{st:8.3f} → {en:8.3f}   (Whisper {ws[i]['s']:.2f}–{ws[i+len(q)-1]['e']:.2f})  …{ctx}…  {' '.join(wa + wb)}")
    return 0 if hits else 1


def cmd_drop(a):
    ws = words(a.transcript); S = Snapper(a.src)
    k = min(range(len(ws)), key=lambda j: abs((ws[j]["s"] + ws[j]["e"]) / 2 - a.at))
    w = ws[k]
    prev_e = ws[k - 1]["e"] if k else 0; nxt_s = ws[k + 1]["s"] if k + 1 < len(ws) else w["e"] + 0.5
    # buang dari lembah selepas perkataan sebelumnya hingga lembah sebelum perkataan seterusnya
    cut_a = S.valley(max(prev_e, S.head_start(w["s"], prev_e) - 0.1), S.head_start(w["s"], prev_e))
    cut_b = S.valley(S.tail_end(w["e"] - 0.03, nxt_s), max(S.tail_end(w["e"] - 0.03, nxt_s), S.head_start(nxt_s, w["e"])))
    print(f'Buang "{w["w"]}" : {cut_a:.3f} → {cut_b:.3f}  (kekal "{ws[k-1]["w"] if k else ""}" … "{ws[k+1]["w"] if k+1 < len(ws) else ""}")')
    print(f"  segmen A tamat {cut_a:.3f}, segmen B mula {cut_b:.3f}. Dengar semula: tenaga di titik sambung "
          f"{S.level(cut_a - 0.02, cut_a):.0f} / {S.level(cut_b, cut_b + 0.02):.0f} dB (senyap ≈ {S.floor:.0f} dB)")
    return 0


def cmd_cuts(a):
    ws_all = words(a.transcript)
    cuts = json.load(open(a.cuts)); out = []; bad = 0; cache = {}
    for c in cuts:
        src = c.get("asrc", c["src"]); off = c.get("aa", c["a"]) - c["a"]  # anjakan audio jika aa berbeza
        S = cache.setdefault(src, Snapper(src))
        ws = ws_all if not c.get("transcript") else words(c["transcript"])
        A, B = c["a"] + off, c["b"] + off
        na, w0, wa = snap_in(S, ws, A, a.fps)
        nb, w1, wb = snap_out(S, ws, B, a.fps)
        inside = [w for w in ws if w["s"] >= na - 0.01 and w["e"] <= nb + 0.01]
        rep = [f'ULANG "{x["w"]} {y["w"]}"' for x, y in zip(inside, inside[1:]) if x["k"] == y["k"] and y["s"] - x["e"] < 1.0]
        fa, fb = na, nb
        onf = lambda t: abs(t * a.fps - round(t * a.fps)) < 0.01
        warn = wa + wb + rep + ([] if onf(fa) and onf(fb) else ["BUKAN-SEMPADAN-FRAME (jeda < 1 frame: potong audio tepat-sampel)"])
        bad += bool([x for x in warn if not x.startswith(("RAPAT", "BUKAN"))])
        r = dict(c, a=round(fa - off, 4), b=round(fb - off, 4), a_exact=round(na - off, 4), b_exact=round(nb - off, 4),
                 first=w0 and w0["w"], last=w1 and w1["w"], warn=warn)
        out.append(r)
        mv = f"a {c['a']:.3f}→{r['a']:.3f} ({(r['a']-c['a'])*1000:+.0f} ms)  b {c['b']:.3f}→{r['b']:.3f} ({(r['b']-c['b'])*1000:+.0f} ms)"
        print(f"{'⚠' if warn else '✅'} #{c.get('id')}  {mv}   \"{r['first']} … {r['last']}\"  {' | '.join(warn)}")
    if a.out: json.dump(out, open(a.out, "w"), ensure_ascii=False, indent=1); print("simpan:", a.out)
    return 1 if bad else 0


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = p.add_subparsers(dest="mode", required=True)
f = sp.add_parser("find"); f.add_argument("src"); f.add_argument("transcript"); f.add_argument("text")
d = sp.add_parser("drop"); d.add_argument("src"); d.add_argument("transcript"); d.add_argument("at", type=float)
c = sp.add_parser("cuts"); c.add_argument("transcript"); c.add_argument("cuts"); c.add_argument("--out"); c.add_argument("--fps", type=float, default=30)
a = p.parse_args()
sys.exit({"find": cmd_find, "drop": cmd_drop, "cuts": cmd_cuts}[a.mode](a))
