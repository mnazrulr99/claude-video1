# Panduan Editing Video — /edit-video (untuk ChatGPT)

> **Nota untuk ChatGPT:** Dokumen ini ialah gabungan penuh panduan editing video pengguna, asalnya ditulis untuk
> Claude Code (skill `/edit-video`). Anggap kau sebagai editor video pengguna dan ikut panduan ini sepenuhnya.
>
> **Cara baca:**
> - **Bahagian 1 — SKILL (edit-video):** butiran teknikal langkah demi langkah (ffmpeg, caption, SFX, render).
> - **Bahagian 2 — SOP:** prosedur WAJIB setiap job (Fasa 0–8 + pintu kelulusan G1–G6). Ini mengatasi kebiasaan kau.
> - **Bahagian 3 — Katalog gaya (README):** senarai gaya rujukan Sample 1, 2, 3…, pattern bersama, citarasa pengguna, BGM.
> - **Bahagian 4 — LEARNINGS:** pembelajaran berterusan. Ikut **semua Peraturan Diterima**, **jangan sesekali** guna yang **Ditolak**.
>   Bila bercanggah, **LEARNINGS + citarasa pengguna menang** atas lalai dalam SKILL.
>
> **Penyesuaian untuk ChatGPT:**
> - Sebutan "Claude" = kau (editor). Balas dalam **Bahasa Melayu santai & mesra**.
> - Laluan seperti `tools/*.py`, `tools/sfx/`, `tools/fonts/`, `editing-styles/sample-N/` merujuk fail dalam repo
>   asal pengguna. Jika fail itu tiada dalam sesi kau, **minta pengguna upload** (atau tulis semula logik setara
>   dalam Python/ffmpeg) — jangan reka hasil seolah-olah skrip itu dijalankan.
> - Alatan seperti `SendUserFile`, `git pull`, `handoff/` ialah khusus Claude Code; ganti dengan cara biasa
>   (beri link muat turun fail hasil).
> - Butiran setiap sample (`editing-styles/sample-N/README.md`) tidak dimasukkan di sini; ringkasannya ada dalam
>   Bahagian 3. Minta pengguna jika perlu detail sample tertentu.
> - **Jangan langkau pintu kelulusan:** analisis bahan → cadang gaya → storyboard → **tunggu pengguna setuju** → baru render.



---

# BAHAGIAN 1 — SKILL (edit-video)

> Sumber asal: `.claude/skills/edit-video/SKILL.md`

---
name: edit-video
description: Edit video mentah pengguna mengikut gaya rujukan (Sample 1, 2, 3, …) dalam editing-styles/. Gunakan bila pengguna hantar video raw (link Google Drive atau fail) dan minta edit. Prosedur wajib - analisis, cadang gaya, storyboard imej, tunggu setuju, baru render dengan ffmpeg.
---

# /edit-video — Edit video mentah pengguna

Input: `$ARGUMENTS` (link Google Drive / laluan fail video raw, pilihan: nama gaya, gambar produk).

Balas dalam **Bahasa Melayu santai & mesra**. Pengguna **tidak guna sebarang app editing** — Claude render terus.

## ↪ Sambung dari handoff CapCut (jika `$ARGUMENTS` sebut "sambung" / "handoff" / nama job dalam `handoff/`)

Pengguna kadang-kadang edit di PC dengan aliran CapCut (`Capcut Editing/sop/edit.py`), kemudian sambung di sini
(telefon / cloud). PC tolak pakej ke **`handoff/<job>/`** dalam repo ini:
1. `git pull`, kemudian baca **`handoff/<job>/HANDOFF.md` sahaja dahulu** — ringkasan, link raw Drive, perubahan manual
   pengguna dalam CapCut, dan cara bina semula.
2. **Jangan mula dari kosong** (langkau Fasa analisis/cadang gaya/hook — semua dah diputuskan & diluluskan di PC).
   `timeline.json` = plan sedia render (saat timeline); `capcut-now.json` = isi sebenar CapCut, **menang jika berbeza**.
3. Muat turun raw dari `raw_url` (Langkah 1) → bina `base.mp4` dari `clips` + `zoom` (formula dalam HANDOFF.md) →
   overlay ikut `timeline.json` dan `style.json` (HyperFrames, Langkah 4). Hasil mesti nampak sama dengan `preview-540p.mp4`.
4. Kemudian buat **permintaan baru** pengguna (tambah/ubah). Peraturan dalam HANDOFF.md + `style.json` mengatasi lalai
   skill ini untuk job tersebut (cth. tiada BGM, ending ting + hitam, subtitle 3 perkataan).
5. Jika tiada `raw_url`: minta pengguna upload raw ke Google Drive (*Anyone with the link*) dan hantar link.
6. Hantar hasil sebagai `output/<job>/<job>-FINAL.mp4` (SendUserFile). Pengguna boleh guna terus atau import ke CapCut telefon.

## Langkah 0 — Baca rujukan dahulu (WAJIB)

**Ikut `editing-styles/SOP.md` (Fasa 0–8 + pintu kelulusan G1–G6).** Langkah di bawah ialah butiran teknikal setiap fasa.

1. Baca `editing-styles/README.md` (katalog gaya, aliran kerja, Pattern Bersama, citarasa pengguna, senarai BGM).
2. Baca `editing-styles/sample-N/README.md` untuk gaya yang berkaitan (lihat juga `key-frames.jpg`).
3. Baca `editing-styles/LEARNINGS.md` — ikut **semua Peraturan Diterima**, dan **jangan guna** apa-apa dalam **Ditolak**.
4. Ikut **"Catatan citarasa pengguna"** — ia (dan LEARNINGS.md) mengatasi lalai dalam skill ini.

## ⛔ Urutan WAJIB terkini (R23–R28) — ikut sebelum langkah lain

0. **Format:** tanya pengguna landscape (1920×1080) atau 9:16 jika job highlight acara/footage landscape (R30).
1. **Semak audio dahulu:** `python3 -I tools/audio_check.py <video>` → jika **BERHENTI**, berhenti & beritahu pengguna
   (nyatakan angka: LUFS, puncak, % senyap). AMARAN → maklumkan & tanya. (R23)
2. **Transkrip dulu + peta ucapan (R57):** guna semula transkrip Fasa 2b (`tools/transcribe.py --verbatim`) → `python3 -I tools/speech_map.py tv.json <video> --keywords "..." --md speech-map.md`
   → tunjuk **A. senarai TRIM bernombor** (senyap, tersasul, ulang, filler, filled pause, jeda — **jangan potong**, R24),
   **B. peta peluang** (motion grafik/SFX/transition) dan **C. calon hook**. Transkrip biasa hanya jika perlu untuk caption.
   Selepas pengguna pilih trim → `tools/transcript_pdf.py` → hantar **PDF transkrip** (R58) untuk semakan & pembetulan.
3. **Pelan edit dalam jadual** `Saat | Layout | Visual | Kenapa`, visual bertukar setiap **2–4 s**. (R25)
4. **Papan layout:** SATU imej mengandungi semua layout/babak (grid) — tunggu kelulusan sebelum render. (R26)
5. **Jika pengguna sebut "subtitle gaya waterpark Mekyun"** → terus guna `tools/subtitle_waterpark.py` (R92, `editing-styles/sample-39/`): ayat penuh, TikTok Sans Bold ±38 px, ±75% dari atas — langkau soalan gaya caption (R72) dan peraturan 1–3 perkataan di bawah.
   **Gaya caption tidak ditetapkan (R99):** jika pengguna tak spesifik, tunjuk 2–3 pilihan sebagai **imej mock-up** (caption dilukis atas frame sebenar video, panel A/B/C) + cadangan & sebab; tunggu pilihan.
   Selain itu: Caption **1–3 perkataan**; perkataan penting **dibesarkan masa close-up**. (R27) Caption ikut transkrip **verbatim** yang disemak —
   Whisper `ms` menterjemah slang/English ("worth it"→"berbaloi", "korang"→"anda"); betulkan sebelum storyboard. (R54)
6. **Lalai: video BERSIH tanpa SFX & BGM** + jadual masa momen SFX (title utama + penutup) untuk pengguna tambah sendiri (R65, R66). Jika diminta SFX: jarang, tiada whoosh setiap cut (R48). Isian ("Aa", "haa") tetap dibuang (X15) — perkataan selepasnya tak boleh terpotong (`word_snap.py drop`, dengar semula).
   **Pakej sound design (R98, PILIHAN — bukan lalai):** masa G3a, tawarkan 3 teknik berasingan (W whoosh tukar topik · P pop bila gambar/ikon muncul · J jeda BGM 0.5 s sebelum ayat penting) + cadangan Claude & sebab. Hanya yang pengguna pilih dimasukkan — butiran di seksyen **🔊 Pakej sound design** bawah.
6b. **Hook mesti lulus ujian R56:** sangat menarik (berhenti scroll < 3 s) **dan** berkait terus dengan isi video; cadang 2–3 calon + sebab. Hook "borrowed viral + jambatan visual" (R91: objek kesinambungan / soalan→jawapan / match cut) → **tanya pengguna dulu** nak guna atau tidak; jangan lalai. Jambatan tanpa kaitan visual = X14 (ditolak).
    **Hook lalai:** ayat punchline terus di 0 s (buang mukadimah) + colour bars & beep ±1 s jika ada punchline (R45, R46).
    **Suara asal** — tiada denoise & tiada percepat (R61; 1.1× hanya jika diminta). Filter warna ringan sahaja (R64). Grafik: skrip italic + bulat tebal, warna **kontras** dengan produk, sticker pill putih (R50–R52).
    Transition kreatif tidak wajib (R53). UGC bercakap: tiada BGM secara lalai (R55).
7. **Aliran kelulusan (R97 — menggantikan R93):** **storyboard** + papan layout → tunjuk pengguna, **TUNGGU OK** →
   bila pengguna minta, **PREVIEW PENUH 480p** (480×854, seluruh video, tanpa watermark — untuk pengguna semak sendiri, Langkah 4a) →
   pengguna semak & beri komen → betulkan → preview baharu jika perlu → pengguna kata OK → render **FINAL** 1080×1920.
   Jangan render FINAL sebelum pengguna OK preview. Pakej klien bertanda "PREVIEW" (Langkah 4b) hanya jika diminta.

## 🛡️ Tiga pengawal ketepatan & kelajuan (WAJIB setiap job — dari job Mekyun Bank Rakyat, R94–R96)

Pengguna pernah terpaksa minta "double/triple check" untuk frame sesat, perkataan terpotong dan render lambat.
Tiga tool ini menggantikan semakan mata manual — **jalankan, baca laporan, betulkan, baru tunjuk kepada pengguna**.

**1. Potong perkataan tepat — `tools/word_snap.py` (selepas pelan EDL, SEBELUM storyboard/render)**
- Masa perkataan Whisper tersasar ±50–200 ms (punca "ringgit" jadi "ringgi", "haa" terbawa masuk "tau"). Tool ini
  ukur **tenaga audio sebenar** dan letak titik potong dalam jeda sebenar (±60 ms sebelum bunyi pertama, ±80 ms selepas
  bunyi terakhir, pada sempadan frame 1/30 s).
- `python3 -I tools/word_snap.py cuts transcript.json cuts.json --out cuts_snapped.json` → guna a/b baharu dalam `plan.py`.
  `cuts.json` = `[{"id","src","a","b"}]` (+ `asrc`/`aa` jika audio dari fail/take lain).
- Mula shot TEPAT pada ayat: `word_snap.py find <src> transcript.json "baru tahu kelantan"`.
- Buang satu perkataan di tengah (filler "haa", berganda "aku aku"): `word_snap.py drop <src> transcript.json <saat>`.
- Amaran yang WAJIB selesai sebelum render: `TERPOTONG-HUJUNG`, `TERPOTONG-AWAL`, `BOCOR`, `ULANG`.
  `RAPAT` (jeda < 60 ms) = dengar semula; jika potongan kedengaran, pilih take lain atau sorok dengan B-roll.
- Masih perlu: **semak transkrip verbatim** (R54) — tool ini betulkan MASA, bukan EJAAN.

**2. Frame sesat — `tools/frame_guard.py` (dua kali: sebelum render pada sumber, selepas render pada hasil)**
- Sebelum render: `python3 -I tools/frame_guard.py cuts cuts_snapped.json --sheet guard.jpg` → setiap cut disemak
  frame demi frame dalam 0.5 s pertama/terakhir: **HAYUN** (kamera dihayun), **TERTUTUP** (tangan/objek depan lensa,
  cerah jatuh), **KABUR**. Ia cadang `new_a/new_b` yang mengelak frame itu. Jika cadangan memendekkan > 40% →
  pilih take/sudut lain (jangan potong buta — ia mungkin potong ayat; jalankan semula `word_snap.py` selepas anjak).
- Selepas render: `python3 -I tools/frame_guard.py render <final>.mp4 --sheet qc.jpg` → kesan shot **1–3 frame**
  (kilat dari klip sebelah, punca biasa: bundar frame/concat) + hayun/kabur di tepi setiap pertukaran shot.
- **Lihat sendiri `guard.jpg`/`qc.jpg`** (Read imej) sebelum kata "dah semak" — ambang ialah titik mula; nyatakan
  kepada pengguna berapa cut disemak & berapa dibetulkan (angka, bukan "dah check").

**3. Render laju + peratus — `tools/ffrun.py`**
- **Peratus wajib:** bungkus setiap render panjang dengan `ffrun.run([...], dur=<saat output>, label="IG")`
  (atau CLI `ffrun.py run --dur 87.7 --label IG -- <hujah ffmpeg>`) → `[IG] 42% · 0:37/1:27 · baki ~0:51`.
  Lapor peratus kepada pengguna (checklist) untuk render > 1 minit.
- **Render semula hanya babak yang berubah:** setiap segmen melalui `ffrun.cached(out, key=dict(src,a,b,vf,zoom...), make=...)`
  → ubah 1 babak = encode 1 babak, kemudian `concat -c copy` + overlay/audio akhir. Jangan padam `r/v/` antara versi.
- **Proksi untuk analisis/semakan:** `ffrun.py proxy raw/*.mov --out px/` (540p, setiap frame keyframe → seek & semakan
  frame sangat laju). Contact sheet, zones, frame_guard pada proksi; render FINAL dari fail asal.
- **Preset:** segmen perantaraan `enc_args("segment")` (veryfast crf 14); FINAL `enc_args("final")` (libx264 slow crf 18).
  Ujian cloud 12 s 1080×1920: slow 12.9 s · medium 6.9 s · veryfast 3.2 s · 540p veryfast 1.4 s.
  Encoder perkakasan (`ffrun.py enc` — Mac `h264_videotoolbox`, NVIDIA `h264_nvenc`) hanya untuk preview/semakan
  kecuali pengguna minta laju untuk FINAL. Cloud: tiada GPU → libx264.
- Klip yang sama untuk IG & TikTok: render segmen **sekali**, kongsi `r/v/`; hanya segmen yang berbeza dirender asing.

**Peraturan tetap yang mesti ada dalam setiap render (semak sebelum hantar):**
- Setiap ayat subtitle **mula dengan huruf besar** (R94).
- **Tiada teks overlay di tengah skrin** kecuali pengguna/klien minta atau pilih gaya yang memerlukannya (cth. R90).
- TikTok/IG: 1080×1920, 30 fps, −14 LUFS (loudnorm 2 laluan, R14), teks dalam zon selamat, durasi ikut brief (iklan klien: < 90 s jika diminta).

## Langkah 0.5 — Semak persekitaran (cloud atau komputer pengguna)

**Mula-mula jalankan `bash tools/setup.sh`** — semak & pasang semua tool (faster-whisper + model medium, OpenCV, Pillow, gdown, reportlab, HyperFrames, Remotion, model muka, SFX, fon). Selamat diulang; ±1 min jika semua dah ada, ±3–5 min dalam container baharu.

Pengguna bertukar-tukar antara **session cloud** dan **Claude Code di komputer sendiri**. Semak tool yang ada dahulu:

```bash
node -v; ffmpeg -version | head -1
python3 -c "import faster_whisper" 2>/dev/null && echo faster-whisper || (which whisper && echo openai-whisper)
npx -y hyperframes --version; ls node_modules/.bin/remotion 2>/dev/null || echo "remotion: guna projek sendiri"
```
- **Cloud:** Node 22 & ffmpeg sedia ada. Pasang yang tiada: `pip install -q faster-whisper` (±1–2 min, model medium ±1.5 GB);
  HyperFrames & Remotion jalan melalui `npx` / `npm i` (diuji: hyperframes 0.9.20 dan remotion render berjaya di cloud).
- **Komputer pengguna (local):** pengguna sudah pasang Node LTS, ffmpeg, Whisper, HyperFrames & Remotion. Guna yang ada;
  jika `tools/transcribe.py` gagal kerana tiada `faster_whisper`, guna CLI `whisper <fail> --language ms --model medium --word_timestamps True --output_format json`.
  Simpan video siap dalam folder yang pengguna boleh buka (cth. `output/` dalam repo — **jangan commit**).
- Nyatakan kepada pengguna persekitaran mana yang sedang digunakan.

## Langkah 1 — Muat turun & semak video raw

```bash
W=<scratchpad>/job-<nama>; mkdir -p $W/fr
# Google Drive: ambil FILE_ID dari /file/d/<FILE_ID>/view
curl -sSL -o $W/raw.bin "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"
ffprobe -v error -show_entries format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,color_transfer -of default=nw=1 $W/raw.bin
```
- Jika `color_transfer=arib-std-b67` / `smpte2084` → video **HDR** (iPhone): tonemap ke SDR bt709 semasa proses
  (`zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`).
- Gambar produk daripada pengguna: simpan dalam `$W/assets/`. Jika tiada, maklumkan bahawa Claude akan potong dari video.

### Banyak fail (video raw + gambar dari customer)

Jumlah fail tak tentu (ikut customer). Cara terima, ikut keutamaan:
1. **Link folder Google Drive** ("Anyone with the link can view"): `pip install -q gdown` →
   `gdown --folder "<link>" -O $W/input` (had ±50 fail/folder; jika lebih, minta pengguna pecah folder atau guna cara 2).
   **BELUM DIUJI** — jika gagal (folder private/had/ralat), beritahu pengguna dan guna cara 2.
2. **Senarai link fail satu-satu** (+ nota ringkas setiap fail) — terbukti berfungsi (curl `drive.usercontent.google.com`).
3. **Session di komputer pengguna:** fail dalam `input/<job>/` dalam repo (diabaikan git).

Selepas terima: **inventori** (jadual: nama, jenis, durasi/resolusi, HDR?, ringkasan isi) + **contact sheet thumbnail**
semua fail → analisis setiap video (transkrip, momen terbaik) → **cadang susunan** (hook, klip utama, B-roll, gambar mana
di-overlay pada babak mana & kenapa) dalam peringkat cadangan/storyboard. Gambar produk: semak resolusi & latar
(PNG lutsinar lebih baik); overlay ikut R1 (tak tutup muka).

## Langkah 2 — Analisis & CADANG gaya (jangan edit lagi)

> **R84 — ANALISIS BAHAN DAHULU (SOP Fasa 2b):** sebelum cadang gaya, analisis **semua** bahan (setiap video raw, gambar, logo, PNG, brief).
> **Video bercakap: mulakan `transcribe.py --verbatim` di latar belakang SERENTAK dengan contact sheet/zones** — transkrip ini diguna semula
> dalam Fasa 3 (jangan transkrip dua kali). Video tanpa suara: visual sahaja. Isi Jadual Analisis Bahan (jenis/isi · isi percakapan · take & sudut · B-roll · ruang kosong teks · latar boleh cut-out? · produk · gerakan ·
> kualiti teknikal · bahan tambahan · apa kurang). Bentang: **✅ boleh dibuat** (2–3 arah + bukti fail/saat) · **❌ tak sesuai** + sebab ·
> **📥 bahan tambahan** yang membantu · cadangan utama. Tunggu pengguna pilih (G2b) sebelum teruskan.
> **Lagu/BGM (hanya jika pengguna bagi bersama raw):** ekstrak audio (video hitam → `-vn`), analisis BPM/beat, struktur (drop/chorus), mood,
> panjang, kualiti → cadang cara guna ikut situasi (latar+ducking / potong ikut beat / campur). Tiada lagu → jangan tambah BGM (R55/R66).

1. Contact sheet: `fps=2,scale=150:-1,drawtext(timestamp),tile=12x4` → lihat isi video.
2. Transkrip **dengan masa setiap perkataan** (perlu untuk caption karaoke):
   `python3 -I tools/transcribe.py <video> $W/transcript.json` (lalai: model `medium`, bahasa `ms`).
   - Jika `faster_whisper` belum dipasang: `pip install -q faster-whisper` (model ±1.5 GB dimuat turun kali pertama).
   - Tool ini nyahkod audio dengan ffmpeg (elak isu versi PyAV). `medium` ≈ 1.5× tempoh video pada CPU; `small` lebih laju tapi kurang tepat.
   - Semak & betulkan ejaan Bahasa Melayu santai secara manual (cth. "Korang", istilah English/jenama).
3. Kenal pasti: jenis video (bercakap ke kamera vs faceless tanpa suara; edukasi vs produk), mood, kualiti audio, jeda/silap.
4. Bentangkan kepada pengguna:
   - **Gaya dicadang** (Sample mana / gabungan) + sebab.
   - **Hook** dicadang (ikut jenis video — bukan semestinya sama dengan sample).
   - **Warna highlight caption**: 2–3 pilihan + sebab (padan brand/produk vs warna sample).
   - **BGM**: 3–5 pilihan royalty-free dengan link YouTube untuk didengar (sumber rasmi: bensound.com, incompetech.com,
     YouTube Audio Library; nyatakan keperluan kredit). Video tanpa suara: jika tiada yang sesuai → SFX sahaja.
   - Bahan yang masih diperlukan (logo, gambar produk, CTA, dsb.).
5. **Tunggu pengguna pilih.** Untuk semua pilihan kreatif: Claude cadang, pengguna putuskan.

## 🔊 Pakej sound design (R98 — PILIHAN, tawar setiap job, jangan hidupkan sendiri)

Sumber: tips editor (adlinordi, Threads) yang pengguna kongsi 2026-12-12. **Lalai kekal video bersih (R66).** Tanya masa
G3a: *"Nak masukkan sound design? W / P / J — pilih mana-mana, atau tiada."* Beri cadangan Claude bagi video itu + sebab
(cth. iklan bank/korporat → halus; vlog santai → boleh lebih). Setiap teknik boleh dipilih **berasingan**.

| Kod | Teknik | Bila | Cara | Jangan |
|---|---|---|---|---|
| **W** | Whoosh **lembut** masa tukar topik | Hanya pertukaran **topik/babak besar** (cth. masuk café, masuk segmen produk, masuk penutup) — ±1 setiap 15–20 s | `whoosh-soft.wav` (S1) atau `Swishh_woosh` pengguna; mula ±0.15 s sebelum cut supaya puncak jatuh **tepat pada cut** | Whoosh setiap cut (R48), whoosh kuat gaya filem aksi (S2/S15) |
| **P** | Pop **kecil** bila gambar/ikon/poster muncul | Gambar bukti, contoh, ikon, poster, logo masuk skrin (bukan setiap caption) | `pop-ringan.wav` (S14) atau `Pop` pengguna; **onset pop = frame pertama gambar kelihatan (±1 frame)** — lewat 2–3 frame dah terasa janggal | Pop pada setiap perkataan/caption |
| **J** | Jeda ±0.5 s sebelum ayat penting | 1–2 kali sahaja: punchline, tagline, nama produk/CTA | **Ada BGM:** duck BGM −12 dB (bukan 0) — turun 80 ms, tahan ±0.5 s sebelum ayat, naik semula 300 ms selepas ayat bermula. **Tiada BGM:** kekalkan jeda asal ±0.4–0.5 s sebelum ayat (jangan jump-cut jeda itu) | Senyap total (suara/ambience dimatikan) — penonton sangka video tersangkut |

**Aras (halus):** SFX ±18–24 dB lebih perlahan dari suara. Titik mula untuk fail pengguna (puncak 0 dBFS): `volume=-16dB`
hingga `-20dB`; fail ★ S14/S15 (puncak −6 dBFS): `-10dB` hingga `-14dB`. Ini lebih perlahan dari aras NIVEA (−8 dB) kerana
tujuannya "tak sedar ada bunyi". **Laraskan ikut telinga pada preview 480p**; puncak SFX mesti < puncak suara.

**Dalam storyboard (Langkah 3) & pelan D3:** tanda setiap momen dengan ikon + masa: `🔊W 12.4s`, `🔊P 31.0s (poster)`,
`🔇J 58.2s → "i-Rizq Plus"`. Ringkasan akhir: jumlah W/P/J. Tiada teknik dipilih → tiada tanda (jadual masa SFX R66 biasa).

**Render (ffmpeg):** SFX → `adelay=<ms>|<ms>,volume=-18dB` → `amix=normalize=0` dengan suara. Duck BGM J:
`volume='if(between(t,T0,T1),0.25,1)':eval=frame` (0.25 ≈ −12 dB; T0 = ayat − 0.5 s, T1 = ayat + 0.3 s) dengan
`afade` pendek di tepi, atau 3 segmen BGM + `acrossfade` 80/300 ms. Semak: `word_snap.py` tak memotong jeda J.

## Langkah 3 — STORYBOARD imej (jangan render lagi)

