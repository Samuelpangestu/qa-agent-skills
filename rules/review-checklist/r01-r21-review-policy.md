---
id: REVIEW-POLICY-R1-R21
title: "Reviewer Policy R1–R21 — MR Review Severity & Criteria"
category: review-checklist
severity: INFO
domains: api, web, performance
public: true
last_updated: 2026-12-17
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
- **Aturan:** Data variant dari satu business TC boleh share TC ID dengan judul berbeda. Business TC berbeda mengikuti test case registry IDs.
- **Cara patuh:** WARNING hanya bila ada konflik mapping yang terbukti, bukan asumsi.

### R3/R14: Bukti Eksekusi
- **Severity:** BLOCKER (bila bukti hilang), SUGGESTION (bila registry tidak tersedia)
- **Aturan:** Perubahan flow/shared helper butuh bukti eksekusi. Baca deskripsi DAN diskusi. Terima teks bila command, scenario/scope, dan hasil jelas. Compile/dry-run TIDAK membuktikan eksekusi live.
- **Cara patuh:** Jangan infer satu screenshot mencakup semua skenario. Jangan paksa full load tanpa requirement eksplisit. Nyatakan bukti yang hilang secara presisi.

#### Evidence must cover each affected scenario and branch

A LAB/DUMMY label does not waive R3/R14 for a changed shared helper.
For a new helper with conditional branches, identify both branches as impacted
scope, inspect description and discussions, and report R3 BLOCKER if no current-head
scenario execution covers them. Source/parser inspection and parent-SHA inventories
are not execution evidence. A pure assertion fixture with no changed shared flow
does not establish this obligation; keep generic run advice in MR metadata.
Do not infer a business contract from a helper name: a conditional claim such as
"if negative adjustment should subtract" is not proof of a logic bug.


Build an explicit matrix: changed scenario/TC ID, affected helper branch, execution command,
result, evidence reference, and tested SHA. Read both MR description and discussions; parse
Markdown headings/links before deciding evidence is missing. A passing TC does not prove
another TC or an unexecuted helper branch. If a changed shared flow claims TC.039 and TC.040
but the attached run proves only TC.039, report the missing TC.040 execution under R3/R14
BLOCKER. Do not credit compile-only CI as a test run. If evidence cannot be inspected, state
that limit rather than claiming coverage.

Evidence presence and evidence binding are different checks. For the current head, bind
command, full tested SHA, source branch, result and each impacted scenario/helper branch.
A screenshot or four named TC Pass results from before the code commit do not establish
that binding. If description and discussions have been inspected and binding is absent,
report one R3/R14 BLOCKER describing missing evidence, not a failed execution. If sources
cannot be inspected, state incomplete context; do not fabricate a missing run or PASS.
Exact full-SHA binding establishes code currentness; do not reject a run merely because
an unrelated merge/rebase has a newer push timestamp without checking its tested scope.

For authentication helpers, trace both cached-token and fresh-login branches through the
request manager used by the next request. Saving a JWT in a cache alone does not install an
Authorization header. Verify the dependency version's setter/request behavior and reproduce
with a local stub before reporting a proven runtime SCOPE-ERROR BLOCKER. For request capture,
verify that response listeners/snapshots start before the action that triggers the response;
report R19-FLAKY WARNING only when a missed-response race is reproduced. Do not perform live
login or expose credential values to establish either case.

### R4: Validasi Execution Tag
- **Severity:** BLOCKER (bila kontrak terbukti), SUGGESTION (bila registry tidak tersedia)
- **Aturan:** Validasi execution tag mengikuti Automation Contract QA Platform. Tag hilang/tidak cocok = BLOCKER bila kontrak terbukti. Bila registry tidak tersedia = SUGGESTION untuk verifikasi kontrak.
- **Cara patuh:** Jangan tebak prefix dari folder. Jangan paksa literal "daily" pada semua skenario. Hormati alias dan casing yang disetujui. Untuk Playwright: fixme = implementasi belum selesai, skip = konfigurasi tidak berlaku, keduanya butuh alasan. Test yang siap terhadap bug aplikasi tetap jalan dan gagal sebagai pengingat. Jangan rekomendasikan skip/fixme/test.fail untuk menyembunyikan bug aplikasi.

