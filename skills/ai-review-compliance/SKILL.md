---
name: ai-review-compliance
description: Memastikan code yang di-generate mematuhi rule AI review (R1-R21) sehingga minim feedback dari AI reviewer. Gunakan saat generate test code baru, modify existing test code, atau review code sendiri sebelum commit.
version: 1.0.0
last_updated: 2026-12-08
status: Belum divalidasi Samuel
priority: P0
validated_by: Samuel
---

# AI Review Compliance

Skill ini memastikan code yang di-generate mematuhi rule AI review (R1-R21) sehingga minim feedback dari AI reviewer.

## Kapan Dipakai / Kapan Gunakan Skill Ini

- Generate test code baru (API, Web, Performance)
- Modify existing test code
- Review code sendiri sebelum commit
- Agent lain minta "buat code yang compliant dengan AI review"

## Kapan TIDAK Dipakai

- Saat perlu generate dokumen (Test Plan, SIT Report, UAT) — gunakan `test-plan-doc`, `test-reporting`, atau `uat-doc`
- Saat perlu generate skenario QATM — gunakan `qatm-content-generator`
- Saat perlu review application code (bukan test code) — gunakan `qa-application-review`
- Saat perlu validasi skill lain — gunakan `qa-skills-testing`

## Rule AI Review (R1-R21)

### R1: Shared Data Mutation
**SUGGESTION** untuk test yang mengubah data bersama di QA.
- ✅ Jelaskan identitas data, isolasi, dan cleanup
- ❌ Jangan menaikkan severity hanya karena shared mutation

### R2: TC ID dan Variasi Scenario
- ✅ Variasi data untuk 1 business TC boleh pakai ID sama dengan judul berbeda
- ✅ Business TC berbeda harus pakai ID berbeda (ikuti QATM)
- 🟡 WARNING hanya jika konflik mapping terbukti
- ❌ Jangan mengarang ID baru

### R3/R14: Evidence Wajib
Setiap MR wajib punya bagian evidence:
- Command yang dijalankan
- Scope/scenario yang di-test
- Hasil (passed/failed/skipped)
- Commit yang diuji
- Screenshot/report

**Severity:**
- 🟡 WARNING jika evidence kurang lengkap
- 🔴 BLOCKER jika perubahan shared helper belum dieksekusi

### R4/R5: Execution Tag
- ✅ Istilah yang dipakai: "execution tag" (bukan "daily tag")
- ✅ Source of truth: Automation Contract QA Platform
- 🔴 BLOCKER jika:
  - Tag `@e2e`/`@regression` hilang tapi test adalah kontrak utama
  - Tag tidak match dengan scope yang di-test (mis. test API di-tag `@web`)
  - Execution tag diperlukan untuk pipeline selection tapi tidak ada
- 🟢 SUGGESTION jika:
  - Tag ada tapi naming tidak konsisten (mis. `@E2E` vs `@e2e`)
  - Tag optional untuk test yang bukan kontrak utama
  - Registry tidak tersedia
- ❌ Jangan menebak prefix dari folder
- ❌ Jangan paksa literal "daily" pada semua scenario

### R6: Performance Sizing
**SUGGESTION** untuk:
- VU, target RPS, threshold, think time tanpa pengukuran/kontrak
- Target workload dan threshold minimum yang berbeda

❌ Jangan:
- Menurunkan VU hanya demi keseragaman
- Mengganti arrival-rate dengan VU stages hanya untuk match peer
- Klaim memory leak tanpa inspect generator lifecycle

### R7: DRY dan Scenario Panjang
- 🟢 SUGGESTION untuk setup/payload/helper berulang
- 🟡 WARNING jika:
  - Naming convention violation menyebabkan ambiguity atau bug (mis. `baseUrl` vs `base_url` di file yang sama)
  - Formatting error menyebabkan parse failure atau lint error
  - Inconsistent naming di test suite yang sama (3+ file)
  - Boilerplate diulang 3+ kali
  - 50+ lines duplikasi yang bisa di-eliminate dengan helper
- 🟢 SUGGESTION jika:
  - Minor naming inconsistency tanpa dampak functional
  - Formatting cosmetic (spacing, indentation) yang tidak affect execution
  - Single file dengan naming yang bisa di-improve

### R8: JSON Schema tanpa Required
**SUGGESTION** sampai kontrak field wajib terbukti.
- ❌ Jangan menambah required berdasarkan tebakan
- ❌ Jangan melemahkan constraint yang valid

