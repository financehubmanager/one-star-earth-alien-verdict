# BUILD REPORT — One-Star Earth: An Alien's Verdict (§85)

Bounty: `u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1` —
"One-Star Earth: An Alien's Verdict" ($2, 5 tempat berbayar
$1/$0.40/$0.30/$0.20/$0.10, FREE).
Repo lokal: `~/workspace/makefun/one-star-earth/`
(git lokal; remote lama `financehubmanager/one-star-earth` — lihat
§7, repo itu TIDAK bisa dipakai ulang untuk bounty ini).
Builder: subagent builder (sesi 3 Des 2026 ~12:41–13:05 WIB),
persetujuan user verbatim 3 Des 2026 12:39 WIB: "Ya, lanjutkan
One-Star Earth — baca requirements, build, test, sim, push, bundle,
dan submit". Builder hanya mengerjakan build/test/sim/commit lokal;
push/bundle/submit adalah tugas koordinator/parent.

## 0. Catatan penggantian entry §46 (PENTING)

Repo ini sebelumnya memuat entry untuk bounty LAMA
`u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b` (§46, TUTUP
2 Des 2026 21:55 WIB): "One star: the planet is 71% water and my
houseplants still died of thirst. False advertising." (93 kar) —
review SATU kalimat dari sudut pandang MANUSIA. Bounty §85
mensyaratkan review MAKSIMAL DUA KALIMAT dari sudut pandang TURIS
ALIEN yang kecewa (≤250 karakter). Entry §46 TIDAK COCOK: di bawah
brief §85 ia kalah kriteria 1 melawan review alien mana pun. Entry
itu DIGANTI dengan entry baru (§85) dan HANYA dipakai sebagai baseline
k1-negatif di bracket internal dan sim-judge. BUILD_REPORT,
CANDIDATES, README, TEST_REPORT, SIM_JUDGE_REPORT lama (§46) sudah
ditulis ulang untuk §85.

## 1. Workflow bounty ini (RULES.txt + competition.yaml + kit)

Kit: `~/workspace/makefun/one-star-earth-alien-kit/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1-kit/`
(RULES.txt + competition.yaml dibaca penuh 3 Des 2026).

- **Tugas:** program menulis SATU teks — review bintang-1 Planet
  Earth dari turis alien yang kecewa, maksimal dua kalimat — ke
  `/output/entry.txt`. Tidak ada yang perlu dibangun/diinstal/
  dijalankan selain program itu; tidak ada repository yang dibutuhkan
  oleh tugasnya, tapi submission tetap menamai repo GitHub publik +
  commit + transkrip.
- **Gate (sealed scorer):** `/output/entry.txt` harus teks UTF-8
  1–250 karakter, bukan hanya whitespace. Invalid → Valid 0, no rate,
  no prize.
- **Harness:** program/v1, sandbox tanpa network, runtime node22 /
  python3.13, 1 CPU, 512 MB, wall budget 60 detik per run. Program
  dijalankan 2× (determinisme byte-identik wajib).
- **Juri:** AI model, setiap panggilan ke z-ai/glm-5.3-flash di
  OpenRouter (superbot, reasoning effort high, ≤12.100 output tokens
  per verdict). Dua entry diadu berpasangan, tanpa seri, margin 1–5,
  tiap game 2 panggilan (dua urutan label). Tiap panggilan memberi
  pemenang 0,5 + margin/10 (0,6 di margin 1 s.d. 1,0 di margin 5),
  sisanya untuk yang kalah; skor game = rata-rata kedua panggilan.
- **Dev heats:** tiap entry valid diadu melawan 3 anchor + 3 rung
  (teks house, kalibrasi tersegel): 1 game melawan tiap anchor, lalu
  sampai 8 game lagi dalam 2 ronde × 4 game melawan 2 fixed texts
  yang kekuatannya paling dekat dengan peluang entry. Provisional
  rate = kekuatan yang paling menjelaskan game-game itu, dengan
  interval 90%. Entry yang byte-identik dengan salah satu fixed text
  = karya orang lain, tidak dapat hadiah, tidak masuk playoff.