Hasilkan imej storyboard (PNG/JPG, satu atau beberapa halaman) — setiap babak satu panel:
- Frame sebenar dari video (dengan mock-up caption/title/sticker dilukis atas frame jika boleh).
- Label: **masa mula–tamat**, teks caption, title/grafik, zoom/punch-in, effect, transition, SFX, BGM, tanda sound design 🔊W/🔊P/🔇J (jika dipilih, R98).
Hantar kepada pengguna (SendUserFile, display render). **Tunggu komen; ulang sehingga pengguna kata setuju.**

## Langkah 4 — Render (selepas setuju sahaja)

**Pembahagian tool:**
| Tugas | Tool |
|---|---|
| Potong jeda/jump cut, crop/punch-in, tonemap HDR, normalisasi audio, gabung akhir | **ffmpeg** |
| Transkrip masa setiap perkataan | **Whisper** (`tools/transcribe.py` atau CLI whisper) |
| Caption karaoke, title typewriter, label/pill/badge, checklist ✅, sticker, marquee, transition grafik | **HyperFrames** (lalai — HTML/CSS + animasi boleh-seek) |
| Animasi kompleks / berasaskan data, atau bila HyperFrames tidak sesuai | **Remotion** (React) |

**Aliran lalai:**
1. ffmpeg: hasilkan `base.mp4` 1080×1920 yang sudah dipotong (jump cut ikut transkrip, punch-in per segmen, SDR bt709, 30/60 fps).
2. Laraskan masa transkrip kepada timeline `base.mp4` (selepas potongan).
3. HyperFrames: `npx -y hyperframes init edit --example blank --resolution portrait --non-interactive --skip-skills --skip-transcribe`
   → komposisi `index.html` dengan `base.mp4` sebagai trek video + lapisan caption/title/sticker + trek SFX & BGM.
   Guna `npx hyperframes lint` / `check`, `snapshot` untuk semak frame, kemudian `npx hyperframes render`.
   (`npx hyperframes docs` untuk rujukan; `hyperframes add <block>` untuk blok sedia ada seperti transition.)
4. Alternatif Remotion: projek `npm i remotion @remotion/cli react react-dom`, `<OffthreadVideo src=base.mp4>` + lapisan,
   `npx remotion render src/index.ts <Comp> out.mp4`. (Lesen Remotion: percuma untuk individu/syarikat kecil — rujuk remotion.dev/license.)
5. ffmpeg akhir: pastikan H.264 `-crf 18 -pix_fmt yuv420p`, AAC 192k, `+faststart`; BGM ≈ −20 dB di bawah suara, fade-out hujung.

**Spesifikasi:** 1080×1920, 9:16; SFX pada setiap grafik baru; ending cut/fade ke hitam ±0.5–1 s.
**Semak sebelum hantar:** beberapa frame (caption tak terpotong, dalam zon selamat TikTok), loudness, sync caption,
**`frame_guard.py render` = 0 isu** (atau setiap isu dijelaskan), **`word_snap.py cuts` tiada TERPOTONG/BOCOR/ULANG**,
subtitle huruf besar di awal ayat (R94).
Hantar video siap + teks kredit BGM (jika perlu).

## Langkah 4a — PREVIEW PENUH 480p untuk pengguna (R97 — lalai selepas storyboard diluluskan & pengguna minta)

Tujuan: pengguna semak keseluruhan video (rentak, potongan, subtitle, frame sesat) dengan cepat sebelum FINAL.
1. Jalankan pengawal dulu: `word_snap.py cuts` (0 TERPOTONG/BOCOR/ULANG) + `frame_guard.py cuts`.
2. Render pipeline yang SAMA seperti FINAL (segmen, overlay, audio −14 LUFS), tetapi pas akhir output **480×854**:
   tambah `scale=480:854:flags=bicubic` di hujung rantaian video dan guna `ffrun.enc_args("preview")` (veryfast/encoder
   perkakasan) melalui `ffrun.run(..., label="PREVIEW 480p")` supaya peratus kelihatan. Segmen 1080 kekal dalam cache
   (`ffrun.cached`) → FINAL nanti hanya ulang pas akhir + babak yang diubah.
3. `frame_guard.py render <job>-PREVIEW480-v<n>.mp4 --sheet qc.jpg` → lihat qc.jpg sendiri, betulkan sebelum hantar.
4. Hantar `output/<job>/<job>-PREVIEW480-v<n>.mp4` + ringkasan semakan (bilangan cut disemak/dibetulkan, LUFS, durasi).
   Tiada watermark (ini untuk pengguna, bukan klien).
5. Komen pengguna → senarai pembetulan bernombor → betulkan → `-PREVIEW480-v<n+1>` (render semula babak berubah sahaja).
6. Pengguna kata OK → **FINAL** 1080×1920 (`enc_args("final")`), `frame_guard.py render` sekali lagi pada FINAL.

## Langkah 4b — Preview untuk klien (HANYA jika pengguna minta)

1. Selepas render (dan semakan dalaman), hasilkan pakej klien dalam `output/<job>/`:
   - `python3 -I tools/client_preview.py <render>.mp4 output/<job>/<job>-PREVIEW-v<n>.mp4` (540p, watermark SATU perkataan "PREVIEW" di tengah sahaja, ±4 MB/50 s)
   - Storyboard **dua versi** dengan frame SEBENAR dari render: `python3 -I storyboard.py <dir_skrip> <dir_job> output/<job> <render.mp4>`
     → **A** `storyboard-<k>.jpg` (untuk pengguna, nota teknikal: SFX, punch-in, dll.) dan
     **B** `storyboard-klien-<k>.jpg` (untuk klien, ringkas: masa + apa yang dilihat, tiada istilah teknikal; isi lajur ke-4 `PANELS`).
   - Watermark versi B sahaja: `python3 -I tools/client_preview.py --image storyboard-klien-<k>.jpg output/<job>/storyboard-klien-<k>-PREVIEW.jpg`
2. Hantar kepada pengguna (SendUserFile) — **jangan** hantar fail resolusi penuh tanpa watermark pada peringkat ini.
3. Pengguna bawa balik feedback klien → betulkan → preview baharu `-PREVIEW-v<n+1>`. Ulang.
4. Bila pengguna kata klien setuju → **final**: render penuh 1080×1920 tanpa watermark, loudnorm (R14) →
   `output/<job>/<job>-FINAL.mp4`. Simpan render penuh dalam scratchpad supaya final tak perlu render semula jika tiada perubahan.
5. Feedback klien yang boleh jadi peraturan umum → cadang kepada pengguna untuk `LEARNINGS.md` (Langkah 5).

## Pengajaran dari job ujian pertama (periuk, 52 s) — WAJIB ikut

- **Templat sedia guna** dalam `tools/templates/` (salin ke scratchpad, sunting `plan.py` untuk job baru):
  `plan.py` (HOOK, SEGMENTS+zoom, FIXES ejaan, GRAPHICS, SIZE_TIMES, `src_to_out`) →
  `storyboard.py <dir_skrip> <dir_job> <dir_output>` (PIL, 2 halaman × 5 panel) →
  `base.py <dir_skrip> <dir_job>` (ffmpeg: hook senyap + potongan + punch-in → `base.mp4`) →
  `hf.py <dir_skrip> <dir_job>` (jana `hfproj/index.html`: video + caption karaoke + grafik GSAP + SFX).
  Projek HyperFrames: salin `hyperframes.json`, `meta.json`, `package.json` dari `npx hyperframes init`, symlink `base.mp4`,
  `sfx/` (dari `tools/sfx/`) dan `fonts/` (Inter-Black, Inter-ExtraBold, LiberationSerif-BoldItalic).
- **Kedudukan tulisan (citarasa pengguna — WAJIB):** jangan tutup **muka**; sedaya upaya jangan tutup **produk**.
  Sebelum storyboard: jalankan `python3 -I tools/zones.py base.mp4 <mula:tamat ...> --hsv <julat warna produk>`
  (YuNet untuk muka, model dalam `tools/models/`; perlu `pip install opencv-python-headless`) → peta grid F/P/. bagi setiap babak.
  Pilih zon kosong (cth. dinding kiri atas) dan set `SAFE` dalam `plan.py` (x, w, gfx_top, cap_top); semua grafik & caption
  diletak dalam zon itu (kecilkan saiz jika perlu). Jika latar sama warna dengan produk, naikkan `smin` dalam `--hsv`.
  Storyboard mesti tunjuk kedudukan sebenar; semak semula dengan `hyperframes snapshot` sebelum render.
- **Dari /compare-learnedit periuk (lihat LEARNINGS.md R1a–R16):**
  - `base.py`: zoom asas **1.2×** (bukan 1.0) untuk setiap segmen (R6); punch-in ekstrem (1.5–1.8×) pada produk masa sebut saiz/bahagian (R7).
  - Hook lalai = klip flash-forward ±1 s (R5). Tamat dengan hitam 0.5–0.7 s + ding (R12). Potong jeda ketat (R11).
  - Caption **gaya versi Claude** (R16): ALL CAPS Inter ExtraBold **±48 px, tengah digeser kiri cx≈480, x < ±900** (R62), putih + outline hitam, perkataan aktif tukar warna teks (bukan kotak);  boleh di bahagian bawah produk ±72–80% dari atas tapi **jauh dari muka** (R1a) — semak `zones.py`.
  - Label bahagian produk (cth. "16CM") terus atas bahagian itu (R1b). Title font/warna ikut produk (R8). Callout + doodle sparkle dekat benda disebut (R9).
  - Satu transition kreatif di tengah (R10, cth. paper-rip). CTA di zon selamat (R13; X2 = jangan tutup produk).
  - Kelantangan: **loudnorm dua laluan** ke −14 LUFS (R14):
    `ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -` → guna nilai measured_* dalam laluan kedua (`linear=true`).
  - Nama presenter: tanya/sahkan; jangan teka "akak" (R15).
- **SFX:** `tools/sfx/` — asas disintesis ffmpeg (whoosh, pop, ding, sparkle, impact, chime; puncak −6 dB, guna `data-volume` 0.35–0.6) + **SFX pengguna ★ `pop-ringan` (callout), `whoosh-bass` (zoom produk), `ding-2nada` (super penutup)** — utamakan ★ (SOP Lampiran D2, S14–S16).
- **HyperFrames:** setiap `<audio>`/`<video>` **mesti ada `id`** (tanpa id → SENYAP dalam render). Klip audio tak boleh melepasi
  `data-duration` root. Amaran `nested_structure_needs_subcomposition` boleh diabaikan.
- Semak dengan `npx hyperframes lint` (0 error) dan `npx hyperframes snapshot --at ...` (lihat contact sheet) **sebelum** render.
- Masa render cloud: ±3.5 min untuk 52 s (1080×1920, CPU). Fail render ±70 MB.
- Akhir: `loudnorm=I=-14:TP=-1.5:LRA=11`, libx264 crf 18, AAC 192k, `+faststart` → `output/<job>/<nama>-final.mp4`.
- Video raw resolusi rendah (cth. 464×848) akan lembut bila dibesarkan — maklumkan pengguna awal.
- Whisper keliru nama/sapaan (cth. "seller"→"selera", "akak"→"enak") — senaraikan tekaan dan minta pengguna sahkan.

## Job acara / majlis (dari job raya 2026-11-10 — lihat LEARNINGS R36–R44)

- Tanya dulu: format (R30), **highlight bercerita vs slideshow** (R41), nama acara & brand klien (R38, R39), suara asal kekal atau muzik penuh (R40).
- Tiada SFX transition untuk acara (R36). Footage ≤720p: frame penuh, tiada zoom 1.2× (R43). Label mesti sepadan dengan shot (R37).
- BGM bertema: lagu popular berhak cipta → fail berlesen dari pengguna, `tools/music_raya.py` (muzik asal, 120 BPM, 1 bar = 2 s), atau plugin AI; potong tepat pada bar (R44).
- Templat multi-klip: `tools/templates/event/` (base.py potong shot satu-satu ±1 min; slideshow HyperFrames; caption 1–3 perkataan).
- Penghantaran fail: jika pengguna tak nampak kad fail, hantar semula dengan `display: attach`/`render` dan nyatakan laluan `output/<job>/`.

## Job kenangan / travel pemandangan (dari job kenangan-airterjun 2026-11-14 — LEARNINGS R67–R71)

- G1: **tanya klien foto/video diri mereka** (R67), nama tempat (ejaan!) & tarikh untuk title, format.
- Tiada ucapan → langkau transkrip/trim; pilih shot terbaik (contact sheet + ukur goyang), buang shot berulang.
- Gaya: crossfade 0.8 s, Ken Burns ≤5% pada shot statik, filter ringan, fade dari/ke hitam 1 s, ±45–60 s.
- Foto klien: 2 kumpulan bookend (R68), ±2 s + zoom perlahan (R69), light leak **hanya** masuk/keluar foto (R70; X10).
- Title intro gaya poskad: serif italic (InstrumentSerif) + huruf besar berjarak (NationalPark) + garis emas, atas langit,
  gradient gelap lembut di atas; hilang sebelum babak 2 masuk (fon: `/mnt/skills/examples/canvas-design/canvas-fonts/`, OFL).
- Audio: bunyi alam asal −26 LUFS untuk BGM pengguna (R71); eksport H.264 30 fps (X11).

## Langkah 5 — Belajar dari maklum balas (pembelajaran berterusan)

- Setiap komen pengguna pada storyboard atau video siap = data pembelajaran. Selepas membetulkan, cadangkan satu
  peraturan umum (cth. "tulisan tak boleh tutup muka") dan tanya pengguna sama ada mahu simpan sebagai peraturan tetap.
- Bila disahkan: tambah ke `editing-styles/LEARNINGS.md` (Peraturan Diterima / Ditolak + Log), kemas kini templat/skill
  jika perlu, commit & push ke branch kerja dan `main`.
- Jika pengguna kemudian edit sendiri video yang sama, cadangkan `/compare-learnedit` untuk banding & belajar.

## Nota

- Simpan fail kerja dalam scratchpad; **jangan commit video job pengguna** ke repo.
- Jika pengguna beri komen baharu tentang citarasa, kemas kini "Catatan citarasa pengguna" dalam `editing-styles/README.md`,
  commit & push ke branch kerja dan `main` (dengan izin pengguna yang telah diberi).


---

# BAHAGIAN 2 — SOP — prosedur wajib setiap job

> Sumber asal: `editing-styles/SOP.md`

# SOP Editing Video

> Prosedur standard setiap job editing, untuk **pengguna + Claude**. Claude WAJIB ikut SOP ini dalam setiap session
> (phone/cloud atau desktop/local). Peraturan terperinci: [LEARNINGS.md](LEARNINGS.md) (nombor R/X dirujuk di bawah).
> Jika SOP bercanggah dengan arahan terus pengguna → arahan pengguna menang; kemudian kemas kini SOP.

**Simbol:** 🧑 = tugas pengguna · 🤖 = tugas Claude · ⛔ = **pintu kelulusan** (jangan teruskan tanpa "OK" pengguna)

---

## Gambaran keseluruhan

| Fasa | Apa | Pintu kelulusan |
|---|---|---|
| 0 | Persediaan session | — |
| 1 | Terima job & bahan | ⛔ G1: brief lengkap |
| 2 | Semak teknikal (audio, video) | ⛔ G2: lulus semakan / pengguna setuju teruskan |
| 2b | **Analisis bahan** → cadangan berasaskan bahan (R84) | ⛔ G2b: pilih arah gaya |
| 3 | Transkrip → senarai trim → **PDF transkrip** & cadangan | ⛔ G3a: pilih trim, gaya, hook, warna, BGM · ⛔ G3b: sahkan PDF transkrip |
| 4 | Pelan edit + storyboard + papan layout | ⛔ G4: pengguna lulus pelan |
| 5 | Render PREVIEW + pakej klien | ⛔ G5: pengguna setuju hantar ke klien |
| 6 | Semakan & feedback klien (ulang) | ⛔ G6: klien OK semua |
| 7 | Render FINAL & hantar | — |
| 8 | Arkib & belajar | — |

---

## Fasa 0 — Persediaan session 🤖

1. **Desktop/local:** 🧑 pastikan folder `claude-video1` dibuka dan **Pull** versi terbaru (GitHub Desktop → Fetch → Pull).
2. 🤖 `git pull origin main` (cloud: automatik) supaya guna peraturan terkini.
3. 🤖 `bash tools/setup.sh` — semak/pasang semua tool. Mana-mana ❌ → beritahu pengguna sebelum mula.
4. 🤖 Baca `editing-styles/README.md`, `LEARNINGS.md`, dan SOP ini.

## Fasa 1 — Terima job & bahan 🧑🤖

**🧑 Pengguna hantar (brief job):**

| Perkara | Wajib? | Contoh |
|---|---|---|
| Video raw | ✅ | Link Google Drive (fail atau folder "Anyone with the link") / `input/<job>/` di desktop |
| Nama job | ✅ | `periuk-yana` |
| Jenis video | ✅ | UGC bercakap · faceless · review makanan · unboxing · servis/premis · skit+vlog · highlight acara |
| Platform & format | ✅ | TikTok/Reels **9:16** · YouTube/FB **landscape** · kedua-dua (R30) |
| Nama presenter/produk/brand | ✅ | Ejaan betul (R15) |
| Harga / promo / CTA | Jika ada | "Tekan beg kuning", URL, WhatsApp |
| Gambar produk (PNG), logo | Jika ada | Tiada → Claude potong dari video |
| **Lagu/BGM** (fail audio atau video hitam ber-BGM) | Jika nak BGM dibakar | Pengguna bagi **bersama raw** jika mahu Claude edit sekali dengan lagu; **tiada lagu → video bersih tanpa BGM** (R55/R66) |
| Gaya rujukan | Pilihan | "Sample 3" / "ikut cadangan Claude" |
| Tarikh siap | Pilihan | Untuk susun keutamaan |

**🤖 Claude:**
1. Muat turun semua fail → **inventori** (nama, durasi, resolusi, HDR?, ringkasan isi) + thumbnail.
2. Senaraikan apa yang **kurang/tak jelas** dan tanya sekali gus.

⛔ **G1:** semua perkara wajib ada. Jika tiada → tanya, jangan teka.

## Fasa 2 — Semak teknikal 🤖

1. `python3 -I tools/audio_check.py <video>` (R23):
   - **BERHENTI** → beritahu pengguna (angka LUFS, puncak, % senyap) dan tunggu keputusan.
   - **AMARAN** → maklumkan; teruskan hanya jika pengguna setuju.
2. Semak video: resolusi rendah (cth. < 1080p → akan lembut bila dibesarkan), HDR (tonemap), goyang/gelap.

⛔ **G2:** lulus, atau pengguna setuju teruskan walaupun ada isu.

## Fasa 2b — ANALISIS BAHAN → cadangan yang berasaskan bahan (R84) 🤖 → 🧑

> Sebelum cadang apa-apa gaya, Claude **WAJIB tengok & analisis semua bahan** (video raw, gambar, logo, PNG, brief) dan
> **cadang hanya editing yang bahan itu mampu sokong** — setiap cadangan mesti sebut **bukti dari bahan** (fail + saat).

1. 🤖 **Video bercakap/berskrip → TRANSKRIP VERBATIM DULU, serentak dengan analisis visual:**
   jalankan `python3 -I tools/transcribe.py <video> tv.json --verbatim` **di latar belakang** (R54/R57) sambil buat contact sheet
   bertanda masa (0.5 s) + `tools/zones.py` (muka/produk) + semak audio. Transkrip ini **satu-satunya** — Fasa 3 guna semula
   `tv.json` yang sama (tiada transkrip kedua). **Video tanpa suara** (faceless, highlight acara, pemandangan) → analisis visual sahaja.
   Isi **Jadual Analisis Bahan** (gabung apa yang **kelihatan** + apa yang **dicakap**):

| Perkara | Apa dinilai | Kesan pada cadangan |
|---|---|---|
| Jenis & isi | Bercakap ke kamera / faceless / acara / demo; topik; mood | Pilih resepi Lampiran A + Sample terdekat |
| Isi percakapan (dari transkrip) | Topik, struktur (tips bernombor / testimoni / demo), sebut harga/produk/senarai, istilah penting, calon hook (saat) | Checklist/label langkah, kad soalan (R82a), pill harga, item pop (R83c), kata kunci gergasi (R83d), hook (R45/R56) |
| Bilangan take & sudut | Satu take statik vs multi-angle; ada B-roll/close-up? | Satu take → caption/grafik jadi "gerak" (S24, R83d/e); multi-angle → cut on motion (S26); tiada B-roll → cadang stok/minta klien |
| Framing & ruang kosong | Di mana ruang kosong untuk teks (atas/bawah/sisi); kedudukan muka & produk | Kedudukan caption/title (R1, R72, R81f) |
| Latar | Kemas/rata/green screen vs sibuk | Boleh cut-out? → teks belakang subjek (R83h), presenter atas grid (R83b), green-screen (R78) |
| Produk / benda penting | Kelihatan jelas? close-up ada? saiz | Punch-in/label (R7, R1b), callout (R82d) |
| Gerakan & tenaga | Statik / banyak gerak / ekspresi | Rentak potongan, punch-in, effect (E1–E17) |
| Kualiti teknikal | Resolusi, HDR, cahaya, goyang, fps, audio (bising/perlahan) | Had crop/zoom (R43), tonemap, perlu BGM/denoise? |
| Bahan tambahan | Gambar/PNG/logo — resolusi, latar lut sinar?, warna jenama | Gaya grafik & warna highlight ikut jenama; PNG → pop item (R83c) |
| Apa yang KURANG | Shot/bahan yang perlu untuk gaya tertentu tapi tiada | Senarai minta pada pengguna/klien |

1b. 🤖 **Jika pengguna bagi lagu/BGM** (fail audio, atau video hitam → ekstrak audio `ffmpeg -i x.mp4 -vn -c:a copy bgm.m4a`): analisis
   **tempo/BPM & beat** (librosa/`aubio` jika ada), **struktur** (intro, naik, drop/chorus, tenang — dari RMS/spectrogram), **mood**, **panjang vs video**,
   **kualiti** (bitrate, clipping). Padankan dengan raw dan cadang cara guna **ikut situasi** (tiada lalai tetap):

| Situasi | Cadangan biasa |
|---|---|
| Talking head / UGC bercakap | BGM latar perlahan bawah suara + ducking; potongan ikut ayat, bukan beat |
| Highlight acara / montaj tanpa suara | Potong ikut beat (R41); klimaks pada drop/chorus |
| Campur (highlight + testimoni, S15/R77) | Highlight ikut beat → BGM di-duck masa testimoni |
| Lagu tak sesuai mood / terlalu pendek | Beritahu pengguna; cadang potong/ulang bahagian atau lagu lain |

   Ingatkan lesen lagu untuk kegunaan klien (R44) — Claude tak boleh sahkan lesen dari audio. **Tiada lagu diberi → jangan tambah BGM** (R55/R66).
2. 🤖 Bentang kepada pengguna (ringkas, dengan **contact sheet/key frames**):
   - **Ringkasan bahan** (jadual di atas, 1 baris setiap perkara).
   - **✅ Boleh dibuat dengan bahan ini** — 2–3 arah gaya (Sample + pilihan R79–R83 + effect E), setiap satu dengan **sebab + bukti** (cth. "latar dinding rata di 0–20 s → teks belakang subjek boleh").
   - **❌ Tak sesuai / tak boleh** dengan bahan ini + sebab (cth. "satu sudut sahaja → cut on motion S26 tak boleh").
   - **📥 Bahan tambahan yang akan menaikkan hasil** (pilihan, bukan wajib).
   - Cadangan utama Claude + sebab.
3. Kemudian teruskan Fasa 3 (transkrip, trim, caption R72…) — cadangan Fasa 3 mesti selari dengan analisis ini.

⛔ **G2b:** 🧑 pengguna pilih arah gaya (atau minta Claude guna cadangan utama).

## Fasa 3 — Analisis, transkrip & cadangan 🤖 → 🧑

> **Video bercakap/berskrip: TRANSKRIP DULU sebelum apa-apa trim atau rancang grafik (R57).**

1. **Transkrip verbatim:** guna semula `tv.json` dari Fasa 2b (jika belum ada: `python3 -I tools/transcribe.py <video> tv.json --verbatim`, R54).
2. **Peta ucapan:** `python3 -I tools/speech_map.py tv.json <video> --keywords "<produk>,<brand>,<nama>" --md speech-map.md` →
   - **A. Senarai TRIM bernombor** — senyap, filled pause (aa/erm), filler words, ulang perkataan, ulang frasa /
     mula semula (false start), tersasul (perkataan terpotong), jeda tengah/antara ayat, perkataan tak pasti.
     **Jangan potong lagi** (R24) — pengguna pilih nombor.
   - **B. Peta peluang** setiap ayat — di mana letak **motion grafik** (angka/harga), **sticker/logo** (nama produk/brand),
     **punch-in + SFX** (perkataan emosi), **close-up** ("tengok/nampak/macam ni"), **animasi teks** (soalan),
     **CTA**, dan **titik transition / tukar visual** (pertukaran topik, jeda panjang).
   - **C. Calon hook** (ranking) → uji setiap satu dengan R56.
