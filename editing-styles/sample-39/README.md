# Gaya Subtitle: **SAMPLE 39** — **"Gaya waterpark Mekyun"** (vlog lifestyle @mekyunnnn)

> **Cara guna:** *"Buat subtitle gaya waterpark Mekyun."* → terus guna tool:
>
> ```bash
> python3 -I tools/subtitle_waterpark.py in.mp4 out.mp4 --srt subtitle.srt [--labels labels.json] [--loudnorm]
> ```
>
> Peraturan: **LEARNINGS R92**. Ini gaya **subtitle sahaja** (bukan gaya edit penuh) — boleh dipakai atas mana-mana video 9:16 bercakap.

## Asal-usul

- Rujukan: vlog Mekyun di **Escape Park Penang** (folder Drive sample `1lFhA17JXB5XjRyRc5Aezp6wnJvucvkFa`, fail `b3a0a43d….mp4`, 576×1024, 1:59).
- Dua vlog Mekyun lain dalam folder sama (hari jadi Mok, Pizza Hut) guna gaya hampir sama, tapi pengguna pilih **versi waterpark** (lebih tebal & lebih kecil).
- Pertama kali dipakai: job **Glade × Mekyun** (2026-11-27) — diukur terus dari frame waterpark, disahkan pengguna ("ikut waterpark").

## Spesifikasi (diukur dari frame, lebar rujukan 1080)

| Item | Nilai |
|---|---|
| Font | **TikTok Sans Bold** (wght 700) — `tools/fonts/TikTokSans-VF.ttf` (OFL) |
| Saiz | **±38 px** (baris "Dah lama sangat tau Mekyun nak datang sini" ≈ 750 px lebar) — **pengecualian X1** (≥40 px) yang disahkan pengguna |
| Warna | Putih, **outline gelap nipis (1 px) + bayang lembut** (blur ±2.5 px, offset 1/2 px) — tiada kotak, tiada highlight warna |
| Huruf | **Sentence case** (bukan ALL CAPS), ejaan santai ikut percakapan sebenar (R54) |
| Panjang | **Ayat penuh**, 1–2 baris, lebar maks ±860 px; **pecahan baris seimbang** (cth. "Ini lah Tube Water Slide / paling panjang dalam dunia") |
| Emoji | 1–2 emoji di **hujung ayat** (😍🥰🥹✨🍋); emoji **tak pernah jatuh ke baris sendiri** |
| Kedudukan | Tengah, pusat blok **±75% dari atas**; jarak baris 1.45× |
| Masa | Ikut ayat (mula ±0.05 s sebelum perkataan pertama, hilang bila ayat tamat); bahagian tanpa cakap = tiada subtitle |
| Label produk (pilihan) | Italic tebal putih + bayang, **atas (±13–16%)**, baris 2 lebih kecil — cth. "🌿 Lemongrass & Bergamot / fresh and refreshing"; mesti sepadan dengan shot (R37) |
| Edit | Sesuai dengan vlog **hard cut, tiada effect/transition** (permintaan klien Mekyun) |

Gambar rujukan: `key-frames.jpg` (atas: crop subtitle asal waterpark; bawah: perbandingan asal vs hasil tool).

## Nota

- Watermark/kad akhir TikTok dalam video rujukan = platform, bukan gaya (X12).
- Gaya subtitle Mekyun versi awal (TikTok Sans SemiBold ±46 px, outline lebih tebal) digantikan oleh gaya ini atas permintaan pengguna.
