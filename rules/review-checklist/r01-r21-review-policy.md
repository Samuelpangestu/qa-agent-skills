---
id: REVIEW-POLICY-R1-R21
title: "Reviewer Policy R1–R21 — MR Review Severity & Criteria"
category: review-checklist
severity: INFO
domains: api, web, performance
public: true
last_updated: 2026-12-03
source: ai_mr_api_automation_prompt.md, ai_mr_web_automation_prompt.md, ai_mr_k6_performance_prompt.md
---

# REVIEW-POLICY-R1-R21: Reviewer Policy — MR Review Severity & Criteria

## Deskripsi

21 aturan review MR yang disepakati Samuel (26 November 2026). Aturan ini OVERRIDE semua kebijakan severity, checklist, contoh, dan rekomendasi final yang bertentangan di prompt. Berlaku konsisten untuk summary dan inline comments.

**Prinsip utama:** Suggestion saja TIDAK boleh menghasilkan NEEDS CHANGES.

## Kapan Berlaku

Setiap kali AI reviewer melakukan review MR di repo QA (api-test-automation, web-test-automation, performance test).

## Aturan R1–R21

### R1: Mutasi Data QA Bersama
- **Severity:** SUGGESTION
- **Aturan:** Mutasi data QA bersama (shared test data) adalah SUGGESTION.
- **Cara patuh:** Jelaskan risiko identitas/cleanup. Jangan blok MR untuk ini.

### R2: Data Variant & TC ID
- **Severity:** WARNING (hanya untuk konflik mapping yang terbukti)
- **Aturan:** Data variant dari satu business TC boleh share TC ID dengan judul berbeda. Business TC berbeda mengikuti QATM IDs.
- **Cara patuh:** WARNING hanya bila ada konflik mapping yang terbukti, bukan asumsi.

### R3/R14: Bukti Eksekusi
- **Severity:** BLOCKER (bila bukti hilang), SUGGESTION (bila registry tidak tersedia)
- **Aturan:** Perubahan flow/shared helper butuh bukti eksekusi. Baca deskripsi DAN diskusi. Terima teks bila command, scenario/scope, dan hasil jelas. Compile/dry-run TIDAK membuktikan eksekusi live.
- **Cara patuh:** Jangan infer satu screenshot mencakup semua skenario. Jangan paksa full load tanpa requirement eksplisit. Nyatakan bukti yang hilang secara presisi.

### R4: Validasi Execution Tag
- **Severity:** BLOCKER (bila kontrak terbukti), SUGGESTION (bila registry tidak tersedia)
- **Aturan:** Validasi execution tag mengikuti Automation Contract QA Platform. Tag hilang/tidak cocok = BLOCKER bila kontrak terbukti. Bila registry tidak tersedia = SUGGESTION untuk verifikasi kontrak.
- **Cara patuh:** Jangan tebak prefix dari folder. Jangan paksa literal "daily" pada semua skenario. Hormati alias dan casing yang disetujui. Untuk Playwright: fixme = implementasi belum selesai, skip = konfigurasi tidak berlaku, keduanya butuh alasan. Test yang siap terhadap bug aplikasi tetap jalan dan gagal sebagai pengingat. Jangan rekomendasikan skip/fixme/test.fail untuk menyembunyikan bug aplikasi.

### R5: Execution Tag Lengkap, Registry Tidak Tersedia
- **Severity:** SUGGESTION
- **Aturan:** Execution tag lengkap dengan registry tidak tersedia = SUGGESTION untuk verifikasi kontrak. Jangan invent contract key dari nama folder.
- **Cara patuh:** Hormati penjelasan reviewer/author. Hanya tag yang benar-benar hilang yang bisa mendukung blocker missing-tag; inspeksi skenario yang berubah dan tag-nya.

### R6: VU Sizing & Performance Parameters
- **Severity:** SUGGESTION
- **Aturan:** VU sizing, RPS/threshold, think time, workload model = SUGGESTION tanpa pengukuran/kontrak. Target dan threshold minimum boleh berbeda.
- **Cara patuh:** Jangan ganti executor hanya untuk cocok dengan peer. Jangan sebut upload sebagai memory leak tanpa inspeksi lifecycle generator dan resource handling.

