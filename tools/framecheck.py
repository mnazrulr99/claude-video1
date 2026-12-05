#!/usr/bin/env python3
"""Semakan SETIAP FRAME sebelum tanya "nak render?" (R94).

"Frame tersesat" = 1–2 frame (atau syot sangat pendek) yang TIDAK sepatutnya ada:
  (a) frame dari syot/momen lain di hujung atau awal segmen — biasanya raw ada POTONGAN DALAMAN
      1–2 frame sebelum/selepas titik trim (cth. job Ayam Brand: hujung hook 7.4333 s, raw S6 ada
      potongan di frame 222→223 → 1 frame "Mekyun tunjuk jari" terselit = kelip);
  (b) kelip A-B-A: satu frame berbeza di antara dua frame yang serupa (glitch, overlay hilang 1 frame);
  (c) frame hitam/kosong yang tak sengaja di tengah video;
  (d) frame duplikat/beku yang tak sengaja (rasa "lag").

Guna:
  python3 -I tools/framecheck.py VIDEO [--min-shot 8] [--bounds render.log] [--expect-dup 3.33,76.13]
         [--overlay x0,y0,x1,y1] [--from S --to S]

  --bounds   : fail log yang mengandungi '#<sid>  <mula>s' (format render.py) → potongan yang BUKAN di
               sempadan segmen disenaraikan (biasanya jump cut dalaman raw — tengok frame untuk sahkan).
  --overlay  : kawasan sticker/kad (piksel 1080×1920) → lapor setiap kali kandungan kawasan itu
               bertukar (tukar kad / muncul / hilang) dan kelip overlay < 3 frame.
  --contact  : simpan contact sheet ±3 frame sekitar setiap isu (PNG) ke folder ini.
Keluar 1 jika ada frame tersesat / kelip / syot terlalu pendek.
"""
import argparse, re, subprocess, sys, os
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--min-shot", type=int, default=8)
ap.add_argument("--bounds"); ap.add_argument("--expect-dup", default="")
ap.add_argument("--overlay"); ap.add_argument("--contact")
ap.add_argument("--cut", type=float, default=18.0, help="ambang beza purata (0–255) untuk kira potongan")
a = ap.parse_args()

probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", a.video], capture_output=True, text=True).stdout.strip()
n_, d_ = probe.split("/"); FPS = float(n_) / float(d_)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", "scale=270:480,format=gray", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270).astype(np.int16)
N = len(V); T = lambda i: round(i / FPS, 2)
df = np.abs(np.diff(V, axis=0)).mean(axis=(1, 2))
mean = V.mean(axis=(1, 2))
bad = False; issues = []

cuts = [i + 1 for i in range(len(df)) if df[i] > a.cut]
edges = [0] + cuts + [N]
shots = [(edges[k], edges[k + 1]) for k in range(len(edges) - 1)]
short = [(T(s), e - s) for s, e in shots if e - s < a.min_shot and mean[s:e].mean() > 5]
print(f"Video: {a.video}\n  {N} frame @ {FPS:g} fps ({N / FPS:.2f} s) · {len(cuts)} potongan · syot terpendek "
      f"{min(e - s for s, e in shots)} frame")
print(f"(a) Syot < {a.min_shot} frame (calon FRAME TERSESAT):", short or "TIADA")
if short: bad = True; issues += [round(t * FPS) for t, _ in short]

aba = []
for i in range(1, N - 1):
    p, q = df[i - 1], df[i]; r = np.abs(V[i + 1] - V[i - 1]).mean()
    if p > 10 and q > 10 and r < 0.5 * min(p, q): aba.append(T(i))
print("(b) Kelip A-B-A (1 frame lain sendiri):", aba or "TIADA")
if aba: bad = True; issues += [round(t * FPS) for t in aba]

blk = [i for i in range(N) if mean[i] < 4]
tail = set(range(N - 1, -1, -1)) and [i for i in blk]
runs = []
for i in blk:
    if runs and i == runs[-1][1] + 1: runs[-1][1] = i
    else: runs.append([i, i])
mid = [(T(s), e - s + 1) for s, e in runs if e < N - 1 and s > 0]
print("(c) Frame hitam di tengah video:", mid or "TIADA", "| ekor hitam:",
      f"{(runs[-1][1] - runs[-1][0] + 1) / FPS:.2f} s" if runs and runs[-1][1] == N - 1 else "tiada")
if mid: bad = True

exp = [float(x) for x in a.expect_dup.split(",") if x.strip()]
dup = [i + 1 for i in range(len(df)) if df[i] < 0.05 and mean[i + 1] > 5]
unexp = [T(i) for i in dup if not any(abs(T(i) - e) <= 0.07 for e in exp)]
print("(d) Frame duplikat (bukan hitam):", [T(i) for i in dup] or "TIADA",
      "| TIDAK dijangka:", unexp or "TIADA")

if a.bounds:
    log = open(a.bounds).read()
    b = [round(float(m.group(2)) * FPS) for m in re.finditer(r"#(\S+)\s+([\d.]+)s", log)][1:]
    far = [T(c) for c in cuts if not b or min(abs(c - x) for x in b) > 3]
    print("    Potongan BUKAN di sempadan segmen (jump cut dalaman raw? — sahkan dengan contact sheet):", far or "TIADA")
    issues += [round(t * FPS) for t in far]

if a.overlay:
    x0, y0, x1, y1 = map(int, a.overlay.split(","))
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale=64:64",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    O = np.frombuffer(r, np.uint8).reshape(-1, 64, 64, 3).astype(np.int16)
    od = np.abs(np.diff(O, axis=0)).mean(axis=(1, 2, 3))
    ch = [i + 1 for i in range(len(od)) if od[i] > 20]
    cs = set(cuts) | {c - 1 for c in cuts} | {c + 1 for c in cuts}
    print("    Overlay: kandungan kawasan bertukar (bukan di potongan video) pada", [T(i) for i in ch if i not in cs] or "TIADA")
    blink = [T(ch[k]) for k in range(len(ch) - 1) if ch[k + 1] - ch[k] < 3 and
             np.abs(O[ch[k + 1]] - O[ch[k] - 1]).mean() < 10]
    print("    Overlay kelip (< 3 frame lalu kembali):", blink or "TIADA")
    if blink: bad = True; issues += [round(t * FPS) for t in blink]

if a.contact and issues:
    os.makedirs(a.contact, exist_ok=True)
    for f in sorted(set(issues))[:40]:
        out = f"{a.contact}/frame_{f:05d}_{T(f):.2f}s.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf",
                        f"select='between(n,{max(f - 3, 0)},{f + 3})',scale=216:384,tile=7x1", "-vsync", "0",
                        "-frames:v", "1", out])
    print(f"    Contact sheet isu → {a.contact}/ (frame ke-4 = frame yang disyaki)")
print("\nKEPUTUSAN:", "❌ ADA ISU — betulkan sebelum tanya render" if bad else "✅ LULUS (tiada frame tersesat/kelip)")
sys.exit(1 if bad else 0)