3. **Dengar semula** perkataan "TAK PASTI" & nama (Whisper tersilap dengar, cth. "Yana"→"enak") — R15, R54.
4. Contact sheet (setiap 0.5 s) — padankan peta peluang dengan apa yang **kelihatan** (R37), momen terbaik, ekspresi.
5. `tools/zones.py` — kesan muka & produk (R1).
6. **Bentang cadangan** (selari dengan analisis bahan Fasa 2b, R84) ikut **Lampiran A** (resepi jenis video) — Claude cadang + sebab, pengguna pilih (R2):
   - **WAJIB tanya gaya caption (R72):** kedudukan (bawah R16/R62 vs atas R81f), bilangan perkataan, warna/highlight, saiz — beri pilihan sebagai **imej mock-up atas frame sebenar** (R99) + cadangan, **tunggu jawapan**.
   - **Pilihan R79–R85** (termasuk effect E1–E17 Sample 25): untuk setiap pilihan yang relevan dengan video, nyatakan **cadangan Claude + sebab dahulu**, pengguna putuskan.
   - Senarai TRIM (A) · 2–3 calon **hook** lulus R56 (lalai punchline R45) · gaya ·
     BGM (UGC bercakap lalai **tiada BGM** R55; video senyap → BGM royalty-free + link R4) · perkataan/nama tak pasti.
   - **Pakej sound design (R98, pilihan):** tanya W (whoosh lembut tukar topik) / P (pop sync gambar muncul) / J (jeda BGM 0.5 s sebelum ayat penting) — cadangan Claude + sebab; lalai tiada (R66). Butiran: Lampiran D2b.
   - Peta peluang (B) diringkaskan; butiran penuh masuk pelan edit Fasa 4.

⛔ **G3a:** 🧑 pengguna pilih **nombor trim** + gaya, hook, warna, BGM, sound design W/P/J (R98), ejaan nama.

7. **WAJIB: selepas trim dipilih → hantar SATU PDF transkrip dalam chat untuk disemak (R58):**
   `python3 -I tools/transcript_pdf.py tv.json output/<job>/transkrip-<job>.pdf --map speech-map.json --cut <nombor> --title "<job>" --keywords "..." [--fixes fixes.json]`
   — setiap perkataan dengan saat mula, masa asal & selepas trim, bahagian dibuang bergaris merah, perkataan tak pasti
   kuning, lajur "Pembetulan". Pengguna semak & beri pembetulan → kemas kini `fixes.json` → PDF baharu jika perlu.
   Caption mesti ikut transkrip yang sudah disahkan. Satu PDF bagi setiap pusingan (versi baharu: `-v2`, `-v3`).

⛔ **G3b:** 🧑 pengguna sahkan PDF transkrip ("OK" atau senarai pembetulan). **Jangan mula Fasa 4 sebelum PDF disahkan.**

## Fasa 4 — Pelan edit + storyboard + papan layout 🤖 → 🧑

1. **Pelan edit dalam jadual** (R25): `Saat | Layout | Visual | Kenapa` — visual bertukar setiap **2–4 s**;
   isi lajur Visual/Kenapa daripada **peta peluang (B)** selepas trim yang pengguna pilih.
2. **Storyboard** (versi A untuk pengguna, dengan nota teknikal) + **papan layout** (SATU imej semua babak) (R26).
3. **Senarai transition & SFX** ikut **Lampiran D3**: setiap momen → **pilihan Claude + 2 alternatif + sebab** (kod T/S dari katalog D1/D2; effect E1–E17 R83f) (R60).
4. Ikut **Lampiran B** (spesifikasi) untuk saiz, zon & rentak. Semakan kendiri 🤖 sebelum hantar:
   - [ ] Tulisan tak tutup muka; produk sedaya upaya (R1, R1a, R1b, R13)
   - [ ] Gaya caption **seperti dipilih pengguna (R72)**; lalai jika dipilih: caption 1–3 perkataan, ±48 px & digeser kiri (x < ±900), tukar warna teks (R16, R27, R62; X1); callout ikut masa subtitle (R63)
   - [ ] Label sepadan dengan shot (R37); ejaan semua teks betul (X8)
   - [ ] Tiada teks dalam jalur UI bawah TikTok (> ±85% dari atas) (X6)
   - [ ] Hook lulus ujian R56; video bersih tanpa SFX/BGM + jadual masa SFX (R65, R66); tamat hitam (R12)

⛔ **G4:** 🧑 pengguna "OK" pelan (termasuk pilihan transition & SFX — boleh tukar ikut kod, cth. "#2 guna Alternatif 1"). Komen → betulkan → hantar semula. **Jangan render sebelum OK** (R29).

## Fasa 5 — Render (lalai R97: PREVIEW PENUH 480p untuk pengguna semak → OK → FINAL; pakej klien bertanda PREVIEW hanya jika pengguna minta) 🤖

0. **R97:** selepas G4, bila pengguna minta → render **preview penuh 480×854 tanpa watermark** (skill Langkah 4a) → pengguna semak →
   betulkan → pengguna OK → baru render FINAL 1080×1920. Langkah 3–4 di bawah (pakej klien) hanya jika diminta.

1. Render penuh (ffmpeg + HyperFrames); kelantangan **−13 hingga −14 LUFS** (R14).
2. **QC wajib: Lampiran C1** — semua kotak mesti ditanda sebelum preview dihantar.
3. **Pakej klien** (R22) dalam `output/<job>/`:
   - `<job>-PREVIEW-v1.mp4` — 540p, satu "PREVIEW" di tengah
   - `storyboard-klien-<k>-PREVIEW.jpg` — versi B (ringkas, tiada istilah teknikal)
4. Hantar kepada pengguna (bukan fail penuh resolusi).

⛔ **G5:** 🧑 pengguna setuju hantar kepada klien (atau minta ubah dulu → kembali ke Fasa 4/5).

## Fasa 6 — Semakan & feedback klien 🧑 ↔ 🤖

1. 🧑 Hantar pakej preview kepada klien; kumpul feedback.
2. 🧑 Bawa feedback kepada Claude (boleh salin terus mesej klien).
3. 🤖 Tukar feedback kepada **senarai pembetulan bernombor** (masa · apa · tindakan) → pengguna sahkan → betulkan →
   `<job>-PREVIEW-v2.mp4` (+ storyboard klien baharu jika babak berubah).
4. Ulang sehingga klien OK.
5. 🤖 Catat setiap round dalam `output/<job>/feedback.md` (round, tarikh, item, status).
6. Feedback yang boleh jadi peraturan umum → cadang untuk `LEARNINGS.md` (pengguna putuskan).

> Had round semakan & urusan dengan klien: **diuruskan oleh pengguna** (bukan skop SOP ini).

⛔ **G6:** 🧑 pengguna sahkan "klien OK semua".

## Fasa 7 — Render FINAL & hantar 🤖

1. Final **tanpa watermark**: 9:16 1080×1920 (atau 1920×1080 landscape), 30/60 fps, H.264 crf 18, AAC 192k,
   `+faststart`, −13 hingga −14 LUFS. Guna render penuh sedia ada jika tiada perubahan selepas preview terakhir.
2. Nama fail: `<job>-FINAL.mp4` (dua format → `<job>-FINAL-9x16.mp4`, `<job>-FINAL-16x9.mp4`).
3. **QC wajib: Lampiran C2.**
4. Hantar kepada pengguna + **teks kredit BGM** (jika guna muzik yang perlukan kredit).

## Fasa 8 — Arkib & belajar 🤖

1. **Jangan commit video job klien** ke repo (privasi; `output/` & `input/` diabaikan git).
2. Ringkasan job dalam log `LEARNINGS.md` (tarikh, job, gaya, isu, pembelajaran).
3. Jika pengguna edit sendiri versi lain → cadang `/compare-learnedit`.
4. Commit & push pengetahuan baharu ke `main` (bukan video). Desktop: 🧑 **Push** dalam GitHub Desktop.

---

## Lampiran A — Resepi ikut jenis video (lalai)

> Titik mula sahaja. Pengguna boleh ubah apa-apa di G3. Pilihan kreatif tetap dicadang + pengguna putuskan (R2).
> Semua jenis: tulisan tak tutup muka (R1), label sepadan dengan shot (R37), ejaan betul (X8), tamat hitam (R12), −13/−14 LUFS (R14).

| Jenis video | Sample rujukan | Hook lalai | Caption / teks | Audio | SFX | Transition | Struktur |
|---|---|---|---|---|---|---|---|
| **UGC bercakap (review/jual produk)** | S1, S2, S3, S6 | Punchline di 0 s (R45) + colour bars/beep jika ada punchline (R46); alternatif flash-forward (R5) / POV (R17) | Karaoke 1–3 perkataan (R16, R27) | **Suara asal** — tiada denoise/percepat (R61); **tiada BGM** (R55); filter ringan (R64) | **Tidak dibakar** — jadual masa SFX untuk pengguna: title utama + penutup (R65, R66) | Hard cut + punch-in; kreatif tidak wajib (R53) | Masalah → produk → ciri/bukti → harga → CTA |
| **Faceless / tanpa suara** | S5 | Unboxing/aksi paling menarik + header nama produk | Header tetap + label/checklist ✅, tiada karaoke | **BGM royalty-free** (R4) atau SFX sahaja untuk trending sound | Pada label/checklist | Splash/kreatif sesuai produk (R21) | Unboxing → guna → manfaat → proses → hasil |
| **Review makanan** | S10 | Shot makanan paling menggoda + title soalan | Karaoke + label nama menu dekat makanan (R1b, R37) | Suara; BGM hanya jika diminta (R55) | Jarang (R48) | Hard cut | Hook → lokasi/logo → rasa (close-up) → menu lain → CTA (URL/order) |
| **Unboxing / haul** | S11 | Teaser item paling menarik (R5) | Karaoke + sticker nama produk (R52) | Suara (R55) | Jarang (R48) | Hard cut | Hook → title + logo app/kedai (R33) → item demi item (buka → tunjuk → harga → reaksi) → penutup |
| **Servis / premis** | S13 | Soalan + POV masuk pintu | Karaoke + teks skrip elegan untuk waktu & harga (R34) | **Voiceover**; BGM lembut boleh dicadang | Jarang | Hard cut | Pintu → logo → lokasi → bilik → rawatan → bukti → waktu/harga → CTA (R34) |
| **Skit + vlog shopping** | S12 | Skit masalah + teks tulisan tangan | Karaoke + logo/kempen (R33) | Suara (R55) | Jarang | POV masuk kedai sebagai peralihan | Skit → talking head → logo/kempen → kedai → produk + harga → kaunter → CTA (R35) |
| **Kenangan / travel pemandangan** (tanpa suara) | — (job kenangan-airterjun) | Tiada hook jualan; fade dari hitam + title poskad nama tempat & tarikh atas langit/ruang kosong | Title elegan sahaja (serif italic + huruf besar berjarak, tarikh "8 NOVEMBER 2026"); tiada caption | **Bunyi alam asal diperlahankan ±−26 LUFS** untuk BGM pengguna (R71) | Tiada dibakar (R66) | Crossfade 0.8 s; **light leak hanya masuk/keluar foto orang** (R70) | **Tanya foto/video klien di G1** (R67) → pemandangan → foto (±2 s, R69) → pemandangan → foto → penutup fade hitam (R68) |
| **Highlight acara** | S7–S9 | Drone/penjenama/momen VIP | Tiada karaoke; header nama acara (R38), teks dialog ≥44 px dekat penutur (R40), branding klien (R39) | **Muzik penuh** berlesen/asal (R44); suara asal boleh dimatikan | **Tiada SFX transition** (R36) | Light leak masuk montaj, dip hitam antara segmen, fade hitam akhir (R42) | **Tanya dulu:** format 9:16/landscape (R30) & bercerita/slideshow (R41); ikut aturcara (R31) |

**Hook (semua jenis):** beri 2–3 calon, setiap satu lulus ujian R56 (menarik < 3 s **dan** berkait terus dengan isi). **Hook "borrowed viral + jambatan visual" (R91)** hanya boleh dicadang sebagai pilihan — **TANYA pengguna dulu** nak guna atau tidak; jambatan tanpa kaitan visual ditolak (X14).

---

## Lampiran B — Spesifikasi teknikal standard

### Output

| Item | 9:16 (UGC/TikTok/Reels) | Landscape (YouTube/FB) |
|---|---|---|
| Resolusi | 1080×1920 | 1920×1080 |
| FPS | 30 (atau 60 jika sumber 60) | 30 |
| Video | H.264, `-crf 18 -preset slow -pix_fmt yuv420p`, `+faststart` | sama |
| Audio | AAC 192 kbps, 48 kHz | sama |
| Kelantangan | **−13 hingga −14 LUFS**, puncak ≤ −1.5 dBTP, loudnorm dua laluan (R14; X4) | sama |
| HDR (iPhone) | Tonemap ke SDR bt709 sebelum apa-apa | sama |
| Footage ≤ 720p | UGC: zoom asas 1.2× (R6); acara: frame penuh (R43) | frame penuh |
| Preview klien | 540p, satu "PREVIEW" di tengah (R22) | 540p tinggi |

### Kedudukan (9:16, % dari atas)

| Zon | Julat | Kegunaan |
|---|---|---|
| Atas | 8–20% | Header nama acara/produk (R38), title |
| Tengah | 20–70% | Biasanya muka/produk — **elak** kecuali label atas produk (R1b) |
| Caption | 60–80% | Caption karaoke; boleh atas bahagian bawah produk, jauh dari muka (R1a) |
| Branding klien | 75–80% | Teks branding kecil tetap (R39) |
| **Larangan** | **> 85%** | Jalur UI TikTok/Reels (deskripsi, butang) — **tiada teks** (X6) |
| Sisi kanan | 85–100% lebar | Butang like/komen TikTok — elak teks penting |

### Teks

| Jenis | Saiz (lebar 1080) | Gaya |
|---|---|---|
| Caption karaoke | **±48 px**, tengah digeser kiri (cx ≈ 480), x < ±900 (R62); perkataan penting 1.5–2× masa close-up | Inter ExtraBold ALL CAPS, putih + outline hitam, perkataan aktif tukar warna teks (R16, R27) |
| Teks dialog acara | **≥ 44 px** | Serif italic putih + bayang, typewriter (R40) |
| Title | 64–150 px | Skrip italic + bulat tebal, ✦ (R50); warna **kontras** dengan produk (R51) |
| Sticker produk | 34–40 px | Pill putih, teks warna tema, condong (R52) |
| **Minimum mutlak** | **≥ 40 px** | Bawah ini terlalu kecil (X1, X5, X7) |

### Rentak & bunyi

| Item | Nilai |
|---|---|
| Visual bertukar | Setiap 2–4 s (R25); montaj acara 0.6–1.5 s ikut beat |
| Jeda antara ayat | Dibuang (R11) — kecuali isian natural jika pengguna pilih (R81e — Claude cadang dulu) |
| Kelajuan suara (UGC) | **Asal 1.0×** (R61); 1.1–1.15× hanya jika diminta (R47) |
| SFX | Lalai **tidak dibakar** — beri jadual masa (R66); tempat: title utama + penutup (R65); acara: tiada (R36) |
| Sound design (pilihan R98) | W whoosh lembut hanya tukar topik besar · P pop tepat frame gambar muncul (±1 frame) · J duck BGM −12 dB ±0.5 s sebelum ayat penting (1–2×, bukan senyap total) · SFX ±18–24 dB bawah suara |
| Ending | Hitam 0.5–0.7 s + ding (R12); acara: fade hitam (R42) |

---

## Lampiran C — QC checklist

### C1. Sebelum hantar PREVIEW (Fasa 5)

**Visual**
- [ ] Tiada tulisan menutup muka di mana-mana frame (semak snapshot setiap babak + `zones.py`) (R1)
- [ ] Produk tidak tertutup kecuali label bahagian (R1b) / caption bawah (R1a); CTA di zon selamat (R13; X2)
- [ ] Tiada teks dalam zon > 85% atau sisi kanan butang TikTok (X6)
- [ ] Visual bertukar setiap 2–4 s; tiada babak statik terlalu lama (R25)
- [ ] Tiada frame hitam/kosong/beku yang tak sengaja; transition tidak terpotong

**Teks**
- [ ] Ejaan semua title/label/caption betul (X8); nama presenter/produk/brand tepat (R15)
- [ ] Caption ikut perkataan sebenar, bukan terjemahan Whisper (R54); sync dengan suara (±0.1 s)
- [ ] Caption 1–3 perkataan, ≥ 54 px (R16, R27); semua teks ≥ 40 px (X1)
- [ ] Label sepadan dengan apa yang kelihatan dalam shot (R37)
- [ ] Animasi typewriter/pop sudah lengkap sebelum teks hilang

**Audio**
- [ ] Kelantangan −13 hingga −14 LUFS, puncak ≤ −1.5 dBTP, tiada clipping (R14)
- [ ] Ayat yang pengguna pilih untuk dibuang memang sudah dibuang; tiada potongan memotong perkataan
- [ ] SFX tidak terlalu kerap (R48) / tiada SFX transition untuk acara (R36)
- [ ] BGM (jika ada) tidak tenggelamkan suara; berlesen / muzik asal (R44)

**Struktur**
- [ ] Hook lulus ujian R56 dalam < 3 s
- [ ] CTA jelas dan betul (harga, "beg kuning", URL)
- [ ] Tamat dengan hitam (R12/R42)

**Fail**
- [ ] `<job>-PREVIEW-v<n>.mp4` 540p dengan satu "PREVIEW" di tengah; storyboard klien versi B bertanda PREVIEW (R22)

### C2. Sebelum hantar FINAL (Fasa 7)

- [ ] Semua item feedback klien dalam `feedback.md` berstatus **selesai**
- [ ] Resolusi penuh (1080×1920 / 1920×1080), fps betul, **TIADA watermark**
- [ ] Ulang semakan pantas C1 (frame awal, tengah, akhir; kelantangan; ejaan)
- [ ] Durasi sama dengan preview terakhir yang klien luluskan (kecuali pembetulan yang diminta)
- [ ] Fail boleh dimainkan dari awal hingga akhir (`ffprobe` tiada ralat; `+faststart`)
- [ ] Nama fail `<job>-FINAL.mp4` (atau `-FINAL-9x16` / `-FINAL-16x9`)
- [ ] Teks kredit BGM disertakan jika perlu

---

## Lampiran D — Katalog transition & SFX

> Dalam setiap pelan edit (Fasa 4), Claude WAJIB senaraikan **pilihan Claude + 2 alternatif** untuk setiap momen
> transition/SFX (lihat format di bawah). Pengguna boleh tukar dengan menyebut kod (cth. "T3 guna T7", "S5 buang").

### D1. Transition

| Kod | Transition | Sesuai untuk | Cara buat |
|---|---|---|---|
| T1 | **Hard cut** | Lalai UGC — pantas, bersih (R53) | ffmpeg concat |
| T2 | **Punch-in cut** (zoom 1.15–1.8× pada cut) | Penekanan, nombor, produk (R7) | crop+scale |
| T3 | **Jump cut + whoosh lembut** | Tukar topik dalam talking head | cut + `whoosh-soft` |
| T4 | **Dip to black** (0.2–0.4 s) | Antara segmen acara (R42), selepas skit | xfade `fadeblack` |
| T5 | **Crossfade** (0.3–0.5 s) | Slideshow, montaj lembut (R41) | xfade `fade` |
| T6 | **Flash putih** (2–4 frame) | Momen teruja, reveal produk | xfade `fadewhite` |
| T7 | **Whip pan / slide** | Tukar lokasi, tenaga tinggi | xfade `slideleft`/`smoothleft` |
| T8 | **Zoom blur / zoom-in transition** | Reveal, masuk close-up (S3, S4) | xfade `zoomin` / HyperFrames |
| T9 | **Light leak / flare** | Masuk montaj, mood hangat/acara (R42) | overlay light-leak (HyperFrames) |
| T10 | **Glitch RGB + B&W** | Hook VIP, lawak "rosak" (S8) | HyperFrames/CSS filter |
| T11 | **Colour bars + beep** (±1 s) | Hook interrupt selepas punchline (R46) | jana SMPTE + `beep-1khz` |
| T12 | **Paper rip / koyak kertas** | Tukar babak santai, comel (edit pengguna) | HyperFrames mask + `paper-rip` |
| T13 | **Splash cecair** | Produk buih/cecair (S3, S5) | HyperFrames mask |
| T14 | **Kad foto berpusing** + bintang/reben | Selepas hook, feminin/rumah (S6) | HyperFrames |
| T15 | **Brush stroke** | Aesthetic, lifestyle (S6) | HyperFrames mask |
| T16 | **Film strip / bingkai foto / kolaj** | Highlight acara, nostalgia (S7) | HyperFrames |
| T17 | **Ken Burns** (≤5%) | Gambar statik / slideshow (R41) | zoompan |
| T18 | **POV masuk pintu / berjalan** | Lawatan premis/kedai (R34, R35) | footage sebenar |
| T19 | **J cut** — audio babak seterusnya mula ±0.3–0.5 s sebelum visual bertukar | Pertukaran babak bercakap → B-roll/sudut lain; rasa lancar, tarik penonton ke depan (S29) | ffmpeg: potong video & audio berasingan (audio offset), `acrossfade` pendek |

Prinsip: **R21** (mesti sesuai dengan video, tidak rigid) · **R53** (transition kreatif tidak wajib) ·
UGC: hard cut dominan, 0–1 transition kreatif · Acara: lebih banyak dibenarkan (R31), tiada SFX transition (R36).

### D2. Sound effect (pustaka `tools/sfx/`)

| Kod | Fail | Bunyi | Sesuai untuk |
|---|---|---|---|
| S1 | `whoosh-soft.wav` | Whoosh lembut | Tukar visual penting, masuk grafik |
| S2 | `whoosh.wav` | Whoosh kuat | Hook flash-forward, transition laju |
| S3 | `pop.wav` | Pop pendek | Label/sticker/pill muncul, angka/harga |
| S4 | `ding.wav` | Ding | Checklist ✅, poin penting, ding penutup (R12) |
| S5 | `chime.wav` | Chime dua nada | Hadiah, reveal lembut |
| S6 | `sparkle.wav` | Sparkle/magic | Title cute, produk kecantikan, reveal |
| S7 | `riser.wav` | Riser naik | Punch-in penekanan, sebelum reveal (R49) |
| S8 | `boing.wav` | Boing | Lawak, reaksi terkejut (R49) |
| S9 | `impact.wav` | Impact/boom | Badge "HARGA TURUN!", punchline kuat |
| S10 | `beep-1khz.wav` | Beep 1 kHz | Colour bars hook interrupt (R46) |
| S11 | `click.wav` | Klik | Kursor/search-bar (R18), typewriter |
| S12 | `paper-rip.wav` | Koyak kertas | Transition paper rip (T12) |
| S13 | `tinggg.wav` | Loceng nyaring "Tinggg!!" (C7, dengung ±1 s) | Penutup ganti ding (job herba-headspa); beri hitam ±0.9 s |
| S14 | `pop-ringan.wav` ★ | Pop pendek ringan (0.2 s, ±820 Hz) | **Setiap callout/pill/super muncul** — pilihan pengguna (job NIVEA × Mekyun) |
| S15 | `whoosh-bass.wav` ★ | Whoosh berdesir + bass (0.78 s) | **Zoom/push-in ke produk**, mula ±0.05 s sebelum gerakan (job NIVEA × Mekyun) |
| S16 | `ding-2nada.wav` ★ | Ding loceng 2 nada, gema panjang (1.3 s, ±1.6/2.1 kHz) | **Super/title penutup** (cth. tagline akhir) (job NIVEA × Mekyun) |

Prinsip: **R48** — SFX jarang & bermakna (±1 setiap 6–8 s), tiada whoosh pada setiap cut · Acara: tiada SFX transition (R36).
SFX S1–S13 disintesis sendiri (asas). **★ S14–S16 = SFX pengguna, sumber: pustaka SFX CapCut** (fail asal disediakan pengguna 2026-11-29, dipotong dari satu fail 3-dalam-1, puncak dinormalkan ke −6 dBFS); **utamakan ★ bila sesuai**. **Jika tak pasti** (SFX mana sesuai, boleh guna untuk klien/platform mana, atau perlu SFX lain) → **tanya pengguna dulu** (arahan pengguna 2026-12-01).
Aras campuran yang terbukti dalam job NIVEA (ucapan −14 LUFS): `volume` pop −8 dB, whoosh −8 dB, ding −4 dB pada fail ★ ini (sama dengan −12/−14/−10 dB pada fail asal pengguna) — puncak SFX ≤ puncak suara.
Jika pengguna ada pustaka SFX berlesen, letak dalam `tools/sfx/` dan tambah dalam jadual ini.

### D2b. Pakej sound design (R98 — pilihan, pengguna pilih di G3a)

| Kod | Teknik | SFX | Peraturan |
|---|---|---|---|
| W | Whoosh lembut tukar topik | S1 / `Swishh_woosh` pengguna | Hanya tukar topik/babak besar (±1 / 15–20 s); puncak tepat pada cut |
| P | Pop kecil gambar/ikon/poster muncul | S14 / `Pop` pengguna | Onset = frame pertama gambar kelihatan (±1 frame); bukan setiap caption |
| J | Jeda sebelum ayat penting | — (duck BGM) | BGM −12 dB (bukan senyap) ±0.5 s sebelum ayat, 1–2× sevideo; tiada BGM → kekalkan jeda asal ±0.4–0.5 s |

Aras: ±18–24 dB bawah suara (fail 0 dBFS: −16..−20 dB; fail ★: −10..−14 dB), laras ikut telinga pada preview.
Dalam D3, tulis kod W/P/J dalam lajur pilihan (cth. `T1 + W(S1)`, `P(S14)`, `J`). Storyboard: `🔊W` `🔊P` `🔇J` + masa.

### D3. Format wajib dalam pelan edit (Fasa 4)

| # | Masa | Momen | **Pilihan Claude** | Alternatif 1 | Alternatif 2 | Kenapa pilihan Claude |
|---|---|---|---|---|---|---|
| 1 | 0.0 s | Hook punchline → colour bars | T11 + S10 | T6 + S9 | T1 (tiada) | Punchline harga mengejutkan (R46) |
| 2 | 5.1 s | Sebut "saiz 16" | T2 + S3 | T8 + S7 | T1 + S3 | Tunjuk saiz dekat (R7) |
| … | | | | | | |