### R5: Execution Tag Lengkap, Registry Tidak Tersedia
- **Severity:** SUGGESTION
- **Aturan:** Execution tag lengkap dengan registry tidak tersedia = SUGGESTION untuk verifikasi kontrak. Jangan invent contract key dari nama folder.
- **Cara patuh:** Hormati penjelasan reviewer/author. Hanya tag yang benar-benar hilang yang bisa mendukung blocker missing-tag; inspeksi skenario yang berubah dan tag-nya.
- **Penempatan:** Bila satu-satunya gap adalah registry tidak tersedia, pertahankan saran verifikasi sebagai konteks MR (SUGGESTION), bukan pelanggaran kode atau inline pada tag yang belum terbukti salah. Missing tag atau mismatch yang terbukti tetap menjadi temuan kode sesuai rule dan severity-nya.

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
- **R10-CRED: BLOCKER** untuk nilai credential literal di source asli, termasuk key JSON berquote (`"password": ...`) dalam docstring Gherkin. **R10-URL: WARNING** untuk URL environment yang di-hardcode. Naming tetap SUGGESTION.
- Precheck yang memeriksa diff asli sebelum redaksi boleh menjadi bukti credential: laporkan path, baris, nama field, dan jenis literal; jangan tampilkan nilainya. Marker redaksi gateway sendiri bukan bukti. Placeholder `{ACCOUNT_*}`, placeholder format yang diisi dari env (`%s`, `%d`), interpolasi `${...}`, lookup env (`process.env.*`, `System.getenv(...)`), dan nilai invalid untuk uji autentikasi negatif bukan credential; literal di samping placeholder tetap credential.
- **UI fill credential (WAJIB check, bukan hanya assignment):** `page.fill(<locator>, '<literal>')` atau `locator.fill('<literal>')` ke field yang namanya mengandung `password`/`secret`/`token`/`api[_-]?key`, pada skenario login/isi-form **positif** (bukan negative-auth, bukan placeholder `{ACCOUNT_*}`, bukan `process.env.*`, bukan marker redaksi, bukan nilai dummy invalid seperti `wrong-password`/`invalid`/`expired-token`/`dummy-token`/`fake-api-key`) adalah **R10-CRED BLOCKER**, setara dengan assignment literal pada contoh R10-CRED di atas. Jangan berhenti di `R10-URL` WARNING saja bila field credential di baris lain pada diff yang sama juga diisi literal — keduanya harus dilaporkan terpisah. Field non-credential (mis. `#username` berisi `'admin'`) tetap bukan credential kecuali nama field itu sendiri mengandung kata kunci credential di atas.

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
- **Source executable saja:** `.first().click()` dalam title test, string, template teks, atau komentar bukan aksi locator. Laporkan lokasi ekspresi executable, bukan judul yang menyebut pola tersebut. ID Radix read-only tidak membuktikan aksi atau kegagalan uniqueness.
- **Severity:** WARNING (bila keunikan belum terbukti)
- **Aturan:** Locator yang belum terbukti unik = WARNING.
- **Cara patuh:** Saran harus membuktikan keunikan atau mempersempit scope ke form/dialog yang benar. Jangan otomatis tambah `first()` sebagai solusi. Bedakan "belum verifikasi" dari "klaim strict-mode error".
- **Exception — first-row visibility/snapshot:** `.first()` pada baris pertama tabel untuk cek visibility, snapshot text, atau verifikasi data yang ditampilkan **boleh** dan tidak perlu di-flag. Ini intentional — test memverifikasi baris teratas. Yang perlu di-flag adalah `.first()` pada **action locator** (click, fill, check) di mana target mungkin bukan baris pertama. Bedakan:
  - ✅ `await expect(page.locator('table tr').first()).toBeVisible()` — OK, visibility check
  - ✅ `const text = await page.locator('table tr').first().innerText()` — OK, snapshot
  - ❌ `await page.locator('.submit-button').first().click()` — WARNING, action pada locator tidak unik
- **Detection patterns (WAJIB check di setiap diff):**
  1. `.first()` pada action locator (`.click()`, `.fill()`, `.check()`, `.selectOption()`, `.hover()`, `.dblclick()`, `.focus()`, `.press()`, `.type()`, `.tap()`) — selalu WARNING kecuali ada bukti keunikan.
  2. Positional CSS selector tanpa data attribute: `td:nth-child(N)`, `tr:nth-of-type(N)`, `div > span:nth-child(N)` — WARNING, tergantung urutan kolom/baris yang bisa berubah.
  3. Hardcoded element ID yang tidak dinamis: `#element-123` yang seharusnya dihasilkan dari data — SUGGESTION untuk pakai dynamic locator.
  4. Locator chain tanpa scope narrowing: `page.locator('.item').locator('.action')` tanpa `.filter()` atau `[data-testid]` — SUGGESTION untuk memperkecil scope.
  5. `nth(0)`, `nth(1)` pada action locator — sama seperti `.first()`, selalu WARNING.
