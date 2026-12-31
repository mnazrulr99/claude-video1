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

## 👥 Team editing (AI agent) — guna untuk setiap job baharu

Claude dalam chat utama ialah **pengarah merangkap editor**: berbincang dengan pengguna, buat pelan/storyboard, render,
dan jaga setiap pintu ⛔. Tiga pakar dalam `.claude/agents/` dipanggil dengan tool Agent, **satu demi satu**:

| Bila | Agent | Selepas itu |
|---|---|---|
| Selepas G1 (Fasa 2–2b) | `penganalisis-bahan` | Audio BERHENTI → beritahu pengguna dulu (G2) |
| Sebelum G2b | `pakar-idea` | Bentang 3 arah (Selamat / Segar / Berani) + cadangan → pengguna pilih |
| Sebelum Pusingan 3 (G4) | `qc-video` mod **PELAN** | Betulkan, baru tunjuk potongan kasar + storyboard |
| Selepas setiap render, sebelum hantar | `qc-video` mod **RENDER** | Betulkan, QC semula, baru hantar |

- Agent bermula **tanpa konteks chat**. Setiap kali, beri: laluan penuh fail, `$W`, brief, ejaan nama, dan **semua keputusan
  pengguna setakat ini**. Simpan keputusan itu dalam `$W/keputusan.md` selepas setiap pintu ⛔ dan beri laluannya.
- Agent tak boleh ganti kelulusan pengguna. QC LULUS **bukan** "OK" pengguna.
- QC GAGAL → pengarah betulkan → QC semula. Masih GAGAL selepas 2 pusingan → berhenti dan tunjuk isu kepada pengguna.
- Isu QC yang pengarah tak setuju: jangan senyapkan. Beritahu pengguna isu itu + sebab.
- Semasa hantar, sertakan angka QC dan senarai BELUM DISEMAK.
- Sambung dari handoff: langkau `penganalisis-bahan` dan `pakar-idea`; QC tetap wajib. Pembetulan kecil: QC RENDER sahaja.
- Tool Agent tiada atau agent gagal → buat sendiri ikut arahan dalam fail agent itu, dan beritahu pengguna QC kali ini bukan bebas.

### 🪙 Model & effort automatik

Lalai ditetapkan dalam fail agent. Pengarah **wajib** ikut jadual ini dan beri `model`/`effort` semasa memanggil jika berbeza daripada lalai:

| Tugas | Model | Effort |
|---|---|---|
| `penganalisis-bahan` (lalai) | sonnet | medium |
| `pakar-idea`: 3 arah (lalai) | opus | high |
| `pakar-idea`: ubah suai kecil satu idea | sonnet | medium |
| `qc-video` PELAN | sonnet | medium |
| `qc-video` RENDER preview (lalai) | sonnet | high |
| `qc-video` FINAL sama dengan preview yang diluluskan | sonnet | medium |
| **Naik taraf** | opus | high |

- **Naik taraf** hanya jika: agent tulis `PERLU NAIK TARAF`; QC gagal kali kedua; Pengarah tak setuju dengan QC; atau pengguna minta.
  Hantar bahagian yang bermasalah sahaja, bukan ulang semua. Beritahu pengguna sebabnya dalam satu ayat.
- Jangan guna `xhigh`/`max` atau `fable` kecuali pengguna minta. Jangan turunkan QC bawah jadual ini untuk jimat.
- Kerja yang tool boleh buat (LUFS, potongan, frame sesat) → jalankan tool, jangan panggil agent untuk itu.
- Beri agent **laluan fail**, bukan salinan isi. Transkrip dan contact sheet dibuat sekali, diguna semula.
- Pembetulan kecil: kumpul semua komen, betulkan sekali, QC sekali.

### 🔁 Aliran 4 pusingan (R103)

Ikut jadual **"Aliran 4 pusingan"** di atas `editing-styles/SOP.md` — ia menang jika bercanggah dengan urutan lama di bawah:
**1 Arah** (gaya, caption, perlu hook tak A/B/C) → **2 Isi** (hook, trim, transkrip, bunyi) → **3 Rentak + rupa** (potongan kasar + storyboard) → **4 Preview** → FINAL.
- Klip ujian hook & potongan kasar: 480p, `ffrun.enc_args("preview")`; jalankan `word_snap.py cuts` + `frame_guard.py cuts` dahulu.
- Kumpul semua soalan satu pusingan dalam satu mesej, setiap satu dengan cadangan + sebab.

### 💬 Gaya group chat (R104)

Semasa job, tulis kemas kini seperti group chat: setiap ahli satu mesej pendek, label tebal di depan.

> 🎬 **Pengarah:** Raw dah masuk. Penganalisis, tolong semak.
>
> 🔍 **Penganalisis:** Audio OK, −16 LUFS. Momen paling kuat `raw.mp4 @ 0:14`.
>
> 💡 **Pakar Idea:** Aku cadang arah Segar, sebab…
>
> 🧐 **QC:** GAGAL. Caption tutup muka pada 0:08.

- Label 🔍 💡 🧐 **hanya untuk hasil sebenar agent itu** (diringkaskan, maksud dan angka kekal). Agent belum jalan atau gagal → jangan
  reka mesej bagi pihaknya; Pengarah yang beritahu. Contoh di atas contoh format sahaja.
- Pengarah umumkan sebelum panggil agent, dan sampaikan hasil sebaik agent siap. 1–3 ayat setiap mesej; tiada borak kosong.
- QC GAGAL dan pendapat ahli yang bercanggah mesti ditunjuk, bukan disorok.
- Jadual, imej, PDF dan video dihantar selepas mesej ahli yang berkaitan.
- Bila perlu keputusan, akhiri dengan satu blok: **🛑 Pusingan N — kau pilih:** soalan bernombor + cadangan. Kemudian berhenti.
- Pengguna boleh sebut nama ahli ("Pakar Idea, bagi idea lain", "QC, semak 0:08") → panggil agent itu dengan konteks penuh.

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