### R9: Kosmetik
**SUGGESTION inline** untuk:
- Format, grammar, komentar
- Return type, scope judul
- Konsistensi path

✅ Valid syntax tidak boleh disebut syntax error
❌ Klaim lint butuh aturan lint repo yang nyata

### R10: ENV Naming
- ✅ Prefix mengikuti jenis data + nama modul jelas
- 🟢 SUGGESTION untuk concern penamaan
- ❌ Jangan paksa ACCOUNT_ untuk device ID atau non-account data
- ✅ Periksa mekanisme env/Sheets/core getter sebelum minta key baru

### R11: Exact Error Message
**SUGGESTION** — author memilih exact vs substring sesuai kontrak.

### R12: Lifecycle Komentar
Saat rerun:
- ✅ Revalidasi terhadap source terbaru
- ✅ Resolve temuan yang sudah diperbaiki
- ✅ Pertahankan temuan valid
- ❌ Jangan simpulkan semua temuan lama fixed dari output model kosong
- ✅ Severity summary dan inline harus sama
- ✅ Jaga thread yang berisi diskusi manusia

### R13: Risiko Hipotetis
❌ Abaikan risiko yang hanya muncul jika kode berubah di masa depan.
✅ Config null yang aman pada semua method yang dipakai sekarang = abaikan.

### R15: Keunikan Locator
**WARNING** untuk locator yang belum dibuktikan unik.
- ✅ Suggestion harus membuktikan keunikan atau persempit scope
- ❌ Jangan otomatis tambah `.first()` sebagai solusi
- ✅ Bedakan "belum terverifikasi" dengan "strict-mode error sudah terjadi"
- ✅ **Exception — first-row visibility/snapshot:** `.first()` **boleh** dipakai untuk cek visibility atau snapshot baris pertama tabel (bukan untuk action locator). Marker `// first-row-allow` bisa dipakai untuk menandakan ini intentional.
  - ✅ `await expect(page.locator('.row').first()).toBeVisible()` — OK untuk visibility check
  - ✅ `const firstRowText = await page.locator('.row').first().innerText()` — OK untuk snapshot
  - ❌ `await page.locator('.row').first().click()` — WARNING, action locator harus unik

### R16: Helper Tidak Terlihat
**SUGGESTION** untuk author verifikasi.
- ✅ AI harus coba trace implementasi dan export
- ❌ Jangan nyatakan method hilang hanya karena context tidak memuatnya

### R17: Assertion Vacuous
**WARNING** jika tujuan bisnis scenario belum dibuktikan assertion lain.
**SUGGESTION** jika assertion lain sudah membuktikannya.

✅ Baca seluruh scenario dan helper sebelum menilai
❌ Status code/schema saja belum tentu membuktikan perilaku filter/permission/status change

### R18: Default Timeout dalam Helper
**WARNING** untuk setiap perubahan default timeout page di tengah helper.
✅ Suggestion timeout per aksi jika kebutuhan panjang hanya untuk aksi tertentu.

### R19: Snapshot Assertion
**SUGGESTION** untuk count/text snapshot vs web-first assertion.
**WARNING** jika race condition atau flakiness terbukti.
- ✅ **Exception — payment/processing context:** Snapshot quota via `innerText`/`textContent` setelah proses payment atau operasi yang membutuhkan waktu lama **boleh** dipakai bila:
  1. Ada marker eksplisit (mis. `// speed-check-allow`) yang menandakan ini intentional
  2. Snapshot dilakukan setelah proses selesai (bukan saat loading)
  3. Ada assertion web-final setelah snapshot yang membuktikan hasil akhir
  - ✅ `await page.waitForTimeout(3000); const quota = await page.locator('.quota').innerText();` dengan marker `speed-check-allow` dan assertion akhir — OK
  - ❌ `await page.waitForTimeout(5000); expect(await page.locator('.status').innerText()).toBe('success');` tanpa marker dan tanpa assertion web-final — SUGGESTION

### R20: Popup Opsional
**SUGGESTION** untuk verifikasi sifat popup.
**WARNING** jika popup terbukti opsional dan klik langsung menyebabkan kegagalan.

### R21: Keyword Schema Tidak Sesuai Tipe
**WARNING** jika constraint terbukti tidak efektif.
Contoh: type string pakai `minimum` untuk batasi panjang.
✅ Nilai pengganti tetap ikuti kontrak
❌ Jangan menebak `minLength` hanya dari angka yang terlihat