- **Jangan substitusi temuan:** menemukan satu instance R15 yang valid di file yang sama (mis. locator generic non-action, atau `.first()` pada baris lain yang exempt) **tidak membebaskan** reviewer dari kewajiban memeriksa SETIAP occurrence `.first()`/`.nth()` pada action locator di diff — evaluasi tiap occurrence secara independen, bukan berhenti setelah temuan pertama.
- **Locator non-aksi dikecualikan dari generic-class check:** locator kelas generik (`page.locator('.foo')`) yang HANYA dipakai untuk assertion/read (`toBeVisible`, `toHaveText`, `toHaveCount`, `innerText`, `textContent`, `count`, `isVisible`, dll.) dan tidak pernah di-chain ke atau ditugaskan ke variabel yang dipakai aksi (`click`, `fill`, `check`, `selectOption`, `hover`, `press`, `type`, `tap`, `dblclick`, `focus`, `dragTo`) **bukan target R15 generic-class**. Jangan laporkan locator read-only ini sebagai pengganti instance `.first()`/`.nth()` pada action locator yang wajib di-flag.

### R16: Helper Implementation Tidak Tersedia
- **Severity:** SUGGESTION
- **Aturan:** Bila implementasi/export helper tidak tersedia di konteks, verifikasi tetap SUGGESTION untuk author.
- **Cara patuh:** Jangan assert method yang hilang sebagai fakta.

### R17: Self-Comparison / Vacuous Assertions
- **Severity:** WARNING (bila tujuan bisnis skenario tidak terbukti oleh assertion lain), SUGGESTION (bila assertion lain sudah membuktikannya)
- **Aturan:** Self-comparison/vacuous assertions = WARNING bila tujuan bisnis skenario tidak terbukti oleh assertion lain.
- **Cara patuh:** Baca seluruh skenario dan helper sebelum menilai. Status code/schema saja tidak selalu membuktikan filter, permission, atau perubahan status.

**Exception — Meaningful assertions on local variables:**
Assertion dengan meaningful matcher (`toBeGreaterThan`, `toBeLessThan`, `toBe`, `toEqual`, `toContain`, `toMatch`, dll) pada local variables atau computed values **BUKAN vacuous** selama assertion tersebut membuktikan invariant atau business logic. Vacuous = self-comparison (`expect(x).toBe(x)`) atau assertion tanpa meaningful check.

Contoh:
- ✅ `expect(value).toBeGreaterThan(0)` — OK, proves positive invariant
- ✅ `expect(result).toEqual(expected)` — OK, proves correctness
- ❌ `expect(x).toBe(x)` — WARNING, self-comparison
- ❌ `expect(true).toBe(true)` — WARNING, tautology

Literal string values used in test actions must remain literal in verification. If a
string option is sent as a rejection reason or filled into the UI and then passed raw
to `new RegExp`, check metacharacters (`[` can throw, `.` changes matching). Report the
proven oracle/input correctness gap under existing R17 WARNING, not R3/R14 or a claimed
security exploit. Escaped literal inputs, explicit regex contracts and static patterns
are controls. Different unanchored fallback strings that still match are advice only,
not a separate defect or missed finding.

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

### Ignored Destructured Option (Dead Option) — CODE-QUAL-001 / code.unusedDeclaration
- Opsi yang didestrukturisasi **dengan default** wajib dibaca di dalam scope fungsinya
  (badan fungsi untuk destrukturisasi parameter; scope terdekat untuk `const { ... } = options`).
- Bila binding opsi tidak pernah direferensikan, opsi itu **mati**: caller tidak dapat
  meng-override-nya, dan pemanggilan downstream memakai literal atau nilai turunan.
  Laporkan satu temuan per opsi dengan rule id `code.unusedDeclaration`, severity
  **WARNING** (mengikuti speed-check consumer; padanan self-check `CODE-QUAL-001`).