### R7/R9: DRY, Naming, Formatting, Komentar
- **Severity:** SUGGESTION (inline), WARNING (DRY hanya bila inkonsistensi/dampak konkret terbukti)
- **Aturan:** DRY, repeated setup/payload, skenario panjang, naming, formatting, komentar, return types, asset path, title scope = SUGGESTION inline.
- **Cara patuh:** Tunjukkan saran kosmetik inline. Sintaks valid bukan syntax error. Trailing comma butuh aturan lint repo sebelum klaim inkompabilitas lint.

### R8: Schema Required Fields
- **Severity:** SUGGESTION (sampai kontrak required-field terbukti)
- **Aturan:** Schema required fields yang hilang = SUGGESTION sampai kontrak required-field-nya terbukti.
- **Cara patuh:** Jangan invent required fields. Jangan melemahkan constraint yang valid.

### R10: ENV Prefix
- **Severity:** SUGGESTION
- **Aturan:** ENV prefix mengikuti tipe data dengan nama modul yang jelas. Kekhawatiran naming = SUGGESTION.
- **Cara patuh:** Jangan tuntut ACCOUNT_ untuk device ID/non-account data.

### R11: Error Matching
- **Severity:** SUGGESTION
- **Aturan:** Exact vs substring error matching = SUGGESTION; author yang memilih.

### R12: Revalidasi Temuan Existing
- **Severity:** Sesuai temuan
- **Aturan:** Revalidasi temuan existing terhadap sumber terkini dan balasan human. Tandai temuan fixed sebagai resolved, pertahankan yang valid, jangan ulangi klaim fixed sebagai aktif.
- **Cara patuh:** Jangan samakan "tidak ada temuan baru" dengan "semua temuan lama fixed". Severity summary dan inline harus konsisten.

### R13: Hipotetis Null-Config
- **Severity:** Abaikan
- **Aturan:** Abaikan kegagalan null-config hipotetis yang bergantung pada perubahan kode di masa depan sampai kegagalan aktual terjadi.

### R15: Locator Unik
- **Severity:** WARNING (bila keunikan belum terbukti)
- **Aturan:** Locator yang belum terbukti unik = WARNING.
- **Cara patuh:** Saran harus membuktikan keunikan atau mempersempit scope ke form/dialog yang benar. Jangan otomatis tambah `first()` sebagai solusi. Bedakan "belum verifikasi" dari "klaim strict-mode error".
- **Exception — first-row visibility/snapshot:** `.first()` pada baris pertama tabel untuk cek visibility, snapshot text, atau verifikasi data yang ditampilkan **boleh** dan tidak perlu di-flag. Ini intentional — test memverifikasi baris teratas. Yang perlu di-flag adalah `.first()` pada **action locator** (click, fill, check) di mana target mungkin bukan baris pertama. Bedakan:
  - ✅ `await expect(page.locator('table tr').first()).toBeVisible()` — OK, visibility check
  - ✅ `const text = await page.locator('table tr').first().innerText()` — OK, snapshot
  - ❌ `await page.locator('.submit-button').first().click()` — WARNING, action pada locator tidak unik

### R16: Helper Implementation Tidak Tersedia
- **Severity:** SUGGESTION
- **Aturan:** Bila implementasi/export helper tidak tersedia di konteks, verifikasi tetap SUGGESTION untuk author.
- **Cara patuh:** Jangan assert method yang hilang sebagai fakta.

### R17: Self-Comparison / Vacuous Assertions
- **Severity:** WARNING (bila tujuan bisnis skenario tidak terbukti oleh assertion lain), SUGGESTION (bila assertion lain sudah membuktikannya)
- **Aturan:** Self-comparison/vacuous assertions = WARNING bila tujuan bisnis skenario tidak terbukti oleh assertion lain.
- **Cara patuh:** Baca seluruh skenario dan helper sebelum menilai. Status code/schema saja tidak selalu membuktikan filter, permission, atau perubahan status.

### R18: Default Page Timeout
- **Severity:** WARNING
- **Aturan:** Perubahan default page timeout di tengah helper = WARNING.
- **Cara patuh:** Sarankan per-action timeout bila waktu lama hanya berlaku untuk aksi spesifik.