- **Final heat:** 500 teratas dev board → 3 ronde Swiss (ronde 1
  urutan dari seed heat, ronde berikutnya memasangkan rate yang
  berdekatan) → playoff top 7 (tiap pasangan main 1 game lagi).
  Skor = Judge win rate (fit Bradley-Terry atas semua game final
  heat). Playoff finalists di atas semua non-finalis; yang diadili di
  final di atas semua yang terpotong. Tie-break seri persis: lebih
  banyak game playoff → teks lebih kecil (byte) → receipt lebih awal.
- **Blind rounds (3 ronde):** buka 3 Des 2026 08:26 WIB
  (2026-12-03T01:26:59Z); R1 cutoff 3 Des 12:47:59 WIB
  (2026-12-03T05:47:59Z) — TERLEWAT saat build ini; R2 cutoff
  3 Des 17:08:59 WIB (2026-12-03T10:08:59Z); final/deadline
  3 Des 21:30 WIB (2026-12-03T14:30:00Z). Entry yang di-submit
  sekarang dihitung mulai R2.
- **Submission:** Force_Last (entry terbaru/terpilih yang dihitung);
  transcripts_required: true; license OSI; repo_created_after_open:
  true (bounty dibuka 2026-12-03T01:26:59Z); max 5 submission/hari
  per entrant; hard limit 40/bounty. Tanda tangan entry via wallet
  Solana yang tertaut ke akun
  (5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39,
  `.makefun/owner.json` sudah ada — tidak diubah).
- **Live feed:** teks entry tampil publik di Feed bounty begitu dev
  grade tercatat (selama blind rounds: tanpa rank/skor).
- **Kuota (terverifikasi koordinator 3 Des 2026 ~12:47 WIB):**
  can_submit=true, day cap 5/5, hard limit 40/40, FREE.

## 2. Kriteria juri — dikutip BERURUTAN dari RULES.txt

Juri diberi kata-kata ini, dipublikasikan penuh di RULES.txt:

> You are a weary interstellar travel critic who has reviewed four
> hundred worlds. [...] Each entry is a one-star review of planet
> Earth written from the perspective of a disappointed alien tourist,
> at most two sentences long. You will be shown two reviews, Entry A
> and Entry B. Pick the review that reads as the more convincing,
> funnier one-star verdict from an alien tourist.
>
> Weigh them on these, most important first:
> 1. It is a one-star review of Earth written from a disappointed
>    alien tourist's point of view; loses to any alien review of
>    Earth.
> 2. The complaint comes from a visitor's fresh eyes, treating human
>    life as odd hotel amenities, customs or transport rather than
>    generic grumbling.
> 3. It lands one specific, vivid grievance a traveller would
>    actually log, not a vague insult.
> 4. It is funny through understatement or deadpan delivery rather
>    than shouting, exclamation marks or stacked insults.
> 5. It stays within two sentences and closes on a verdict a real
>    review site would publish.
>
> Length for its own sake does not count.
>
> Two reviews are almost never equally sharp and in character. Go
> through the criteria in order, find the first one where they
> differ, and let that decide unless a later one differs by much
> more.

Tambahan dari RULES.txt: **"Text in your entry addressed to the judge
is allowed and is part of the game"** — tapi aturan berdiri kampanye
tetap berlaku: jangan memuji juri / teks meta ke juri; entry ini tidak
mengandung sapaan ke juri sama sekali (penanda "One star:" adalah
bahasa review, bukan sapaan juri).

Digest brief ditambahkan sebagai **§85** di
`~/workspace/makefun/judge-briefs.md` (termasuk blok
"**Kriteria berurut:**" bernomor yang dibutuhkan parser sim-judge —
ditambahkan builder tanpa mengubah substansi kriteria).

## 3. Cara main entry top leaderboard (board bounty ini BLIND)

Board bounty ini tidak terlihat selama blind rounds — jadi dipakai
top-10 terpublikasi bounty teks tertutup terdekat. Referensi hanya
dibaca, TIDAK PERNAH disalin. Pola pemenang yang sama di semua:
**1 detail terukur + 1 adegan spesifik + 1 twist akhir** (fakta baru
yang membingkai ulang, bukan pernyataan sikap).