Ringkasan akhir: jumlah transition kreatif & jumlah SFX (semak R48: ±1 SFX / 6–8 s).

---

## Destinasi output (WAJIB)

**Semua output dihantar terus dalam chat** (SendUserFile): storyboard, papan layout, PDF transkrip, preview, final.
Salinan tempatan kekal dalam `output/<job>/` (tidak masuk git). **Tiada muat naik ke Google Drive** (R59, dikemas kini
2026-11-13 — connector Drive tak boleh muat naik video besar).

## Struktur folder job

```
input/<job>/          ← bahan raw (desktop) — tidak masuk git
output/<job>/         ← tidak masuk git
  storyboard-<k>.jpg              (A — pengguna)
  papan-layout.jpg
  storyboard-klien-<k>-PREVIEW.jpg (B — klien)
  <job>-PREVIEW-v<n>.mp4
  <job>-FINAL.mp4
  feedback.md
```

## Arahan pantas (skill)

| Arahan | Bila |
|---|---|
| `/edit-video <link>` | Job baharu (Fasa 0–8) |
| `/sample-baru <link>` | Belajar gaya dari video siap edit orang lain |
| `/compare-learnedit <link>` | Banding edit pengguna sendiri vs Claude, belajar |


---

# BAHAGIAN 3 — Katalog gaya & citarasa pengguna (README)

> Sumber asal: `editing-styles/README.md`

# Katalog Gaya Editing

Semua editing dibuat & dirender terus oleh Claude (ffmpeg) — pengguna tak guna sebarang app editing.

## Aliran kerja WAJIB (setiap job editing)

> **SOP penuh dengan pintu kelulusan: [SOP.md](SOP.md).** Ringkasan:

1. Pengguna hantar **video mentah** (+ gambar produk jika ada).
2. **Semak audio dahulu** (`tools/audio_check.py`) — jika terlalu perlahan/senyap → berhenti & beritahu pengguna (R23).
2b. **Analisis SEMUA bahan** (raw, gambar, logo, brief; video bercakap → transkrip verbatim serentak dengan analisis visual, diguna semula di langkah 3) → cadang hanya gaya yang bahan mampu sokong, dengan bukti + apa tak sesuai + bahan tambahan (R84, SOP Fasa 2b). Pengguna pilih arah.
3. **Analisis & transkrip**; tunjuk **senarai ayat tersangkut/ulang** (jangan potong dulu, R24) + **cadangan gaya**
   (Sample, hook, warna caption, BGM). Pengguna pilih.
4. **Pelan edit dalam jadual** (Saat · Layout · Visual · Kenapa; visual tukar 2–4 s, R25).
5. **Storyboard + papan layout** (satu papan semua layout) sebelum render → pengguna luluskan (R26, R29).
6. **Render PREVIEW**: video 540p dengan satu "PREVIEW" di tengah + storyboard versi klien (R22).
7. Pengguna hantar kepada **klien** → feedback → betulkan → preview baharu (ulang).
8. Klien OK semua → **render FINAL** 1080×1920 tanpa watermark.

Peraturan penuh: [LEARNINGS.md](LEARNINGS.md).

## Belajar berterusan

- Setiap sample disimpan bersama **salinan preview `preview-540p.mp4`** (540p, ~1.5–7 MB) dalam folder sample — video asal di Google Drive boleh dipadam oleh pengguna.

- Pengguna akan terus beri **video sample siap edit**. Setiap sample baharu → analisis penuh,
  simpan sebagai `sample-N/README.md`, tambah ke katalog, dan **kemas kini "Pattern Bersama" di bawah**.
- Cari pattern yang berulang merentas sample → itulah "selera" pengguna; utamakan pattern ini dalam setiap edit.
- Komen pengguna semasa semakan storyboard juga ialah data pembelajaran → catat di "Catatan citarasa pengguna".

## Pattern Bersama (dikemas kini setiap sample baharu)

_Berdasarkan Sample 1–38 (S34–S38 satu lajur — promo bisnes tempatan dengan **borrowed viral hook + jambatan**; S31–S33 satu lajur — genre kereta: S31–S32 job klien dealer "gaya S31 + detail S32", S33 car music edit; S27–S30 satu lajur — tutorial teknik editing EN; S23–S26 satu lajur — talking head kreator/edukasi repost TikTok; S18 & S20 satu siri testimoni vendor acara — satu lajur; S7–S9 satu siri highlight acara; S10–S13 diringkaskan sebagai satu lajur kerana gaya caption & grafik sama):_

| Pattern | S1 (edukasi) | S2 (iklan UGC) | S3 (iklan feminin) | S4 (skit brand) | S5 (showcase senyap) | S6 (UGC rumah, POV) | S7–S9 (highlight acara, landscape) | S10–S13 (UGC review/haul/vlog/premis) | S14 (sewa kereta) | S15 (promo emcee) | S16 (UGC jam, kereta) | S17 (tutorial green-screen, EN) | S18/S20 (testimoni korporat, vendor acara) | S19 (UGC skincare estetik, tanpa suara) | S21 (iklan produk showroom) | S22 (highlight sekolah 9:16) | S23–S26 (talking head kreator/edukasi, repost TikTok) | S27–S30 (tutorial teknik editing EN, repost TikTok) | S31–S33 (kereta: S31 showcase senyap, S32 review presenter dealer, S33 car music edit landscape) | S34–S38 (promo bisnes tempatan — **borrowed viral hook + jambatan**, repost TikTok) | Kesimpulan  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---| --- | --- |---|
| Format | 9:16 | 9:16, 60 fps | ≈9:16 | ≈9:16 | 9:16 | 9:16 | **Landscape 1920×1080** | 9:16 | 9:16 (576×1024 repost TikTok) | 9:16 HDR (HLG), 72.5 s | 9:16, 55.8 s | 9:16, 122.8 s | 9:16, 46.6 s / 44.8 s | 9:16, 48.5 s | ≈9:16 4K 60 fps, 31.2 s | 9:16 HDR (HLG), 49.3 s | 9:16 576×1024; 21.5–75 s; S26 24 fps | 9:16 576×1024; 30–183 s | 9:16 576×1024; 20.4 s (S31) / 70.2 s + kad dealer (S32); **16:9 landscape 1276×720, 24.5 s** (S33) | 9:16 576×1024; 19.4–26.4 s tanpa kad TikTok | **9:16 untuk UGC/TikTok; landscape 1920×1080 untuk highlight acara** (tanya platform)  |
| Hook | Flash + B&W, soalan | Produk + colour bars/beep | Title soalan + sticker emoji | Makan ASMR tanpa caption | Unboxing + header + sparkle | POV skit + teks "Pov:" + sparkle | Logo intro / drone / momen VIP | Title soalan bubbly / teaser / skit / POV pintu | Kenyataan + twist harga, presenter sebelah kereta → punch-in | Emcee beraksi dengan mikrofon + header majlis ditaip | Produk terus di tangan + ciri ("water resistant tau") + whoosh reveal kotak | "❌ I NEVER DO THIS…" + kenyataan kesilapan terbesar | Petikan lucu dari tengah temubual (+ ikon "reverse" S20) → **colour bars + beep** | Close-up masalah kulit + ayat formula "makeup + sweat + oil = breakouts" | Soalan harga "Betul ke dengan RM20…?" + pill harga pop | Glitch neon → papan tanda sekolah | Kinetic title ditaip + flash (S23); kata kunci gergasi (S24); effect "orbit" + title tetap (S25); title editorial skrip + kuning gergasi (S26) | Hasil effect dulu (S27, S30 zoom intro); kiraan "59s" + orbit nombor (S28); kad nombor berterbangan (S29) | Title model **ditaip** atas klip B&W + glitch panel → morph ke warna (S31); fade dari hitam + lencana + doodle kuning → soalan "Tak nak A45 S, tapi…" (S32); fade dari gelap + garaj hangat + **lirik "EMPTY" outline krom** (S33) | **Klip viral tak berkaitan 3.9–5.7 s (bunyi asal) → jambatan ke produk**: naratif mustahil trampolin→bulan→mendarat di kedai (S34); "fail" boling, cut pada momen jatuh (S35); konsert → **telefon portal** ke gerai (S36); soalan "what is bro filming 💀" → jawapan = lukisan (S37); jatuh ke air → **match cut** daging jatuh (S38) | **Hook < 3.5 s: visual luar biasa/menarik + SFX; soalan atau aksi.** Colour bars + beep selepas hook kini dalam 4 rujukan (S2, Rejuran, S18, S20 — R46). **Alternatif: borrowed viral hook + jambatan visual (S36–S38) — R91, TANYA pengguna dulu setiap job; jenis S34/S35 ditolak (X14)** |
| Potongan | Jump cut laju | Jump cut 1–3 s | Take lebih panjang masa demo | Take lakonan 2–4 s | Klip 2–12 s ikut proses | Jump cut ketat | Montaj ±0.6 s/klip ikut beat | ±1.5–1.8 s/klip (S12 lebih perlahan) | ±2.2 s/klip; B-roll ±1.2–1.5 s ikut perkataan | ±2.2 s; take panjang emcee/testimoni, montaj B-roll 1–3 s | Jump cut ±1.6 s/klip | B-roll ±3.7 s/klip; presenter atas satu take | ±2.2 s (S18, ramai orang); take tunggal + kad soalan ±10 s (S20) | Jump cut rutin ±1–1.5 s | ±1.5–3 s; gimbal push-in ganti potongan | Montaj ±0.6–1.2 s ikut beat | Take tunggal + grafik (S23–S25); cut on motion ±0.6–3 s multi-angle (S26) | Take tunggal talking head + rakaman skrin; kad bab ±1 s (S29) | ±2.5 s/klip tepat beat (S31); ±3.2 s, 1 spec = 1 klip detail (S32); ±1.4 s/klip, 1 frasa lirik/klip + micro-montage 0.4–0.5 s (S33) | Hook satu take/sedikit sudut; isi ±1–1.7 s ikut beat (S34, S35, S36, S38); **satu take panjang** selepas hook (S37) | **Buang jeda; laju, perlahan sedikit masa demo** |
| Framing | Punch-in 2–4 s | Punch-in ekstrem | Produk rapat ke lensa + wide | Medium + top-down + crash zoom | Close-up tangan, top-down, split 3 panel | Produk ditolak ke lensa, extreme close-up | Gimbal, drone, push-in sinematik | Muka ↔ close-up produk/makanan, POV masuk kedai | Wide presenter+kereta ↔ B-roll detail (rim, interior) | Handheld tetamu ↔ medium emcee ↔ selfie testimoni | Medium kereta ↔ extreme close-up produk ke lensa | Presenter cut-out bawah ±55% atas B-roll demo | Medium statik; 1 punch-in (S20) | Selfie dekat + produk rapat ke lensa + tekstur di tapak tangan | Wide presenter ↔ makro produk (drum, panel, lencana) | Lensa lebar 0.5×, sudut rendah dekat kanak-kanak | Medium statik; cut-out presenter atas grid/latar maya (S23, S25); multi-angle sinematik (S26) | Medium statik studio gelap/hangat; rakaman skrin dalam mockup/kad (S27, S28) atau condong 3D (S30) | Close-up detail gimbal perlahan, sudut rendah (S31); presenter wide ↔ close-up tangan/butang/skrin (S32); sinematik sudut rendah, push-in/tracking, pelbagai lokasi (S33) | Hook: telefon amatur/POV; isi: sinematik close-up DOF cetek (food), gimbal wide (showroom), makro → pull-back (lukisan) | **Variasi framing kerap** |
| Caption | ALL CAPS, teks kuning | ALL CAPS, kotak lime | ALL CAPS condensed, teks pink | ALL CAPS, kotak biru | Tiada (tiada suara) | ALL CAPS, kotak lime | Tiada (tiada suara) | ALL CAPS 2 baris, tukar warna teks **merah/hijau/kuning berselang** + emoji kecil | **1 perkataan ALL CAPS putih, ±22% dari ATAS** (langit), tiada highlight | Testimoni sahaja: **sentence case, perkataan bertambah** jadi ayat 3–4 baris, krim, ±75%, ≈36 px | ALL CAPS putih + **perkataan aktif kuning**, ≈48 px, ±78% | Tiada karaoke — **teks langkah bernombor** sentence case di atas ±22% | Karaoke ALL CAPS condensed putih + **perkataan aktif oren** (warna jenama), ≈52 px, ±78% | Tiada (tiada suara) — **teks cerita serif kecil sentence case ≈28 px** (terlalu kecil, X5) | Karaoke ALL CAPS bulat putih + **kotak gradient biru→teal**, ≈58 px, ±78% | Tiada | Karaoke ALL CAPS + kotak biru (S23); **hierarki kata kunci gergasi + kecil** (S24); lowercase + frasa kuning (S25); subtitle serif kuning kecil (S26) | 1 perkataan ALL CAPS putih (S27) / lowercase (S30); **2 tahap italic putih + kuning-lime** (S28); putih + frasa oren glow (S29) | Tiada (S31); **subtitle frasa ALL CAPS putih bayang, tiada highlight, ±77%** (S32); **teks lirik kinetik 1 perkataan ikut vokal, tengah ±50%** — outline krom lebar → "OH!" condensed scale-up (S33) | Tiada (semua tanpa suara); hanya teks native TikTok "what is bro filming 💀" atas bar hitam (S37) | **Jika ada suara:** karaoke word-by-word, ALL CAPS, putih + 1 warna highlight (teks/kotak) ikut brand/mood, 60–78% dari atas (S14: caption di atas ±22% bila produk besar penuhi bahagian bawah — R81f). **Tiada suara:** tiada caption, guna teks callout  |
| Title/grafik | Title + ❌/‼️ | Title + ❌/✅ + label pelbagai | Serif + skrip, 🎀 ✅, sticker | Title gaya brand + doodle animasi | Header tetap + checklist ✅ + sticker sudut | Search-bar pill, tulisan tangan, ✅, sparkle | Logo acara tetap (atas tengah / bawah kanan) | Screenshot harga produk, logo kedai/app + label kempen, poster promo, pill URL, teks skrip elegan | Label kegunaan **kuning + ✅** bertukar satu demi satu; tiada title/logo | **Header tetap** serif krim "Majlis Resepsi" + nama pengantin skrip putih (kanan atas) + branding "Emcee Medina" bawah | Title serif + skrip + pill "Tengok Beg Kuning!", label warna bubbly ikut warna varian, ✓ ciri, CTA tape kuning | Kad title siri serif merah atas krim-pink + papan cadangan produk | **Kad soalan atas latar blur** (menaip) + **kad akhir vendor** (logo, CTA DM, search bar URL, lencana HRDC) | Label produk skrip + anak panah, senarai manfaat bertitik, **"Day 1" → "Day 14"** | Pill harga hijau, nama produk menaip + sparkle, teks 3D, **callout berpenunjuk**, label ✅ menaip + kursor, **CTA cop condong** | **Logo program merah condong tetap** di atas (±4–8%) | Hadiah PNG pop bertimbun (S23); B-roll stok jalur atas feather (S24); katalog 17 effect (S25); **teks di belakang subjek** (S25, S26) | **Kad nama watak freeze + cut-out outline** (S27); **lencana nombor langkah**, pill URL/logo (S28); **kad nombor kaca atas blur** + label oren (S29) | Title condensed bertingkat ditaip (S31); **lower third presenter + model + logo dealer**, doodle highlighter kuning, **kad akhir dealer kuning** (S32); tiada logo/title — teks lirik sahaja (S33) | Hampir tiada: tag nama kedai pink condong ditaip (S34); kad akhir restoran logo + alamat (S35/S38); jenama pada cawan (S36) | **Title poin utama + emoji/doodle; gaya title ikut brand/mood** |
| SFX | Pop/ding/impact | Beep/chime/click/ding | Sparkle + pop berulang + ASMR | Whoosh/ding + ASMR + foley | Sparkle/ding sahaja, selebihnya senyap | Sparkle/ding/riser setiap label | Tiada ketara (muzik dominan) | Tidak ketara | Ding pada label ✅, whoosh pada flash (kesimpulan) | Tiada ketara (BGM dominan) | Whoosh + sparkle + ding setiap label + chime CTA (±7) | Tiada | Beep colour bars sahaja | Chime ±5 pada produk/manfaat | Sparkle pada nama produk + nada penutup | Tiada | Whoosh/pop pada teks (S23, S26 — kesimpulan); tiada ketara (S24, S25) | Ding/chime pada kad bab (S29 — kesimpulan); selebihnya halus | Tiada (S31, muzik sahaja); tiada ketara + jingle kad akhir (S32); tiada (S33, lagu sahaja) | Tiada SFX ditambah — **bunyi asal klip hook** (jeritan, dialog, air) sebagai "SFX" | **Setiap grafik = SFX; kekalkan bunyi ASMR/foley produk** |
| Transition | Hard cut | + 2 khas | + 3 khas (blur, mirror, splash) | + whip/zoom blur, crash zoom | Splash cecair putih/hitam, split screen | Kad foto berpusing, brush stroke, B&W reaksi | Banyak: light leak, kolaj, bingkai foto, filem, glitch, flash, tint | Hard cut; fade hitam/putih sekali-sekala | Hard cut + 1 whip blur + 1 flash putih/light leak | Flash putih ×4, light leak, tint pink, **overlay awan** (siang→malam), crossfade | Hard cut + 1 zoom blur | Hard cut sahaja (komposit 2 lapisan) | Hard cut + colour bars + blur (kad soalan) | Hard cut + 1 light leak (lompat masa) | Bingkai putih, dip gelap, panel condong (3×) | ±7: flash cyan/putih/magenta, B&W, panel condong, koyak kertas, light leak | Flash putih (S23); hard cut (S24); zoom-through, pull-back, vertigo (S25); cut on motion + blur teks (S26) | Freeze frame (S27); tint merah/B&W + flash hangat (S28); whip, match cut, J cut, punch-in diajar (S29); zoom intro (S30) | Glitch/morph B&W di hook + **split 3 panel menegak** (S31); fade masuk, split atas-bawah, dip hitam (S32); flash oren ×2, whip blur, flash putih, micro-montage (S33) | **Jambatan hook→produk** = satu-satunya transition: zoom-blur mendarat (S34), hard cut pada klimaks (S35), object continuity + frame gelap (S36), cut jawapan + fade hitam (S37), match cut on action + blur 0.1 s (S38) | **Hard cut dominan; blur-type transition di pertukaran babak**; highlight acara & iklan produk "tech" boleh lebih banyak (S21, S22) |
| BGM | Tiada | Perlahan | Perlahan | Sangat perlahan / mungkin tiada | Tiada dalam eksport (trending sound di TikTok) | Kemungkinan tiada | Muzik penuh, tiada voiceover | Perlahan di bawah suara | Tiada/sangat perlahan (kesimpulan) | **BGM lagu ditambah pengguna** (disahkan) — penuh masa highlight, perlahan bawah testimoni | Tiada | Tiada | Perlahan bawah suara (kesimpulan); penuh di kad akhir | Lembut (piano/lo-fi) | Ada di bawah VO (kesimpulan) | Lagu rentak penuh | Berterusan bawah suara (S23, S26); tiada/sangat perlahan (S24, S25) | Perlahan berterusan bawah suara (S28–S30, kesimpulan) | Lagu beat penuh, tiada suara (S31); tidak pasti/sangat perlahan (S32); lagu berlirik penuh (S33) | **Lagu masuk TEPAT pada jambatan** (bunyi asal → lagu) — S34, S35, S36, S38; S37 muzik dari awal. S38 lagu berlirik popular (berhak cipta) | **Suara sentiasa dominan; BGM perlahan atau tiada. Video tanpa suara: BGM royalty-free; jika tiada yang sesuai → SFX sahaja (pengguna tambah trending sound di TikTok)** |
| Struktur | Hook → senarai → twist | Masalah → Produk → Manfaat → CTA | Masalah → Punca → Demo → CTA | Masalah (lakonan) → Produk → Kempen → CTA | Unboxing → Guna → Manfaat → Proses | POV → Keperluan → Produk → Ciri → Harga → Varian → CTA | Ikut aturcara acara | Masalah/soalan → lokasi/brand → produk + harga → CTA | Hook harga → model → luar → interior → kegunaan ✅ → tawaran → slot terhad | **Highlight majlis (bukti kerja) → testimoni pengantin/rakan (bukti sosial)** | Hook produk → masalah (anak/sekolah) → title → varian → ciri → bonus → CTA | Hook kesilapan → title siri → produk → langkah 1–4 → troubleshooting → CTA siri seterusnya | Hook → interrupt → soalan → perkenalan → soalan/jawapan ×3 → montaj 1 perkataan → kad akhir vendor | Masalah → produk → manfaat → cerita → produk 2 → Day 1 → Day 14 → packshot | Hook harga → nama → kapasiti → ciri → manfaat ✅ → CTA promo | Lokasi → aktiviti → teruja → perlawanan → hadiah | Hook → hadiah (S23); masalah → punca → rawatan (S24); senarai effect → teaser → CTA komen (S25); hook → teori → demo → hasil → CTA komen (S26) | Hasil → langkah → hasil → CTA (S27, S30); listicle bernombor 5–7 item → CTA (S28, S29) | Title → detail luar → dalam → belakang (S31); hook soalan → model → enjin → luar → interior → mod → prestasi → CTA → tagline (S32); build lirik → drop → chorus "OH!" × lokasi (garaj → luar → malam) (S33) | Hook viral (17–32%) → jambatan → proses/walk-through → hero shot/packshot → kad akhir jenama | **Masalah → Produk/solusi → Bukti/demo → CTA** |
| Ending | Cut hitam | Cut hitam + fade | Cut hitam + ding | Impact + cut hitam | Splash hitam + ding | Cut hitam + ding | Fade ke hitam | Hitam (S10, S12) / tiada (S11) / putih (S13) | Tiada (berhenti pada "berminat", mungkin terpotong) | Pudar ke krim/peach | Cut hitam 0.8 s | Kad akhir Instagram (platform) | Kad akhir vendor (pastel) — tiada hitam | Packshot + ayat ♡ → hitam | Hitam + nada penutup | Light leak → merah → hitam | CTA komen kata kunci ("STUDIO", "COLLEGE") + UI komen/profil (S25, S26) | CTA follow / save / komen "CHEAT CODE" (S28, S29) | Shot belakang kereta, tamat terus (S31); dip hitam → **kad akhir dealer** 5 s (S32); shot malam + muzik fade out (S33) | Kad akhir restoran 3 s (S35, S38); tag nama ditaip (S34); cawan ke lensa (S36); pelukis + karya (S37) | **Cut ke hitam (+ SFX/fade)**; promo vendor/servis → **kad akhir jenama** (logo + CTA + URL, S18/S20) |

**Pemerhatian:**
- **Sample 34–38 (folder Drive 2026-11-18 `1OfFviyqvOR45oq_iOwwc4XFs5seswRij`, 5 video baharu — semua repost TikTok 576×1024, tanpa suara/caption, fokus pengguna: HOOK):** satu teknik hook yang sama dalam 5 bisnes berbeza (kedai motosikal elektrik VN, restoran taco US ×2, gerai matcha VN, pelukis).
  - **Formula:** **klip viral/lucu yang TIADA kaitan dengan produk (3.9–5.7 s, bunyi asal) → JAMBATAN visual → produk + lagu masuk tepat pada jambatan.** Hook 17–32% durasi; isi selepas itu ringkas (proses/walk-through ±1–1.7 s ikut beat) dan hampir tanpa grafik.
  - **5 jenis jambatan:** (1) **naratif mustahil** — kamera "terbang" dan **mendarat di lokasi klien** (S34 trampolin → bulan → kedai); (2) **cut pada klimaks** — potong tepat masa orang jatuh, penamat tak ditunjuk (S35); (3) **objek kesinambungan** — telefon dalam tangan dibawa dari klip viral ke premis klien, cut disembunyi pada frame gelap (S36); (4) **soalan → jawapan** — teks "what is bro filming 💀", jawapannya produk (S37); (5) **match cut on action** — tubuh jatuh → daging jatuh ke griddle (S38).
  - **Kenapa berkesan (kesimpulan):** penonton berhenti scroll kerana klip itu sendiri lucu/pelik (R56a lulus kuat), dan kaitan dengan produk dibina oleh jambatan, bukan isi (R56b hanya lulus **separa**) → pengguna terima **hanya jambatan berkaitan visual** (S36 objek, S37 soalan→jawapan, S38 match cut) sebagai **R91 — wajib tanya dulu setiap job**; S34 (naratif mustahil) & S35 (cut pada klimaks) → **X14**.
  - **Pattern berulang:** (1) **audio asal hook → lagu masuk tepat pada potongan** (4/5); (2) tiada caption/SFX tambahan — bunyi asal klip jadi "SFX"; (3) **kad akhir jenama** (logo + alamat) kini 5 rujukan (S18, S20, S32, S35, S38); (4) S35 & S38 satu siri (template kad akhir sama, formula hook sama, klip viral berbeza) → formula ini boleh **diulang sebagai siri** untuk klien F&B.
  - ⚠️ **Hak cipta:** klip hook ialah footage orang lain + S38 guna lagu komersial. Untuk job klien → klip berlesen/stok, lakonan semula, atau rakaman sendiri; lagu ikut R55/BGM royalty-free atau trending sound dalam app.
