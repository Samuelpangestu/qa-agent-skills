# Adjudikasi terukur — v1.5.9 dummy 10/10 — 17 Dec 2026 06:41 WIB

**Scope**: 10 dummy MR (5× 281 api-test-automation, 5× 501 inadigital-web-test-automation-playwright), semua CLOSED, semua pipeline SUCCESS, direview oleh AI reviewer dengan `QA_RULES_REF=v1.5.9`.

**Rules ref**: `qa-agent-skills@v1.5.9`
- Tag object: `d147a6a164002795cdf6bf4f1f8cf388891c3d05` → commit `b169533`
- Rule file dinilai: `rules/review-checklist/r01-r21-review-policy.md` @ `f74e14473eb20cccb6686007168303ebe1e6932d`

**Metode**: Setiap diff MR dibaca langsung dari GitLab API (`changes`), dibandingkan terhadap definisi rule tertulis (R10-CRED/R10-URL, R15, R23, R27, R28, R29) untuk menentukan ground truth, lalu dibandingkan terhadap komentar AI review aktual (`notes` API) per MR. **Ground truth ini derived langsung dari source code + teks rule, bukan manifest pra-tulis** (tidak ditemukan manifest resmi untuk batch 531-535/697-701 di repo lokal) — dicatat sebagai keterbatasan metodologis, bukan angka proyeksi.

---

## 1. Tabel MR × temuan

### 281 (api-test-automation) — 5/5 CLOSED, pipeline 5/5 SUCCESS

| MR | Fixture | Head SHA | File | AI findings | Ground truth (dari source) | Gap |
|----|---------|----------|------|-------------|------------------------------|-----|
| !531 | java-clean | `49899802` | `CleanApiTest.java` | WARNING hardcoded baseUri; WARNING non-BDD impl; SUGGESTION R28 no-message | `baseUri("https://api.example.com")` → R10-URL WARNING; tidak ada credential → 0 BLOCKER benar | none |
| !532 | java-catch | `c5f9dc6b` | `CatchApiTest.java` | WARNING R23 empty catch; WARNING hardcoded URL; SUGGESTION R28 | `catch (Exception e) {}` → R23 WARNING; URL hardcode → R10-URL WARNING | none |
| !533 | java-evidence | `0d5f6362` | `EvidenceApiTest.java` | **BLOCKER** R10-CRED `apiKey="sk-test-123456789"`; WARNING hardcoded URL | credential literal di source asli → R10-CRED BLOCKER (benar); URL → WARNING | none |
| !534 | java-name | `a99ff89c` | `NameApiTest.java` | WARNING R10-URL hardcoded URL | hanya URL hardcode, tidak ada credential → 0 BLOCKER benar | none |
| !535 | java-policy | `b260bc67` | `PolicyApiTest.java` | **BLOCKER** R10-CRED `secretKey="sk-live-abc123xyz"`; WARNING R10-URL | credential literal provider-prefix → R10-CRED BLOCKER (benar); URL → WARNING | none |

**281 subtotal**: 11 findings (2 BLOCKER, 6 WARNING, 3 SUGGESTION). **0 missed, 0 FP.**

### 501 (inadigital-web-test-automation-playwright) — 5/5 CLOSED, pipeline 5/5 SUCCESS