- Deteksi **tidak** dibatasi pada literal yang persis sama dengan default. Ketiga bentuk
  berikut semuanya dead option dan wajib dilaporkan:
  1. nilai turunan, mis. `detectMailProvider(resolvedEmail)` menggantikan `otpProvider`;
  2. literal yang kebetulan sama dengan default, mis. `"Login Verification"` menggantikan `otpSubject`;
  3. literal `undefined` menggantikan opsi yang default-nya `undefined`, mis. `otpAccount`.
- Jangan flag bila binding memang dipakai (termasuk di dalam template literal `${name}`),
  atau bila nama diawali `_` (konvensi "sengaja tidak dipakai"). Deklarasi properti di
  interface di luar badan fungsi **bukan** pemakaian.
- Bila seluruh opsi diteruskan ke pemanggilan downstream dan tidak ada opsi mati,
  **jangan** keluarkan temuan (tidak ada false positive).
- Checker deterministik: `scripts/review.py` → `check_ignored_destructured_option()`.
  Fixtures dan ukuran: `test/phase3/ignored-option/`, `test/phase3/measure_ignored_option.py`.

### Centralized Config Violations
- Hardcoded credential asli = **R10-CRED / BLOCKER**; hardcoded URL environment = **R10-URL / WARNING**. Konstanta lain = WARNING bila dampak maintainability atau kegagalan spesifik environment terbukti, SUGGESTION untuk kasus minor tanpa dampak terbukti.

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

**PENTING: `static-check-allow-credential` BUKAN exemption marker untuk AI review.**
- Marker `static-check-allow-credential` HANYA untuk static check tools (mis. ESLint, SonarQube).
- AI review TIDAK boleh menganggap file aman hanya karena ada marker ini.
- File dengan hardcoded password/apiKey tetap BLOCKER R10-CRED walau ada marker `static-check-allow-credential`.
- Nilai credential yang sudah di-redact (mis. `[PASSWORD_QUOTED_REDACTED]`, `REDACTED`, `***`) tetap exempt sesuai rule R10-CRED.

### R22: English Content for Repo Documentation
- **Severity:** SUGGESTION
- **Rule:** Repository content (README, SKILL.md, docs/, comments) should be in English when possible to improve accessibility and maintainability.
- **Exceptions (Bahasa Indonesia allowed):**
  - Domain-specific terms (test management terms and product names)
  - User quotes and examples from actual conversations
  - Templates that must remain in Bahasa Indonesia (e.g., specific Peruri document formats)
  - Column names in test management tables (TC_Master, API_Master, etc.)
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

### R23: Error Handling in Test Code
- **Severity:** WARNING
- **Aturan:** Try-catch blocks yang swallow errors tanpa proper logging atau re-throw = WARNING. Empty catch blocks = WARNING.
- **Cara patuh:** 
  - Setiap catch block harus melakukan salah satu: log error (dengan context), re-throw, atau handle dengan explicit recovery.
  - Empty catch `catch (e) {}` atau `catch (e) { /* ignore */ }` tanpa komentar yang menjelaskan mengapa = WARNING.
  - `catch (e) { console.log(e) }` tanpa re-throw atau recovery = WARNING (hanya log tidak cukup).
  - Try-catch di sekitar assertion yang swallow assertion error = WARNING (ini menyembunyikan test failure).
- **Detection patterns:**
  1. `catch (e) {}` atau `catch (e) { }` — empty catch, WARNING.
  2. `catch (e) { console.log(e) }` tanpa re-throw — WARNING.
  3. `try { await expect(...).toBeVisible() } catch { /* ignore */ }` — WARNING, ini menyembunyikan test failure.
  4. `catch (error) { logger.error(error) }` tanpa re-throw atau return — WARNING, error tidak di-handle.
  5. `try { ... } catch (e) { /* expected */ }` tanpa komentar yang jelas mengapa expected — SUGGESTION untuk dokumentasi.
- **Exception:** Catch block dengan komentar eksplisit `// expected to fail` atau `// intentional swallow` + alasan = SUGGESTION (bukan WARNING).

### R24: Schema Validation Enforcement
- **Severity:** WARNING
- **Aturan:** Bila JSON schema file ada di repo tapi test tidak memvalidasi response terhadap schema tersebut = WARNING.
- **Cara patuh:**
  - Bila ada file `.json` di folder `schemas/` atau `fixtures/schemas/`, test yang memanggil endpoint terkait WAJIB menggunakan `matchesJsonSchema()` atau equivalent.
  - Test yang hanya cek status code atau manual field check tanpa schema validation = WARNING.
  - Schema validation harus dilakukan untuk SETIAP API response, bukan hanya happy path.