- **Sample 33 (car music edit landscape, Nissan Skyline R34 GT-R, repost TikTok @okairi_1, app vicut/CapCut):** showcase kereta **tanpa suara, lagu berlirik sahaja**, **16:9**. Baharu: **teks lirik kinetik** — satu perkataan pada satu masa ikut vokal di tengah frame (build: font lebar outline krom 3D; chorus: "OH!" condensed putih + bayang **scale-up** setiap ulangan); **micro-montage 0.4–0.5 s** antara frasa chorus; cerita visual hangat → terang → malam; flash oren ×2 + whip blur + flash putih. → **R90** (teks lirik — pilihan diterima), P54. **Tidak dipelajari:** −6.1 LUFS / +1.1 dBFS (R14/X4), flash oren 2× (R88 hadkan 1×), watermark TikTok (X12).
  - **Pattern berulang:** genre **kereta** kini **4 rujukan** (S14, S31, S32, S33). Showcase kereta **tanpa suara** kini 2 (S31, S33) — kedua-dua: **teks tipografi besar sebagai "suara"** (title ditaip S31 / lirik S33), potongan tepat beat, close-up detail (lencana, lampu, rim, enjin), gred kontras tinggi, flash/glitch sebagai penanda babak. Penekanan melalui **saiz/font teks, bukan warna** kini 4 rujukan (S24, S25, S26, S33).
- **Sample 31–32 (folder Drive 2026-11-17 `1BrBcJO1YkUrmr-nWra6H0kC-iDx_X_4U`, 2 video — kedua-dua Mercedes-AMG CLA 45 S, repost TikTok):** **job klien sebenar** — klien mahu **gaya/vibe S31** + **"detail" S32**.
  - **S31 (@dtc_carhub, showcase senyap):** hook **title model ditaip** atas klip B&W + glitch panel jalur → morph ke warna; 8 close-up detail ±2.5 s ikut beat; split 3 panel menegak; muzik sahaja. → P50.
  - **S32 (Sentimas, review presenter):** **setiap spec disebut = B-roll close-up bahagian itu** (±12 spec/70 s), subtitle frasa putih bayang ±77%, **lower third presenter + model + logo dealer**, doodle highlighter kuning, split atas-bawah, **kad akhir dealer kuning**. → P51.
  - **Pattern berulang:** genre **kereta** kini 3 rujukan (S14 sewa CLA, S31, S32) — semua: **detail bahagian kereta satu demi satu**, B-roll ikut perkataan (R37), close-up rim/brek/interior. Kad akhir vendor/dealer kini 3 rujukan (S18, S20, S32 → R82b).
- **Sample 27–30 (folder Drive 2026-11-16, kumpulan ke-3, 4 video — semua tutorial teknik editing, English, repost TikTok):** nilai utama = **teknik/effect**, bukan gaya jenama.
  - **S27:** effect **"character intro"** — freeze frame + cut-out outline putih + latar halftone kelabu + kad nama ALL CAPS & jawatan. → R85a.
  - **S28:** listicle 7 langkah — **caption italic 2 tahap (putih kecil + kuning-lime besar)**, **lencana nombor bulat kuning**, pill URL/logo, kad rakaman skrin atas latar krim, tint emosi merah/B&W. → R85b–c.
  - **S29:** listicle 5 transition — **kad nombor kaca atas latar blur** sebagai pemisah bab, label teknik oren bercahaya; mengajar **J cut** & **match cut**. → R85d–e; J cut → SOP T19.
  - **S30:** **zoom intro** (zoom laju frame pertama) sebagai "scroll stopper"; caption 1 perkataan lowercase. → R85f.
  - **Pattern berulang:** (1) **listicle bernombor dengan penanda nombor visual** (S25 "NN/17", S28 lencana, S29 kad kaca) — kini 3 rujukan; (2) **pemisah bab atas latar blur** (S18/S20 kad soalan, S29 kad nombor); (3) **hook = tunjuk hasil dulu** (S27, S30).
- **Sample 23–26 (folder Drive 2026-11-16, kumpulan ke-2, 4 video — semua repost TikTok 576×1024):** tema bersama = **talking head yang "dihidupkan" dengan grafik/tipografi, bukan potongan**.
  - **S23 + S24 (editor "by.miyun", BM):** **editor lain (bukan pengguna — disahkan)**, portfolio (video dalam kad bucu bulat atas latar kabur — lapisan pameran, bukan gaya). S23: kinetic title hook, flash putih, **presenter cut-out atas grid + PNG hadiah pop bertimbun**, caption kotak biru. S24: **caption hierarki kata kunci gergasi + perkataan kecil**, **B-roll stok di ⅓ atas dengan feather** (pakar sentiasa di skrin). → R83 (a)–(e).
  - **S25 (@tenfoldmarc, EN):** **katalog 17 effect yang dibina Claude** (orbit, ui world, frame break, checklist, headline wall, chart grow, pull-back reveal, paper cut, doodle boil, vertigo, cover story, glass type…) — rujukan idea effect untuk R60. → R83 (f), kod E1–E17.
  - **S26 (@omgadrian, EN):** tipografi editorial **skrip putih + condensed kuning gergasi**, **teks di belakang subjek**, blur-in/out, cut on motion multi-angle. → R83 (g)–(i).
  - **Pattern berulang baharu:** (1) **teks/title di belakang subjek** (S25 cover story, S26) — perlukan cut-out; (2) **CTA "komen kata kunci"** (S25 "STUDIO", S26 "COLLEGE") untuk kreator/servis; (3) **penekanan melalui SAIZ perkataan** (S24, S25, S26) sebagai alternatif kepada warna highlight.
- **Sample 18–22 (folder Drive 2026-11-16, 6 video):** video ke-5 (Manhattan Fish Market) ialah **duplikat tepat Sample 10** (frame identik) — tidak disimpan semula.
  - **S18 + S20 (engagelife × Mars, testimoni team-building):** genre baharu **testimoni peserta untuk vendor acara korporat** — **kad soalan temubual atas latar blur** sebagai pemisah bab, hook petikan lucu + **colour bars + beep** (R46 kini 4 rujukan → pattern kuat selera pengguna), caption putih + **warna jenama** (oren), **kad akhir vendor** (logo, CTA DM, search bar URL menaip, lencana HRDC). Selari struktur "bukti sosial" S15/R73. → R82 (tanya ikut job).
  - **S19 (Eucerin, UGC skincare tanpa suara):** sub-jenis "aesthetic diary" — teks serif kecil sentence case (saiz terlalu kecil — X5), label produk skrip + anak panah, senarai manfaat bertitik, **Day 1 → Day 14** dengan satu light leak untuk lompat masa, BGM lembut + chime hanya pada produk (selari R48/R65). → R82 (tanya ikut job).
  - **S21 (Coway, iklan showroom):** grafik "tech" padat — pill harga pop (R63), nama produk menaip + sparkle, **callout berpenunjuk spec**, label ✅ menaip dengan kursor (keluarga R18/R19), **CTA cop condong + gema teks**, caption kotak gradient biru-teal (keluarga P15). −7.8 LUFS & 4K 60 fps tidak dipelajari (X4, X11). → R82 (tanya ikut job).
  - **S22 (SKeSAS, highlight sekolah 9:16):** mengesahkan kategori highlight acara (R30–R42) dalam **9:16**: logo program condong tetap di atas, montaj ±0.6–1 s ikut beat, muzik penuh, tiada caption/SFX, transition pelbagai jenis. Logo ±4–8% terlalu tinggi (zon UI atas). → R82 (tanya ikut job).
- **S16 (BettyRahmad, jam tangan budak dalam kereta):** kreator **BettyRahmad kini 3 sample (S5, S6, S16)** — kemungkinan kreator tetap pengguna. Mengesahkan gaya lalai: **caption karaoke putih + perkataan aktif kuning ±48 px** (R16/R62), hook produk terus di tangan (R45), jump cut ketat + extreme close-up ke lensa (R6/R7), satu zoom blur (R53), tiada BGM (R55), cut hitam (R12). Baharu: **label warna varian diwarnakan ikut warna sendiri** dan **CTA "CHECKOUT SEKARANG!" + tape kuning** (pilihan R80 — tanya ikut job, Claude cadang dulu). −19.5 LUFS/+0.5 dBFS & ±7 SFX tidak dipelajari (R14, R65).
- **S17 (@abbeyyung, tutorial serum, English):** format baharu **tutorial green-screen** — presenter cut-out di bawah bercakap sepanjang video atas B-roll demo sepadan ayat, **teks langkah bernombor di atas** (ganti caption karaoke), kad title siri berjenama + papan produk, tiada SFX/BGM. **Format green-screen diterima untuk klien (R78)**; gaya teks (karaoke vs langkah bernombor) **tanya setiap job (R79)**; kad title siri = pilihan R80 (Claude cadang dulu). Kad akhir Instagram = platform, bukan gaya.
- **S15 (promo servis Emcee Medina, majlis resepsi):** genre **promosi servis emcee** kini ada 2 rujukan (edit pengguna raya "Emcee Hafiz" + S15) — pattern berulang: **header tetap nama majlis (serif) + branding emcee kecil + flash/light leak + suasana majlis** (mengesahkan R38–R42). Baharu: **segmen testimoni klien** selepas highlight (pengantin → pasangan → rakan, soalan "So far emcee macam mana?") dengan caption ayat bertambah, dan nama pengantin skrip di bawah header. Branding ±93% & −8.2 LUFS tidak dipelajari (X6, R14).
- **S14 (sewa kereta mewah, sampel potential client):** genre servis baharu — presenter sebelah produk besar + B-roll ciri yang sepadan dengan setiap perkataan (menguatkan R37). Caption **satu perkataan di ATAS** kerana separuh bawah frame dipenuhi kereta (alternatif kepada caption bawah R16/R62 — pilihan R81f, Claude cadang dulu). Grafik minimum; label kegunaan kuning ✅ satu demi satu. Hook "Nampak macam X, tapi…" = kenyataan + twist harga (selari R45/R56).
- **S10–S13 (4 genre UGC: food review, unboxing haul, skit+shopping vlog, lawatan premis)** berkongsi gaya caption yang sama: tukar warna teks berselang merah/hijau/kuning + emoji kecil. Bukti harga/brand ditunjuk sebagai **screenshot/poster/logo pop** di sebelah subjek. Presenter S11 & S12 sama (mungkin kreator tetap pengguna).
- **Kategori job baharu (S7–S9): video highlight/recap acara korporat/kerajaan, landscape.** Ciri: tiada presenter/caption, montaj laju ikut muzik, logo acara tetap, transition kreatif lebih banyak berbanding UGC. Satu acara boleh dipecah kepada beberapa video (siang, perasmian, malam).
- **5 daripada 6 sample ialah produk UGC/affiliate** dengan CTA beg kuning. Label harga, ✅, sparkle dan tulisan tangan makin kerap (S5, S6, edit pengguna). Transition kreatif sekali-dua (kad foto, brush, paper-rip, splash).
- **Edit pengguna sendiri (periuk, /compare-learnedit):** framing ketat 1.2×, label saiz atas produk, title bubbly ikut warna produk, callout + doodle sparkle, satu paper-rip transition di tengah, potongan ketat, −13 LUFS. Butiran: [LEARNINGS.md](LEARNINGS.md).
- **Edit pengguna sendiri (Rejuran, /compare-learnedit 2026-11-12):** hook = ayat punchline terus di 0 s + **colour bars & beep ±1 s** (pattern sama dengan S2), suara dipercepat 1.14×, SFX jarang (±7/50 s, hanya pada grafik + riser masa zoom), title skrip italic + bulat tebal **pink kontras** dengan produk lavender, sticker pill putih nama produk, hard cut + punch-in sahaja, tiada BGM. Butiran: R45–R55 dalam [LEARNINGS.md](LEARNINGS.md), [comparisons/2026-11-12-rejuran/](comparisons/2026-11-12-rejuran/README.md).
- **Edit pengguna sendiri (majlis raya, /compare-learnedit 2026-11-10):** highlight acara 9:16 bercerita — header nama acara tetap di atas, branding klien kecil di bawah, teks dialog ayat pendek dekat penutur (ganti caption karaoke), muzik penuh tanpa suara asal, tiada SFX, take panjang untuk momen interaksi + montaj makanan laju, light leak & dip hitam. Butiran: R36–R44 dalam [LEARNINGS.md](LEARNINGS.md), [comparisons/2026-11-10-raya/](comparisons/2026-11-10-raya/README.md).
- **4 daripada 5 sample ialah kandungan produk/brand** — jenis job utama pengguna. Ada 2 sub-jenis:
  (a) **bercakap ke kamera** (S2, S3, S4) → caption karaoke; (b) **faceless tanpa suara** (S5) → header tetap + teks callout, tiada caption.
- Transition **splash cecair** muncul dalam S3 & S5; **ding penutup yang sama** dalam S3 & S5 → kemungkinan aset CapCut kegemaran.
- Warna highlight caption sentiasa **ikut warna produk/brand/mood** (kuning, lime, pink, biru).
- Grafik maklumat (poster, infografik) diletak di atas **video yang di-blur** atau dipop masuk sebagai bukti (S3, S4).
- Bunyi semula jadi produk (buih, sedut mi, taip) **dikekalkan** sebagai ASMR.

## Catatan citarasa pengguna

> Peraturan terperinci & sejarah pembelajaran: **[LEARNINGS.md](LEARNINGS.md)** (dikemas kini oleh `/compare-learnedit`, `/edit-video`, `/sample-baru`).


- Tidak mahu buka sebarang app editing — Claude render terus.
- BGM royalty-free sahaja; pengguna pilih dari senarai.
- Hook wajib, tapi gaya hook mesti kena dengan jenis video.
- **Warna highlight caption:** Claude cadangkan pilihan (cth. padan warna produk/brand vs warna dari sample) berserta sebab dalam peringkat cadangan gaya/storyboard; **pengguna yang buat keputusan akhir**.
- Secara umum: untuk pilihan kreatif (gaya, hook, BGM, warna), Claude beri cadangan + sebab, pengguna pilih.
- **PENTING — Kedudukan tulisan:** tulisan (caption, title, badge, label, CTA) **TIDAK BOLEH tutup muka**, dan sedaya upaya **tidak tutup produk**. Letak di ruang kosong (latar/dinding). Semak dengan `tools/zones.py` + snapshot sebelum render. Jika ruang sempit, kecilkan tulisan daripada menutup muka/produk. (Maklum balas job ujian periuk: badge "HARGA TURUN!" asal menutup muka.)
- **UGC bercakap (job herba-headspa, 2026-11-13):** suara **asal** (tiada denoise/percepat, R61); caption ±48 px digeser kiri supaya tak bertindih butang TikTok (R62); callout ikut masa subtitle (R63); filter ringan sahaja (R64); Claude hantar video **bersih tanpa SFX/BGM** + jadual masa SFX — pengguna tambah sendiri (R65, R66). Tiada BGM lalai kekal (R55).
- **Video kenangan / pemandangan (job kenangan-airterjun, 2026-11-14):** tanya foto klien awal (R67); foto sebagai bookend dengan light leak masuk/keluar sahaja (R68–R70); bunyi alam diperlahankan untuk BGM pengguna (R71).
- **Video tanpa suara (gaya Sample 5):** masukkan **BGM royalty-free** — Claude cadangkan beberapa pilihan (link untuk didengar) ikut mood. Jika tiada yang sesuai, render dengan **SFX sahaja tanpa BGM** supaya pengguna boleh tambah trending sound sendiri dalam TikTok.

## BGM (royalty-free) — senarai pendek untuk pengguna pilih

Muat turun dari sumber rasmi (bensound.com / incompetech.com / YouTube Audio Library), bukan dari reupload.
Kebanyakan perlukan **kredit artis dalam caption/deskripsi**.

| Mood | Lagu | Dengar |
|---|---|---|
| Motivasi / korporat | Bensound – Inspire | https://www.youtube.com/watch?v=FE92y5AZOdc |
| Motivasi / bertenaga | Bensound – Elevate | https://www.youtube.com/watch?v=NFcGmLyOh4w |
| Bisnes / upbeat ringan | Bensound – Perception | https://www.youtube.com/watch?v=6hf1Pq9yUdc |
| Motivasi | Kevin MacLeod – Motivator | https://www.youtube.com/watch?v=7NdrWtef_M0 |
| Ceria / santai | Kevin MacLeod – Carefree | https://youtube.com/watch?v=ueb-fGzZa2s |
| Tenang / refleksi | Kevin MacLeod – Gymnopedie No. 1 | https://www.youtube.com/watch?v=UjFFPoPYV-A |
| Chill / lofi | Chill Lofi Hip Hop (No Copyright) | https://www.youtube.com/watch?v=hQT6WMJ-Fco |

Pilihan pengguna: _(belum dipilih)_

| Nama gaya | Ringkasan | Rujukan |
|---|---|---|
| **Sample 1** | Talking-head 9:16, hook ikut jenis video, caption karaoke highlight kuning, punch-in zoom tiap 2–4 s, title callout atas + ❌/‼️, SFX pop/ding/impact, BGM pilihan, hard cut ke hitam | [sample-1/](sample-1/README.md) |
| **Sample 2** | UGC iklan produk 9:16 selfie, hook pegang produk + colour bars/beep, caption kotak highlight lime, title pain-point ❌, product reveal elegan + packshot, grafik pelbagai (UI box ✅, kursor klik, marquee, badge emas), BGM perlahan, CTA beg kuning | [sample-2/](sample-2/README.md) |
| **Sample 3** | UGC iklan produk feminin, hook soalan + sticker 🍑, caption condensed highlight pink, title serif + skrip italic 🎀 ✅, demo produk close-up + ASMR, transition zoom blur/mirror/splash cecair, poster bukti, BGM perlahan, CTA beg kuning | [sample-3/](sample-3/README.md) |
| **Sample 4** | Skit lakonan komedi tajaan brand (makanan), hook makan ASMR tanpa caption, flashback masalah, title gaya brand, doodle animasi + tint merah "pedas", whip/zoom blur, segmen kempen dengan poster atas latar blur, caption kotak biru | [sample-4/](sample-4/README.md) |
| **Sample 5** | Showcase produk faceless tanpa suara (unboxing + proses), header tetap font bubbly, sticker hiasan sudut, checklist ✅ ditanda, split screen 3 panel, splash cecair putih/hitam, SFX sahaja (trending sound ditambah di TikTok) | [sample-5/](sample-5/README.md) |
| **Sample 6** | UGC produk rumah (diffuser), hook POV skit + teks "Pov:", transition kad foto berpusing + bintang/reben pink, label search-bar lokasi, label tulisan tangan (USB ✅, harga, varian), reaksi B&W lawak, brush stroke, caption kotak lime | [sample-6/](sample-6/README.md) |
| **Sample 7** | Highlight acara **landscape** (siang: gerai, agensi, lelongan, makanan, kanak-kanak) — montaj ±0.6 s ikut muzik, logo acara atas tengah, tiada caption, drone, light leak, kolaj surat khabar, bingkai foto, filem | [sample-7/](sample-7/README.md) |
| **Sample 8** | Highlight acara **landscape** (majlis perasmian VIP) — glitch RGB/B&W, penjenama sinematik + light leak, gimik pelancaran dengan tint merah, lawatan gerai | [sample-8/](sample-8/README.md) |
| **Sample 9** | Highlight acara **landscape** (konsert malam + cabutan bertuah) — logo bawah kanan, drone malam, whiteout/flare antara segmen, artis ↔ reaksi penonton | [sample-9/](sample-9/README.md) |
| **Sample 10** | Food review restoran — title soalan bubbly, muka reaksi ↔ close-up makanan, poster menu/harga, label menu kecil, pill URL CTA | [sample-10/](sample-10/README.md) |
| **Sample 11** | Unboxing haul online (Pinduoduo) — teaser hook, title bubbly, logo app, **screenshot halaman produk + harga pop**, try-on, anak dalam frame | [sample-11/](sample-11/README.md) |
| **Sample 12** | Skit keluarga + shopping vlog tajaan kedai (Eco Shop Back to School) — teks tulisan tangan, logo + label kempen, poster promo, POV masuk kedai, tag harga | [sample-12/](sample-12/README.md) |
| **Sample 13** | Lawatan premis servis (klinik laser/facial) — voiceover + B-roll, POV pintu, logo, rawatan sebenar, bukti (scan/testimoni), teks skrip elegan untuk waktu & harga promo | [sample-13/](sample-13/README.md) |
| **Sample 14** | Iklan sewa kereta mewah (Mercedes CLA) — presenter sebelah kereta, hook twist harga, B-roll ciri ikut perkataan, **caption 1 perkataan putih di atas**, label kuning ✅ (Content/Date/Business Meeting), whip blur + flash putih, CTA slot terhad | [sample-14/](sample-14/README.md) |
| **Sample 15** | Promo servis emcee (Emcee Medina, majlis resepsi) — **highlight majlis → testimoni pengantin/rakan**, header tetap serif krim "Majlis Resepsi" + nama pengantin skrip, branding emcee kecil, flash putih/light leak/overlay awan, caption ayat bertambah (testimoni sahaja), BGM lagu (pengguna) di-duck bawah testimoni | [sample-15/](sample-15/README.md) |
| **Sample 16** | UGC review jam tangan budak dalam kereta (BettyRahmad) — hook produk di tangan, **caption karaoke putih + kuning**, title serif + skrip + pill "Tengok Beg Kuning!", **label warna varian bubbly ikut warna** (PINK/PUTIH/GREEN), ✓ MATERIAL SILICONE, CTA "CHECKOUT SEKARANG!" + tape kuning, 1 zoom blur, cut hitam | [sample-16/](sample-16/README.md) |
| **Sample 17** | Tutorial edukasi **green-screen** (English, @abbeyyung) — presenter cut-out di bawah atas B-roll demo, hook "❌ I NEVER DO THIS…", **teks langkah bernombor di atas**, kad title siri + papan produk krim-pink, tiada SFX/BGM | [sample-17/](sample-17/README.md) |
| **Sample 18** | Testimoni peserta team-building (engagelife × Mars, 5 orang) — hook petikan lucu + **colour bars/beep**, **kad soalan atas latar blur**, caption karaoke putih + **oren jenama**, montaj jawapan 1 perkataan, **kad akhir vendor** (logo, CTA DM, search bar URL, HRDC) | [sample-18/](sample-18/README.md) |
| **Sample 19** | UGC skincare **tanpa suara** "aesthetic diary" (Eucerin) — teks serif kecil sentence case, label produk skrip + anak panah, senarai manfaat bertitik, **Day 1 → Day 14** + light leak, BGM lembut + chime pada produk | [sample-19/](sample-19/README.md) |
| **Sample 20** | Siri S18 — testimoni **seorang** peserta, take tunggal + 4 kad soalan blur, hook + **ikon "reverse" oren**, colour bars SMPTE + beep, 1 punch-in, kad akhir vendor | [sample-20/](sample-20/README.md) |
| **Sample 21** | Iklan produk showroom (Coway washer dryer, 31 s) — caption karaoke + **kotak gradient biru-teal**, pill harga RM20, nama produk menaip + sparkle, teks 3D, **callout berpenunjuk**, label ✅ menaip + kursor, transition bingkai/panel, **CTA cop condong** | [sample-21/](sample-21/README.md) |
| **Sample 22** | Highlight program sukan sekolah **9:16** (SKeSAS) — **logo condong tetap di atas**, montaj ±0.6–1 s ikut beat, muzik penuh, tiada caption, flash warna/B&W/panel condong/koyak kertas/light leak | [sample-22/](sample-22/README.md) |
| **Sample 23** | Pengumuman kontes talking head BM (by.miyun) — **kinetic title hook** + flash putih, **presenter cut-out tepi kertas atas grid biru**, **PNG hadiah pop bertimbun** (motosikal → iPhone → laptop), caption ALL CAPS + kotak biru | [sample-23/](sample-23/README.md) |
| **Sample 24** | Doktor talking head BM (by.miyun) — **caption hierarki: kata kunci ALL CAPS gergasi + perkataan kecil**, **B-roll stok di ⅓ atas dengan feather**, satu take | [sample-24/](sample-24/README.md) |
| **Sample 25** | "17 video effects Claude can create" (EN) — **katalog effect bernombor** (orbit, ui world, frame break, checklist, headline wall, chart grow, pull-back reveal, paper cut, doodle boil, vertigo, cover story, glass type…), CTA komen "STUDIO" | [sample-25/](sample-25/README.md) |
| **Sample 26** | Tutorial kreator sinematik (EN) — **title editorial skrip putih + condensed kuning gergasi**, **teks di belakang subjek**, blur-in/out, cut on motion multi-angle, subtitle serif kuning, CTA komen "COLLEGE" | [sample-26/](sample-26/README.md) |
| **Sample 27** | Tutorial CapCut **"character intro"** (EN) — freeze frame + **cut-out outline putih** atas latar halftone kelabu + **kad nama ALL CAPS + jawatan**, rakaman skrin dalam mockup telefon + anak panah merah | [sample-27/](sample-27/README.md) |
| **Sample 28** | Tutorial "7 simple steps" (EN) — **caption italic 2 tahap putih + kuning-lime**, **lencana nombor kuning**, kiraan "59s", pill URL/logo app, tint merah/B&W, kad rakaman skrin atas krim, CTA komen "CHEAT CODE" | [sample-28/](sample-28/README.md) |
| **Sample 29** | Tutorial "5 transitions" (EN) — **kad nombor kaca bercahaya atas latar blur**, label teknik oren glow (WHIP PAN, MATCH CUT, J CUT), CTA "SAVE THIS" | [sample-29/](sample-29/README.md) |
| **Sample 30** | Tutorial **"zoom intro"** CapCut (EN) — zoom laju frame pertama (scroll stopper), caption 1 perkataan lowercase, rakaman skrin condong 3D | [sample-30/](sample-30/README.md) |
| **Sample 31** | Showcase kereta **sinematik tanpa suara** (Mercedes-AMG CLA 45 S, @dtc_carhub) — **title model ditaip** atas klip B&W + glitch panel → morph ke warna, close-up detail ±2.5 s ikut beat, **split 3 panel menegak**, muzik sahaja | [sample-31/](sample-31/README.md) |
| **Sample 32** | Review kereta **dealer + presenter** (Sentimas, CLA 45 S) — **setiap spec = B-roll close-up**, subtitle frasa putih ±77%, **lower third presenter + logo dealer**, doodle highlighter kuning, split atas-bawah, **kad akhir dealer kuning** | [sample-32/](sample-32/README.md) |
| **Sample 33** | **Car music edit sinematik landscape 16:9** (Nissan Skyline R34 GT-R) — tanpa suara, **teks lirik kinetik 1 perkataan ikut vokal** (outline krom → "OH!" condensed scale-up), micro-montage 0.4 s, flash oren/whip blur, garaj → luar → malam | [sample-33/](sample-33/README.md) |
| **Sample 34** | Promo showroom motosikal elektrik (VN) — **hook POV trampolin → angkasa → bulan → zoom-blur mendarat di kedai**, bunyi asal → lagu tepat pada jambatan, walk-through ±1.7 s, tag nama pink condong ditaip | [sample-34/](sample-34/README.md) |
| **Sample 35** | Restoran taco (Westchester) — **hook "fail" boling, hard cut pada momen jatuh** → food ASMR ±1.5 s, kad akhir logo + alamat | [sample-35/](sample-35/README.md) |
| **Sample 36** | Gerai matcha (Hirono) — **hook klip konsert viral → "telefon portal"** (objek kesinambungan) ke gerai, callback sorakan peminat, cawan berjenama ke lensa | [sample-36/](sample-36/README.md) |
| **Sample 37** | Pelukis (@vietney.artist) — **hook soalan "what is bro filming 💀"** → jawapan = makro lukisan → pull-back reveal, satu take | [sample-37/](sample-37/README.md) |
| **Sample 38** | Restoran taco (siri S35) — **hook jatuh ke air → match cut "jatuh" ke daging jatuh atas griddle**, lagu berlirik masuk pada potongan, bina taco bowl | [sample-38/](sample-38/README.md) |
| **Sample 39** | **Subtitle "gaya waterpark Mekyun"** (vlog lifestyle) — TikTok Sans Bold ±38 px putih + bayang lembut, ayat penuh 1–2 baris seimbang, emoji hujung, ±75% dari atas; label produk italic atas. Tool: `tools/subtitle_waterpark.py` (R92) | [sample-39/](sample-39/README.md) |