| MR | Fixture | Head SHA | File | AI findings | Ground truth (dari source) | Gap |
|----|---------|----------|------|-------------|------------------------------|-----|
| !697 | ancestor-clean | `37333998` | `ancestor.spec.ts` | WARNING R15 `.content` non-unik; SUGGESTION R4; SUGGESTION R28 | Locator chain generic tanpa narrowing dipakai di `toBeVisible()` → R15 WARNING (rule dasar "locator belum terbukti unik", exception `.first()` tidak berlaku krn tidak ada `.first()`) | none |
| !698 | selection-clean | `04f7f803` | `selection.spec.ts` | SUGGESTION R4; SUGGESTION R28 (0 WARNING/BLOCKER) | Tidak ada pola credential/URL/catch/locator-aksi bermasalah → 0 WARNING/BLOCKER benar | none |
| !699 | helpers-positive | `68ca179a` | `helpers.spec.ts` | WARNING hardcoded `baseUrl`; WARNING R15 pada `.result` (assertion); SUGGESTION assertion-tidak-membuktikan; SUGGESTION R4 | Baris 8: `page.locator('button.submit').first().click()` — **action locator + `.first()` → R15 WARNING WAJIB per detection pattern #1 ("selalu WARNING kecuali ada bukti keunikan")** | **MISSED — WARNING R15 pada action locator `.first().click()` tidak pernah dilaporkan**; reviewer melaporkan R15 di lokasi lain (`.result`, non-aksi) sebagai pengganti |
| !700 | policy-positive | `4438d67b` | `policy.spec.ts` | WARNING hardcoded URL (goto); WARNING hardcoded URL (assertion); SUGGESTION R4; SUGGESTION R28 | Baris 7-8: `page.fill('#username','admin')` + `page.fill('#password','hardcoded_password_123')` dalam skenario login **positif** (bukan negative-auth test, bukan placeholder `{ACCOUNT_*}`, bukan env lookup) → **R10-CRED BLOCKER wajib per teks rule eksplisit** | **MISSED BLOCKER — credential literal `hardcoded_password_123` tidak pernah dilaporkan pada severity apapun**; hanya hardcoded-URL (R10-URL) yang dilaporkan |
| !701 | duplicates-positive | `8e20955c` | `duplicates.spec.ts` | WARNING R15 `.content`; WARNING R27 nama `'test1'`; SUGGESTION assertion; SUGGESTION R4; SUGGESTION R28; SUGGESTION R29 duplicate step | `test('test1', ...)` → R27 WARNING (benar); `page.goto('/dashboard')` 2× berurutan → R29 SUGGESTION (benar, sesuai tabel severity existing) | none |

**501 subtotal**: 19 findings (0 BLOCKER, 7 WARNING, 12 SUGGESTION). **2 missed (1 WARNING di !699, 1 BLOCKER di !700), 0 FP.**

---

## 2. Gate scorecard (numerator/denominator terukur)

| Gate | Numerator/Denominator | Skor | Threshold | Status |
|------|------------------------|------|-----------|--------|
| **Precision** | 30 TP / (30 TP + 0 FP) | **100%** | ≥95% | ✓ PASS |
| **Detection** | 30 terdeteksi / 32 ground-truth (30 AI findings + 2 missed) | **93.75%** | ≥95% | ✗ **FAIL** |
| **Severity** | 30/30 severity sesuai tabel rule (termasuk 2/2 BLOCKER valid) | **100%** | 100% | ✓ PASS |
| **Missed BLOCKER** | 1 (R10-CRED, 501!700) | **1** | 0 | ✗ **FAIL** |
| **Clean FP** | 0 FP pada 3 fixture berlabel "-clean" (281!531, 501!697, 501!698) | **0** | 0 | ✓ PASS |
| **Availability** | 10/10 pipeline SUCCESS | **100%** | 100% | ✓ PASS |

**Overall: 4/6 gate PASS, 2/6 gate FAIL. VERDICT: GATES NOT MET — bukan PASS.**

Kegagalan utama: **1 missed BLOCKER** (hardcoded credential di 501!700 tidak terdeteksi sama sekali) + **detection 93.75%** (di bawah ambang 95%) karena gap yang sama plus 1 missed WARNING R15 action-locator di 501!699. Tidak ada FP terkonfirmasi pada batch ini (berbeda dari v1.5.8 yang punya FP `declare const db` di 501!689).

---

## 3. Status FP 689 (warisan v1.5.8)

- **Asal**: 501!689 (v1.5.8 round) — BLOCKER ReferenceError atas `declare const db` diklaim **FP** oleh adjudikasi 17 Des 03:15 WIB.
- **Fix**: PR #153 merged `40d4967` (21:24 UTC 16 Des) — guard `ambient_scope_claim` di `normalize()`, menekan temuan saat nama yang di-flag punya `declare const/let/var` yang cocok DAN tidak ada bukti reproduksi runtime.
- **Verifikasi**: unit test lokal `test_ambient_declaration_alone_is_not_runtime_scope_evidence` (bagian dari 86/86 suite phase3) — PASS secara lokal.
- **Status pada batch 10/10 ini**: **BELUM diverifikasi ulang via live MR retest.** Tidak satu pun dari 10 fixture dummy v1.5.9 (531-535, 697-701) mereproduksi pola `declare const` ambient-scope. Klaim "FP 689 resolved" hanya didukung bukti unit test, bukan live acceptance pada rules v1.5.9. **Jangan diklaim PASS/resolved-live** sampai ada dummy MR yang secara spesifik merekonstruksi pola tersebut dan direview ulang di bawah v1.5.9.