### Thread.sleep / Polling dengan Deadline
- `Thread.sleep()` di Java/API test **boleh** bila merupakan polling loop dengan deadline dan assertion (mis. `while (elapsed < timeout) { check(); if (ok) break; sleep(pollInterval); }` dengan `AssertionError` bila timeout). Ini bukan hardcoded delay — ini polling.
- **Hardcoded `Thread.sleep()` tanpa polling loop** = SUGGESTION untuk diganti dengan wait condition atau assertion.

### Diff Besar yang Dipotong (Truncated Diff)
- Bila diff terlalu besar dan reviewer memotong beberapa file (low-signal atau terlalu besar), reviewer **WAJIB**:
  1. Mencantumkan daftar file yang **tidak di-review** secara eksplisit di review output
  2. Merekomendasikan split MR atau re-review terpisah untuk file yang dipotong
  3. **TIDAK** mengklaim full coverage bila ada file yang tidak di-review
- Contoh format: `> ℹ️ MR besar: diff direview dalam 2 bagian. Diff dipotong: file-a.json, file-b.json. File ini tidak di-review.`

### Stale Rules / Re-review Setelah Pin Naik
- Bila QA rules version di review **lebih lama** dari version yang di-pin di repo, review tersebut **STALE**.
- Reviewer atau pipeline **HARUS** trigger re-review dengan rules version terbaru bila:
  1. Pin version naik (mis. dari v0.3.0 ke v0.6.0)
  2. MR masih open dan belum merged
- Review stale tidak bisa dijadikan acuan compliance — temuan mungkin tidak mengikuti rule terbaru.

### Exception Marker untuk Pattern yang Diizinkan
- Beberapa pattern yang biasanya di-flag bisa di-izinkan dengan **marker eksplisit** di komentar:
  - `// speed-check-allow` — untuk `waitForTimeout` di payment/processing context (R19)
  - `// first-row-allow` — untuk `.first()` pada visibility/snapshot check (R15)
- Marker harus di baris yang sama atau baris sebelumnya dari pattern yang di-izinkan.
- Reviewer **TIDAK** perlu flag pattern yang punya marker, tapi tetap bisa SUGGESTION untuk verifikasi.

### Error Scope yang Menghentikan Eksekusi
🔴 BLOCKER untuk kesalahan scope terbukti yang menghentikan jalur eksekusi.
✅ Playwright mentransformasi TypeScript tanpa type check
✅ Test bisa mulai, lalu ReferenceError ketika variabel tak terdefinisi dieksekusi
✅ Jelaskan tahap kegagalan secara tepat

## Gap Disclosure

**What this skill CAN enforce:**
- Code-level rules (R1-R21, CODE-QUAL-*, AUTO-CONT-*) via MR AI review and `review.py` self-check
- Pattern-based checks: hardcoded URLs, vacuous assertions, generic locators, boilerplate

**What this skill CANNOT enforce:**
- Application-level rules (QA-PRD-002, QA-PRD-004, QA-SEC-001..005) — these require access to application code, not test code
- AI review focuses on test code quality, not application architecture