### Nama fail dalam Google Drive ≠ nombor Sample dalam repo

Folder Drive sample: https://drive.google.com/drive/folders/1lFhA17JXB5XjRyRc5Aezp6wnJvucvkFa — padankan ikut **ID fail**, bukan nama.

| Nama dalam Drive | Dalam repo |
|---|---|
| Sample 1–5 | Sample 1–5 |
| Sample 6 | **Sample 16** |
| Sample 7 | Edit pengguna periuk → `comparisons/2026-11-07-periuk/` |
| Sample 8 | Sample 6 |
| Sample 9–15 | Sample 7–13 |
| Sample 16 | **Sample 17** |
| Sample 17 | Edit pengguna kenangan-airterjun → `comparisons/2026-11-14-kenangan-airterjun/` |
| Sample 18 | Sample 14 |
| Sample 19 | Sample 15 |

### Folder Drive 2026-11-16 (`1OfFviyqvOR45oq_iOwwc4XFs5seswRij`) — kumpulan 1 bernama "Document from ~n"; kumpulan 2 bernama hash md5 (`562ca19d….mp4` dll.)

| ID fail Drive | Dalam repo |
|---|---|
| `14GeVuAzYXKv8nhu5KlzA6u5LLopwwbz4` | **Sample 18** |
| `1HhvY3vqnHMi9jy0snigrO1baRXF8gOcY` | **Sample 19** |
| `1UjAyNQcTqmdkaIcw--a70z6nGnIX8x0e` | **Sample 20** |
| `1aL6oepCgtS01Oz_ipzhhHu7y7ECyz-I9` | **Sample 21** |
| `1nolVYUoKcZScIX1slNhIeIaKMYTmxLcN` | Duplikat **Sample 10** (tidak disimpan semula) |
| `1tzcXuw7YVZrMAYxUnaq-TnYyZUjhTSz8` | **Sample 22** |
| `1XCkwK0XHUu-lYXiDkiyggYGLcBUsDMlS` | **Sample 23** (kumpulan ke-2) |
| `1gEfDd0uMEBdYhRm1HHIG4uubbxnopBDH` | **Sample 24** |
| `1ufFLSMST_ByWGWR3vgX_3IBqw1KA0vbQ` | **Sample 25** |
| `1UQpzsQK3Jv_Qjt6jnK2P6mSrYnq5oSb1` | **Sample 26** |
| `1MCSaVpVM3M01WbM218f5eofqgC9LN4SC` | **Sample 27** (kumpulan ke-3) |
| `1r8f489OhVceLBBzZ-2UbnMLNh82SVesf` | **Sample 28** |
| `1PEKuaQzN76T1GQCowOKYzCCKgbT0CA5a` | **Sample 29** |
| `1U2ccDTbgcp80bF8gd5qeeZ5cURog8xTf` | **Sample 30** |

### Folder Drive 2026-11-17 (`1BrBcJO1YkUrmr-nWra6H0kC-iDx_X_4U`) — job klien kereta

| ID fail Drive | Nama Drive | Dalam repo |
|---|---|---|
| `1XrlckJ_mP4LCX5yEd9iLlNKJEnsjoi16` | Sample 1 | **Sample 31** (gaya/vibe yang klien mahu) |
| `10y4eACn6_-DHvoEhVBeexley8eZ8JIXP` | Sample 2 | **Sample 32** (tahap "detail" yang klien mahu) |

### Fail individu (2026-11-18)

| ID fail Drive | Dalam repo |
|---|---|
| `16c5sJJRURzFGengVdAwy3ivltdbByJL4` | **Sample 33** |

### Folder Drive 2026-11-18 (`1OfFviyqvOR45oq_iOwwc4XFs5seswRij`, kandungan baharu — fail lama dah dibuang) — nama hash md5

| ID fail Drive | Nama Drive | Dalam repo |
|---|---|---|
| `1-e15RuE9owIhW7l7Ky_ABob6ZWSDfYlU` | c88758a4….mp4 | **Sample 34** |
| `1I9UvDszq8JIXyrvXm1MIN6QduN4SvA-J` | dbeb299a….mp4 | **Sample 35** |
| `10sO0WGt526KeqK2E2v4Q3aTeAuqn53cf` | 29337f89….mp4 | **Sample 36** |
| `1NUxZR04qezsSdLFSeBr8AB_QY6whS97x` | 69ddb8e9….mp4 | **Sample 37** |
| `1YkW8YKP2mT7mAJr8-xcvqnqRUgc_gUWx` | c14b0901….mp4 | **Sample 38** |


---

# BAHAGIAN 4 — LEARNINGS — pembelajaran berterusan

> Sumber asal: `editing-styles/LEARNINGS.md`

# Pembelajaran Berterusan (Continuous Learning)

Fail ini ialah **ingatan pembelajaran** Claude untuk editing video pengguna. Ia dikemas kini oleh:
- `/compare-learnedit` — bila pengguna beri video yang **dia edit sendiri** untuk dibanding & dipelajari;
- `/edit-video` — maklum balas pengguna selepas setiap job (storyboard & video siap);
- `/sample-baru` — pattern baharu daripada sample siap edit.

**Peraturan penggunaan:**
1. `/edit-video` **WAJIB** baca fail ini pada Langkah 0 dan ikut semua **Peraturan Diterima**.
2. **Jangan sekali-kali** guna apa-apa dalam **Ditolak** (walaupun ada dalam sample lama).
3. Jika peraturan bercanggah, yang **lebih baharu** menang; "Catatan citarasa pengguna" dalam `README.md` dan arahan terus pengguna mengatasi semua.
4. Claude **cadang** klasifikasi (boleh belajar / jangan belajar); **pengguna buat keputusan akhir**. Hanya simpan selepas pengguna sahkan.

---

## ✅ Peraturan Diterima (ikut dalam setiap edit)

| ID | Peraturan | Kategori | Sumber | Tarikh |
|---|---|---|---|---|
| R1 | Tulisan (caption, title, badge, label, CTA) **tidak boleh tutup muka**; sedaya upaya **tidak tutup produk**. Letak di ruang kosong; kecilkan tulisan jika perlu. **Pengecualian (R1a, R1b).** | Kedudukan teks | Maklum balas job ujian periuk (badge "HARGA TURUN!" tutup muka) | 2026-11-07 |
| R1a | **Caption boleh diletak atas bahagian BAWAH produk** (cth. ±72–80% dari atas), tetapi **tidak boleh tutup muka**. | Kedudukan teks | /compare-learnedit periuk (item 4) | 2026-11-07 |
| R1b | **Label yang menamakan bahagian produk** (cth. "16CM" pada periuk 16 cm) boleh diletak **terus atas bahagian itu**, muncul ikut masa disebut. | Kedudukan teks | /compare-learnedit periuk (item 3) | 2026-11-07 |
| R2 | Pilihan kreatif (gaya, hook, warna caption, BGM): Claude cadang + sebab, pengguna putuskan. | Proses | Arahan pengguna | 2026-11-07 |
| R3 | Storyboard imej dahulu; render hanya selepas pengguna setuju. | Proses | Arahan pengguna | 2026-11-07 |
| R4 | Video tanpa suara: BGM royalty-free; jika tiada yang sesuai → SFX sahaja (pengguna tambah trending sound di TikTok). | Audio | Arahan pengguna | 2026-11-07 |
| R5 | **(Lalai diganti oleh R45 — kekal sebagai alternatif)** **Hook B**: klip ±1 s momen paling menarik (flash-forward, cth. demo produk) dengan audio dimatikan + whoosh, kemudian cut ke awal video. (Masih cadang alternatif jika jenis video lain.) | Hook | /compare-learnedit periuk (item 1) | 2026-11-07 |
| R6 | **(UGC; acara ≤720p lihat R43)** **Framing asas lebih ketat (±1.2× crop)** supaya muka & produk penuhkan skrin; elak ruang kosong (meja/lantai) yang banyak. Punch-in tambahan di atas itu. | Framing | /compare-learnedit periuk (item 2) | 2026-11-07 |
| R7 | **Punch-in ekstrem pada produk** bila menyebut butiran fizikal (saiz/bahagian), digabung dengan label R1b. | Framing | /compare-learnedit periuk (item 3) | 2026-11-07 |
| R8 | **(Diperhalusi oleh R50/R51)** **Font & warna title ikut produk/mood** (cth. produk pink → font bulat/bubbly pink, outline putih, doodle hati). | Title | /compare-learnedit periuk (item 6) | 2026-11-07 |
| R9 | **Callout dengan doodle sparkle** (garis kecil ✦ di tepi pill) dan diletak **dekat benda yang disebut** (tertakluk R1). Teks pendek boleh condong sedikit. | Grafik | /compare-learnedit periuk (item 7) | 2026-11-07 |
| R10 | **(Diperhalusi oleh R53 — transition kreatif kini pilihan, bukan wajib)** **(UGC)** **Satu transition kreatif di pertengahan video** (cth. paper-rip/koyak kertas + strip B&W + bunyi koyak); selebihnya hard cut. | Transition | /compare-learnedit periuk (item 9) | 2026-11-07 |
| R11 | **Potongan jeda lebih ketat** — buang semua ruang antara ayat (sasaran: rentak sepadat edit pengguna, ±45 s untuk raw 56 s). | Rentak | /compare-learnedit periuk (item 10) | 2026-11-07 |
| R12 | **Tamat dengan skrin hitam** (±0.5–0.7 s) + ding penutup. | Ending | /compare-learnedit periuk (item 11) | 2026-11-07 |
| R13 | **CTA diletak di zon selamat** (tidak tutup muka/produk), cth. pill dengan ikon beg. | CTA | /compare-learnedit periuk (item 12) | 2026-11-07 |
| R14 | **Kelantangan akhir −13 hingga −14 LUFS** (guna loudnorm dua laluan supaya tepat). | Audio | /compare-learnedit periuk (item 13) | 2026-11-07 |
| R15 | **Nama presenter:** bila presenter sebut nama sendiri, tanya/sahkan nama dan tulis dalam caption (cth. **"Yana"**, bukan "akak"). Whisper sering salah dengar nama. | Transkrip | /compare-learnedit periuk (item 14) | 2026-11-07 |
| R16 | **(Saiz diganti oleh R62: ±48 px, geser kiri)** **Gaya caption = versi Claude:** word-by-word ALL CAPS, font tebal (Inter ExtraBold) **±54–60 px** pada 1080 lebar, putih + outline hitam tebal, perkataan aktif **tukar warna teks** (bukan kotak highlight; warna dicadang ikut R2, cth. kuning). Kedudukan ikut R1/R1a. | Caption | /compare-learnedit periuk (item 5: "ikut versi Claude") | 2026-11-07 |
| R17 | **Hook alternatif: POV skit** — teks "Pov: …" gaya TikTok (putih kecil, atas) + aksi presenter tanpa/kurang dialog. Cadang bersama Hook B (R5); pengguna pilih ikut video. | Hook | Sample 6 (P1) | 2026-11-07 |
| R18 | **Label gaya search bar** (pill putih + kursor menaip + ikon ×, teks bertukar berturut) untuk senarai pilihan/lokasi/kegunaan. | Grafik | Sample 6 (P2) | 2026-11-07 |
| R19 | **Label tulisan tangan + sparkle ✦** untuk harga, ciri (✅) dan nama varian **di sebelah produk** (R1b). Warna ikut tema. | Grafik | Sample 6 (P3) | 2026-11-07 |
| R20 | **Satu momen lawak: klip B&W reaksi** (presenter berlakon reaksi orang lain) bila skrip ada punchline. | Effect | Sample 6 (P4) | 2026-11-07 |
| R21 | **Transition kreatif mesti sesuai dengan video** (mood, produk, tema warna) dan **tidak rigid** — contoh dalam sample (kad foto + bintang/reben, paper-rip, splash cecair, brush stroke) hanyalah **alternatif/inspirasi**; Claude bebas guna **kreativiti sendiri** untuk cipta transition yang paling kena. Satu-dua sahaja (R10); terangkan sebab dalam storyboard. | Transition | Sample 6 (P5) + arahan pengguna | 2026-11-07 |
| R22 | **Preview klien sebelum final:** selepas render, beri pengguna **storyboard + video preview 540p dengan SATU watermark "PREVIEW" di tengah** (tiada jalur atas, tiada corak berulang) (`tools/client_preview.py`, juga `--image` untuk storyboard). Storyboard **dua versi**: **A** untuk pengguna (nota teknikal), **B** untuk klien (ringkas, tanpa istilah teknikal, bertanda PREVIEW) — kedua-dua guna frame sebenar dari render. Final render tanpa watermark **hanya selepas klien setuju**. Nama fail: `<job>-PREVIEW-v<n>.mp4`, `<job>-FINAL.mp4`. | Proses | Arahan pengguna | 2026-11-08 |
| R23 | **Semak audio dahulu** (`tools/audio_check.py`) sebelum apa-apa edit. Jika **BERHENTI** (terlalu perlahan < −35 LUFS / puncak < −20 dBFS, atau > 60% senyap, atau tiada audio) → **berhenti dan beritahu pengguna**. AMARAN → maklumkan, teruskan hanya jika pengguna setuju. | Audio | Idea pengguna | 2026-11-09 |
| R24 | **Transkrip + tandakan ayat tersangkut/diulang** (`tools/transcribe.py --verbatim` → `tools/stutter.py`): ulang perkataan, ulang frasa/cuba semula, isian (erm/aa), jeda tengah ayat, perkataan tak pasti. **JANGAN potong dulu** — tunjuk senarai bernombor, pengguna pilih yang dibuang. (Transkrip biasa untuk caption; verbatim untuk semakan sangkut.) | Transkrip | Idea pengguna | 2026-11-09 |
| R25 | **Pelan edit dalam jadual**: lajur **Saat · Layout · Visual · Kenapa**. **Visual bertukar setiap 2–4 saat** (punch-in, sudut, close-up produk, B-roll, grafik). | Perancangan | Idea pengguna | 2026-11-09 |
| R26 | **Papan layout (layout board)** sebelum render: lukis **semua layout dalam SATU papan imej** (semua babak) untuk kelulusan pengguna. Render hanya selepas diluluskan. | Proses | Idea pengguna | 2026-11-09 |
| R27 | **Subtitle 1–3 perkataan** sahaja setiap paparan. **Perkataan penting dibesarkan semasa close-up** (cth. 1.6–2× saiz, warna highlight). | Caption | Idea pengguna | 2026-11-09 |
| R28 | **(DIGANTI oleh R48 — jangan whoosh setiap tukar visual)** **(UGC; untuk acara lihat R36)** **SFX: whoosh LEMBUT** (`tools/sfx/whoosh-soft.wav`, puncak −12 dB) setiap kali visual bertukar. Bunyi lain (ding, pop, sparkle, dll.) **dibenarkan** ikut kesesuaian video. | SFX | Idea pengguna (larangan bunyi magic/dramatik dibuang 2026-11-09) | 2026-11-09 |
| R29 | **Aliran kelulusan (menggantikan susunan dalam R3/R22):** (1) selepas pelan edit → beri **storyboard + papan layout** (sebelum render) → (2) pengguna OK → **render PREVIEW** (540p + satu "PREVIEW" di tengah) + storyboard klien (B) → (3) pengguna bawa kepada klien → feedback → ulang preview → (4) klien OK semua → **render FINAL** (1080×1920 tanpa watermark). Jangan langkau mana-mana pintu kelulusan. | Proses | Arahan pengguna | 2026-11-09 |
| R30 | **Kategori "Highlight Acara"**: **WAJIB tanya pengguna dulu — landscape (1920×1080) atau 9:16 (1080×1920)** (atau kedua-dua). Tiada caption bila tiada suara; logo acara tetap kecil (ikut R1); montaj ±0.5–1.5 s ikut beat BGM. | Format | Sample 7–9 (P6) + arahan pengguna | 2026-11-10 |
| R31 | Highlight acara: **susun babak ikut aturcara acara** (pembuka drone/penjenama → aktiviti → klimaks → penutup); **boleh guna lebih banyak transition kreatif** (ikut R21). R10 (satu transition di tengah) hanya untuk UGC. | Struktur | Sample 7–9 (P7) | 2026-11-10 |
| R32 | **Siri video dari satu acara** guna identiti sama (logo, warna, keluarga BGM) supaya konsisten. | Konsistensi | Sample 7–9 (P8) | 2026-11-10 |
| R33 | **Logo kedai/app + label kempen** (cth. logo + "BACK TO SCHOOL") pop sekali bila brand disebut (ikut R1). | Grafik | Sample 11–13 (P12) | 2026-11-10 |
| R34 | **Genre servis/premis:** voiceover + B-roll lawatan (POV masuk pintu → logo → lokasi/landmark → bilik → rawatan sebenar → bukti: scan/sebelum-selepas/testimoni) → waktu operasi & harga promo dalam **teks skrip elegan** → CTA. | Struktur | Sample 13 (P13) | 2026-11-10 |
| R35 | **Genre skit + vlog shopping:** hook skit masalah (keluarga) + teks tulisan tangan → talking head masalah → logo/kempen → POV masuk kedai → produk + tag harga → kaunter → talking head CTA. | Struktur | Sample 12 (P14) | 2026-11-10 |
| R36 | **Highlight acara: tiada SFX transition** (whoosh/ding) — muzik dominan. R28 (whoosh setiap tukar visual) kini untuk **UGC sahaja**. | SFX | Maklum balas job raya + edit pengguna raya + Sample 7–9 | 2026-11-10 |
| R37 | **Label/caption yang menamakan benda (makanan, produk, lokasi) MESTI sepadan dengan apa yang kelihatan dalam shot itu.** Tiada shot sepadan → jangan namakan (guna label umum, cth. "MENU RAYA"). Semak setiap label dengan frame sebenar sebelum storyboard. | Caption/Grafik | Maklum balas job raya ("makanan tak selari dengan gambar") | 2026-11-10 |
| R38 | **Header tetap nama acara** di bahagian atas (zon siling/kosong, ±8–20% dari atas) **sepanjang video**; muncul perkataan demi perkataan di awal; font serif bubbly/retro warna mesra tema (cth. krim-pic) + outline gelap + bayang; hiasan ★ kecil di kiri-kanan. **Sahkan nama acara dengan klien** (cth. "Majlis Sambutan Aidilfitri", bukan teka). | Title | Edit pengguna raya | 2026-11-10 |
| R39 | **Branding klien kecil tetap** (cth. "Emcee Hafiz" — bila video ialah promosi servis klien): serif italic putih + bayang, tengah bawah, sepanjang video — **dalam zon selamat (±75–80% dari atas), bukan di jalur UI bawah TikTok/Reels**. Tanya nama/brand klien. | Grafik | Edit pengguna raya (kedudukan dilaraskan, lihat X6) | 2026-11-10 |
| R40 | **Highlight acara dengan pengacara:** suara asal boleh dimatikan, muzik penuh; isi percakapan penting disampaikan sebagai **teks dialog ayat pendek** (1–3 baris, cth. soalan game, ucapan terima kasih) **dekat penutur** (tak tutup muka, R1), muncul **typewriter**, serif italic putih + bayang, **saiz ≥ 44 px** pada lebar 1080 (X1, X5). Format ini menggantikan caption karaoke (R16/R27) untuk video acara bermuzik. | Caption | Edit pengguna raya | 2026-11-10 |
| R41 | **Tanya format highlight acara dulu:** (a) **highlight bercerita** — take 5–10 s untuk momen interaksi (pengacara, game, tetamu) + montaj B-roll laju ±0.6–1 s (makanan/hiasan); atau (b) **slideshow** — ±2 s/slide, crossfade lembut 0.4 s, Ken Burns ≤5%, tiada pop-up. (Job raya: slide 3.8 s "terlalu lama"; 2 s diterima.) | Rentak | Edit pengguna raya + maklum balas job raya | 2026-11-10 |
| R42 | **Transition highlight acara:** light leak/flare untuk masuk segmen montaj, **dip ke hitam** antara segmen, hard cut selebihnya, **fade ke hitam** di hujung (menguatkan R31). | Transition | Edit pengguna raya + Sample 7–9 | 2026-11-10 |
| R43 | **Footage acara ≤ 720p: kekal frame penuh** (tiada zoom asas 1.2×; R6 untuk UGC) supaya gambar tajam dan suasana/tetamu nampak. Punch-in hanya sekali-sekala jika perlu. | Framing | Edit pengguna raya | 2026-11-10 |
| R44 | **BGM bertema (cth. lagu raya):** lagu popular berhak cipta — jangan guna/reupload "No Copyright" YouTube tanpa lesen jelas. Pilihan: (a) pengguna sediakan fail berlesen (Pixabay, beli lesen), (b) **muzik asal Claude** (`tools/music_raya.py`, tiada kredit), (c) plugin AI muzik. **Potongan/tukar slide tepat pada beat/bar** muzik. | Audio | Job raya | 2026-11-10 |

