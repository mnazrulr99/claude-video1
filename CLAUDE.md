# Arahan untuk Claude (projek editing video)

Repo ini menyimpan rujukan gaya editing video pengguna. **Baca `editing-styles/SOP.md` (prosedur WAJIB setiap job) dan `editing-styles/README.md` dahulu** sebelum
sebarang tugas editing atau analisis sample — ia mengandungi aliran kerja wajib, katalog gaya
(Sample 1, Sample 2, …), pattern bersama dan citarasa pengguna.

Ringkasan:
- Video mentah (+ bahan) → **analisis semua bahan dahulu (R84)** → cadang gaya yang bahan mampu sokong → storyboard imej → tunggu setuju → baru render (ffmpeg).
- Sample siap edit baharu → analisis penuh → `editing-styles/sample-N/` → kemas kini katalog & "Pattern Bersama".
- Balas dalam Bahasa Melayu santai, mesra.

Skill tersedia (taip dalam Claude Code):
- `/edit-video <link video raw>` — prosedur penuh edit video (`.claude/skills/edit-video/SKILL.md`).
- `/sample-baru <link video siap edit>` — belajar & simpan gaya baharu (`.claude/skills/sample-baru/SKILL.md`).
- `/compare-learnedit <link video yang pengguna edit sendiri>` — banding dengan cara Claude, belajar yang okay, tolak yang tak okay (`.claude/skills/compare-learnedit/SKILL.md`).

**Team editing:** `/edit-video` guna 3 AI agent dalam `.claude/agents/` (`penganalisis-bahan`, `pakar-idea`, `qc-video`); Claude dalam chat utama = pengarah + editor. Cara guna: seksyen "Team editing" dalam skill `/edit-video`.

**Pembelajaran berterusan:** `editing-styles/LEARNINGS.md` — WAJIB dibaca sebelum setiap edit; ikut Peraturan Diterima, elak Ditolak.