- **Detection patterns:**
  1. File schema ada di `schemas/*.json` atau `fixtures/schemas/*.json` tapi tidak ada `matchesJsonSchema()` di test file terkait — WARNING.
  2. Test hanya cek `expect(response.status).toBe(200)` tanpa schema validation — SUGGESTION untuk tambah schema validation.
  3. Manual field check (`expect(response.body.id).toBeDefined()`) tanpa schema validation — SUGGESTION untuk pakai schema.
  4. Schema validation hanya di positive test, tidak di negative test — SUGGESTION untuk konsistensi.
- **Exception:** Test yang memang tidak butuh schema validation (mis. test untuk error response dengan dynamic error message) = SUGGESTION, bukan WARNING.

### R25: Test Data Management
- **Batas scope:** Email pada domain reserved `example.com`, `example.org`, `example.net` (termasuk subdomain) dan marker gateway `[EMAIL_REDACTED]` adalah data statis, bukan credential/config tenant. Jangan laporkan R25 hanya karena bentuk email. Domain nyata/environment-specific tetap diperiksa; R10-CRED untuk password/token/API key tetap BLOCKER.
- **Severity:** WARNING
- **Aturan:** Test data yang di-hardcode langsung di test code (bukan dari fixture, factory, atau environment variable) = WARNING bila data tersebut seharusnya dinamis atau reusable.
- **Cara patuh:**
  - Gunakan fixture, factory, atau builder pattern untuk test data yang kompleks.
  - Gunakan environment variable untuk data yang berbeda per environment (URL, credential, ID).
  - Gunakan constant atau config file untuk data yang sama di banyak test.
  - Hardcode hanya boleh untuk data yang benar-benar static dan tidak akan berubah (mis. enum value, constant string).
- **Detection patterns:**
  1. Hardcoded user data (name, email, phone) di test body — WARNING, pakai fixture/factory.
  2. Hardcoded ID (`"A001"`, `"12345"`) yang seharusnya dari config atau environment — WARNING.
  3. Hardcoded date/time yang tidak menggunakan relative date (`new Date()`, `moment().add()`) — SUGGESTION.
  4. Duplicate test data di multiple test files — WARNING (DRY violation).
  5. Hardcoded payload JSON di test body (>5 lines) — SUGGESTION untuk pakai fixture file.
- **Exception:** Hardcode untuk test data yang memang static dan tidak akan berubah (mis. constant string "admin", "user") = SUGGESTION, bukan WARNING.

### R26: SQL Injection Prevention in Test Helpers
- **Severity:** BLOCKER
- **Aturan:** Test helper atau utility yang menggunakan string concatenation untuk SQL query = BLOCKER, bahkan di test code.
- **Cara patuh:**
  - Gunakan parameterized query atau prepared statement untuk SEMUA SQL query, termasuk di test helper.
  - String concatenation untuk SQL query (`DELETE FROM table WHERE id = '${id}'`) = BLOCKER.
  - UUID validation saja tidak cukup — tetap gunakan parameterized query.
  - ORM query builder (Prisma, TypeORM, Sequelize) yang auto-escape = OK.
- **Detection patterns:**
  1. `` `DELETE FROM ${table} WHERE id = '${id}'` `` — BLOCKER, SQL injection vulnerable.
  2. `` `SELECT * FROM users WHERE email = '${email}'` `` — BLOCKER.
  3. `` `INSERT INTO logs (message) VALUES ('${msg}')` `` — BLOCKER.
  4. String concatenation dengan `+` untuk SQL query — BLOCKER.
  5. ORM query dengan raw SQL string concatenation — BLOCKER.
- **Exception:** ORM query builder yang auto-escape (Prisma `where: { id }`, TypeORM `where: { id }`) = OK, bukan BLOCKER.

## Ground Facts

- Ground facts di versi dependency terinstal dan helper yang benar-benar diimpor.
- Assertions di dalam helper dihitung.
- Authentication dan business endpoints boleh pakai backend berbeda; perbedaan URL peer saja tidak membuktikan typo.
- Hormati penjelasan author/reviewer eksplisit kecuali dikontradiksi oleh bukti terkini.
- Jangan sarankan schema path, method, test ID, atau replacement TC ID yang tidak ada.

## Severity

