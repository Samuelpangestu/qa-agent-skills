# Adjudikasi Organik ai-review-compliance v1.5.21 — 28 Des 2026

Strata: **organik saja**, denominator terpisah dari dummy/sintetis/historis/collection.
Baseline `qa-agent-skills@v1.5.21`, note AI exact-head per MR, findings **code-only**
(MR-format dan "MR terkait" dikeluarkan dari denominator).
Ground truth: diff MR + isi file pada head exact, read-only via glab
(`git.inadigital.co.id`). MR developer tidak dikomentari/diubah; 281!466 tidak disentuh.
Bukan PASS/GO — validasi final Samuel. Detection/coverage **UNMEASURED**
(tidak ada ground truth independen penuh).

## Kohort: 9/10 MR eligible kumulatif

| MR | Head | BLOCKER | WARNING | SUGGESTION code-only |
|---|---|---:|---:|---:|
| 501!779 | 9e4e4f99 | 0 | 0 | 56 |
| 501!778 | 1e948146 | 0 | 0 | 8 |
| 501!772 | dfa70259 | 0 | 0 | 1 |
| 281!600 | 42296264 | 0 | 0 | 28 |
| 501!683 | 3d01a29e | 1 | 0 | 15 |
| 501!786 | 8506ef83 | 0 | 0 | 2 |
| 281!606 | 9ff4994f | 0 | 0 | 0 |
| 501!785 | 8f90e2ba | 0 | 0 | 0 |
| 501!775 | a95a293c | 0 | 2 | 18 |
| **Total** | | **1** | **2** | **128** |

Total findings teradjudikasi: **131/131** (target 50 terlampaui; target MR 9/10 belum penuh).

## Hasil per severity

| Severity | TP | FP | UNCERTAIN | Presisi |
|---|---:|---:|---:|---:|
| BLOCKER | 1 | 0 | 0 | **1/1 = 100%** |
| WARNING | 2 | 0 | 0 | **2/2 = 100%** |
| SUGGESTION | 103 | 25 | 0 | **103/128 = 80,5%** |
| **Total** | **106** | **25** | **0** | **106/131 = 80,9%** |

Di luar 281!600 (sumber semua FP): presisi **103/103 = 100%** pada 8 MR lain.

## FP: satu pola, 25/25

Semua FP adalah **R9 `@Step` pada Cucumber glue** di 281!600
`TsaSteps.java`: 25 method publik beranotasi `@Given/@When/@Then/@And`
tepat di baris sebelum method (terverifikasi satu-satu pada head
`42296264`), ditandai "missing @Step annotation". `@Step` Serenity tidak
berlaku untuk glue Cucumber. Pola yang sama persis dengan FP dominan
collection batch 2 (110 FP di 281!458) — fix R9 yang sudah direncanakan
(skip method beranotasi Cucumber / file import `io.cucumber.*`) akan
menghapus kelas FP ini di strata organik juga.

## TP dominan: R28

87/103 TP SUGGESTION adalah **R28 assertion tanpa pesan kegagalan kustom**
(501!779: 54, 501!775: 14, 501!683: 9, 501!778: 5, lainnya tersebar).
Setiap baris yang dikutip terverifikasi `expect(...)` satu argumen pada
head exact. Ini presisi benar, tapi volumenya mendominasi denominator:
presisi organik sangat ditentukan satu rule gaya. Tanpa R28 dan R9,
findings semantik = 19 (1 BLOCKER + 2 WARNING + 16 SUGGESTION), semua TP.

## Findings semantik (19/19 TP, 1 dengan caveat)

- **BLOCKER 501!683** test-evidence: deskripsi MR sendiri menyatakan
  "Rerun TC.RGS.FORM.008/009 setelah update fixture masih perlu dilakukan
  untuk verifikasi akhir", tanpa screenshot/log/command output head
  terbaru. TP.
- **WARNING 501!775** fixture duplikat: file baru
  `src/main/fixtures/WindigitalNeoAuthFixtures.ts` adalah versi lama
  (`OtpProvider`, return `Promise<string>`) dari
  `windigital-neo/WindigitalNeoAuthFixtures.ts` (`MailProvider`,
  `Promise<void>`); spec mengimpor path `windigital-neo/...`. TP.
- **WARNING 501!775 R15** `.first()` lalu click pada
  `getByText(/Tanda Tangan Digital/i)`. TP.
- SUGGESTION semantik lain terverifikasi: double `requestAnimationFrame`
  dan fallback `div...last()` (501!779); locator `canvas` /
  `input[type=file]` generik dan endpoint `/backend/speciment` hardcoded
  (501!778); R19 snapshot `.count()` (501!772); path concatenation,
  Then hanya status code di 4 skenario, dan duplikasi method PDF/TXT
  berbadan identik (281!600); `.last()` menu profil dan peer
  `management-speciment` yang masih `#radix-_r_0_` di 3 file peer pada
  head (501!683); locator `button`+hasText dan indentasi (501!786 —
  catatan scope: 2 baris ini bukan added lines diff exact-head, thread
  review sebelumnya yang dipertahankan); redundansi resolusi
  email/provider dan inkonsistensi tag `@cots-windigitalneo-` vs
  `@cots-windigitalNeo-` sibling (501!775).
- **Caveat 501!683** "assertion tidak membuktikan Then" (logout): judul
  menjanjikan redirect dashboard + bahasa Indonesia, assertion akhir
  hanya `Email` terlihat. TP untuk substansi judul-vs-assertion, tetapi
  kalimat finding "tidak ada verifikasi user berhasil logout" terlalu
  kuat — `Email` terlihat adalah bukti logout ke halaman login.

## Missed yang terlihat dari diff (contoh, bukan detection rate)

- 501!775: `const loginResult = await loginToWinDigitalNeoWithOTP(page)`
  lalu `expect(loginResult).not.toBeNull()`, padahal helper pada head
  return `Promise<void>` — assertion vacuous, tidak ditandai.
- 501!779: beberapa `.first()` pada locator aksi/assertion (toast,
  tooltip kuota, `tbody tr`.first(), columnheader `.first()`) tidak
  ditandai R15, sementara pola sama ditandai di 501!775 — inkonsistensi
  cakupan R15.

Detection/coverage/missed-defect rate tetap **UNMEASURED** tanpa ground
truth independen penuh atas 9 diff.

## Kesimpulan adjudikasi

Presisi organik v1.5.21 pada kohort ini **106/131 = 80,9%**, ditarik turun
satu pola FP yang sudah dikenal (R9 Cucumber, 25/25 FP) dan didominasi
satu rule gaya berpresisi benar (R28, 87 TP). BLOCKER/WARNING kecil
(1/1, 2/2) — denominator terlalu kecil untuk klaim severity.
Target findings 131/50 tercapai, target MR 9/10 belum. Bukan PASS/GO;
validasi final Samuel.
