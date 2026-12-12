#!/usr/bin/env python3
"""FFRUN — render ffmpeg dengan PERATUS kemajuan, cache segmen, encoder perkakasan & proksi laju.

CLI:
  python3 -I tools/ffrun.py enc                     # encoder H.264 terpantas yang BETUL-BETUL jalan di mesin ini
  python3 -I tools/ffrun.py proxy <src...> --out px/ # proksi 540x960 (all-keyframe ringan) untuk analisis/semakan laju
  python3 -I tools/ffrun.py run --dur 87.7 --label IG -- <hujah ffmpeg tanpa 'ffmpeg'>
        → cetak "[IG] 42% · 0:37/1:27 · baki ~0:51" setiap ~5%

Dalam skrip Python (import):
  import sys; sys.path.insert(0, "tools"); from ffrun import run, cached, best_encoder, enc_args
  run([...hujah ffmpeg...], dur=87.7, label="IG")              # sama seperti subprocess, tapi ada %
  cached("r/v/03.mp4", key=dict(src=..., a=..., b=..., vf=...), make=lambda tmp: run([... , tmp]))
        → render HANYA jika parameter segmen berubah (hash disimpan dlm r/v/03.mp4.key). Ubah 1 babak = render 1 babak.
  enc_args("final")   → ["-c:v","libx264","-crf","18","-preset","slow"]  (kualiti penghantaran — lalai CPU)
  enc_args("preview") → encoder perkakasan jika ada (videotoolbox/nvenc/qsv), jika tidak libx264 veryfast crf 23

Nota: encoder perkakasan LAJU tapi fail lebih besar/kualiti sedikit rendah pada bitrate sama — guna untuk preview &
semakan; FINAL kekal libx264 (atau hw dengan bitrate tinggi jika pengguna minta laju).
"""
import hashlib, json, os, re, subprocess, sys, time, shutil

_ENC = None


def best_encoder():
    """Uji encode 1 saat sebenar — senarai '-encoders' sahaja tak cukup (cth. nvenc tersenarai tanpa GPU)."""
    global _ENC
    if _ENC: return _ENC
    for e in ("h264_videotoolbox", "h264_nvenc", "h264_qsv", "h264_amf"):
        r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=1",
                            "-c:v", e, "-f", "null", "-"], capture_output=True)
        if r.returncode == 0:
            _ENC = e; return e
    _ENC = "libx264"; return _ENC


def enc_args(kind="final"):
    if kind == "final":
        return ["-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p"]
    if kind == "segment":  # segmen perantaraan (akan di-encode semula di akhir) — laju & hampir tanpa rugi
        return ["-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p"]
    e = best_encoder()
    if e == "h264_videotoolbox": return ["-c:v", e, "-b:v", "6M", "-pix_fmt", "yuv420p"]
    if e == "h264_nvenc": return ["-c:v", e, "-preset", "p4", "-cq", "23", "-pix_fmt", "yuv420p"]
    if e == "h264_qsv": return ["-c:v", e, "-global_quality", "23", "-pix_fmt", "nv12"]
    if e == "h264_amf": return ["-c:v", e, "-quality", "speed", "-pix_fmt", "yuv420p"]
    return ["-c:v", "libx264", "-crf", "23", "-preset", "veryfast", "-pix_fmt", "yuv420p"]


def _fmt(s):
    s = max(0, int(s)); return f"{s // 60}:{s % 60:02d}"


def run(args, dur=None, label="render", step=5):
    """Jalankan ffmpeg (args tanpa 'ffmpeg') sambil cetak peratus. dur = tempoh OUTPUT (saat)."""
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-y", "-progress", "pipe:1", "-nostats"] + list(args)
    t0 = time.time(); last = -step
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for line in p.stdout:
        m = re.match(r"out_time_us=(\d+)", line)
        if m and dur:
            done = int(m.group(1)) / 1e6; pct = min(100, done / dur * 100)
            if pct - last >= step:
                last = pct; el = time.time() - t0
                eta = el / pct * (100 - pct) if pct > 0 else 0
                print(f"[{label}] {pct:3.0f}% · {_fmt(done)}/{_fmt(dur)} · baki ~{_fmt(eta)}", flush=True)
    err = p.stderr.read(); p.wait()
    if p.returncode:
        sys.stderr.write(err); raise subprocess.CalledProcessError(p.returncode, cmd)
    print(f"[{label}] 100% siap dalam {_fmt(time.time() - t0)}", flush=True)


def cached(out, key, make):
    """Bina 'out' melalui make(tmp_path) hanya jika key (dict) berubah sejak render lepas."""
    h = hashlib.sha1(json.dumps(key, sort_keys=True, default=str).encode()).hexdigest()
    kf = out + ".key"
    if os.path.exists(out) and os.path.exists(kf) and open(kf).read().strip() == h:
        return False  # guna semula
    tmp = out + ".tmp" + os.path.splitext(out)[1]
    make(tmp); os.replace(tmp, out); open(kf, "w").write(h)
    return True


def proxy(srcs, outdir):
    os.makedirs(outdir, exist_ok=True)
    for i, s in enumerate(srcs, 1):
        o = os.path.join(outdir, os.path.splitext(os.path.basename(s))[0] + ".mp4")
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", s],
                                 capture_output=True, text=True).stdout or 0)
        cached(o, dict(src=os.path.abspath(s), m=os.path.getmtime(s), v=2), lambda tmp: run(
            ["-i", s, "-map", "0:v:0", "-map", "0:a:0?", "-vf", "scale=540:-2,fps=30", "-c:v", "libx264", "-preset", "ultrafast",
             "-crf", "26", "-g", "1", "-c:a", "aac", "-b:a", "96k", "-ac", "1", tmp], dur=d, label=f"proksi {i}/{len(srcs)}", step=25))


if __name__ == "__main__":
    import argparse
    if len(sys.argv) > 1 and sys.argv[1] == "run":
        i = sys.argv.index("--") if "--" in sys.argv else len(sys.argv)
        ap = argparse.ArgumentParser(); ap.add_argument("x"); ap.add_argument("--dur", type=float); ap.add_argument("--label", default="render")
        o = ap.parse_args(sys.argv[1:i]); run(sys.argv[i + 1:], o.dur, o.label)
    elif len(sys.argv) > 1 and sys.argv[1] == "enc":
        print(best_encoder())
    elif len(sys.argv) > 1 and sys.argv[1] == "proxy":
        ap = argparse.ArgumentParser(); ap.add_argument("x"); ap.add_argument("src", nargs="+"); ap.add_argument("--out", default="px")
        o = ap.parse_args(); proxy(o.src, o.out)
    else:
        print(__doc__)
