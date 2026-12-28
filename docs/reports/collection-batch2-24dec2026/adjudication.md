# Adjudikasi TP/FP collection batch 2 — 28 Desember 2026

Adjudikasi seluruh **383/383 temuan** collection batch 2 (42 MR developer, PR #231).
Strata collection terpisah dari controlled/native/organik/dummy/sintetis/historis/replay;
denominator tidak dicampur. Ini bukan PASS final — validasi final Samuel.
Skor v1.5.10 resmi tetap **4/6 GATES NOT MET**.

## Hasil

| Severity | TP | FP | UNCERTAIN | Total | Presisi TP/(TP+FP) |
|---|---|---|---|---|---|
| BLOCKER | 11 | 4 | 0 | 15 | 11/15 = 73,3% |
| WARNING | 11 | 8 | 2 | 21 | 11/19 = 57,9% |
| SUGGESTION | 217 | 125 | 5 | 347 | 217/342 = 63,5% |
| **Total** | **239** | **137** | **7** | **383** | **239/376 = 63,6%** |

## Metode

- Temuan diparse dari snapshot evidence review batch 2 (note review per MR);
  hitungan parse cocok persis inventory: 15/21/347 = 383, tanpa mismatch.
- Ground truth: diff MR asal (GitLab changes, read-only) untuk 42/42 MR.
  Untuk file berstatus `collapsed` di diff (501!678 `listProductOverride.ts`),
  diverifikasi ke file mentah pada reviewed SHA.
- TP: masalah/pelanggaran benar-benar ada pada kode yang direview, saran valid.
  FP: kutipan tidak cocok, klaim keliru, duplikat temuan lain dalam MR sama,
  saran salah, atau spekulatif tanpa dasar kode.
  UNCERTAIN: tak terputuskan dari diff+teks (kontrak API/runtime di luar diff).
- Verdict per temuan + alasan singkat: `adjudication.json` (383 objek).

## Temuan utama

- **FP terkonsentrasi di satu MR**: 281!458 menyumbang 115/137 FP (83,9%).
  110 di antaranya SUGGESTION R9 `@Step` Serenity pada metode Cucumber glue
  (`@When`/`@And` `io.cucumber`) — anotasi Serenity tidak berlaku di stack itu.
  Di luar 281!458: TP 225, FP 22, UNCERTAIN 7 dari 254 temuan;
  presisi 225/247 = 91,1%.
- **BLOCKER FP 4/15**: 3 duplikat sink SQL yang sama dengan temuan payung
  di 281!458; 1 di 281!506 (password hanya placeholder `%s` dari env, bukan literal).
  BLOCKER TP 11/15 didominasi konkatenasi SQL `DELETE ... + escaped` (R26) di 281!458.
- **WARNING presisi terendah** 11/19 = 57,9%: FP antara lain URL data uji
  disangka konfigurasi environment (281!458), helper yang ternyata sudah
  memvalidasi (501!647, 501!644), klaim vacuous keliru (501!679).
- SUGGESTION TP didominasi temuan deterministik R28 (assertion tanpa pesan kustom)
  yang terverifikasi baris-per-baris terhadap diff.
- UNCERTAIN tersisa 7/383: kontrak API `serial_number` (281!459), import di luar
  hunk (501!586), diff collapsed (501!644, 281!506), judul MR (501!644),
  assertion terpotong + file peer di luar diff (501!683 ×2).

## Caveat

- Diff yang dipakai adalah diff MR saat pengambilan 28 Des 2026; untuk MR yang
  head-nya bergerak sesudah review, kutipan Current temuan menjadi rujukan utama.
  Satu review (501!579) sejak awal tercatat tidak cocok captured head.
- 3 file Java terbesar 281!458 collapsed di diff; adjudikasinya bertumpu pada
  konsistensi kutipan antar-temuan + diff utuh file lain dalam MR yang sama.
- Presisi ini mengukur keluaran review yang terkumpul (versi rules beragam
  v0.6.0–v1.5.6, 4 MR rules UNAVAILABLE), bukan satu versi skill.
  Detection/coverage/missed-defect tetap UNMEASURED (tanpa ground truth independen).
