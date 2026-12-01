#!/usr/bin/env python3
"""
Subtitle "GAYA WATERPARK MEKYUN" (LEARNINGS R92, editing-styles/sample-39/).

Bakar subtitle ayat penuh gaya vlog Mekyun (video Escape Park) atas mana-mana video 9:16:
  - TikTok Sans Bold, ±38 px pada lebar 1080 (skala ikut lebar video), putih
  - outline gelap nipis + bayang lembut (blur), TANPA kotak / highlight
  - tengah, pusat blok teks ±75% dari atas
  - ayat penuh 1–2 baris, PECAHAN BARIS SEIMBANG; emoji sentiasa melekat pada perkataan sebelumnya
  - pilihan: label produk italic tebal di atas (±13–16% dari atas), baris kedua lebih kecil

Guna:
  python3 -I tools/subtitle_waterpark.py in.mp4 out.mp4 --srt subtitle.srt [--labels labels.json] [--loudnorm]
  python3 -I tools/subtitle_waterpark.py in.mp4 out.mp4 --json subs.json        # [[mula, tamat, "teks", (pilihan) y_pusat, x_pusat, lebar_maks_px], ...]
  python3 -I tools/subtitle_waterpark.py --preview frame.png "Teks contoh 🥰" preview.png   # mock-up satu frame

labels.json: [[mula, tamat, ["Baris 1", "baris 2"], y_pecahan], ...]   cth. [[52.2, 57.0, ["Glade Luxury Spa Collection", "Scented Gel"], 0.13]]

Nota: pengguna minta saiz SAMA seperti video waterpark (38 px) walaupun bawah minimum X1 (≥40 px) — ini pengecualian
yang disahkan pengguna untuk gaya ini sahaja (R92).
"""
import argparse, json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "TikTokSans-VF.ttf")          # OFL, github.com/tiktok/TikTokSans
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

# ---- spec gaya (lebar rujukan 1080) ----
SIZE, WEIGHT, Y_CENTER, MAX_W, LINE_H = 38, 700, float(os.environ.get("SUB_Y_CENTER", 0.752)), int(os.environ.get("SUB_MAX_W", 860)), 1.45   # SUB_MAX_W: had lebar baris (zon selamat TikTok/Reels)


def font(sz, wt=WEIGHT, slant=0):
    f = ImageFont.truetype(FONT, sz)
    try:
        f.set_variation_by_axes([36, 100, wt, slant])   # opsz, wdth, wght, slnt
    except Exception:
        pass
    return f


def is_emo(ch):
    o = ord(ch)
    return o >= 0x1F000 or 0x2600 <= o <= 0x27BF or o in (0x200D, 0xFE0F, 0x2640, 0x2642, 0x2728)


def runs(t):
    out = []
    for ch in t:
        e = is_emo(ch)
        if out and out[-1][0] == e:
            out[-1][1] += ch
        else:
            out.append([e, ch])
    return out


_EF = None
_EC = {}
def emoji_img(cluster, sz):
    if (cluster, sz) in _EC:
        return _EC[(cluster, sz)]
    _EC[(cluster, sz)] = _emoji_img(cluster, sz)
    return _EC[(cluster, sz)]


def _emoji_img(cluster, sz):
    global _EF
    if _EF is None:
        _EF = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (180, 140)); ImageDraw.Draw(im).text((0, 0), cluster, font=_EF, embedded_color=True)
    bb = im.getbbox(); im = im.crop(bb) if bb else im
    return im.resize((max(1, int(im.width * sz / max(1, im.height))), sz))


def clusters(run):
    """Pecah satu larian emoji kepada emoji individu (kekalkan urutan ZWJ / FE0F / ton kulit)."""
    out = []
    for ch in run:
        o = ord(ch)
        if out and (o in (0x200D, 0xFE0F) or 0x1F3FB <= o <= 0x1F3FF or out[-1].endswith("\u200d")):
            out[-1] += ch
        else:
            out.append(ch)
    return out


def width(d, t, f, sz):
    return sum(sum(emoji_img(c, int(sz * 1.05)).width + 8 for c in clusters(s)) if e else d.textlength(s, font=f) for e, s in runs(t))


def tokens(t):
    words = []
    for w in t.split(" "):
        if words and w and all(is_emo(c) for c in w):
            words[-1] += " " + w          # emoji melekat pada perkataan sebelumnya
        else:
            words.append(w)
    return words


def wrap_greedy(d, words, f, sz, maxw):
    lines = [""]
    for w in words:
        test = (lines[-1] + " " + w).strip()
        if width(d, test, f, sz) <= maxw or not lines[-1]:
            lines[-1] = test
        else:
            lines.append(w)
    return lines


def wrap_balanced(d, t, f, sz, maxw):
    if "\n" in t:   # pecahan baris manual (cth. nama produk ikut susunan klien)
        return [x.strip() for x in t.split("\n")]
    if width(d, t, f, sz) <= maxw:
        return [t]
    words = tokens(t); best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        m = max(width(d, a, f, sz), width(d, b, f, sz))
        if best is None or m < best[0]:
            best = (m, [a, b])
    return best[1] if best and best[0] <= maxw else wrap_greedy(d, words, f, sz, maxw)