### R19: Snapshot vs Web-First Assertions
- **Severity:** SUGGESTION, WARNING (bila race condition/flakiness terbukti)
- **Aturan:** Snapshot text/count vs web-first assertions = SUGGESTION.
- **Cara patuh:** WARNING hanya bila race condition atau flakiness terbukti.
- **Exception — payment/processing context:** Snapshot quota via `innerText`/`textContent` setelah proses payment atau operasi yang membutuhkan waktu lama **boleh** dipakai bila:
  1. Ada marker eksplisit (mis. `// speed-check-allow` atau komentar serupa) yang menandakan ini intentional
  2. Snapshot dilakukan setelah proses selesai (bukan saat loading)
  3. Ada assertion web-final setelah snapshot yang membuktikan hasil akhir
  - ✅ `await page.waitForTimeout(3000); const quota = await page.locator('.quota').innerText();` dengan marker `speed-check-allow` dan assertion akhir — OK
  - ❌ `await page.waitForTimeout(5000); expect(await page.locator('.status').innerText()).toBe('success');` tanpa marker dan tanpa assertion web-final — SUGGESTION

### R20: Optional Popup Clicks
- **Severity:** SUGGESTION, WARNING (bila optionalitas dan kegagalan click terbukti)
- **Aturan:** Dugaan klik popup opsional = SUGGESTION untuk verifikasi optionalitas.
- **Cara patuh:** WARNING hanya bila optionalitas dan kegagalan click yang dihasilkan terbukti.

### R21: Schema Keywords Tidak Efektif
- **Severity:** WARNING
- **Aturan:** Schema keywords yang terbukti tidak efektif untuk tipe field = WARNING.
- **Contoh:** `type: string` menggunakan `minimum` untuk membatasi panjang.
- **Cara patuh:** Nilai pengganti tetap mengikuti kontrak; jangan tebak minLength dari angka visible saja.

## Aturan Tambahan (di luar R1-R21)

### Scope Error = BLOCKER
- Error scope yang menghentikan eksekusi = BLOCKER.
- Playwright mentransformasi TypeScript tanpa type check; test bisa mulai tapi kena ReferenceError saat variabel undefined benar-benar dieksekusi.
- Deskripsikan stage kegagalan secara presisi.

### Jangan Echo Feedback Reviewer
- Jangan echo feedback reviewer sebagai temuan independen. Laporkan issue berdasarkan analisis kode, bukan dengan mengulang instruksi reviewer human.

### Setiap Temuan Wajib Mengutip Bukti
- **WAJIB:** setiap temuan menyebut **file**, **nomor baris**, dan **potongan kode persis** yang menjadi dasar temuan.
- **WAJIB:** angka hitungan ("diulang 10x", "muncul 3 kali", "dipakai di 5 tempat") harus bisa diverifikasi dari bukti yang dikutip. Bila bukti yang dikutip tidak mendukung angka itu, **jangan laporkan temuannya**.
- Bila temuan bergantung pada membedakan **literal** dari **variabel yang memegangnya**, kutip keduanya secara terpisah dan nyatakan mana yang dihitung.
- Temuan tanpa bukti sitasi tidak boleh muncul sebagai BLOCKER atau WARNING.

**Contoh salah:**
> String literal "Penjelasan otomatis QA." di-hardcode 10x dalam satu fungsi.

Tidak ada 10 baris literal yang dikutip, dan angka itu berasal dari pemakaian variabel.

**Contoh benar:**
> `PelaporanFlow.ts:136` — `const note = "Penjelasan otomatis QA.";` — literal muncul 1x.
> Baris 140, 152, 161 memakai `note` (variabel), bukan literal. Tidak ada pelanggaran.

### Magic-String Findings Wajib Menghitung LITERAL
- Temuan soal "literal berulang" / magic-string **WAJIB** menghitung kemunculan
  **literal string itu sendiri** di diff, **bukan** kemunculan variabel yang memegangnya.
- String yang dideklarasikan **sekali** sebagai `const` (atau `final`, atau variabel
  bernama) lalu dipakai ulang melalui variabelnya adalah **PATUH**, bukan pelanggaran.
  Jangan flag, dan jangan sarankan "deklarasikan sebagai `const`" bila `const`-nya
  **sudah ada**.
- Bila literal muncul **1 kali** dan sisanya pemakaian variabel, **jangan laporkan**.
  Bila literal benar-benar berulang **≥2 kali sebagai literal**, sebut jumlah persisnya
  dan kutip tiap barisnya.