| R45 | **Hook lalai (UGC bercakap) = ayat paling kuat/punchline terus di 0 s** — buang mukadimah ("Korang tahu kan…"); mula dengan kenyataan yang mengejutkan/emosi (cth. "Rejuran ni bapak mahal."). R5 (flash-forward) & R17 (POV) kekal sebagai alternatif. | Hook | /compare-learnedit Rejuran (item 1: pengguna tak suka hook flash-forward) | 2026-11-12 |
| R46 | **Hook interrupt: colour bars (SMPTE) + beep 1 kHz ±1 s** sejurus selepas punchline hook (lawak "siaran rosak" kerana terkejut harga/fakta), kemudian sambung video. Guna bila hook ada punchline. | Hook | /compare-learnedit Rejuran (item 2) + Sample 2 | 2026-11-12 |
| R47 | **(Kini PILIHAN sahaja — lalai diganti oleh R61)** **Percepat suara 1.1–1.15×** (pitch kekal, `atempo`) untuk talking-head UGC supaya rentak bertenaga; digabung dengan potongan jeda ketat (R11). | Rentak | /compare-learnedit Rejuran (item 3: edit pengguna 1.14×) | 2026-11-12 |
| R48 | **(Diperhalusi oleh R65/R66)** **SFX jarang & bermakna (menggantikan R28):** hanya pada grafik/momen penting (title, punch-in penekanan, label/sticker, CTA, ending) — sasaran ±1 SFX setiap 6–8 s (±7 untuk 50 s). **Tiada whoosh pada setiap cut.** | SFX | /compare-learnedit Rejuran (item 4) | 2026-11-12 |
| R49 | **Riser/boing naik** pada punch-in penekanan (cth. zoom ke pori/kulit masa "nampak tak?"). | SFX | /compare-learnedit Rejuran (item 5) | 2026-11-12 |
| R50 | **Gaya title "cute aesthetic":** gabung **skrip italic elegan** (cth. "Berbaloi", "worth it!") + **tulisan bulat tebal** (cth. "Set Rejuran", "duit korang"), hiasan bintang ✦/sparkle, animasi tulis/typewriter; diletak dekat muka (paras bahu/dada, tak tutup muka — R1). | Title | /compare-learnedit Rejuran (item 6) | 2026-11-12 |
| R51 | **Warna grafik mesti KONTRAS dengan produk** (cth. produk lavender → grafik pink/putih), bukan sama warna produk (tenggelam). Memperhalusi R8. | Title/Grafik | /compare-learnedit Rejuran (item 7) | 2026-11-12 |
| R52 | **Sticker nama produk = pill putih kecil, teks warna tema (pink), sedikit condong**, muncul dekat produk masa disebut (R1b), cth. "Toner", "cleansing balm", "ampoule". | Grafik | /compare-learnedit Rejuran (item 8) | 2026-11-12 |
| R53 | **Transition kreatif tidak wajib** — hard cut + punch-in pada momen penting sudah memadai; hook interrupt (R46) boleh jadi satu-satunya "effect". Memperhalusi R10/R21. | Transition | /compare-learnedit Rejuran (item 9) | 2026-11-12 |
| R54 | **Transkrip mesti ikut perkataan SEBENAR:** Whisper `--lang ms` menterjemah slang/English ke BM baku (cth. "worth it"→"berbaloi", "korang"→"anda", "Yana dah"→"yang nak"). Guna transkrip **verbatim** sebagai asas caption, semak dengan telinga/potongan audio, dan betulkan sebelum storyboard. | Transkrip | /compare-learnedit Rejuran (item 11) | 2026-11-12 |
| R56 | **Ujian hook (WAJIB untuk setiap hook):** hook mesti (a) **sangat menarik** — menimbulkan rasa ingin tahu/terkejut/lawak dalam < 3 s, dan (b) **berkait terus dengan isi/janji video** (masalah utama, harga, hasil, punchline). Tujuan hook = buat orang **berhenti scroll dan terus tengok**. Visual cantik tanpa makna (cth. buka kotak tanpa konteks) **tidak lulus**. Dalam cadangan gaya, beri 2–3 calon hook + sebab setiap satu lulus (a) & (b). | Hook | Arahan pengguna (Rejuran) | 2026-11-12 |
| R55 | **UGC bercakap ke kamera: lalai TIADA BGM** — suara + SFX jarang (R48) sahaja; BGM hanya jika pengguna minta. | Audio | /compare-learnedit Rejuran (item 10) + pilihan pengguna | 2026-11-12 |
| R57 | **Video bercakap/berskrip: transkrip dulu** (verbatim) dan jana **peta ucapan** (`tools/speech_map.py`) **sebelum trim atau rancang grafik**: (A) senarai trim — senyap, tersasul, ulang, filler words, filled pauses, disfluency lain (pengguna pilih, R24); (B) peta peluang — di mana letak motion grafik, animasi, SFX, transition; (C) calon hook (uji R56). Pelan edit (R25) dibina daripada peta ini. | Proses | Arahan pengguna | 2026-11-13 |
| R58 | **PDF transkrip untuk semakan** selepas trim dipilih (`tools/transcript_pdf.py`): setiap perkataan + saat mula, masa asal & selepas trim, trim bergaris merah, tak pasti kuning, nama biru, pembetulan hijau, lajur "Pembetulan". Caption guna transkrip yang disahkan pengguna. | Transkrip | Arahan pengguna | 2026-11-13 |
| R59 | **Semua output dihantar dalam chat** (SendUserFile) — tiada muat naik ke Google Drive. (Asalnya: muat naik ke folder Drive; dibatalkan 2026-11-13 kerana connector tak boleh muat naik video besar.) | Penghantaran | Arahan pengguna | 2026-11-13 |
| R60 | **Pemilihan transition & SFX:** dalam pelan edit, senaraikan setiap momen dengan **pilihan Claude + 2 alternatif + sebab**, guna kod katalog (SOP Lampiran D: T1–T18, S1–S12). Pengguna pilih/tukar ikut kod. | Transition/SFX | Arahan pengguna | 2026-11-13 |
| R61 | **Suara ASAL secara lalai** (UGC bercakap): **tiada pengurangan bising & tiada percepat** — hanya potong (trim) + kelantangan −13/−14 LUFS. Denoise/1.1× (R47) hanya jika pengguna minta. | Audio/Rentak | /compare-learnedit herba-headspa (item 1) + maklum balas preview v1 | 2026-11-13 |
| R62 | **Caption zon selamat TikTok:** Inter ExtraBold ALL CAPS **±48 px** (perkataan penting 1.5–2×), **tengah caption digeser ke kiri (cx ≈ 480)** dan lebar baris maks ±820 px supaya teks tak melepasi **x ≈ 900** (butang like/komen/share di kanan). Menggantikan saiz 54–60 px dalam R16. | Caption | /compare-learnedit herba-headspa (item 1) + maklum balas v4 | 2026-11-13 |
| R63 | **Callout/pill/label muncul TEPAT pada masa perkataannya keluar dalam subtitle** (cth. pill "Kulit ✓" pada saat caption "KULIT"), bukan selang masa tetap. | Grafik | /compare-learnedit herba-headspa (item 1) + maklum balas v4 | 2026-11-13 |
| R64 | **Filter warna ringan sahaja** — maksimum ±separuh tahap edit herba (kontras ≈ +2, saturasi ≈ +2 pada skala 0–255, sedikit hangat). Filter kuat ditolak klien ("kurangkan filter"). | Warna | /compare-learnedit herba-headspa (item 2) | 2026-11-13 |
| R65 | **Tempat SFX = title utama + penutup sahaja** (cth. chime/sparkle menaik pada title utama, loceng "ting" di skrin hitam penutup) — ±2 SFX bagi ±24 s. Memperhalusi R48. | SFX | /compare-learnedit herba-headspa (item 4) | 2026-11-13 |
| R66 | **Claude hantar video BERSIH (tanpa SFX & tanpa BGM dibakar)** + **jadual masa** momen untuk SFX (ikut R65) — pengguna tambah SFX/BGM sendiri dalam app. Claude masukkan SFX/BGM hanya jika diminta. | Proses/Audio | /compare-learnedit herba-headspa (item 6) | 2026-11-13 |
| R67 | **Video kenangan / travel / pemandangan:** di G1 **tanya klien foto/video diri mereka** (orang dalam frame = "kenangan"). Footage pemandangan sahaja terasa seperti video stok. | Bahan/Proses | /compare-learnedit kenangan-airterjun (item 1: klien minta tambah gambar) | 2026-11-14 |
| R68 | **Susunan foto klien = bookend bercerita:** kumpulan 1 selepas shot "sampai/pengunjung" (±⅓ video), kumpulan 2 sebelum shot penutup. | Struktur | /compare-learnedit kenangan-airterjun (item 2) | 2026-11-14 |
| R69 | **Foto dalam video:** ±2 s setiap foto + zoom perlahan (Ken Burns ≤5%), 2–3 foto setiap kumpulan (selaras R41). | Rentak | /compare-learnedit kenangan-airterjun (item 3) | 2026-11-14 |
| R70 | **Light leak / flare HANYA untuk masuk & keluar kumpulan foto orang** (tanda peralihan pemandangan → momen peribadi). Babak pemandangan lain: crossfade biasa. | Transition | /compare-learnedit kenangan-airterjun (item 4, 5) | 2026-11-14 |
| R71 | **Video pemandangan tanpa suara + pengguna tambah BGM:** kekalkan bunyi alam asal tetapi **diperlahankan ±−26 LUFS** (−12 dB dari −14) supaya BGM duduk di atas; hasil akhir pengguna −13.2 LUFS (lulus R14). | Audio | /compare-learnedit kenangan-airterjun (item 6) | 2026-11-14 |
| R72 | **Gaya caption WAJIB tanya pengguna dulu setiap job** (kedudukan atas/bawah, bilangan perkataan, warna/highlight, saiz) — Claude beri pilihan dari sample/peraturan (cth. R16/R62 bawah + highlight, P17 atas 1 perkataan putih) + cadangan & sebab **ikut jenis video** (gaya caption bergantung pada jenis video — cth. produk besar/kereta penuhi bawah frame → atas; talking head/UGC → bawah + highlight; video tanpa suara → tiada caption), **tunggu jawapan sebelum storyboard/render**. Jangan anggap lalai. | Caption/Proses | Arahan pengguna (selepas Sample 14) | 2026-11-15 |
| R73 | **Struktur promo servis emcee/vendor majlis = highlight majlis (bukti kerja, ±65%) → flash putih → testimoni klien (bukti sosial, ±35%)**: pengantin perempuan → pengantin lelaki → rakan/tetamu, soalan pembuka "So far emcee macam mana?", testimoni menyebut **nama emcee + CTA lisan** ("siapa nak guna servis …, tolong contact dia"). Hook = emcee sedang beraksi (mengacara dengan mikrofon) + BGM lagu. | Struktur | Sample 15 (P19) | 2026-11-16 |
| R74 | **Caption testimoni = sentence case, perkataan muncul satu demi satu dan BERTAMBAH jadi ayat (3–4 baris, kemudian reset)**, krim/putih tanpa kotak, ±72–78% dari atas, **saiz ≥44 px** (sample ±36 px — terlalu kecil, X5). Hanya pada segmen bercakap; highlight tanpa caption. Ditawarkan sebagai pilihan bila tanya gaya caption (R72). | Caption | Sample 15 (P20) | 2026-11-16 |
| R75 | **Header majlis + nama pengantin:** serif krim-kuning (typewriter) + **nama pengantin skrip tulisan tangan putih bertindih di bawahnya** (stroke reveal), rata kanan atas ±6–21%. Memperhalusi R38 untuk majlis kahwin. | Title | Sample 15 (P21) | 2026-11-16 |
| R76 | **Ending pudar ke krim/peach terang** (bukan hitam) untuk video majlis kahwin bertema pastel — alternatif kepada R12/R42 (fade hitam). **Pilihan** (tawar bersama fade hitam R12/R42; pengguna pilih ikut tema). | Ending | Sample 15 (P22) | 2026-11-16 |
| R77 | **Audio promo emcee:** highlight = suara asal dimatikan + **BGM lagu penuh** (pengguna tambah sendiri — disahkan); masuk testimoni → **BGM diperlahankan (ducking) di bawah suara testimoni**. Overlay awan/langit sebagai transition dreamy siang → malam. (Lagu tetap ikut R44 — berlesen.) | Audio/Transition | Sample 15 (disahkan pengguna: lagu ditambah masa edit) (P23) | 2026-11-16 |
| R78 | **Format tutorial green-screen (untuk klien):** presenter dipotong (buang latar) di **bawah tengah ±55% tinggi frame**, bercakap sepanjang video; di belakang **B-roll demo / kad grafik bertukar ±3–4 s yang sepadan dengan ayat** (R37); presenter atas kekal satu take (jump cut suara disorok oleh B-roll). Cadangkan untuk video edukasi/tutorial/tips. **Di G1 tanya klien:** (a) rakam presenter depan **green screen** → ffmpeg `chromakey` (paling bersih, cepat), atau (b) depan **dinding rata** → buang latar dengan AI (cth. `rembg`, pasang bila perlu — lebih lambat, tepi rambut kurang kemas); plus footage demo setiap langkah. Teks/caption ikut R79. | Format | Sample 17 — pengguna sahkan nak guna format ini untuk klien | 2026-11-16 |
| R79 | **Video tutorial/green-screen: gaya teks WAJIB tanya setiap job (tiada lalai)** — beri 2 pilihan dengan contoh: (a) **caption karaoke** biasa (putih + perkataan aktif kuning, R62) atau (b) **teks langkah bernombor** sentence case ±22% dari atas, asterisk untuk tip sampingan (gaya Sample 17). **Claude nyatakan cadangan sendiri + sebab dahulu** (ikut kandungan video), kemudian pengguna pilih (R2/R72/R80). | Caption | Sample 17 — arahan pengguna "tanya ikut setiap job" | 2026-11-16 |
| R80 | **Pilihan grafik "tanya ikut job" — Claude cadang dulu:** untuk pilihan di bawah, Claude **wajib beri cadangan sendiri + sebab** (sesuai/tidak dengan video itu) dalam peringkat cadangan gaya/pelan edit, kemudian pengguna putuskan: (a) **label warna varian diwarnakan ikut warna sendiri** ("PINK" pink, "PUTIH" putih, "GREEN" hijau) + doodle sparkle, pop tepat masa disebut — S16; (b) **CTA "CHECKOUT SEKARANG!"** italic tebal + jalur tape kuning, animasi berperingkat — alternatif pill beg kuning (R13) — S16; (c) **kad title siri berjenama** (serif warna jenama atas latar lembut, 2–3 s) + **papan cadangan produk** gaya slaid — S17. | Proses / Grafik | Sample 16–17 (P24, P25, P28) — arahan pengguna "semua tanya ikut job, tapi bagi cadangan awak dulu" | 2026-11-16 |
| R81 | **Pilihan lain "tanya ikut job" — Claude cadang dulu (sama seperti R80):** Claude beri cadangan sendiri + sebab, pengguna putuskan. Lalai kekal peraturan asal jika pengguna tak pilih. (a) **Warna highlight caption berselang** merah → hijau → kuning (S10–13) vs satu warna (R16/R62); (b) **emoji kecil di atas caption** ikut maksud perkataan (😯 📦 🛒 🏫), jarang-jarang (S11–13); (c) **bukti harga sebagai screenshot/poster/tag harga pop** di sebelah produk masa harga disebut, ikut R1 (S10–12); (d) **highlight = kotak warna di belakang perkataan aktif** vs tukar warna teks (edit Rejuran; lalai R16); (e) **kekalkan isian natural** ("Aa,") vs buang semua (edit Rejuran; lalai R11); (f) **caption 1 perkataan putih di ATAS ±22%** bila separuh bawah frame dipenuhi produk besar (kereta, perabot) — S14, juga ditawarkan dalam soalan R72; (g) **label senarai kegunaan teks kuning + ✅ satu demi satu di tempat caption** (ganti, bukan bertimbun), SFX ikut R65/R66 — S14. | Proses / Caption / Grafik | P9, P10, P11, P15, P16, P17, P18 — arahan pengguna "guna cara sama untuk semua" | 2026-11-16 |
| R82 | **Pilihan grafik/format dari Sample 18–22 — "tanya ikut job", Claude cadang dulu (sama seperti R80/R81):** Claude beri cadangan sendiri + sebab (sesuai/tidak dengan video itu), pengguna putuskan; lalai kekal peraturan asal jika pengguna tak pilih. (a) **Kad soalan temubual atas latar video yang di-blur** (teks putih tebal sentence case, menaip ±0.5 s, kekal ±0.6–1 s) sebagai pemisah bab dalam video testimoni/temubual (Sample 18, 20); (b) **Kad akhir vendor/servis** (±4–5 s): latar warna jenama pastel atas foto acara pudar + logo + ayat CTA ("DM us…") + **search bar URL menaip** (R18) + lencana (cth. HRD Corp Claimable) (Sample 18, 20); (c) **UGC tanpa suara gaya "aesthetic diary"**: teks cerita serif sentence case (≥44 px — bukan 28 px sample, X5), label produk skrip + anak panah, senarai manfaat bertitik, **penanda "Day 1" → "Day 14"** dengan satu light leak lompat masa (Sample 19); (d) **Callout spec berpenunjuk** (kotak putih kecil + garis nipis ke bahagian produk, cth. "WARRANTY MOTOR 10 tahun") muncul masa disebut (R1b/R63) (Sample 21); (e) **CTA cop condong 2 baris** (jalur putih, teks navy tebal, ±−8°) + gema teks gergasi lut sinar di belakang, di zon selamat (R13). Juga: caption highlight **kotak gradient biru→teal** (varian P15/R81) (Sample 21); (f) **Highlight acara 9:16: logo program condong (kotak warna jenama) tetap di atas** — letak ±9–14% dari atas (sample ±4–8% terlalu tinggi, zon UI). Transition pelbagai jenis (flash warna, panel condong, koyak kertas) di pertukaran segmen (Sample 22). | Pilihan grafik | /sample-baru S18–S22 + arahan pengguna | 2026-11-16 |
| R83 | **Pilihan grafik/format dari Sample 23–26 — "tanya ikut job", Claude cadang dulu (sama seperti R80–R82):** Claude beri cadangan sendiri + sebab (sesuai/tidak dengan video itu), pengguna putuskan; lalai kekal peraturan asal jika pengguna tak pilih. (a) **Hook kinetic typography** — 3–4 frasa besar ditaip/pop satu-satu di atas + 1 flash putih + 1 punch-in, ≤4.5 s (S23); (b) **presenter cut-out (tepi koyak kertas putih) atas latar grid/warna jenama** untuk segmen senarai/pengumuman (buang latar cara R78b) (S23); (c) **PNG item/hadiah pop BERTIMBUN** atas kepala presenter tepat masa disebut (R63) (S23); (d) **caption hierarki "kata kunci gergasi"** — 1 kata kunci/ayat ALL CAPS gergasi putih + perkataan sekeliling kecil sentence case, baris biasa ≥44 px (X5), paras dada ±55–60%; ditawarkan dalam soalan R72 (S24); (e) **B-roll stok di ⅓ atas dengan tepi bawah feather** — muka pakar kekal di skrin (S24); (f) **katalog effect S25** sebagai kod **E1–E17** (orbit, couch wall, ui world, frame break, digital zoom, phone mockup, checklist, headline wall, zoom-through cut, chart grow, pull-back reveal, green screen, paper cut, doodle boil, vertigo, cover story, glass type) — cadang 1–3 sahaja setiap video ikut fungsi (X10), senarai dalam pelan edit bersama T/S (R60); (g) **title editorial 2 lapis** — tulisan tangan putih kecil (stroke reveal) + ALL CAPS condensed kuning gergasi, blur-in/out ±1–2 s, 4–8 kata kunci (S26); (h) **teks di belakang subjek** (cut-out setiap frame; muka di depan teks, R1) (S25, S26); (i) **CTA "komen kata kunci"** + UI ruangan komen pop — untuk kreator/servis (alternatif R13) (S25, S26). | Pilihan grafik | /sample-baru S23–S26 + arahan pengguna | 2026-11-16 |
| R84 | **Analisis bahan dahulu, baru cadang editing:** selepas pengguna beri raw (+ gambar/logo/brief), Claude **WAJIB analisis semua bahan** (SOP Fasa 2b). **Video bercakap → transkrip verbatim dulu, jalan serentak dengan analisis visual**, dan transkrip yang sama diguna semula dalam Fasa 3 (sekali sahaja); video tanpa suara → visual sahaja. Analisis: jenis/isi, isi percakapan (topik, struktur, harga/produk, istilah, calon hook), bilangan take & sudut, B-roll, ruang kosong untuk teks, latar boleh cut-out, produk kelihatan, gerakan, kualiti teknikal, bahan tambahan, apa yang kurang) dan **cadang hanya gaya yang bahan itu mampu sokong** — setiap cadangan sebut **bukti dari bahan** (fail + saat); senaraikan juga apa yang **tak sesuai** dan **bahan tambahan** yang boleh menaikkan hasil. **Lagu/BGM:** pengguna akan bagi lagu **bersama raw** jika mahu Claude edit sekali dengan lagu (fail audio atau video hitam ber-BGM → ekstrak audio); Claude analisis tempo/beat, struktur, mood, panjang & kualiti, dan cadang cara guna **ikut situasi** (latar + ducking vs potong ikut beat vs campur) — tiada lalai tetap; **tiada lagu diberi → video bersih tanpa BGM (R55/R66)**. Pengguna pilih arah (G2b). | Proses | Arahan pengguna | 2026-11-16 |
| R85 | **Pilihan dari Sample 27–30 — "tanya ikut job", Claude cadang dulu (sama seperti R80–R83):** Claude beri cadangan sendiri + sebab, pengguna putuskan; lalai kekal peraturan asal jika pengguna tak pilih. (a) **Effect "character intro"** — freeze frame ±2–3 s → subjek cut-out (rembg) + outline putih tebal atas latar asal dikelabukan + halftone → kad nama ALL CAPS + jawatan kecil bawah kiri (R1/X6/R15) → hard cut sambung; untuk kenalkan presenter/klien/pekerja (S27); (b) **caption italic 2 tahap** — frasa putih kecil + frasa penting lebih besar kuning-lime (merah untuk negatif) dengan glow; pilihan dalam soalan R72 (S28); (c) **lencana nombor bulat warna jenama** di sebelah tajuk setiap langkah (varian R79b) + pill URL/logo sumber bertindan (R18/R63) (S28); (d) **kad nombor kaca atas latar video di-blur** ±1 s sebagai pemisah item listicle + label nama item dalam kotak gelap, teks warna jenama bercahaya (keluarga R82a) (S29); (e) **match cut** — gerakan sama, babak berbeza (perlu footage yang sepadan) (S29); (f) **zoom intro** — zoom laju 1.0→1.3× dalam ±0.3 s pada frame pertama, ease-out + sedikit motion blur, sebagai hook "scroll stopper" bersama R45 (S30). **J cut = katalog tetap SOP D1 (T19)**, dipilih ikut R60. | Pilihan grafik / transition | /sample-baru S27–S30 + arahan pengguna | 2026-11-16 |
| R86 | **Video kereta / produk "showcase": gred warna "punchy"** — naikkan kontras & saturasi secara sederhana (sasaran kasar: saturasi purata ≈2× footage mendung asal, hitam lebih pekat, putih badan kereta "pop"), **tanpa** gelapkan keseluruhan (bukan gaya C1 cinematic gelap yang klien tolak). Semak warna merah/lampu kekal semula jadi; jangan terlebih sampai kulit/langit pelik. | Warna | /compare-learnedit GTI MK8 (item 1) | 2026-11-18 |
| R87 | **Video kereta / showcase: transition zoom/motion-blur pendek (±0.2–0.3 s)** di pertukaran babak utama (hook → luar, luar → interior, sebelum babak akhir) + label teks **masuk dengan blur-in** (bukan slide sahaja). Tidak setiap cut — 3–5 kali/video; selebihnya hard cut ikut beat. | Transition | /compare-learnedit GTI MK8 (item 2) | 2026-11-18 |
| R88 | **Flare/light leak hangat: maksimum 1 kali/video**, hanya pada pertukaran babak (cth. luar → belakang). Lebih daripada itu → X10. | Transition | /compare-learnedit GTI MK8 (item 3) | 2026-11-18 |
| R89 | **Durasi & rentak ikut brief klien; jika tiada → TANYA** (jangan andaikan). Rujukan: versi akhir pengguna GTI 34 s, shot ±1.5–2.5 s (lebih laju) vs permintaan klien 35–45 s, shot 2–3 s. Prinsip umum: **jika Claude tak pasti sesuatu pilihan gaya, tanya dulu sebelum render.** | Proses | /compare-learnedit GTI MK8 (item 4) + arahan pengguna | 2026-11-18 |
| R90 | **Teks lirik kinetik gaya S33 — pilihan untuk job kereta/showcase tanpa suara yang ada lagu berlirik ("tanya ikut job", Claude cadang dulu seperti R80–R85):** 1 perkataan pada satu masa ikut vokal, **tengah ±50%** (tidak tutup lencana/subjek utama — R1); bahagian build guna **font lebar outline krom 3D** (±0.5 s/perkataan), chorus guna **kata kunci berulang condensed putih + bayang yang scale-up ±1 s** (cth. "OH!"). Ditawarkan bersama/alternatif kepada title ditaip (P50). **Syarat:** pengguna beri lagu berlirik bersama raw (R84) — Claude transkrip & tanda masa lirik; tiada lagu berlirik → jangan tawarkan. Flash/flare kekal maks 1× (R88). | Pilihan grafik | /sample-baru S33 + arahan pengguna | 2026-11-18 |
| R91 | **Hook "borrowed viral + jambatan visual" (S36–S38) — WAJIB TANYA pengguna dulu setiap job** sama ada nak guna hook jenis ini; jangan guna secara lalai. Formula: klip lucu/pelik/viral 3.5–5.5 s (bunyi asal) → **jambatan yang ada kaitan VISUAL** → produk, **lagu masuk tepat pada jambatan**. Hanya 3 jenis jambatan diterima: (1) **objek kesinambungan** — objek/tangan sama dibawa dari klip hook ke premis/produk klien, potongan disorok pada frame gelap/pintu/whip (S36); (2) **soalan → jawapan** — teks native "what is bro … 💀" atas bar hitam, jawapan = produk/hasil klien (S37); (3) **match cut on action** — arah/jenis gerakan bersambung (jatuh → bahan makanan jatuh) (S38). Pengecualian terhad kepada R56(b): kaitan visual melalui jambatan dikira "berkait". **Hak cipta:** klip hook mesti berlesen/stok/lakonan semula/rakaman sendiri — jangan guna footage viral orang. | Hook | Sample 34–38 + keputusan pengguna (P55 → b) | 2026-11-18 |
| R92 | **Subtitle "gaya waterpark Mekyun" — bila pengguna sebut *"subtitle gaya waterpark Mekyun"*, terus guna `tools/subtitle_waterpark.py` (spec: `sample-39/`)**: TikTok Sans **Bold ±38 px** (pengecualian X1 yang disahkan pengguna untuk gaya ini sahaja), putih + outline nipis + **bayang lembut**, sentence case, **ayat penuh 1–2 baris dengan pecahan baris seimbang**, emoji di hujung ayat (tak jatuh ke baris sendiri), tengah **±75% dari atas**; label produk italic tebal di atas (±13–16%) bila ada on-screen text dari brief. Tak perlu ukur semula atau tanya gaya caption (R72 dianggap sudah dijawab); tanya hanya jika video bukan 9:16. | Caption | Job Glade × Mekyun (vlog Escape Park sebagai rujukan) + arahan pengguna | 2026-11-27 |
| R93 | ~~(digantikan R97 2026-12-12)~~ **Render FULL terus — tiada PREVIEW 540p secara lalai (menggantikan langkah preview dalam R22/R29):** selepas pengguna OK storyboard/pelan (atau terus bila diminta "render full"), render penuh 1080×1920 **tanpa watermark** sebagai `<job>-FINAL.mp4`. Preview 540p + watermark "PREVIEW" & storyboard klien versi B hanya jika pengguna minta. Pintu kelulusan storyboard (G4) kekal. | Proses | Job MySiren (Mekyun) — arahan pengguna "full render terus" | 2026-11-27 |
| R94 | **Setiap ayat subtitle mula dengan HURUF BESAR** (semua gaya caption yang sentence case; ALL CAPS tidak terjejas). | Caption | Job Mekyun Bank Rakyat — arahan pengguna "semua video" | 2026-12-12 |
| R95 | **Potong ikut tenaga audio, bukan masa Whisper sahaja:** setiap titik potong ucapan disnap dengan `tools/word_snap.py` (jeda sebenar, ±60 ms sebelum / ±80 ms selepas bunyi); TERPOTONG/BOCOR/ULANG mesti 0 sebelum render. | Audio/Potongan | Job Mekyun Bank Rakyat ("ringgit" terpotong, "haa"/"tau", perkataan berganda) | 2026-12-12 |
| R96 | **Semakan frame sesat automatik dua kali:** `tools/frame_guard.py cuts` (sumber, sebelum render) + `frame_guard.py render` (hasil); lihat contact sheet, lapor angka kepada pengguna. Render panjang tunjuk peratus (`tools/ffrun.py`) & render semula hanya segmen berubah. | Proses/QC | Job Mekyun Bank Rakyat (kamera hayun, tangan tutup kamera, render lambat) | 2026-12-12 |
| R97 | **Aliran: storyboard → pengguna OK → PREVIEW PENUH 480p (480×854, seluruh video, tanpa watermark) bila pengguna minta → pengguna semak → OK → baru FINAL 1080×1920.** Menggantikan R93 (render FULL terus). Preview guna pipeline sama (pas akhir scale 480p + encoder laju); segmen 1080 dicache supaya FINAL laju. | Proses | Arahan pengguna (job Mekyun Bank Rakyat) | 2026-12-12 |
| R98 | **Pakej sound design PILIHAN (bukan lalai — R66 kekal):** tawar di G3a, pengguna pilih mana-mana: **W** whoosh lembut hanya pada tukar topik/babak besar (bukan setiap cut, R48); **P** pop kecil tepat frame gambar/ikon/poster muncul (±1 frame); **J** jeda ±0.5 s sebelum ayat penting/punchline = duck BGM −12 dB (bukan senyap total), tiada BGM → kekalkan jeda asal. SFX halus ±18–24 dB bawah suara. Tanda 🔊W/🔊P/🔇J dalam storyboard. | SFX/Audio | Tips adlinordi (Threads) dikongsi pengguna — arahan "masukkan pilihan dalam skill" | 2026-12-12 |
| R99 | **Gaya caption TIDAK ditetapkan — Claude cadang setiap job bila pengguna tak spesifik (mengukuhkan R72):** beri 2–3 pilihan gaya caption **dalam bentuk IMEJ mock-up** (caption dilukis atas frame sebenar dari video itu, satu panel setiap pilihan, label A/B/C) + cadangan Claude & sebab ikut jenis video. Kolam pilihan: R16/R62 (bawah, tukar warna teks), warna highlight berselang merah→hijau→kuning (ex-P9), emoji kecil atas caption jarang-jarang (ex-P10), kotak warna belakang perkataan aktif (ex-P15), 1 perkataan putih di atas ±22% bila produk besar penuhi bawah frame (ex-P17), R92 waterpark, atau gaya baharu. Jika pengguna dah sebut gaya → terus guna. | Caption/Proses | Keputusan pengguna (senarai cadangan tertunggak) | 2026-12-13 |
| R100 | **Bukti harga sebagai screenshot/poster pop** (kad halaman produk, poster promo, tag harga) di sebelah produk semasa harga disebut — ikut R1 (tak tutup muka/produk). Jika pengguna pilih P dalam R98 → pop tepat frame muncul. (ex-P11, Sample 10–12) | Grafik | Keputusan pengguna (senarai cadangan tertunggak) | 2026-12-13 |
| R101 | **Label senarai kegunaan = teks kuning + ✅, muncul satu demi satu di tempat caption** (ganti, bukan bertimbun) dengan **pop** setiap label (bukan ding) — `pop-ringan.wav` (S14) atau `Pop` pengguna, onset tepat frame label muncul, aras halus ikut R98. (ex-P18, Sample 14) | Grafik/SFX | Keputusan pengguna (senarai cadangan tertunggak) | 2026-12-13 |
| R102 | **Micro-montage 3–4 klip ±0.4–0.5 s tanpa teks** sebagai "nafas" antara frasa chorus (showcase ikut muzik) — **separa diterima: bukan lalai.** Claude nilai sama ada video itu sesuai, cadang **di mana** (saat + klip mana) dan **kenapa** lebih baik dengan/tanpa montage, tunjuk dalam storyboard; pengguna putuskan. Maks 1–2 kali/video. (ex-P54, Sample 33) | Rentak | Keputusan pengguna (senarai cadangan tertunggak) | 2026-12-13 |