def draw_line(im, x, y, t, f, sz, stroke):
    d = ImageDraw.Draw(im)
    for e, s in runs(t):
        if e:   # setiap emoji dilukis berasingan (dulu 2 emoji bersebelahan → emoji kedua terpotong)
            for c in clusters(s):
                ei = emoji_img(c, int(sz * 1.05)); im.paste(ei, (int(x + 4), int(y + sz * 0.05)), ei); x += ei.width + 8
        else:
            d.text((x, y), s, font=f, fill="white", stroke_width=stroke, stroke_fill="black"); x += d.textlength(s, font=f)


CAP_LINES = os.environ.get("SUB_CAP_LINES") == "1"   # 1 = huruf besar pada huruf pertama setiap baris
X_CENTER = float(os.environ.get("SUB_X_CENTER", 0.5))   # pecahan lebar; <0.5 = geser kiri jauh dari butang kanan TikTok/Reels


def subtitle(im, text, scale=1.0, yc=None, xc=None, maxw=None):
    sz = round(SIZE * scale); f = font(sz); d = ImageDraw.Draw(im)
    cx = im.width * (X_CENTER if xc is None else xc)
    lines = wrap_balanced(d, text, f, sz, (MAX_W if maxw is None else maxw) * scale); lh = int(sz * LINE_H)
    if CAP_LINES:   # huruf pertama SETIAP baris huruf besar (pilihan pengguna, job Ayam Brand × Mekyun)
        lines = [l[:1].upper() + l[1:] for l in lines]
    y0 = int(im.height * (Y_CENTER if yc is None else yc)) - lh * len(lines) // 2
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for i, l in enumerate(lines):
        w = width(d, l, f, sz)
        sd.text((cx - w / 2 + 1 * scale, y0 + i * lh + 2 * scale), "".join(c for c in l if not is_emo(c)),
                font=f, fill=(0, 0, 0, 200), stroke_width=max(1, round(2 * scale)), stroke_fill=(0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(2.5 * scale)); im.alpha_composite(sh)
    for i, l in enumerate(lines):
        draw_line(im, cx - width(d, l, f, sz) / 2, y0 + i * lh, l, f, sz, max(1, round(scale)))
    return lines


def label(im, lines, yc, scale=1.0):
    d = ImageDraw.Draw(im); base = round(52 * scale); lh = int(base * 1.25); y0 = int(im.height * yc)
    for i, l in enumerate(lines):
        s = base if i == 0 else int(base * 0.8); f = font(s, 800 if i == 0 else 600, -6)
        draw_line(im, (im.width - width(d, l, f, s)) / 2, y0 + i * lh, l, f, s, max(2, round(3 * scale)))


def parse_srt(p):
    def ts(x):
        h, m, s = x.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
    out = []
    for blk in re.split(r"\n\s*\n", open(p, encoding="utf-8-sig").read().strip()):
        ls = [l for l in blk.splitlines() if l.strip()]
        for i, l in enumerate(ls):
            if "-->" in l:
                a, b = [x.strip() for x in l.split("-->")]
                out.append((ts(a), ts(b), " ".join(ls[i + 1:]))); break
    return out


def probe(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip().split(",")
    return int(r[0]), int(r[1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out", nargs="?"); ap.add_argument("extra", nargs="?")
    ap.add_argument("--srt"); ap.add_argument("--json"); ap.add_argument("--labels")
    ap.add_argument("--preview", action="store_true", help="inp=frame.png, out=teks, extra=output.png")
    ap.add_argument("--loudnorm", action="store_true", help="loudnorm 2 laluan ke -14 LUFS (R14); lalai: audio disalin")
    a = ap.parse_args()

    if a.preview:
        im = Image.open(a.inp).convert("RGBA"); subtitle(im, a.out, im.width / 1080); im.convert("RGB").save(a.extra)
        print("ok", a.extra); return

    subs = parse_srt(a.srt) if a.srt else [tuple(x) for x in json.load(open(a.json))] if a.json else []
    labs = [tuple(x) for x in json.load(open(a.labels))] if a.labels else []
    W, H = probe(a.inp); sc = W / 1080
    tmp = tempfile.mkdtemp(); inputs = ["-i", a.inp]; fc = []; last = "0:v"; k = 0
    for kind, items in (("s", subs), ("l", labs)):
        for it in items:
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            subtitle(im, it[2], sc, *(list(it[3:6]) + [None] * (3 - len(it[3:6])))) if kind == "s" else label(im, it[2], it[3], sc)
            f = os.path.join(tmp, f"{kind}{k:03d}.png"); im.save(f); k += 1
            inputs += ["-i", f]
            fc.append(f"[{last}][{k}:v]overlay=0:0:enable='between(t,{it[0]:.3f},{it[1]:.3f})'[o{k}]"); last = f"o{k}"
    if not fc:
        sys.exit("Tiada subtitle/label diberi (--srt / --json / --labels).")
    af = ["-c:a", "copy"]
    if a.loudnorm:
        js = subprocess.run(["ffmpeg", "-nostdin", "-i", a.inp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                             "-f", "null", "-"], capture_output=True, text=True).stderr
        m = json.loads(js[js.rindex("{"):js.rindex("}") + 1])
        af = ["-af", f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                     f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
                     "alimiter=limit=0.78:level=false,aresample=48000", "-c:a", "aac", "-b:a", "192k"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin"] + inputs + ["-filter_complex", ";".join(fc),
                    "-map", f"[{last}]", "-map", "0:a?", "-c:v", "libx264", "-crf", "18", "-preset", "slow",
                    "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]
                   + af + ["-movflags", "+faststart", a.out], check=True)
    print("ok", a.out, f"({len(subs)} subtitle, {len(labs)} label)")


if __name__ == "__main__":
    main()