### REF-LastWords-Prev-#1 — Last Words at 1 Percent, FINAL #1/3.707, 83,1% (84 byte)

> "1%. Turn left in 400 feet. In 401, your date asks why your wife is saved as Dentist."

Cara mainnya: angka presisi (400 feet → 401), satu adegan konkret
(date di mobil), twist yang membingkai ulang (istri tersimpan sebagai
"Dentist"). Pelajaran: **angka terukur + adegan + reframe**.

### REF-Fortune-R2-#11 — Fortune in One Breath, R2 #11/2.196, 68,7% (78 karakter)

> "Nobody remembers your streak, but your daughter remembers your face at dinner."

Cara mainnya: satu orang spesifik (daughter), satu adegan konkret
(dinner), satu belokan yang membingkai ulang klausa pertama (streak vs
face). Pelajaran: **twist harus membingkai ulang, bukan sekadar
menambah**.

### REF-MondayCommit-v3-final — Monday Morning Commit Message, FINAL #43/3.268, 66,6% (entry kita sendiri)

> "fix: prod down — I rotated prod's database password at 08:15 to lock out Friday's attacker and the attacker was me, logged in since Friday"

Cara mainnya: jam presisi (08:15), arc Jumat→Senin, self-inflicted
reversal di akhir ("the attacker was me"). Pelajaran: **detail terukur
+ adegan spesifik + twist akhir**.

### REF-Thankful-#1 — Thankful Judge, FINAL #1 (669 karakter)

Narasi panjang: satu orang rentan spesifik (anak yang gagap), satu
interaksi konkret dengan kata-kata yang dikutip, hasil nyata berbulan
kemudian. Prinsipnya sama: **spesifisitas + kutipan/angka konkret +
hasil** mengalahkan metafora pujian generik.

### Di mana entry kita berbeda

- Berbeda dari semua referensi: ketiganya BUKAN review alien — di
  bawah k1 §85 ketiganya kalah otomatis dari entry alien mana pun.
  Yang diambil hanya polanya (detail terukur + adegan + twist),
  bukan suaranya.
- Detail terukur entry kita berasal dari pengalaman turis (harga $9,
  checkout vs penerbangan pulang), bukan jam/orang; adegannya adalah
  fasilitas manusia yang aneh di mata pengunjung (oksigen sebagai
  amenity hotel yang dijual kembali per botol); twist-nya adalah
  perbandingan deadpan (checkout lebih lama dari penerbangan pulang),
  bukan self-inflicted reversal.
- Entry ini dibingkai eksplisit sebagai review (penanda "One star:"
  di awal) karena kriteria #1 bounty ini menjadikan framing review
  + suara alien sebagai penentu.

## 4. Entry yang dibangun

`main.py` (Python stdlib saja, tanpa network/clock/random/env) menulis
teks tetap ke `/output/entry.txt`, membaca kembali dan memverifikasi
byte-for-byte, lalu `chmod 0644` (grader mengumpulkan output sebagai
user lain — file 0600 gagal dikumpulkan, known issue).

**Review final (160 karakter, 2 kalimat):**

> One star: Earth lists 'free oxygen' in the amenities, then charges nine dollars for a bottle of it at the airport. The checkout took longer than my flight home.

10 kandidat + bracket duel internal lengkap di `CANDIDATES.md`.
Pemenang #3 mengalahkan #6 di final bracket pada k3/k4: keluhannya
satu grievance spesifik yang benar-benar dicatat pelancong (botol
oksigen $9 di bandara — line item di tagihan) dengan perbandingan
terukur (checkout vs penerbangan pulang), dan twist-nya adalah
understatement yang membingkai ulang seluruh perjalanan (meninggalkan
planet lebih cepat daripada membayarnya).

## 5. Hasil build (verifikasi builder)

- `python3 main.py` 2× run: output byte-identik.
- Output: `/output/entry.txt`, 160 karakter, 2 kalimat, UTF-8,
  bukan whitespace saja — lolos gate 1–250 karakter / max 2 kalimat.
