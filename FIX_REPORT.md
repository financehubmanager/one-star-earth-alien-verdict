# FIX_REPORT — One-Star Earth (§85), cacat S1 (SEDANG)

- Bounty: `u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1` (§85)
- Tanggal: 3 Des 2026
- Dasar: tester independen — verdict LAYAK SUBMIT, 0 kritis, 1 cacat
  sedang (S1). Sim-judge sebelumnya: WORTH SUBMIT 1.00 (DeepSeek).
- Persetujuan user (verbatim, 3 Des 2026 12:39 WIB):
  "Ya, lanjutkan One-Star Earth — baca requirements, build, test, sim,
  push, bundle, dan submit"

## Cacat S1

Identitas alien IMPLISIT, bukan eksplisit. Entry lama (commit
0db1b9b, 160 karakter) tak pernah menyebut alien / pesawat / planet
asal / tahun cahaya; satu-satunya isyarat off-world adalah "my flight
home". Di bawah kriteria juri #1 (paling penting — review dari sudut
pandang turis alien yang kecewa; kalah lawan review alien mana pun
bila bukan alien), lawan dengan pembuka alien eksplisit bisa menang k1.

## Perubahan (satu baris, varian #3b)

Lama (160 kar):
> One star: Earth lists 'free oxygen' in the amenities, then charges
> nine dollars for a bottle of it at the airport. The checkout took
> longer than my flight home.

Baru (175 kar):
> One star: Earth lists 'free oxygen' in the amenities, then charges
> nine dollars for a bottle of it at the airport. The checkout took
> longer than my flight home to Kepler-442b.

Diff: hanya akhir kalimat 2 — "my flight home" → "my flight home to
Kepler-442b" (+15 karakter). Kalimat 1 tidak tersentuh.

## Kenapa frasa ini

- Menempel pada twist yang sudah ada, bukan kalimat/keluhan baru —
  ritme dan struktur 2 kalimat utuh.
- Kepler-442b adalah exoplanet nyata (zona layak huni): terbaca
  sebagai nama rumah yang sebenarnya, bukan label tempelan. Alternatif
  "as an alien" ditolak — berbunyi penjelasan meta, bukan suara review.
- Deadpan TIDAK rusak — justru makin tajam: penerbangan pulang kini
  bernama dan berjarak antarbintang, dan tetap kalah cepat dari
  checkout bandara. Tidak ada tanda seru, tidak ada pujian ke juri,
  tidak ada hinaan bertumpuk.
- Keluhan spesifik utuh: oksigen $9 di bandara. Twist utuh: checkout
  lebih lama dari penerbangan pulang.

## File yang diubah

- `main.py` — ENTRY baru.
- `README.md` — baris entry baru (175 karakter) + butir k1/k5
  disesuaikan (penanda eksplisit Kepler-442b).
- `CANDIDATES.md` — seksi "Fix round" baru: cacat S1, varian #3b,
  alasan, alternatif ditolak.
- `FIX_REPORT.md` — file ini (baru).

## Verifikasi

- `python3 main.py` dijalankan 2×: output byte-identik.
- sha256 `/output/entry.txt` (kedua run):
  `11d7c446773950af22912a40946479af6cc569969cd25a7d71e35983b203abe8`
- Panjang: 175 karakter (175 byte, semua ASCII) — gate 1–250 lolos.
- Kalimat: 2 — gate ≤2 lolos.
- Tanpa tanda seru, tanpa teks ke/memuji juri — kriteria #4 dan aturan
  berdiri kampanye lolos.
- main.py lolos verifikasi internal byte-for-byte + chmod 0644
  (tidak ada SystemExit pada kedua run).

## Status

Perubahan DIBIARKAN UNCOMMITTED sesuai tugas — TIDAK di-commit,
TIDAK di-push/bundle/submit. Koordinator yang commit/push.
Penilaian jujur fixer: penanda eksplisit TIDAK merusak kelucuan /
deadpan; entry baru layak lanjut ke sim-judge vs top rank.