**For application-level rules:**  
Use the workaround methodology in [`test/WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md):
- QA-PRD-002: Static analysis + schema validation
- QA-PRD-004: Static analysis + pattern detection
- QA-SEC-001..005: Static analysis + SAST (not yet installed; requires approval)

**SAST enforcement (SonarQube, CodeQL):**  
NOT yet installed in the pipeline. The workaround is a manual/agent-based alternative. Full SAST integration requires approval and setup.

Setiap review HARUS cek apakah perubahan mengikuti prinsip ini:

### 1. Centralized Config
✅ Environment, credentials, URLs, timeouts, constants dari satu sumber config
❌ Bukan scattered literals

**Severity:**
- 🟡 WARNING jika menyebabkan maintainability issues atau environment-specific failures
- 🟢 SUGGESTION untuk kasus minor tanpa dampak terbukti

### 2. Clean & Simple
✅ Prefer readable, direct flow
❌ Hindari unnecessary abstraction, nested branching, clever code, over-engineering

### 3. DRY
❌ Hindari repeated logic, steps, constants, validation, copy-pasted helper

**Severity:**
- 🟡 WARNING jika boilerplate diulang 3+ kali atau 50+ lines duplikasi
- 🟢 SUGGESTION untuk kasus minor

### 4. Easy to Manage
✅ Maintainable oleh tim QA, easy to update, scoped ke module/layer yang tepat

### 5. Easy to Debug
✅ Mudah di-trace dan di-debug

### 6. Standard Patterns
✅ Ikuti pola standar yang sudah ada

## Langkah Kerja

1. **Baca Policy Review** — Pahami R1-R21 dan 6 Core Principles
2. **Baca Code yang Akan Di-review** — Identifikasi test file, helper, dan shared data
3. **Periksa per Kategori** — Execution & Tags, Evidence, Assertion, Locator, Code Quality, Schema, Error Handling
4. **Self-Check** — Gunakan checklist sebelum submit
5. **Klasifikasi Temuan** — BLOCKER/WARNING/SUGGESTION sesuai severity
6. **Berikan Rekomendasi** — Sertakan contoh perbaikan (before/after)

## Checklist Sebelum Submit Code

Sebelum commit, pastikan:

### Execution & Tags
- [ ] Execution tag sudah sesuai Automation Contract
- [ ] Tag tidak hilang atau mismatch dengan kontrak
- [ ] Jika registry tidak tersedia, sudah verifikasi manual

### Evidence
- [ ] Evidence section sudah diisi (command, scope, hasil, commit, screenshot)
- [ ] Jika ubah shared helper, sudah execute dan dokumentasi
- [ ] Screenshot menunjukkan scope dan hasil yang relevan

### Assertion & Validation
- [ ] Assertion membuktikan tujuan bisnis scenario (bukan vacuous)
- [ ] Baca seluruh scenario dan helper sebelum menilai assertion cukup
- [ ] Status code/schema saja tidak cukup untuk prove filter/permission/status change

### Locator & Selectors
- [ ] Locator sudah dibuktikan unik (atau scope dipersempit)
- [ ] Tidak otomatis pakai `.first()` tanpa bukti
- [ ] Tidak pakai koordinat absolut jika bisa pakai selector

### Code Quality
- [ ] Tidak ada boilerplate yang diulang 3+ kali
- [ ] Tidak ada 50+ lines duplikasi yang bisa jadi helper
- [ ] URLs, credentials, timeouts dari centralized config (bukan hardcoded)
- [ ] Clean & simple — tidak over-engineering

### Schema & Validation
- [ ] JSON schema required fields sesuai kontrak (bukan tebakan)
- [ ] Keyword schema sesuai tipe field (string pakai minLength, bukan minimum)
- [ ] Constraint schema efektif dan terbukti

### Error Handling
- [ ] Tidak ada scope error yang menghentikan eksekusi
- [ ] ReferenceError sudah diantisipasi (variabel terdefinisi sebelum dipakai)
- [ ] Retry loop tidak menyebabkan duplikasi side-effect

### Documentation
- [ ] Komentar jelas dan tidak dead code
- [ ] Skip/fixme punya alasan jelas
- [ ] Test yang ready tapi ada bug aplikasi tetap run (tidak di-skip)

## Contoh Good vs Bad Practices

### ❌ BAD: Hardcoded URL
```typescript
const response = await page.request.get('https://api.staging.example.com/v1/users');
```

### ✅ GOOD: Centralized Config
```typescript
const baseUrl = process.env.BASE_URL_API;
const response = await page.request.get(`${baseUrl}/v1/users`);
```

---

### ❌ BAD: Vacuous Assertion
```typescript
test('User can login', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  // Tidak ada assertion — test selalu pass!
});
```

### ✅ GOOD: Meaningful Assertion
```typescript
test('User can login', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
  await expect(page.locator('h1')).toHaveText('Welcome');
});
```

---

### ❌ BAD: Locator Not Proven Unique
```typescript
await page.locator('.submit-button').click(); // Mungkin ada banyak .submit-button
```

### ✅ GOOD: Unique Locator
```typescript
await page.locator('form#login button[type="submit"]').click();
// atau
await page.getByRole('button', { name: 'Login' }).click();
```

---

### ❌ BAD: Boilerplate Diulang
```typescript
test('Test 1', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
  // ... actual test logic
});

test('Test 2', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
  // ... actual test logic
});
```

### ✅ GOOD: Helper Function
```typescript
async function login(page: Page) {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
}

test('Test 1', async ({ page }) => {
  await login(page);
  // ... actual test logic
});