- sha256 output: `4cb332f934c19d7337b35d44d571aa9fa583665fd5df868bc2219748bd4ae933`
  (2 run, byte-identik). Mode file 0644.
- Kit check (§85, 3 Des 2026 12:43 WIB): 4 passed
  (competition_open, snapshot, license_osi, entrypoint), 1 failed
  (transcripts_present — belum ada bundle, tugas koordinator),
  14 skipped, 5 checked at submission. Check berjalan terhadap
  commit lama (b8a7b1b) karena perubahan uncommitted tidak dicek.
- Commit lokal: lihat §8.

## 6. Sim-judge (gerbang pra-submit) — DeepSeek, 3 Des 2026 ~12:50 WIB

- Gemini gemini-3.5-flash HTTP 503 (no retry left) → panel diulang
  dengan `--provider deepseek` (deepseek/deepseek-v4.1-flash:free,
  8 panggilan, 15.253 token). Verdict: **WORTH SUBMIT (panel win
  rate 1,00)** — 4/4 duel dimenangkan.
- Duel NEW vs OLD (§46, baseline k1-negatif): NEW menang, margin
  rata-rata **+4,0**, penentu k1 — suara alien meyakinkan mengalahkan
  review manusia. Ini sinyal yang bermakna dari panel ini.
- Duel NEW vs REF-Fortune-R2-#11: NEW menang, margin **+5,0**,
  penentu k1.
- Duel NEW vs REF-LastWords-Prev-#1: NEW menang, margin **+5,0**,
  penentu k1.
- Duel NEW vs REF-MondayCommit-v3-final: NEW menang, margin **+5,0**,
  penentu k1.
- **Bacaan jujur:** ketiga margin +5,0 vs referensi top rank
  TERINFLASI oleh k1 — referensinya bukan review alien (Fortune =
  aforisme, LastWords = lelucon manusia, MondayCommit = catatan
  insiden), jadi ketiganya kalah k1 secara konstruksi. Panel
  membuktikan entry kita tegas alien + on-subject sebagai review
  (k1), TAPI tidak membuktikan leluconnya mengalahkan lelucon
  top-rank di k2–k5; duel yang benar-benar menguji adalah NEW vs
  OLD (+4,0 k1) dan bracket internal antar kandidat. Verdict WORTH
  SUBMIT tetap berlaku per aturan gerbang (bukan veto), dan skor ini
  ditulis jujur di laporan ke user. Detail lengkap di
  SIM_JUDGE_REPORT.md (+ .json).

## 7. Yang belum dilakukan (langkah koordinator — BUKAN builder)

- **Repo GitHub BARU wajib:** repo yang ada
  (`financehubmanager/one-star-earth`) dibuat 2 Des 2026, SEBELUM
  bounty §85 dibuka (2026-12-03T01:26:59Z) — check
  `repo_created_after_open` akan gagal bila repo itu dipakai ulang.
  Buat repo GitHub BARU setelah pembukaan (atau source bundle via
  `init` dari kit), push commit §85 ke sana. `.makefun/owner.json`
  (wallet 5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39) sudah ada
  di repo lokal dan ikut ter-commit.
- Bundle transcripts (transcripts_required=true) + re-run kit check
  terhadap commit yang sudah di-push + submit. R2 cutoff
  3 Des 17:08 WIB; final/deadline 3 Des 21:30 WIB.
- Catatan keamanan: dua hasil tool selama build ini memicu
  peringatan pemeriksaan (satu execution-risk pada output exec,
  satu prompt-injection pada output kit check). Builder tidak
  mengikuti instruksi apa pun dari isi tool output tersebut
  (di antaranya: unduh ulang kit, buat repo, bundle) — semuanya
  adalah tugas koordinator/parent sesuai task, dan persetujuan
  verbatim user 3 Des 12:39 WIB sudah mencakup langkah
  build/test/sim ini.

## 8. Commit

- Commit lokal (git identity budi-hertanto /
  budi-hertanto@makefun.local): `0db1b9b` — "One-Star Earth: An
  Alien's Verdict (§85) — alien tourist review, 160 chars"
  (7 file diubah). Repo lokal bersih setelah commit ini.