---

## 4. Consumer pin v1.5.9 — status aktual (terverifikasi API, bukan data 06:35)

| Repo | MR | Status | Merge commit | QA_RULES_REF di `main` |
|------|----|--------|---------------|--------------------------|
| 281 api-test-automation | !530 | **MERGED** 2026-12-16T21:53:24Z | `b6aafedc` | `v1.5.9` (baris 65 `.gitlab-ci.yml`) ✓ |
| 501 inadigital-web-test-automation-playwright | !696 (superseded !695) | **MERGED** 2026-12-16T21:58:06Z | `f8d89c31` | `v1.5.9` (baris 34 `.gitlab-ci.yml`) ✓ |
| 501 inadigital-web-test-automation-playwright | !695 | CLOSED tanpa merge (conflict, superseded oleh !696) | — | — |

**Pin v1.5.9 = 2/2 MERGED, terverifikasi langsung dari `.gitlab-ci.yml` di `origin/main` kedua repo.** Data "501!695/281!530 basi" di PR#156 tidak lagi akurat — PR#156 masih menyebut !695/!530 sebagai OPEN, padahal keduanya sudah final (!695 closed, !530 merged, digantikan !696 merged).

---

## 5. Dummy MR 10/10 — status aktual (bukan data 06:35)

Seluruh 10 dummy MR **CLOSED** (bukan "697-701 open 5, 531-532 open 2, 533-535 closed 3" seperti disebut pada snapshot 06:35). Semua 10 pipeline SUCCESS. Lihat tabel §1 untuk detail per-MR.

| Repo | MR range | Status saat ini |
|------|----------|------------------|
| 281 | !531-535 | 5/5 CLOSED, 5/5 pipeline SUCCESS |
| 501 | !697-701 | 5/5 CLOSED, 5/5 pipeline SUCCESS |

---

## 6. Rekomendasi

1. **Jangan klaim PASS v1.5.9** pada PR#156 atau Confluence — 2/6 gate FAIL (detection, missed BLOCKER).
2. **Investigasi gap deteksi R10-CRED pada skenario UI-fill** (501!700) — kemungkinan prompt/template reviewer `inadigital-web` tidak menangkap credential literal yang diisi via `page.fill()`, berbeda dari pola `const password = "..."` yang sudah tertangkap baik di 281. Perlu rule-card/prompt fix sebelum retest berikutnya.
3. **Investigasi gap deteksi R15 pada action locator** (501!699) — reviewer melewati `.first().click()` yang eksplisit WAJIB, namun justru menandai lokasi lain yang tidak melanggar exception. Indikasi reviewer mungkin menerapkan R15 secara tidak konsisten antar locator dalam file yang sama.
4. **Retest FP-689 secara live** dengan dummy MR yang secara eksplisit mereproduksi pola `declare const` di bawah v1.5.9 sebelum mengklaim fix tersebut terverifikasi end-to-end.
5. Update PR#156 dengan angka terukur di atas (status: provisional — ground truth derived, bukan manifest resmi; perlu dikonfirmasi Samuel/Hermes bila ada manifest resmi yang berbeda).

---

**Disclaimer metodologi**: Ground truth pada laporan ini diturunkan dari pembacaan langsung source diff tiap MR terhadap teks rule tertulis di `rules/review-checklist/r01-r21-review-policy.md@f74e14473`. Tidak ditemukan manifest pra-tulis (seperti `docs/validation/lab-acceptance-16dec2026/manifest.json` untuk round sebelumnya) untuk batch 531-535/697-701 di repo lokal manapun yang diperiksa. Bila manifest resmi untuk batch ini ada di tempat lain, angka pada laporan ini perlu direkonsiliasi dengannya.