test('Test 2', async ({ page }) => {
  await login(page);
  // ... actual test logic
});
```

---

### ❌ BAD: Schema Constraint Tidak Sesuai Tipe
```json
{
  "type": "string",
  "minimum": 5  // ❌ minimum untuk number, bukan string
}
```

### ✅ GOOD: Schema Constraint Sesuai Tipe
```json
{
  "type": "string",
  "minLength": 5  // ✅ minLength untuk string
}
```

---

### ❌ BAD: Retry Loop dengan Side-Effect
```typescript
for (let i = 0; i < 3; i++) {
  try {
    await page.click('button.submit');
    await expect(page.locator('.success')).toBeVisible();
    break;
  } catch {
    // ❌ Jika click berhasil tapi expect gagal, loop ulang → click lagi → duplikasi data!
  }
}
```

### ✅ GOOD: Retry Hanya pada Check, Bukan Side-Effect
```typescript
// Retry hanya pada check, tidak pada side-effect
await expect(async () => {
  const isVisible = await page.locator('.success').isVisible();
  expect(isVisible).toBeTruthy();
}).toPass({ timeout: 5000 });
```

---

### ❌ BAD: Execution Tag Tidak Sesuai Kontrak
```typescript
// ❌ Path: tests/cots/telkom-group/
// ❌ Tag: @cots-automationPortal-daily-staging
// Mismatch antara folder dan tag!
```

### ✅ GOOD: Execution Tag Sesuai Kontrak
```typescript
// ✅ Path: tests/cots/telkom-group/
// ✅ Tag: @cots-telkomGroup-daily-staging
// Sesuai Automation Contract
```

## Standar yang Ditegakkan Skill Ini

Skill ini menegakkan 21 rule AI review (R1-R21) yang hidup di `rules/review-checklist/r01-r21-review-policy.md` sebagai single source of truth. Rule ini mencakup:

- **Data & Test Isolation**: R1 (shared data mutation), R2 (TC ID)
- **Evidence & Documentation**: R3/R14 (evidence wajib), R12 (lifecycle komentar)
- **Execution & Tags**: R4/R5 (execution tag), R10 (ENV naming)
- **Code Quality**: R7 (DRY), R9 (kosmetik), R13 (risiko hipotetis)
- **Assertions & Validation**: R8 (JSON schema), R11 (error message), R17 (vacuous assertion), R19 (snapshot), R21 (keyword schema)
- **Locators & Selectors**: R15 (keunikan locator)
- **Helpers & Patterns**: R6 (performance sizing), R16 (helper tidak terlihat), R18 (default timeout), R20 (popup opsional)

Skill ini juga menegakkan 6 Core Principles:
1. Centralized Config
2. Clean & Simple
3. DRY
4. Easy to Manage
5. Easy to Debug
6. Standard Patterns

## Self-Check CLI: review.py

Skill ini menyediakan CLI `scripts/review.py` untuk memeriksa file test secara lokal sebelum MR.

### Cara Pakai

```bash
# Periksa file atau direktori
python3 scripts/review.py --self <path-ke-file-atau-direktori>

# Periksa file-file yang ada di diff/patch
python3 scripts/review.py --diff <file-diff>

# Output JSON
python3 scripts/review.py --self <path> --json