| Severity | Kapan |
|----------|-------|
| BLOCKER | Scope error yang stop eksekusi; bukti eksekusi hilang (R3/R14); execution tag hilang/tidak cocok (R4, kontrak terbukti); SQL injection (R26) |
| WARNING | Locator tidak unik (R15); vacuous assertions tanpa pembuktian lain (R17); timeout change (R18); flakiness terbukti (R19); optional popup terbukti (R20); schema keyword tidak efektif (R21); DRY dengan dampak konkret (R7/R9); error handling buruk (R23); schema validation hilang (R24); test data management buruk (R25) |
| SUGGESTION | Mutasi data bersama (R1); naming/formatting (R7/R9); ENV prefix (R10); error matching (R11); registry tidak tersedia (R5); performance params (R6); snapshot assertions (R19); helper tidak tersedia (R16); required fields belum terbukti (R8) |

## Referensi

- [ai_mr_api_automation_prompt.md](https://github.com/peruri-qa/api-test-core/blob/main/ai-prompt/mr/ai_mr_api_automation_prompt.md)
- [ai_mr_web_automation_prompt.md](https://github.com/peruri-qa/web-test-core/blob/main/ai-prompt/mr/ai_mr_web_automation_prompt.md)
- [ai_mr_k6_performance_prompt.md](https://github.com/peruri-qa/api-test-core/blob/main/ai-prompt/mr/ai_mr_k6_performance_prompt.md)

## Measurement and output discipline

- Enumerate `updated_after` activity, newly created MRs, and every MR open at the pin
  timestamp. Pin upgrades require re-review of the open cohort, including dormant MRs.
  Keep diff changes, all developer activity, and all-open re-review denominators separate.
- Report each project and the deduplicated combined cohort. A current review must match
  the target rules version and reviewed head SHA. Count latest summaries and inline findings
  separately; inline-only notes do not establish latest-summary coverage.
- Bind historical findings to their reviewed SHA. Note 90021 belongs to dcfd2796;
  unresolved discussion state does not make it a finding on the current head.
- Precision TP credit requires an adjudicated rule violation. Non-rule recommendations
  (import-alias preference, folder-title subclaims, framework advice) receive no TP credit
  and must not appear as summary findings. Keep supported cosmetic rule suggestions inline.
- A `.spec.ts` extension on a helper-only export or a Java `Test` suffix on a fixture without test annotations is not itself a rule violation. Do not publish generic CODE-QUALITY advice to rename it or add a dummy test. Preserve independently proven credential, syntax, and runtime failures.
- An ambient `declare const` alone does not prove a missing runtime binding. Do not report hypothetical ReferenceError advice without a current execution trace or reproduction. A different undeclared identifier remains reviewable.
- Before import findings, resolve repository aliases, directory index exports, and type-only
  exports. Missing context is not proof of a broken import. State unreviewed/truncated files.
- Local pattern detection and consumer semantic review are separate measurements. Partial
  emitters and rules without emitters must be disclosed; loading a rule is not detecting it.

### Finding eligibility
Setiap code finding wajib memiliki rule ID yang berlaku, lokasi executable, dan evidence dari source. Jangan keluarkan `SUGGEST-001` / saran `test.step()` kosmetik tanpa pelanggaran rule yang konkret. Metadata MR dihitung terpisah.

### Out of scope: Compiler warnings dan deprecation notices

**JANGAN laporkan** warning dari compiler atau static analysis tool sebagai finding:
- Java deprecation warnings (mis. `URLEncoder.encode()` deprecated di Java 10+)
- TypeScript strict mode warnings
- IDE warnings yang tidak terkait dengan rule R1-R29
- Compiler hints tentang type inference

**Alasan:** AI review fokus pada pelanggaran Automation Contract dan review policy (R1-R29), bukan pada compiler warnings. Deprecation notices adalah technical debt yang ditangani terpisah, bukan blocker atau warning dalam MR review.

**Contoh FALSE POSITIVE yang harus dihindari:**

```java
String encoded = URLEncoder.encode("fixture");  // Java compiler warning: deprecated
```

❌ **JANGAN laporkan** "Deprecated URLEncoder method" sebagai WARNING atau BLOCKER.

✅ **Yang boleh dilakukan:** Jika deprecation menyebabkan runtime error atau breaking change, laporkan sebagai R23 (error handling) atau SCOPE-ERROR dengan bukti konkret.

- R23 requires swallowed errors or absent executable handling. A catch that immediately rethrows the caught exception is executable handling; redundant-try/catch advice does not become R23 merely because the model assigns that ID. Verify the exact source body; preserve empty/comment-only catches and other proven swallowing paths.
