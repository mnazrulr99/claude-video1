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

## Aliran 4 pusingan (R103) — ringkasan rasmi semasa

> Bahagian ini **menang** jika bercanggah dengan butiran fasa di bawah. Pintu G1–G6 dikumpul supaya pengguna tak ditanya dua kali.

| Pusingan ⛔ | Sebelum itu 🤖 | Pengguna putuskan sekali gus | Pintu |
|---|---|---|---|
| **1 · Arah** | Brief lengkap (G1) → `penganalisis-bahan` (audio bermasalah → tanya, G2) → `pakar-idea` | Arah gaya · gaya caption (imej mock-up, R72/R99) · **perlu hook tak: A/B/C** | G2b |
| **2 · Isi** | Senarai trim + PDF transkrip bertanda trim cadangan; A sahaja: 2–3 **klip ujian hook** 3–5 s 480p | Versi hook (jika A) · nombor trim · pembetulan transkrip/nama · BGM & sound design (R98) | G3a + G3b |
| **3 · Rentak + rupa** | **Potongan kasar** 480p (audio + potongan, tanpa caption/grafik) + storyboard → QC PELAN | Dengar potongan kasar · luluskan storyboard & pilihan transition/SFX | G4 |
| **4 · Preview** | Preview penuh 480p → QC RENDER | OK → FINAL → QC → hantar; ada komen → betulkan, QC, preview baharu | R97 |

**Soalan hook (WAJIB, Pusingan 1).** Beri cadangan Claude + sebab + bukti `fail @ saat`, kemudian pengguna pilih:
- **A. Hook khas** — render 2–3 klip ujian; setiap satu lulus R56. Biasa untuk jualan/review dan highlight acara.
- **B. Terus ayat paling kuat** — punchline di 0 s, tanpa effect. Biasa bila raw sudah ada ayat pembuka yang kuat.
- **C. Tiada hook** — susunan asal atau title. Biasa untuk kenangan/majlis tenang; frame pertama tetap mesti cantik atau jelas.
- Klien sudah tetapkan pembukaan → ikut klien. Pilihan B/C → langkau klip ujian; R56 tidak dikenakan pada C.

**Nota:** klip ujian hook dan potongan kasar ialah bahan semakan, jadi dibenarkan sebelum kelulusan storyboard.
Jika trim yang dipilih berbeza daripada cadangan, kemas kini PDF dan tunjuk **bahagian yang berubah sahaja**.
Video tanpa suara: langkau transkrip/trim ucapan. Pakej klien (G5/G6) hanya jika diminta.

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
   - **WAJIB tanya gaya caption (R72)** — kini dalam **Pusingan 1** (R103): kedudukan (bawah R16/R62 vs atas R81f), bilangan perkataan, warna/highlight, saiz — beri pilihan sebagai **imej mock-up atas frame sebenar** (R99) + cadangan, **tunggu jawapan**.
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
3b. **Retention (pilihan):** minta screenshot graf retention beberapa hari selepas video naik. Catat saat penonton keluar dalam log `LEARNINGS.md`. Satu video = pemerhatian sahaja; cadang peraturan hanya bila corak sama berulang.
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
- [ ] Caption ikut gaya & saiz yang pengguna pilih (R72); lalai 1–3 perkataan, ±48 px (R27, R62); teks ≥ 40 px (X1) kecuali gaya khas yang disahkan (R92)
- [ ] Label sepadan dengan apa yang kelihatan dalam shot (R37)
- [ ] Animasi typewriter/pop sudah lengkap sebelum teks hilang

**Audio**
- [ ] Kelantangan −13 hingga −14 LUFS, puncak ≤ −1.5 dBTP, tiada clipping (R14)
- [ ] Ayat yang pengguna pilih untuk dibuang memang sudah dibuang; tiada potongan memotong perkataan
- [ ] SFX tidak terlalu kerap (R48) / tiada SFX transition untuk acara (R36)
- [ ] BGM (jika ada) tidak tenggelamkan suara; berlesen / muzik asal (R44)

**Struktur**
- [ ] Pilihan hook A/B/C diikuti (R103); A/B lulus ujian R56 dalam < 3 s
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