- Rincian prosedur: [CODE-QUAL-001 §4a/4b](../code-quality/centralized-config.md#4a-magic-string-hanya-bila-literal-berulang).

### Centralized Config Violations
- Pelanggaran centralized config (hardcoded URL, kredensial, konstanta) = WARNING bila menyebabkan masalah maintainability atau kegagalan spesifik environment. SUGGESTION untuk kasus minor tanpa dampak terbukti.

### DRY Violations
- Pelanggaran DRY = WARNING bila boilerplate diulang 3+ kali atau menyebabkan 50+ baris duplikasi yang bisa dieliminasi dengan helper. SUGGESTION untuk kasus minor.

### Manual Retry Loops
- Manual retry loop di sekitar side-effects (click) + assertions = WARNING untuk risiko flakiness. Andalkan Playwright auto-waiting.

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

### R22: English Content for Repo Documentation
- **Severity:** SUGGESTION
- **Rule:** Repository content (README, SKILL.md, docs/, comments) should be in English when possible to improve accessibility and maintainability.
- **Exceptions (Bahasa Indonesia allowed):**
  - Domain-specific terms (QATM, Peruri, INADigital product names)
  - User quotes and examples from actual conversations
  - Templates that must remain in Bahasa Indonesia (e.g., specific Peruri document formats)
  - Column names in QATM tables (TC_Master, API_Master, etc.)
  - Code comments explaining Bahasa Indonesia-specific business logic
- **Compliance:** SUGGESTION to translate non-English content to English, but do not block MR for this. Prioritize clarity and accuracy over language.
- **Rationale:** English-first policy improves international collaboration while preserving domain-specific terminology.

### Severity R4/R7 Clarification
**R4 (Execution Tag):**
- **BLOCKER** bila:
  - Tag `@e2e`/`@regression` hilang tapi test adalah kontrak utama
  - Tag tidak match dengan scope yang di-test (mis. test API di-tag `@web`)
  - Execution tag diperlukan untuk pipeline selection tapi tidak ada
- **SUGGESTION** bila:
  - Tag ada tapi naming tidak konsisten (mis. `@E2E` vs `@e2e`)
  - Tag optional untuk test yang bukan kontrak utama

**R7 (Naming/Formatting):**
- **WARNING** bila:
  - Naming convention violation menyebabkan ambiguity atau bug (mis. `baseUrl` vs `base_url` di file yang sama)
  - Formatting error menyebabkan parse failure atau lint error
  - Inconsistent naming di test suite yang sama (3+ file)
- **SUGGESTION** bila:
  - Minor naming inconsistency tanpa dampak functional
  - Formatting cosmetic (spacing, indentation) yang tidak affect execution
  - Single file dengan naming yang bisa di-improve

## Ground Facts

- Ground facts di versi dependency terinstal dan helper yang benar-benar diimpor.
- Assertions di dalam helper dihitung.
- Authentication dan business endpoints boleh pakai backend berbeda; perbedaan URL peer saja tidak membuktikan typo.
- Hormati penjelasan author/reviewer eksplisit kecuali dikontradiksi oleh bukti terkini.
- Jangan sarankan schema path, method, test ID, atau replacement TC ID yang tidak ada.

## Severity

| Severity | Kapan |
|----------|-------|
| BLOCKER | Scope error yang stop eksekusi; bukti eksekusi hilang (R3/R14); execution tag hilang/tidak cocok (R4, kontrak terbukti) |
| WARNING | Locator tidak unik (R15); vacuous assertions tanpa pembuktian lain (R17); timeout change (R18); flakiness terbukti (R19); optional popup terbukti (R20); schema keyword tidak efektif (R21); DRY dengan dampak konkret (R7/R9) |
| SUGGESTION | Mutasi data bersama (R1); naming/formatting (R7/R9); ENV prefix (R10); error matching (R11); registry tidak tersedia (R5); performance params (R6); snapshot assertions (R19); helper tidak tersedia (R16); required fields belum terbukti (R8) |

## Referensi

- [ai_mr_api_automation_prompt.md](https://github.com/peruri-qa/api-test-core/blob/main/ai-prompt/mr/ai_mr_api_automation_prompt.md)
- [ai_mr_web_automation_prompt.md](https://github.com/peruri-qa/web-test-core/blob/main/ai-prompt/mr/ai_mr_web_automation_prompt.md)
- [ai_mr_k6_performance_prompt.md](https://github.com/peruri-qa/api-test-core/blob/main/ai-prompt/mr/ai_mr_k6_performance_prompt.md)