# Ringkasan singkat
python3 scripts/review.py --self <path> --quiet
```

### Exit Code

- **0** — tidak ada BLOCKER
- **1** — ada BLOCKER atau error input (path tidak ditemukan, dll)
- **2** — error parsing argumen

### Apa yang Diperiksa

Skrip melakukan pemeriksaan berbasis pola:
- Hardcoded URL dan kredensial (R10)
- Test tanpa pemanggilan assertion yang dikenali (R17)
- Locator kelas generik yang mungkin tidak unik (R15)
- Pola `@daily` tertentu (R4)
- Blok kode berulang (R7)
- Test dengan banyak aksi tanpa `test.step()` (SUGGESTION)

**Catatan:** Ini pemeriksaan pola, bukan validasi menyeluruh terhadap semua aturan R1-R21 atau Automation Contract.

### Contoh Output (--quiet)

```text
BLOCKER: 0, WARNING: 1, SUGGESTION: 0
```

## Detail Skill

### Siapa Pengguna

| Pengguna | Fungsi skill ini untuk mereka |
|----------|------------------------------|
| QA Engineer (automation) | Menulis test code yang lolos AI review pertama kali — minim BLOCKER/WARNING |
| QA Lead | Memastikan standard code quality diterapkan konsisten di seluruh tim |
| Developer yang menulis test | Referensi cepat rule yang harus dipatuhi sebelum commit |
| Agent lain | Skill ini dipanggil agent lain saat diminta "buat code yang compliant dengan AI review" |

### Input — Apa yang Dibutuhkan

| Input | Wajib/Opsional | Sumber |
|-------|---------------|--------|
| File test code (`.spec.ts`, `.test.ts`, `.js`) | Wajib | User atau agent lain |
| Automation Contract (untuk R4/R5 execution tag) | Wajib untuk verifikasi tag | QA Dashboard Config tab |
| Repo rules (lint config, tsconfig) | Opsional | Root repo |
| Environment variables yang tersedia | Opsional — untuk verifikasi R10 | `.env`, Google Sheet |

### Workflow — Langkah Detail

1. **Baca rule policy**: `rules/review-checklist/r01-r21-review-policy.md` sebagai single source of truth
2. **Baca code target**: file test yang akan di-review
3. **Periksa per kategori rule**:
   - Data & Test Isolation (R1, R2)
   - Evidence & Documentation (R3/R14, R12)
   - Execution & Tags (R4/R5, R10)
   - Code Quality (R7, R9, R13)
   - Assertions & Validation (R8, R11, R17, R19, R21)
   - Locators & Selectors (R15)
   - Helpers & Patterns (R6, R16, R18, R20)
4. **Jalankan self-check** (opsional): `python3 scripts/review.py --self <path>`
5. **Klasifikasi temuan**: BLOCKER → WARNING → SUGGESTION
6. **Berikan rekomendasi perbaikan**: apa yang salah, mengapa, bagaimana memperbaikinya

### Output — Apa yang Dihasilkan

| Output | Format |
|--------|--------|
| Daftar temuan per rule | BLOCKER/WARNING/SUGGESTION + deskripsi + saran perbaikan |
| Ringkasan severity | `BLOCKER: X, WARNING: Y, SUGGESTION: Z` |
| Rekomendasi perbaikan | Kode sebelum vs sesudah (jika relevan) |

### Contoh Hasil

**Review positif (code compliant):**
```text
BLOCKER: 0, WARNING: 0, SUGGESTION: 2
SUGGESTION: R7 — login helper diulang 2x, bisa diekstrak ke function (minor)
SUGGESTION: R9 — gunakan test.step() untuk grouping langkah (kosmetik)
```

**Review negatif (code perlu perbaikan):**
```text
BLOCKER: 1, WARNING: 2, SUGGESTION: 0
BLOCKER: R4 — execution tag @cots-automationPortal-daily-staging tidak sesuai Automation Contract (seharusnya @cots-telkomGroup-daily-staging)
WARNING: R17 — assertion hanya cek status code, tidak membuktikan filter berfungsi
WARNING: R15 — locator '.submit-button' mungkin tidak unik, gunakan getByRole('button', { name: 'Submit' })
```

### Batasan

| Batasan | Keterangan |
|---------|-----------|
| Pattern matching, bukan semantic | `review.py` hanya cek pola — tidak bisa verifikasi semua R1-R21 secara semantic |
| Tidak mengakses Automation Contract | Verifikasi R4/R5 bergantung pada kontrak yang diberikan user/agent |
| Tidak menjalankan test | Skill ini review statis — tidak mengeksekusi test untuk verifikasi |
| Bukan pengganti AI reviewer | Skill ini untuk pre-check sebelum MR, bukan pengganti AI reviewer di pipeline |

### Pemetaan ke Template & Referensi

| Komponen Skill | Template/Referensi | Lokasi |
|---------------|-------------------|--------|
| 21 Rule (R1-R21) | `r01-r21-review-policy.md` | `rules/review-checklist/` |
| Review scope | `review-scope.md` | `rules/review-checklist/` |
| Self-check CLI | `review.py` | `scripts/` |
| API automation prompt | `ai_mr_api_automation_prompt.md` | `api-test-core/ai-prompt/mr/` |
| Web automation prompt | `ai_mr_web_automation_prompt.md` | `web-test-core/ai-prompt/mr/` |
| K6 performance prompt | `ai_mr_k6_performance_prompt.md` | `api-test-core/ai-prompt/mr/` |
| Automation Contract (tags) | QATM Config tab | QA Dashboard |

## References

- `rules/review-checklist/r01-r21-review-policy.md` — Single source of truth untuk R1-R21
- `rules/review-checklist/review-scope.md` — Rule REVIEW SCOPE (hanya review diff saat ini)
- `scripts/review.py` — CLI self-check untuk pemeriksaan lokal
- Prompt files:
  - `api-test-core/ai-prompt/mr/ai_mr_api_automation_prompt.md`
  - `web-test-core/ai-prompt/mr/ai_mr_web_automation_prompt.md`
  - `api-test-core/ai-prompt/mr/ai_mr_k6_performance_prompt.md`