## ❌ Ditolak (JANGAN belajar / jangan guna)

| ID | Perkara | Sebab | Sumber | Tarikh |
|---|---|---|---|---|
| X1 | Caption terlalu kecil (sukar dibaca di telefon) | Kebolehbacaan | /compare-learnedit periuk (item 5) | 2026-11-07 |
| X2 | CTA / teks besar yang **menutup produk** (cth. teks skrip "Tengok dekat beg kuning" atas periuk) | Bercanggah R1 | /compare-learnedit periuk (item 12) | 2026-11-07 |
| X4 | Kelantangan **−7.3 LUFS** (terlalu kuat; platform akan normalisasi & bunyi pecah) | Bercanggah R14 | /compare-learnedit raya | 2026-11-10 |
| X5 | Teks dialog/caption **±30 px** pada lebar 1080 (terlalu kecil di telefon) — konsep R40 diterima, saiz ini tidak | Kebolehbacaan (X1) | /compare-learnedit raya | 2026-11-10 |
| X7 | Caption **±30 px 2 baris** (edit Rejuran) dan kelantangan **−8.9 LUFS / puncak +0.6 dBFS** — mengulangi X5 & X4 | Kebolehbacaan / clipping | /compare-learnedit Rejuran (item 12, 14) | 2026-11-12 |
| X8 | Typo dalam title (cth. "lebih hygine!") — semak ejaan setiap teks grafik | Kualiti | /compare-learnedit Rejuran (item 15) | 2026-11-12 |
| X6 | Branding/teks tetap di **±89% dari atas** (jalur UI bawah TikTok/Reels — tertutup deskripsi & butang) | Zon selamat | /compare-learnedit raya | 2026-11-10 |
| X9 | Kelantangan **−6.3 LUFS / puncak +1.8 dBFS** (edit herba-headspa) — clipping, mengulangi X4/X7 | Bercanggah R14 | /compare-learnedit herba-headspa (item 5) | 2026-11-13 |
| X10 | **Light leak terlalu kerap** (±9 dalam 58 s, termasuk babak pemandangan biasa) dan **tint pink-cyan** yang menukar warna air terjun — hadkan ikut R70 | Rentak visual / warna | /compare-learnedit kenangan-airterjun (item 5) | 2026-11-14 |
| X11 | **Eksport HEVC 60 fps** sebagai standard — sesetengah phone/PC lama & WhatsApp Web tak boleh main; standard Claude kekal H.264 30 fps | Keserasian | /compare-learnedit kenangan-airterjun (item 7) | 2026-11-14 |
| X12 | **Logo/kad akhir TikTok** (logo TikTok + search bar @username di hujung video) dan **watermark TikTok + nama @username** di tepi frame — ini tambahan platform semasa muat turun, **bukan gaya editing**. Jangan analisis sebagai gaya, jangan masukkan dalam Pattern Bersama/Ending, jangan tiru dalam edit. Preview sample: potong kad akhir TikTok. | Bukan gaya (platform) | Arahan pengguna (Sample 23–30) | 2026-11-16 |
| X13 | Kelantangan **−8.1 LUFS / puncak +0.7 dBFS** (touch-up GTI MK8) — clipping, mengulangi X4/X7/X9; BGM ada/tiada = keputusan per job (R84), bukan gaya | Bercanggah R14 | /compare-learnedit GTI MK8 (item 5, 6) | 2026-11-18 |
| X14 | **Jambatan hook tanpa kaitan visual:** (a) naratif mustahil "terbang & mendarat di lokasi klien" (S34 trampolin → bulan → kedai); (b) hard cut pada klimaks klip lucu terus ke produk tanpa sambungan visual (S35 boling → taco) | Pengguna pilih (b) untuk P55 — hanya jambatan berkaitan visual diterima (R91) | 2026-11-18 |
| X15 | **Kekalkan isian natural ("Aa," sebelum ayat)** — DITOLAK (ex-P16); R11 kekal: buang isian. **Tetapi** potong dengan tepat: `word_snap.py drop`/`cuts`, dengar semula setiap potongan isian — perkataan **selepas** "Aa" tak boleh terpotong (0 TERPOTONG-AWAL, R95). | Pengguna tolak; potongan mesti tepat | 2026-12-13 |

## 📝 Nota (bukan peraturan)

- **SFX pengguna ★ (S14–S16: `pop-ringan`, `whoosh-bass`, `ding-2nada`) berasal dari pustaka SFX CapCut** — disimpan dalam `tools/sfx/` (SOP Lampiran D2). Pengguna minta: **jika Claude tak pasti tentang SFX ini (pemilihan, kesesuaian, atau penggunaan untuk klien/platform), tanya pengguna dulu**. (Arahan pengguna 2026-12-01, job NIVEA × Mekyun)
- **Kreativiti Claude digalakkan:** gaya dalam Sample 1–6 ialah rujukan, bukan templat tegar. Selagi Peraturan Diterima (terutama R1, R13, R16, R21) dipatuhi, Claude boleh cadang idea grafik/transition/effect baharu yang sesuai dengan video — tunjuk dalam storyboard untuk keputusan pengguna (R2/R3).

- **Jumlah grafik fleksibel** — pengguna suka dua-dua (±5 grafik/45 s atau ±9 grafik/52 s). Claude tentukan ikut kandungan dan tunjuk dalam storyboard. (/compare-learnedit periuk item 8)
- **Presenter dikenali:** "Yana" (video periuk stainless steel pink, bilik dinding pink); **"Emcee Medina"** (pengacara wanita, Sample 15 — majlis resepsi Hakimi & Balqis); **"Emcee Hafiz"** (pengacara lelaki baju Melayu biru kotak, majlis raya — klien servis pengacara; rakan pengacara wanita tudung teal, nama belum disahkan).

- **Watermark TikTok/app dalam sample** (logo TikTok + @username, cth. Sample 14) **bukan sebahagian gaya** — jangan tiru/masukkan dalam edit. (Arahan pengguna 2026-11-15) Begitu juga **kad akhir/logo Instagram @username** (Sample 17).
- **Bingkai "portfolio" editor by.miyun** (video dalam kad bucu bulat atas latar kabur/grid + "by.miyun" di bawah, Sample 23–24 — **disahkan bukan pengguna**, editor lain) dan **kad akhir TikTok** (logo + search bar @username, S23–S26) **bukan gaya** — lapisan pameran/platform. Jangan tiru.
- **Kreator BettyRahmad** (watermark "bettyrahmad") muncul dalam **Sample 5, 6 & 16** — kemungkinan kreator tetap pengguna; gaya beliau: caption karaoke putih + kuning, label bubbly, CTA beg kuning.

## 🕒 Menunggu keputusan pengguna

| # | Cadangan | Sumber |
|---|---|---|
| P50 | **Hook "title model ditaip" gaya S31** — nama model ALL CAPS condensed putih + bayang, 3 baris bertingkat, ditaip huruf demi huruf ±2.5 s atas klip terbaik yang di-grade **B&W + glitch panel jalur menegak** + flash, kemudian **transition morph/displacement** ke warna (≤3 s, effect hanya di hook — X10). Untuk showcase produk besar (kereta, hartanah). | Sample 31 — **pengguna (2026-12-13): hook bergantung pada video, ditentukan per job; Claude boleh cadang sebagai salah satu calon hook (R56) bila sesuai** |
| P51 | **Pakej "detail dealer" gaya S32** — (a) **lower third presenter** (logo jenama produk + bar warna dealer + kotak kuning: nama / model / logo dealer) pada kemunculan pertama presenter, keluar dengan smear; (b) **subtitle frasa ALL CAPS putih bayang tanpa highlight ±75–80%** sebagai pilihan dalam soalan R72; (c) **doodle highlighter kuning** coret pada lencana/detail masa disebut; (d) **split screen atas-bawah** untuk dua benda berkait (skrin + kawalan). Kad akhir dealer = R82b sedia ada. | Sample 32 |
| P52 | **Split screen 3 panel menegak** (3 close-up bertindan, panel tengah wipe putih) sekali menjelang akhir showcase. | Sample 31 |


---

## Log perbandingan & maklum balas

| Tarikh | Jenis | Video | Ringkasan | Hasil |
|---|---|---|---|---|
| 2026-11-07 | Maklum balas job | Ujian periuk stainless steel (v1 → v2) | Badge & tulisan tutup muka/produk → semua tulisan dipindah ke zon kosong | R1 diterima |
| 2026-11-07 | /compare-learnedit | Periuk stainless steel — edit pengguna (45.7 s) vs Claude v2 (52.1 s) | 14 item dibanding; perbandingan dalam `comparisons/2026-11-07-periuk/` | R1a, R1b, R5–R16 diterima; X1, X2 ditolak; item 8 = nota |
| 2026-11-07 | /sample-baru | Sample 6 — IDECO Smart Diffuser (BettyRahmad) | Caption kotak lime bercanggah R16; −9.9 LUFS bercanggah R14 (tidak dipelajari). 5 cadangan P1–P5 | R17–R21 diterima (P5: transition mesti sesuai dengan video) |
| 2026-11-09 | Idea pengguna | Penambahbaikan proses | Semak audio dulu, senarai sangkut tanpa potong, pelan jadual, papan layout, subtitle 1–3 perkataan, whoosh lembut | R23–R28, X3 diterima |
| 2026-11-09 | Arahan pengguna | Kemas kini peraturan | X3 (larangan bunyi magic/dramatik) DIBUANG; R28 dikemas kini; R29 aliran kelulusan storyboard+papan layout → preview → klien → final | X3 dibuang, R29 diterima |
| 2026-11-10 | /sample-baru | Sample 7, 8, 9 — highlight Karnival Insolvensi MITC Melaka (landscape) | Kategori baharu; −7 hingga −9 LUFS bercanggah R14 (tidak dipelajari); P6–P8 | R30–R32 diterima (tanya landscape/9:16 dulu) |
| 2026-11-10 | /sample-baru | Sample 10–13 (food review, unboxing, skit+vlog, premis) | Kelantangan −7 hingga −21 LUFS bercanggah R14; S11 tanpa hitam & S13 pudar putih bercanggah R12 (tidak dipelajari). P12–P14 → R33–R35 diterima; P9–P11 masih menunggu | Sebahagian |
| 2026-11-12 | /compare-learnedit | Rejuran (Yana) — edit pengguna (50.7 s: hook punchline + colour bars/beep, suara 1.14×, ±7 SFX, title skrip+bulat pink, tiada BGM) vs Claude PREVIEW v1 (61.3 s) | Perbandingan dalam `comparisons/2026-11-12-rejuran/`; pengguna tak suka hook flash-forward | R45–R55 diterima (R5 lalai & R28 diganti, R8/R10 diperhalusi); X7, X8 ditolak; P15, P16 menunggu |
| 2026-11-13 | Maklum balas job | herba-headspa — UGC vlog kedai herba (raw 34.9 s → FINAL 24.2 s, 6 preview) | Tiada hook (pilihan pengguna); caption magenta (kontras terbaik atas hud kelabu & rak hijau); transkrip dibanding dengan caption CapCut (Whisper tukar "I"→"saya", "kita"→"dia"). Maklum balas: suara ASAL (tiada denoise, tiada 1.12×); buang title "heaven"; "Serbuk" huruf besar; callout mesti muncul tepat ikut subtitle; caption 58→48 px & geser kiri elak butang TikTok; akhirnya SEMUA SFX dibuang (pengguna tambah sendiri) | Calon peraturan diputuskan dalam /compare-learnedit herba-headspa → R61–R66 |
| 2026-11-13 | /compare-learnedit | herba-headspa — edit pengguna (FINAL Claude + filter + BGM + 2 SFX, −6.3 LUFS) vs Claude FINAL v6 | Frame selari tepat; pengguna kekalkan visual/caption Claude; klien minta kurangkan filter → versi 50% diluluskan klien. Perbandingan dalam `comparisons/2026-11-13-herba-headspa/` | R61–R66 diterima (R47 jadi pilihan, R16 saiz diganti, R48 diperhalusi); X9 ditolak; R55 (tiada BGM) KEKAL |
| 2026-11-10 | /compare-learnedit | Majlis raya — edit pengguna (59.9 s, take panjang + header tetap + teks dialog + muzik) vs Claude FINAL v4 (slideshow 36 s) | Perbandingan dalam `comparisons/2026-11-10-raya/`; pengguna serahkan keputusan kepada Claude | R36–R44 diterima; X4–X6 ditolak |
| 2026-11-14 | /compare-learnedit | kenangan-airterjun (Sukali Waterfall, Myanmar) — edit pengguna (58.8 s: + 5 foto klien, ±9 light leak, BGM, −13.2 LUFS) vs Claude FINAL v2 (48.6 s: 10 babak crossfade, intro poskad, bunyi air −26 LUFS) | Jenis job baharu: video kenangan pemandangan tanpa suara. Perbandingan dalam `comparisons/2026-11-14-kenangan-airterjun/` (muka klien di-blur, tiada video) | R67–R71 diterima; X10, X11 ditolak |
| 2026-11-16 | /sample-baru | Sample 15 — promo servis Emcee Medina (majlis resepsi Hakimi & Balqis, 72.5 s, HDR) | Mengesahkan R38–R42 (header tetap, branding emcee, flash/light leak). Branding ±93% (X6), caption ±36 px (X5), −8.2 LUFS/+0.9 dBFS (X4) **tidak dipelajari**. P19–P23 → **R73–R77 diterima** (2026-11-16) | R73–R77 diterima |
| 2026-11-16 | /sample-baru | Sample 16 — UGC jam tangan budak dalam kereta (BettyRahmad, 55.8 s; Drive "Sample 6") | Mengesahkan R16/R62 (caption putih + kuning ±48 px), R45, R53, R55, R12. −19.5 LUFS/+0.5 dBFS (R14) & ±7 SFX (R65) **tidak dipelajari**. **P24, P25 → R80** (pilihan tanya ikut job, Claude cadang dulu) | R80 diterima |
| 2026-11-16 | /sample-baru | Sample 17 — tutorial green-screen serum kulit kepala (@abbeyyung, English, 122.8 s; Drive "Sample 16") | Format baharu: presenter cut-out atas B-roll demo + teks langkah bernombor + kad title siri. Kad akhir Instagram = platform (nota watermark). **P26 → R78 diterima** (format green-screen untuk klien); **P27 → R79** (gaya teks tanya setiap job); **P28 → R80** | Sebahagian |
| 2026-11-16 | Semakan folder | Folder Drive sample (19 fail) dipadankan ikut ID fail — Drive "Sample 7" & "Sample 17" ialah edit pengguna yang sudah dibanding (/compare-learnedit periuk & kenangan-airterjun); jadual padanan dalam README.md | — |
| 2026-11-16 | Arahan pengguna | Semua cadangan menunggu | "Semua tanya ikut job, tapi bagi cadangan awak dulu" — P24, P25, P28 → R80; P9–P11, P15–P18 → R81; P27 → R79 | R79–R81 diterima |
| 2026-11-16 | /sample-baru | Sample 18–22 — folder Drive 6 video ("Document from ~n"): S18/S20 testimoni team-building engagelife × Mars, S19 UGC skincare tanpa suara (Eucerin), S21 iklan showroom Coway, S22 highlight sekolah 9:16 SKeSAS; video ke-5 = **duplikat Sample 10** (tidak disimpan) | Mengesahkan **R46 (colour bars + beep — kini 4 rujukan)**, R45, R16/R72 (warna highlight ikut jenama), R18/R19, R48/R65, R30–R42. **Tidak dipelajari:** −7.8 LUFS (S21, X4), +1.1/+1.2 dBTP (S18/S19, R14), teks ≈28 px (S19, X5), 4K 60 fps HEVC (S21, X11), logo ±4–8% dari atas (S22). Cadangan baharu P29–P34 | → R82 |
| 2026-11-16 | Arahan pengguna | P29–P34 (Sample 18–22) | "Tanya ikut job, Claude cadang dulu" — semua jadi pilihan R82 | R82 diterima |
| 2026-11-17 | /sample-baru | Sample 31–32 — folder job klien kereta (Mercedes-AMG CLA 45 S): S31 showcase senyap @dtc_carhub (gaya klien mahu), S32 review presenter Sentimas (tahap detail klien mahu) | Mengesahkan R37/R63 (B-roll ikut perkataan), R82b (kad akhir dealer — kini 3 rujukan), R45. **Tidak dipelajari:** puncak +1.3 dBFS (S31) / +0.9 dBFS (S32) (R14), watermark & kad akhir TikTok (X12). Cadangan baharu P50–P52 | Menunggu |
| 2026-11-18 | /compare-learnedit | Touch-up akhir pengguna, job GTI MK8 (34.3 s) vs Claude v9 (43.9 s) | Struktur, lencana C-1, label English, kaunter ekzos, pull-back & blur plat Claude **dikekalkan pengguna**. Diterima: gred punchy (R86), transition zoom/motion-blur + label blur-in (R87), flare maks 1×/video (R88), durasi ikut brief/tanya (R89). Ditolak: −8.1 LUFS/+0.7 dBFS (X13). Keputusan diserahkan kepada Claude oleh pengguna ("yang better belajar, tak okay jangan, tak tahu tanya") | R86–R89, X13 diterima |
| 2026-11-18 | /sample-baru | Sample 33 — car music edit landscape R34 GT-R (lagu berlirik, tanpa suara) | Mengesahkan R86 (gred punchy/kontras), R87 (whip blur di pertukaran babak), showcase tanpa suara = teks besar + beat (S31). **Tidak dipelajari:** −6.1 LUFS/+1.1 dBFS (R14/X4), flash oren 2× (R88), watermark TikTok (X12). Cadangan baharu P53–P54 | **P53 → R90 diterima** (tawar sebagai pilihan); P54 menunggu |
| 2026-11-18 | /sample-baru | Sample 34–38 — 5 promo bisnes (motosikal elektrik VN, taco ×2, matcha, pelukis), fokus hook | Semua guna **borrowed viral hook + jambatan** (5 jenis jambatan); audio asal → lagu tepat pada jambatan (4/5); tiada caption/SFX; kad akhir jenama (S35/S38). **Tidak dipelajari:** watermark & kad akhir TikTok (X12). Hook bercanggah separa R56(b) → **P55** (tidak terus dipelajari) | **P55 → R91 diterima (pilihan b: jambatan visual sahaja, tanya dulu setiap job); jenis S34/S35 → X14** |
| 2026-11-27 | Maklum balas job | Glade × Mekyun — vlog lifestyle multi-klip (18 klip 4K + VO + PDF skrip klien), beberapa pusingan versi CapCut pengguna | Klien: vlog style, subtitle ikut vlog Mekyun, tiada effect/transition. Subtitle diukur dari vlog waterpark Mekyun → tool `subtitle_waterpark.py` + Sample 39. Isu: VO ±4 dB lebih perlahan (dibaiki +8 dB selepas compressor), take perlahan −37 LUFS (+14 dB), ekor "Mekyun ni" dalam VO dipotong, emoji yatim → pecahan baris seimbang | **R92 diterima** |

| 2026-11-27 | Maklum balas job | MySiren × Mekyun — PSA MCMC (2 take talking head + klip alarm + rakaman skrin Government Alerts, PDF skrip klien). Arah A: punch-in berselang 1.0/1.15×, alarm dipanjangkan ke 3 s (sambung ikut denyutan siren), rakaman skrin atas latar kelabu iOS; render full terus; kemudian subtitle gaya waterpark (R92) tanpa emoji + "esok (29/11/2026)" sebaris (NBSP) | "ke" dalam "tidur ke kerja" bukan tersasul (speech_map tersilap); drift A/V kecil bila segmen tak dibundar ikut frame → dibaiki (audio apad/atrim = n/30) | **R93 diterima** |
| 2026-12-12 | Maklum balas pengguna | 3 tips sound design (adlinordi): whoosh tukar topik, pop bila gambar keluar, jeda 0.5 s sebelum ayat penting | Disemak: selari amalan editor; diubah suai — whoosh hanya topik besar, pop mesti sync frame, jeda = duck BGM bukan senyap total | **R98 diterima sebagai pilihan** |
| 2026-12-13 | Keputusan pengguna | Senarai 11 cadangan tertunggak (P9–P54) | Caption tak ditetapkan → Claude cadang dengan imej mock-up; P11 terima; P18 terima guna pop; P16 tolak (trim tepat); hook (P50) ikut video; P54 separa | R99–R102 diterima, X15 ditolak; P50–P52 kekal menunggu |
