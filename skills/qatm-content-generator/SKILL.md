---
name: qatm-content-generator
description: Generate content untuk semua 12 tab QATM (QA Test Management) — Summary, External Test Report, Appendix, TC_Master, TC_Execution, BugReport, VAPT Helper, VAPT Detail Finding, VAPT Evidence, API_Execution, API_Master, PerfTest. Output mencakup skenario test case (TC_Master + API_Master) dengan coverage Positive/Negative/Edge, priority mapping, scenario naming standard, Steps/Gherkin, Expected Result terukur, requirement traceability, bug report, VAPT findings, performance test results, dan validasi akhir.
version: 1.3.7
last_updated: 2026-12-10
status: PASS
priority: P0
validated_by: Samuel
---

# QATM Content Generator

Menghasilkan content siap pakai untuk **semua 12 tab QATM** (Google Sheets `[Submodul] QA Test Management [Template]`). Output skill ini mencakup:

- **TC_Master** (kolom A-P) — master test case Web/Mobile
- **API_Master** (kolom A-Q) — master test case API
- **BugReport** (kolom A-V) — defect tracking
- **VAPT - Detail Finding** (kolom A-Z) — security findings
- **VAPT - Evidence** (kolom A-Z) — VAPT evidence & PoC
- **PerfTest** — performance test results
- **External Test Report** — laporan test eksternal
- **Summary, TC_Execution, API_Execution, VAPT - Helper, Appendix** — referensi format dan aturan

Skill ini **TIDAK** menggantikan `test-manager` (planning/monitoring/control) atau `test-reporting` (membaca QATM untuk laporan). Skill ini adalah **generator content** untuk QATM — menghasilkan baris dan data yang nantinya diisi ke sheet oleh QA.

> **Catatan migrasi:** Skill ini sebelumnya bernama `qatm-scenario-generator` (hanya TC_Master + API_Master). Scope diperluas 8 Des 2026 untuk mencakup semua 12 tab QATM.

## Kapan Dipakai

- Saat perlu generate test scenarios dari PRD (Product Requirements Document), Acceptance Criteria (AC), User Stories, atau Use Cases
- Saat perlu generate API test scenarios dari API documentation, Swagger/OpenAPI spec, atau Postman collection
- Saat perlu generate skenario lengkap dengan coverage Positive/Negative/Edge untuk dimasukkan ke QATM
- Saat perlu generate skenario yang sudah ter-cover priority mapping, scenario naming, Steps/Gherkin, dan Expected Result terukur
- Saat perlu generate bug report dari defect input
- Saat perlu generate VAPT finding/evidence dari laporan security testing
- Saat perlu generate PerfTest result dari hasil performance testing
- Saat perlu generate External Test Report dari evidence eksternal
- Saat perlu generate content untuk tab Summary, Appendix, VAPT - Helper dari data yang diberikan
- Saat ada requirement baru atau perubahan requirement yang perlu test case baru

## Kapan TIDAK Dipakai

- Saat perlu membuat Test Plan — gunakan `test-plan-doc`
- Saat perlu membuat laporan test (SIT Report, Execution Summary) — gunakan `test-reporting`
- Saat perlu monitoring & control — gunakan `test-manager`
- Saat perlu generate test code — gunakan `qa-web-automation` atau `qa-web-automation-peruri`
- Saat perlu review test code compliance — gunakan `ai-review-compliance`

## Siapa Pengguna

- QA Engineer / PIC QA yang akan mengisi QATM
- QA Lead yang mereview test scenario sebelum dimasukkan ke sheet
- Siapa pun yang perlu menghasilkan baris QATM dari requirement

## Input

### Wajib
- **PRD / AC / User Story / Use Case** — sumber requirement. Bisa berupa:
  - Dokumen PRD lengkap (file markdown, Confluence page, PDF)
  - Daftar Acceptance Criteria (teks, tabel, checklist)
  - User Stories dengan format "As a [role], I want [goal], so that [benefit]"
  - API documentation / Swagger / OpenAPI spec
- **Project** — nama project (contoh: `SINET Mobile App`, `Customer Portal`)
- **Module** — nama atau kode modul utama (contoh: `1 (Login & Authentication)`, `2 (Transaction)`)
- **SubModule** — kode atau nama SubModule (contoh: `1.1`, `Talenta`)

### Opsional (akan di-assume atau ditandai bila tidak ada)
- **Version** — versi aplikasi (default: `v1.0`)
- **Platform** — target platform (default: ditentukan dari konteks PRD; Web, Mobile, Web & Mobile, atau API)
- **Role list** — daftar role yang relevan (default: dari PRD/AC, minimal `User`)
- **Base URL** — untuk API testing (default: `[Base URL belum ditentukan]`)
- **API Version** — versi API (default: `v1`)
- **Auth method** — metode autentikasi API (default: `Bearer Token`)
- **RTM requirement IDs** — bila menggunakan Requirements Traceability Matrix

### Bila Input Kurang

**JANGAN mengarang requirement.** Bila PRD tidak lengkap:
1. Jalankan PRD review sesuai SCENARIO-GEN-002
2. Laporkan gap: apa yang kurang, dampaknya ke coverage, rekomendasi
3. Tandai field yang tidak bisa diisi sebagai `[Perlu dikonfirmasi]`
4. Tandai asumsi yang dipakai secara eksplisit dengan prefix `⚠️ ASUMSI:`
5. Generate hanya skenario yang requirement-nya cukup; jangan isi celah dengan tebakan

## Langkah Kerja

### 1. PRD Readiness Review (SCENARIO-GEN-002)

Sebelum generate skenario, **wajib** review kesiapan PRD:

- Apakah PRD READY / NOT_READY / CONDITIONAL?
- Identifikasi blockers: AC ambigu, missing validation rules, missing error handling
- Identifikasi rule gaps: business rules tidak jelas, missing edge cases
- Identifikasi missing: user roles, data format, API contract, UI flow
- Identifikasi risks: high-risk areas yang perlu extra coverage

**Bila NOT_READY:** laporkan blockers, jangan generate. **Bila CONDITIONAL:** generate dengan catatan gap.

### 2. Identifikasi Hierarchy

Tentukan Project > Module > SubModule > Feature dari PRD:

| Level | Contoh Layered (SIPGN) | Contoh Flat (INAGOV) |
|-------|------------------------|----------------------|
| Project | SIPGN | INAGOV |
| Module | 1 (Nutrition Management) | — |
| SubModule | 1.1 (Nutritionist App) | Talenta |
| Feature | Meal Plan, Patient Record | Login, Dashboard |

**Platform** ditentukan dari konteks PRD: `Web`, `Mobile`, `Web & Mobile`, atau `API` (untuk API_Master).

**Role (RBAC)** diidentifikasi dari PRD. Role standar: `Admin`, `Super Admin`, `User`, `Viewer`, `Operator`, `Supervisor`, `Guest`.

### 3. Coverage Planning per AC/UC

Untuk **setiap** Acceptance Criteria / Use Case / User Story, buat:

1. **Minimal 1 Positive path** — happy path scenario (WAJIB)
2. **Minimal 1 Negative path** — untuk setiap validation rule yang didefinisikan PRD (WAJIB)
3. **Minimal 1 Edge case** — bila PRD/API context mendukung (kondisional)

**JANGAN** membuat negative/edge scenario yang tidak grounded di PRD. Setiap scenario harus bisa ditelusuri kembali ke AC/requirement.

### 4. Priority Mapping (SCENARIO-GEN-001)

Tentukan Priority berdasarkan dampak:

| Priority | Release Impact | Auto Test Level | Kapan Dipakai |
|----------|---------------|-----------------|---------------|
| Critical | FAIL = release BLOCKED | Smoke | Auth token, RBAC, data loss, payment failure, security bypass |
| High | FAIL = perlu PM approval | Smoke | Major flow broken, validation failure, permission error |
| Medium | Potential blocker, fix before UAT | Smoke | Negative/edge cases, boundary, error handling |
| Low | Non-blocker, next sprint | Regression | Minor usability, cosmetic, rare condition |
| Lowest | Optional, nice to have | Regression | Improvement suggestion, cosmetic polish |

**Mapping Priority ke severity testing matrix:**

| P-Level | Priority | Area |
|---------|----------|------|
| P1 | Critical / High | Auth, RBAC, required fields, data format, file upload validation, form validation, cross-browser |
| P2 | Medium | Input sanitization, SQLi/XSS prevention, boundary values, error handling (400-500), UX flow, responsive |
| P3 | Low / Lowest | Rate limiting, performance, security headers, accessibility |

### 5. Scenario Naming (QATM Standard)

**Happy Path:**
```
[Role] Successfully [Verb] [Object]
```
- Role, Object → Title Case
- Verb → active (Create, Pick Up, Confirm, Submit, Delete, Update, View, Download)
- JANGAN pakai: success/succeed, do, perform, process

Contoh:
- `Nutritionist Successfully Creates Meal Plan`
- `Admin Successfully Deletes User`
- `User Successfully Views Dashboard`

**Negative:**
```
[Role] Failed to [Verb] [Object] with [Condition]
```
Contoh:
- `Admin Failed to Delete User with Invalid ID`
- `User Failed to Log In with Expired Session`
- `User Failed to Submit Form with Empty Required Field`

**Scenario Outline:** Gunakan ketika steps sama, outcome type sama, data berbeda.
Semua Examples harus Positive-only atau Negative-only.

Contoh Negative Outline:
```
User Failed to Log In with <invalid_credential>
Examples:
- Invalid password
- Empty password
- Expired session
```

Contoh Positive Outline:
```
Admin Successfully Creates User with Role <role>
Examples:
- Viewer
- Operator
- Supervisor
```

### 6. Steps / Gherkin (SCENARIO-GEN-001)

Gunakan format BDD **Given/When/And SAJA** di kolom Steps. **Then TIDAK BOLEH ada di kolom Steps.**

```gherkin
Given [initial context / precondition]
And [additional context]
When [action taken]
And [additional action]
```

Rules:
- WAJIB Given/When/And di kolom Steps
- **JANGAN tulis Then di kolom Steps** — Then masuk kolom Expected Result
- **JANGAN gabungkan langkah dengan semicolon (;)** — tiap langkah newline sendiri
- Tulis dari perspektif user/business, bukan implementasi teknis
- Di tabel markdown, gunakan `<br>` untuk line break antar langkah

**Contoh BENAR di tabel markdown:**

```
| Steps / Gherkin |
|-----------------|
| Given user is on forgot password page<br>When user enters registered email address<br>And clicks "Send Reset Link" button |
```

**Contoh SALAH:**
- ❌ `Given user is on login page; When user enters credentials; Then user is redirected` (Then di Steps, pakai semicolon)
- ❌ `Given user is on login page When user enters credentials` (tanpa newline/<br>)

### 7. Expected Result (Terukur)

Expected Result harus **spesifik dan terukur**. **WAJIB** dimulai dengan `Then`:

```
Then [expected outcome]
And [additional outcome]
```

Rules:
- **WAJIB dimulai dengan Then** — Expected Result adalah assertion, bukan action
- **Tiap baris newline sendiri** — jangan gabungkan dengan semicolon (;)
- Di tabel markdown, gunakan `<br>` untuk line break antar baris

✅ Benar:
- `Then system displays generic success message<br>And password reset email containing a token is sent to the registered email address`
- `Then response status code is 201<br>And body: { id, status: "active", created_at }`
- `Then user is redirected to dashboard<br>And welcome message displays "Welcome, Admin"`

❌ Salah:
- `User sees success message: "Account created successfully"` (tidak dimulai Then)
- `It works`
- `Success`
- `System responds correctly; user logged in` (pakai semicolon)

### 8. Requirement Traceability (RTM)

Bila PRD menyediakan Requirement ID, isi kolom O (TC_Master) atau P (API_Master):
- Format: `REQ-[MODULE]-[NUMBER]`, contoh: `REQ-AUTH-001`, `REQ-DASH-002`
- Kolom Requirement Desc (P/Q) opsional — kosongkan bila Feature sudah cukup

### 9. Automated / Test Type / Version

- **Test Type:** `Positive`, `Negative`, atau `Edge Case`
- **Automated:** `Automated` (script exists), `To Do` (planned), `Manual` (stay manual), `Cannot be Automated`
  - Default: `To Do` — QA yang memutuskan setelah review
- **Version:** versi aplikasi saat TC dibuat, contoh: `v1.0`, `v2.3.1`

### 10. Validasi Akhir

Sebelum output, periksa:
- [ ] Setiap AC memiliki minimal 1 Positive + 1 Negative scenario
- [ ] Scenario naming mengikuti standard (Role Successfully/Failed to Verb Object)
- [ ] Steps dalam format Given/When/And — **TIDAK BOLEH ada Then di Steps**
- [ ] Steps **TIDAK BOLEH** pakai semicolon (;) — tiap langkah newline sendiri
- [ ] Expected Result **WAJIB** dimulai dengan Then — tiap baris newline sendiri
- [ ] Expected Result **TIDAK BOLEH** pakai semicolon (;)
- [ ] Di tabel markdown, gunakan `<br>` untuk line break antar langkah
- [ ] Expected Result spesifik dan terukur
- [ ] Priority sesuai severity mapping
- [ ] Semua scenario grounded di PRD/AC (tidak ada yang dikarang)
- [ ] TC_ID unique dan format konsisten
- [ ] Kolom [AUTO] tidak diisi manual
- [ ] Asumsi dan gap terdokumentasi

## Output

### Output Utama: Content Siap QATM

Skill ini menghasilkan content untuk **semua 12 tab QATM**. Setiap tab memiliki output yang sesuai dengan tujuan dan sumber datanya:

#### A. TC_Master (Web/Mobile) — Kolom A-P

Disajikan dalam **tabel markdown** dengan header eksplisit:

```
| No | SubModul | TC_ID | Feature | Priority | Platform | Test Type | Automated | Version | Role (RBAC) | Scenario | Steps / Gherkin | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
```

Kolom `No` (A) dan `[AUTO] Test Level` (N) **tidak diisi** — auto-generated oleh sheet.

#### B. API_Master — Kolom A-Q

Disajikan dalam **tabel markdown** dengan header eksplisit. **⚠️ API_Master header dan note TIDAK selaras 1:1** (lihat bagian API_Master Misalignment di bawah). Output memakai header dari `09_QATM.md` sebagai acuan:

```
| No | SubModul | TC_ID | Feature | Method | Endpoint URL | Priority | Auth | Test Type | Automated | Version | Role (RBAC) | Scenario | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
```

#### C. BugReport — Kolom A-U (21 kolom)

Disajikan dalam **tabel markdown** untuk defect tracking:

```
| Bug ID | Type | Priority | Status | Feature | SubModul | Title / Summary | Description | Environment | Steps to Reproduce | Expected Result | Actual Result | Related TC_ID | Reported By | Assigned To | Date Found | Date Fixed | Sprint | Jira / Link | Notes | Screenshot / Evidence |
```

**PENTING:** BugReport hanya 21 kolom (A-U), BUKAN 22-23 kolom. Kolom `(Screenshot URL)` TIDAK ada di sheet.

**Sumber:** Hanya dari defect input nyata. **JANGAN fabrikasi bug.**

#### D. VAPT - Detail Finding — Kolom A-Z

Disajikan dalam **tabel markdown** untuk security findings:

```
| No | App | Ver | Scp | Status Fix | Status Re-VAPT | Risk | Adjusted Risk | Finding Name | Report Document | Description | Impact | Recommendation | Affected Target | Report Date | Finding Closed Date | Target Remediation Date | Time to Remediate | Security Tester | Perban BSSN | OWASP (All) | OWASP (Specific) | Tested By | Reporter | Envi | System PIC |
```

**Sumber:** Hanya dari laporan VAPT input. **JANGAN fabrikasi finding.**

#### E. VAPT - Evidence — Kolom A-Z (26 kolom)

Disajikan dalam **tabel markdown** untuk VAPT evidence & PoC. Struktur lengkap 26 kolom:

```
| No | App | Scp | Finding Name | Proof of Concept (PoC) Description | PoC Evidence 1 | PoC Evidence 2 | PoC Evidence 3 | PoC Evidence 4 | PoC Evidence 5 | PoC Evidence 6 | PoC Evidence 7 | PoC Evidence 8 | PoC Evidence 9 | PoC Evidence 10 | Re-VAPT Description | Re-VAPT Evidence 1 | Re-VAPT Evidence 2 | Re-VAPT Evidence 3 | Re-VAPT Evidence 4 | Re-VAPT Evidence 5 | Re-VAPT Evidence 6 | Re-VAPT Evidence 7 | Re-VAPT Evidence 8 | Re-VAPT Evidence 9 | Re-VAPT Evidence 10 |
```

**PENTING:** VAPT Evidence harus tepat 26 kolom (A-Z). Re-VAPT Description WAJIB di kolom P (kolom ke-16). Jika PoC Evidence kurang dari 10, sisanya kosongkan dengan tab kosong.

**Struktur Kolom:**
- **A (No):** Kode nomor temuan (contoh: vapt-bgn-ds-001)
- **B (App):** Nama aplikasi/platform
- **C (Scp):** Versi aplikasi/build number
- **D (Finding Name):** Platform/scope fitur VAPT
- **E (Proof of Concept Description):** Langkah sistematis reproduksi temuan, parameter, payload, alur eksploitasi
- **F-O (PoC Evidence 1-10):** 10 kolom untuk screenshot/evidence PoC (URL gambar, video, atau link bukti). Jika evidence < 10, kolom sisanya KOSONG (tab kosong).
- **P (Re-VAPT Description):** Hasil analisis setelah perbaikan Developer - apakah celah sudah tertutup, muncul celah baru, atau accepted
- **Q-Z (Re-VAPT Evidence 1-10):** 10 kolom untuk screenshot/evidence re-test (URL gambar, video, atau link bukti). Jika evidence < 10, kolom sisanya KOSONG (tab kosong).

**Sumber:** Hanya dari evidence input nyata. **JANGAN fabrikasi evidence.**

#### F. PerfTest

Disajikan dalam **tabel markdown** untuk performance test results:

```
| Scenario | Threshold | RPS | Error Rate | P90 | P95 | P99 | VU | CPU | Memory | Status |
```

**Sumber:** Hanya dari hasil performance testing input. **JANGAN fabrikasi metrics.**

**⚠️ Limitasi P99:** Template ini mencakup kolom P99, tetapi **tidak semua tools performance testing** menghasilkan P99. Bila data P99 tidak tersedia:
- Tandai kolom P99 sebagai `[N/A - tool tidak menyediakan]`
- **JANGAN** mengarang nilai P99 dari P95
- Status PASS/FAIL harus berdasarkan threshold yang **benar-benar diukur** — bila threshold P99 ada tetapi data P99 tidak ada, tandai sebagai `⚠️ PARTIAL: P99 threshold tidak bisa divalidasi`
- QA wajib validasi manual apakah Peak P99 melebihi threshold sebelum menandai Status = PASS

**⚠️ PerfTest Completeness Validation:**

Untuk menandai Status = **PASS** (bukan PARTIAL), wajib lengkapi:
- ✅ Threshold untuk P90, P95, P99 (jika ada data)
- ✅ VU target vs VU aktual (bandingkan)
- ✅ Threshold success criteria (RPS, Error Rate, CPU, Memory)
- ✅ Scenario description, prerequisites, monitoring evidence
- ✅ Decision/Recommendation (GO/NO-GO)
- ✅ Report URL (valid URL, bukan placeholder)

**Tandai PARTIAL jika:**
- P50 kosong (tidak ada baseline latency)
- P99 tidak menentukan PASS/FAIL (threshold P99 tidak ada)
- VU aktual tidak dibandingkan dengan target
- Scenario/prerequisites/monitoring evidence kosong
- Notes hanya placeholder
- Report URL dummy/placeholder

**Agent harus:** Validasi kelengkapan sebelum generate. Jika ada field kosong/placeholder, tandai output sebagai `⚠️ PARTIAL: PerfTest incompletely filled` dan list field yang missing.

#### G. External Test Report

Disajikan dalam **tabel markdown** atau format yang sesuai dengan evidence eksternal yang diberikan.

**Sumber:** Hanya dari evidence eksternal input. **JANGAN fabrikasi laporan.**

#### H. Summary

Disajikan sebagai **ringkasan metrik** yang dihitung dari data tab lain:

- Project info, Modul, Submodul
- QA Lead, PIC QA
- Base URL, API Version, Authentication, Environment
- Pass rate, blocker count, open bug count (dihitung dari TC_Execution, API_Execution, BugReport)

**⚠️ PENTING:** Summary metrics adalah **formula/data**, bukan fabrikasi. Hitung dari data yang sudah ada di tab lain.

**Rules Summary Auto-Calculation:**
- **Pass/Fail/Blocked count** = hitung langsung dari TC_Execution + API_Execution (kolom Latest Status)
- **Open Blocker/Bug count** = hitung dari BugReport (Status = Open + Priority = Critical/High)
- **JANGAN klaim manual** — bila tidak ada data execution, tulis `[Menunggu data eksekusi]`
- **Cross-check wajib:** Total Passed + Failed + Blocked harus = total test case yang dieksekusi
- Bila angka di Summary tidak match dengan data execution, **tolak dan minta koreksi**

#### Cross-Tab Reference Validation

**Sebelum generate output, wajib validasi konsistensi antar-tab:**

1. **Bug ID references:** API_Execution dan TC_Execution hanya boleh merujuk Bug ID yang ada di BugReport
   - Contoh: Bila BugReport hanya punya BUG-001, BUG-002 → execution tabs tidak boleh merujuk BUG-003
   
2. **TC_ID references:** TC_Execution dan API_Execution hanya boleh merujuk TC_ID yang ada di TC_Master dan API_Master
   - Contoh: Bila TC_Master hanya punya 1.1.001 s/d 1.1.006 → execution tidak boleh merujuk 1.1.007
   
3. **VAPT Finding references:** VAPT - Helper hanya boleh menghitung finding yang ada di VAPT - Detail Finding
   - Contoh: Bila Detail Finding hanya punya 3 finding → Helper tidak boleh klaim 5 finding
   
4. **Status consistency:** Status values harus konsisten antar-tab
   - VAPT - Detail Finding dan VAPT - Evidence harus punya Status Re-VAPT yang sama untuk finding yang sama
   - BugReport Status dan execution tabs Latest Status harus sinkron untuk bug yang sama

**Validasi sebelum generate:**
- Baca semua data dari tab sumber (TC_Master, API_Master, BugReport, VAPT - Detail Finding)
- Build reference list: Bug IDs, TC IDs, VAPT Finding IDs
- Saat generate execution/helper tabs, **tolak** bila ada referensi ke ID yang tidak ada di reference list
- Laporkan mismatch: "BugReport hanya punya BUG-001, BUG-002 — tidak bisa generate referensi BUG-003 di API_Execution"

#### I. TC_Execution & API_Execution

**TIDAK digenerate** — execution status hanya dari hasil eksekusi nyata. Referensi format:

```
| TC_ID | SubModul | Feature | Priority | Platform | Scenario | [AUTO] Test Level | [Tanggal 1] | [Tanggal 2] | ... | [AUTO] Latest Status |
```

Status values: `TODO`, `PASSED`, `FAILED`, `BLOCKED`, `IN PROGRESS`

**JANGAN fabrikasi PASSED/FAILED** — hanya dari input user setelah eksekusi.

#### J. VAPT - Helper

Referensi format untuk VAPT helper data. **JANGAN fabrikasi counts/metrics.**

**Status Re-VAPT yang valid untuk Helper:** `Open` atau `Closed`
- `Open` = celah belum tertutup, masih aktif
- `Closed` = celah sudah diperbaiki dan diverifikasi
- ❌ **JANGAN** pakai `Pending`, `In Progress`, `TBD` — formula Helper hanya menghitung Open/Closed

**Validasi sebelum generate:** Pastikan semua Status Re-VAPT di VAPT - Detail Finding bernilai `Open` atau `Closed`. Bila ada nilai lain, minta user konfirmasi sebelum generate Helper.

#### K. Appendix

Disajikan sebagai **dokumentasi tambahan**:

- Workflow guide
- Glossary
- References

**Sumber:** Dari konteks PRD/AC dan standar QATM.

#### L. Ringkasan Coverage (TC_Master + API_Master)

Tabel ringkasan yang menunjukkan:
- Jumlah scenario per AC/Feature
- Breakdown Positive / Negative / Edge
- Breakdown per Priority
- Coverage gap (AC yang tidak punya scenario karena PRD tidak lengkap)

#### M. Asumsi & Gap

Daftar eksplisit:
- Asumsi yang dipakai (dengan prefix `⚠️ ASUMSI:`)
- Gap requirement yang perlu dikonfirmasi (dengan prefix `❓ KONFIRMASI:`)
- Rekomendasi untuk melengkapi PRD

#### N. Checklist Validasi

Checklist poin dari langkah validasi akhir di atas.

### Format Output untuk Import

Untuk copy-paste ke Google Sheets, output disajikan dalam **tabel markdown** yang bisa langsung di-copy ke sheet. Header kolom ditulis eksplisit (nama header, bukan huruf kolom) agar tidak ambigu.

Bila diminta, bisa juga dalam format **TSV (tab-separated values)** untuk import langsung.

## Detail Per Kolom — TC_Master (A-P)

Setiap kolom wajib diisi (kecuali yang bertanda AUTO). Berikut aturan detail per kolom:

### Kolom A — No
- **Diisi:** ❌ JANGAN diisi
- **Keterangan:** Row number, auto-filled oleh Google Sheets saat data dimasukkan
- **Sumber:** Auto

### Kolom B — SubModul
- **Diisi:** Kode atau nama SubModule
- **Format:** 
  - Layered project: `1.1`, `1.2`, `2.1`
  - Flat project: `Talenta`, `e-Office`, `SIMPEG`
- **Aturan:** 
  - Harus IDENTICAL dengan SubModul di Summary dan API_Master
  - Smallest standalone unit dalam hierarchy Project > Module > SubModule > Feature
- **Contoh:** `1.1`, `1.2`, `Talenta`
- **Validasi:** Tidak boleh kosong; harus konsisten di semua baris dalam satu SubModule

### Kolom C — TC_ID
- **Diisi:** Test Case ID — unique identifier
- **Format (dari 09_QATM.md v2.1):** `[SubModul].[3-digit]`
  - Web/Mobile: `1.1.001`, `1.1.002`, `1.2.001`
  - Flat project: `Talenta.001`, `e-Office.001`
- **Format alternatif (dari sheet notes):** `TC001`, `TC-LOGIN-001` — dipakai bila konvensi tim berbeda
- **Aturan:**
  - Harus unique dalam 1 modul
  - JANGAN diubah setelah dibuat (traceability)
  - Gunakan format konsisten di seluruh SubModule
  - Penomoran 3-digit mulai dari 001, increment per scenario
  - Prefix API untuk API_Master (lihat bagian API_Master)
- **Cara menghindari duplikasi:**
  - Bila generate untuk SubModule yang sudah ada TC di sheet: cek ID terakhir, lanjutkan penomoran
  - Bila generate baru: mulai dari 001
  - Bila tidak tahu ID terakhir: gunakan `[SubModul].XXX` dan tandai `⚠️ ASUMSI: ID lanjutan, perlu dicek terhadap sheet existing`
- **Contoh:** `1.1.001`, `1.1.002`, `Talenta.005`
- **Validasi:** Format `[SubModul].[3-digit]`; tidak boleh duplikat dalam satu set output

### Kolom D — Feature
- **Diisi:** Nama fitur atau halaman spesifik
- **Format:** Teks bebas, konsisten
- **Aturan:** Digunakan untuk grouping Coverage per Feature di Summary
- **Contoh:** `Login Page`, `Checkout Flow`, `User Management`, `Meal Plan`
- **Validasi:** Tidak boleh kosong; harus konsisten penamaan (satu fitur = satu nama)

### Kolom E — Priority
- **Diisi:** Priority & Impact
- **Nilai yang diizinkan:** `Critical`, `High`, `Medium`, `Low`, `Lowest`
- **Aturan (dari sheet notes):**
  - Critical → Must PASS before release. FAIL = release BLOCKED
  - High → Must PASS in same sprint. FAIL = needs PM approval
  - Medium → Potential blocker. Fix before UAT
  - Low → Non-blocker. Fix in next sprint
  - Lowest → Nice to have. Optional
- **Auto Test Level:** Critical/High/Medium → Smoke; Low/Lowest → Regression
- **Sumber derivasi:** SCENARIO-GEN-001 priority definitions + severity mapping
- **Contoh:** `Critical`, `High`, `Medium`
- **Validasi:** Harus salah satu dari 5 nilai yang diizinkan; case-sensitive

### Kolom F — Platform
- **Diisi:** Target platform
- **Nilai yang diizinkan:** `Web`, `Mobile`, `Web & Mobile`
- **Aturan:** Ditentukan dari konteks PRD
- **Contoh:** `Web`, `Mobile`
- **Validasi:** Harus salah satu dari 3 nilai; tidak boleh kosong

### Kolom G — Test Type
- **Diisi:** Kategori skenario — BUKAN Functional/Regression (itu di Test Level)
- **Nilai yang diizinkan:** `Positive`, `Negative`, `Edge Case`
- **Aturan:**
  - Positive = happy path (valid data, expected flow)
  - Negative = error case (invalid input, rejected action)
  - Edge Case = boundary condition
- **Contoh:** `Positive`, `Negative`, `Edge Case`
- **Validasi:** Harus salah satu dari 3 nilai; case-sensitive

### Kolom H — Automated
- **Diisi:** Status otomasi
- **Nilai yang diizinkan:** `Automated`, `To Do`, `Manual`, `Cannot be Automated`
- **Aturan:**
  - Automated = script exists and runs
  - To Do = planned, not yet done
  - Manual = decided to stay manual
  - Cannot be Automated = technically not possible
- **Default:** `To Do` — QA yang memutuskan setelah review
- **Contoh:** `To Do`, `Automated`, `Manual`
- **Validasi:** Harus salah satu dari 4 nilai

### Kolom I — Version
- **Diisi:** App version saat TC dibuat
- **Format:** `v[major].[minor]` atau `v[major].[minor].[patch]`
- **Contoh:** `v1.0`, `v2.3`, `v1.0.0`
- **Validasi:** Format v + angka; tidak boleh kosong

### Kolom J — Role (RBAC)
- **Diisi:** User role yang menjalankan scenario
- **Nilai yang diizinkan:** `Admin`, `Super Admin`, `User`, `Viewer`, `Operator`, `Supervisor`, `Guest` (dan role spesifik dari PRD)
- **Aturan:**
  - Digunakan untuk verify test coverage per role
  - Untuk confirm access control (RBAC) benar
  - Untuk ensure 403 Forbidden untuk unauthorized roles
- **Contoh:** `Admin`, `User`, `Nutritionist`
- **Validasi:** Tidak boleh kosong; role harus ada di PRD

### Kolom K — Scenario
- **Diisi:** Judul skenario mengikuti Scenario Naming Standard
- **Format:**
  - Happy Path: `[Role] Successfully [Verb] [Object]`
  - Negative: `[Role] Failed to [Verb] [Object] with [Condition]`
  - Scenario Outline: gunakan `<variable>` untuk data yang bervariasi + Examples list
- **Aturan:**
  - Role, Object → Title Case
  - Verb → active (Create, Pick Up, Confirm, Submit)
  - JANGAN: success/succeed, do, perform, process
  - Untuk Outline: semua Examples harus Positive-only atau Negative-only
- **Contoh:** `Nutritionist Successfully Creates Meal Plan`, `Admin Failed to Delete User with Invalid ID`
- **Validasi:** Harus mengikuti format standard; tidak boleh pakai verb terlarang

### Kolom L — Steps / Gherkin
- **Diisi:** Langkah test dalam format BDD — **HANYA Given/When/And**
- **Format:**
  ```
  Given [initial context]
  And [additional context]
  When [action taken]
  And [additional action]
  ```
- **Aturan:**
  - WAJIB Given/When/And
  - **Then TIDAK BOLEH ada di kolom ini** — Then masuk kolom M (Expected Result)
  - **JANGAN gabungkan langkah dengan semicolon (;)** — tiap langkah newline sendiri
  - Tulis dari perspektif user/business
  - Di tabel markdown, gunakan `<br>` untuk line break antar langkah
- **Contoh BENAR:**
  ```
  Given user is on forgot password page
  When user enters registered email address
  And clicks "Send Reset Link" button
  ```
- **Contoh SALAH:**
  - ❌ `Given user is on login page; When user enters credentials; Then user is redirected` (Then di Steps, pakai semicolon)
- **Validasi:** Format Given/When/And; **TOLAK jika ada Then**; **TOLAK jika ada semicolon**

### Kolom M — Expected Result
- **Diisi:** Apa yang harus terjadi bila test PASS — **WAJIB dimulai dengan Then**
- **Format:**
  ```
  Then [expected outcome]
  And [additional outcome]
  ```
- **Aturan:**
  - **WAJIB dimulai dengan Then** — Expected Result adalah assertion
  - **JANGAN gabungkan dengan semicolon (;)** — tiap baris newline sendiri
  - Di tabel markdown, gunakan `<br>` untuk line break antar baris
- **Contoh BENAR:**
  - `Then system displays generic success message<br>And password reset email containing a token is sent to the registered email address`
  - `Then error message "Invalid credentials" is displayed<br>And user remains on login page`
  - `Then user is redirected to dashboard<br>And welcome message displays "Welcome, Admin"`
- **Contoh SALAH:**
  - ❌ `User sees success message` (tidak dimulai Then)
  - ❌ `It works; success` (tidak dimulai Then, pakai semicolon)
- **Validasi:** Tidak boleh kosong; harus dimulai Then; harus mengandung assertion konkret; TOLAK jika pakai semicolon

### Kolom N — [AUTO] Test Level
- **Diisi:** ❌ JANGAN diisi
- **Keterangan:** Auto-calculated oleh sheet berdasarkan Priority:
  - Critical/High/Medium → `Smoke`
  - Low/Lowest → `Regression`
- **Validasi:** Harus kosong di output

### Kolom O — Requirement ID
- **Diisi:** Link test case ke requirement (RTM)
- **Format:** `REQ-[MODULE]-[NUMBER]`
- **Aturan:** Kosongkan bila tidak menggunakan RTM atau PRD tidak menyediakan
- **Contoh:** `REQ-AUTH-001`, `REQ-DASH-002`
- **Validasi:** Format REQ-[MODULE]-[NUMBER] bila diisi

### Kolom P — Requirement Desc
- **Diisi:** Deskripsi singkat requirement
- **Format:** Teks bebas, 1 kalimat
- **Aturan:** Opsional — kosongkan bila kolom Feature sudah cukup
- **Contoh:** `User can login with email & password`, `System validates email format`
- **Validasi:** Boleh kosong

## Detail Per Kolom — API_Master (A-Q)

### ⚠️ API_Master Misalignment (WAJIB DIBACA)

**Header dan note di Google Sheet API_Master TIDAK selaras 1:1.** Berdasarkan analisis QATM-COLUMNS.md dan QATM_SHEET_NOTES.md, note per cell tampak bergeser 1 posisi ke kanan dari header untuk kolom C-L, lalu M-Q selaras kembali.

| Kolom | Header di Sheet | Note di Sheet (mungkin bergeser) |
|-------|-----------------|----------------------------------|
| A | No | API TEST ID |
| B | SubModul | MODUL |
| C | TC_ID | ENDPOINT |
| D | Feature | METHOD |
| E | Method | TEST SCENARIO |
| F | Endpoint URL | REQUEST BODY / PARAMS |
| G | Priority | PRIORITY ✅ |
| H | Auth | EXPECTED STATUS CODE |
| I | Test Type | EXPECTED RESPONSE |
| J | Automated | TEST LEVEL |
| K | Version | FEATURE |
| L | Role (RBAC) | NOTES |
| M | Scenario | SCENARIO ✅ |
| N | Expected Result | Expected Result ✅ |
| O | [AUTO] Test Level | [AUTO] Test Level ✅ |
| P | Requirement ID | Requirement ID ✅ |
| Q | Requirement Desc | Requirement Desc ✅ |

**Keputusan untuk skill ini:** Output memakai **header dari `09_QATM.md` v2.1** (kolom A-Q yang sudah established di template) sebagai acuan, BUKAN header sheet mentah dan BUKAN note sheet mentah. QA yang mengisi sheet harus menyesuaikan kolom sesuai header sheet aktual saat input.

**JANGAN diam-diam menganggap sheet sudah diperbaiki.** Bila header sheet berbeda dari output ini, QA yang menyesuaikan posisi kolom saat input.

### Kolom A — No (API Test ID)
- **Diisi:** ❌ JANGAN diisi (auto row number) ATAU isi API Test ID bila sheet memakai kolom ini
- **Format (bila diisi manual):** `API001`, `API002`, `API003`
- **Aturan:** Unique identifier; format tergantung konvensi sheet aktual
- **Keterangan:** Karena misalignment, kolom ini mungkin berfungsi sebagai API Test ID di sheet

### Kolom B — SubModul
- **Diisi:** Kode SubModule — HARUS IDENTICAL dengan TC_Master
- **Format:** Sama dengan TC_Master (layered: `1.1`, flat: `Talenta`)
- **Aturan:** Match Summary > Modul; digunakan Dashboard untuk merge coverage
- **Contoh:** `1.1`, `API`
- **Validasi:** Tidak boleh kosong; harus match dengan TC_Master

### Kolom C — TC_ID
- **Diisi:** API Test Case ID
- **Format (dari 09_QATM.md v2.1):** `API.[SVC].[FEAT].[3-digit]`
  - `API.AUTH.LOG.001` — Auth service, Login feature, scenario 001
  - `API.USER.CRUD.001` — User service, CRUD feature, scenario 001
  - `API.PAYMENT.TRX.005` — Payment service, Transaction feature, scenario 005
- **Format alternatif (dari sheet notes):** `API001`, `API002`
- **Aturan:**
  - Unique dalam 1 modul
  - JANGAN diubah setelah dibuat
  - Prefix `API` membedakan dari TC_Master
  - [SVC] = service/microservice (3-4 huruf), [FEAT] = feature (3-4 huruf)
- **Contoh:** `API.AUTH.LOG.001`, `API.USER.PROF.003`
- **Validasi:** Format API.[SVC].[FEAT].[3-digit]

### Kolom D — Feature
- **Diisi:** Nama fitur API
- **Format:** Teks bebas, konsisten
- **Contoh:** `Login`, `User Management`, `Payment Gateway`
- **Validasi:** Tidak boleh kosong

### Kolom E — Method
- **Diisi:** HTTP Method
- **Nilai yang diizinkan:** `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`, `OPTIONS`
- **Contoh:** `POST`, `GET`, `PUT`
- **Validasi:** Harus HTTP method yang valid, UPPERCASE

### Kolom F — Endpoint URL
- **Diisi:** API endpoint path (RELATIVE dari Base URL)
- **Format:** `/api/v1/[resource]`, `/api/v1/[resource]/{id}`
- **Aturan:**
  - Relative path, tanpa Base URL
  - Base URL diambil dari Summary tab
  - Gunakan path parameter `{id}` untuk resource spesifik
- **Contoh:** `/api/v1/auth/login`, `/api/v1/users/{id}`, `/api/v1/products`
- **Validasi:** Harus dimulai dengan `/`; tidak boleh mengandung Base URL

### Kolom G — Priority
- **Diisi:** Priority — sama dengan aturan TC_Master
- **Nilai yang diizinkan:** `Critical`, `High`, `Medium`, `Low`, `Lowest`
- **Aturan:** Berdasarkan endpoint importance
- **Contoh:** `Critical`, `High`
- **Validasi:** Harus salah satu dari 5 nilai

### Kolom H — Auth
- **Diisi:** Authentication yang dibutuhkan endpoint
- **Nilai yang diizinkan:** `Bearer Token`, `Basic Auth`, `API Key`, `OAuth 2.0`, `Session Cookie`, `None`
- **Contoh:** `Bearer Token`, `None`
- **Validasi:** Harus menyebutkan tipe auth; `None` untuk public endpoint

### Kolom I — Test Type
- **Diisi:** Kategori skenario — sama dengan aturan TC_Master
- **Nilai yang diizinkan:** `Positive`, `Negative`, `Edge Case`
- **Contoh:** `Positive`, `Negative`

### Kolom J — Automated
- **Diisi:** Status otomasi — sama dengan aturan TC_Master
- **Nilai yang diizinkan:** `Automated`, `To Do`, `Manual`, `Cannot be Automated`
- **Default:** `To Do`
- **Catatan:** API test lebih mudah diotomasi; rekomendasi: `Automated` untuk positive cases

### Kolom K — Version
- **Diisi:** API version saat TC dibuat
- **Format:** `v[major].[minor]`
- **Contoh:** `v1.0`, `v2.0`
- **Validasi:** Format v + angka

### Kolom L — Role (RBAC)
- **Diisi:** User role — sama dengan aturan TC_Master
- **Contoh:** `Admin`, `User`, `Guest`

### Kolom M — Scenario
- **Diisi:** Judul skenario dengan status code suffix
- **Format:**
  - Happy Path: `[Role] Successfully [Verb] [Object] -- [status]`
  - Negative: `[Role] Failed to [Verb] [Object] with [Condition] -- [status]`
  - Scenario Outline: sama dengan aturan TC_Master, dengan status code
- **Aturan:** Sertakan HTTP status code di akhir setelah `--`
- **Contoh:**
  - `User Successfully Creates Meal Plan -- 201`
  - `User Failed to Authenticate with Invalid Token -- 401`
  - `Admin Failed to Delete User with Invalid ID -- 404`
- **Scenario Outline:**
  ```
  User Failed to Authenticate with <auth_condition> -- 401
  Examples:
  - Invalid token
  - Empty token
  - Expired token
  ```
  Rule: semua Examples = same type dan same status. Pisahkan Outline untuk 401 vs 403 — different scenarios.

### Kolom N — Expected Result
- **Diisi:** Expected Result dalam Gherkin Then format — **WAJIB dimulai dengan Then**
- **Format:**
  ```
  Then [HTTP status code] [status text]
  And body: { key_fields }
  ```
- **Aturan:**
  - WAJIB menyertakan HTTP status code + key response body fields
  - **JANGAN gabungkan dengan semicolon (;)** — tiap baris newline sendiri
  - Di tabel markdown, gunakan `<br>` untuk line break antar baris
- **Contoh BENAR:**
  - Positive: `Then 201 Created<br>And body: { id, status: "active", created_at }`
  - Negative: `Then 400 Bad Request<br>And body: { error: "field X is required" }`
  - Auth: `Then 401 Unauthorized<br>And body: { message: "Token invalid or expired" }`
- **Contoh SALAH:**
  - ❌ `201 Created; body: { id, status: "active" }` (tidak dimulai Then, pakai semicolon)
- **Validasi:** Harus dimulai Then; harus mengandung status code + response body assertion; TOLAK jika pakai semicolon

### Kolom O — [AUTO] Test Level
- **Diisi:** ❌ JANGAN diisi
- **Keterangan:** Auto-calculated, sama dengan TC_Master kolom N

### Kolom P — Requirement ID
- **Diisi:** Sama dengan TC_Master kolom O
- **Format:** `REQ-[MODULE]-[NUMBER]`

### Kolom Q — Requirement Desc
- **Diisi:** Sama dengan TC_Master kolom P
- **Aturan:** Opsional

## Hubungan dengan Tab Eksekusi (BATAS PENTING)

### TC_Execution / API_Execution — JANGAN DIFABRIKASI

Skill ini menghasilkan **master scenario** (TC_Master / API_Master). Kolom eksekusi (TC_Execution / API_Execution) adalah ranah terpisah:

- **Kolom sync [AUTO]:** TC_ID, SubModul, Feature, Priority, Platform, Scenario, Test Level — di-sync otomatis oleh sheet dari master; **JANGAN diisi manual**
- **Kolom status eksekusi (tanggal):** TODO/PASSED/FAILED/BLOCKED — diisi setelah eksekusi; **JANGAN difabrikasi oleh skill ini**
- **Latest Status:** Auto-calculated; **JANGAN diisi**

### Summary — JANGAN DIFABRIKASI

Summary adalah KPI dashboard auto-calculated. Skill ini **tidak** menghasilkan isian Summary.

### BugReport, PerfTest, VAPT — DI LUAR SCOPE

Skill ini khusus generate skenario di TC_Master dan API_Master. Tidak mencakup:
- BugReport (defect tracking)
- PerfTest (performance testing)
- VAPT (security testing)
- External Test Report

## Contoh Hasil Lengkap

### Contoh 1: Web/Mobile — Fitur Login

**PRD Context:**
- Project: SINET Mobile App
- Module: 1 (Authentication)
- SubModule: 1.1 (Login)
- AC-001: User dapat login dengan email dan password valid
- AC-002: Sistem menolak login dengan kredensial invalid
- AC-003: Sistem memvalidasi format email
- AC-004: User tidak bisa akses tanpa login
- Roles: User, Admin
- Platform: Web & Mobile
- Version: v2.3.1

#### Baris TC_Master:

| No | SubModul | TC_ID | Feature | Priority | Platform | Test Type | Automated | Version | Role (RBAC) | Scenario | Steps / Gherkin | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
|----|----------|-------|---------|----------|----------|-----------|-----------|---------|-------------|----------|-----------------|-----------------|-------------------|----------------|------------------|
| | 1.1 | 1.1.001 | Login Page | Critical | Web & Mobile | Positive | To Do | v2.3.1 | User | User Successfully Logs In with Valid Credentials | Given user is on login page<br>When user enters valid email and password<br>And clicks login button | Then user is redirected to dashboard<br>And welcome message displays user name | | REQ-AUTH-001 | User can login with email & password |
| | 1.1 | 1.1.002 | Login Page | High | Web & Mobile | Negative | To Do | v2.3.1 | User | User Failed to Log In with Invalid Password | Given user is on login page<br>When user enters valid email and invalid password<br>And clicks login button | Then error message "Invalid credentials" is displayed<br>And user remains on login page | | REQ-AUTH-002 | System rejects login with invalid credentials |
| | 1.1 | 1.1.003 | Login Page | High | Web & Mobile | Negative | To Do | v2.3.1 | User | User Failed to Log In with Empty Password | Given user is on login page<br>When user enters valid email and leaves password field empty<br>And clicks login button | Then error message "Password is required" is displayed<br>And login button is disabled | | REQ-AUTH-003 | System validates required fields |
| | 1.1 | 1.1.004 | Login Page | Medium | Web & Mobile | Negative | To Do | v2.3.1 | User | User Failed to Log In with Invalid Email Format | Given user is on login page<br>When user enters email without "@" symbol and valid password<br>And clicks login button | Then error message "Invalid email format" is displayed | | REQ-AUTH-003 | System validates email format |
| | 1.1 | 1.1.005 | Login Page | Critical | Web & Mobile | Negative | To Do | v2.3.1 | Guest | Guest Failed to Access Dashboard Without Login | Given guest user is not authenticated<br>When guest navigates to dashboard URL directly | Then guest is redirected to login page<br>And message "Please log in to continue" is displayed | | REQ-AUTH-004 | User cannot access without login |
| | 1.1 | 1.1.006 | Login Page | Medium | Web & Mobile | Edge Case | To Do | v2.3.1 | User | User Successfully Logs In with Maximum Password Length | Given user has account with 128-character password<br>When user enters valid email and 128-character password<br>And clicks login button | Then user is redirected to dashboard<br>And login succeeds with maximum valid password length | | REQ-AUTH-001 | User can login with valid credentials |

#### Ringkasan Coverage:

| AC | Positive | Negative | Edge | Total |
|----|----------|----------|------|-------|
| AC-001 (Valid login) | 1 | — | 1 | 2 |
| AC-002 (Invalid credentials) | — | 1 | — | 1 |
| AC-003 (Email validation) | — | 2 | — | 2 |
| AC-004 (Auth required) | — | 1 | — | 1 |
| **Total** | **1** | **4** | **1** | **6** |

| Priority | Count |
|----------|-------|
| Critical | 2 |
| High | 2 |
| Medium | 2 |

#### Asumsi & Gap:
- ⚠️ ASUMSI: Maksimum password length 128 karakter (tidak disebutkan di PRD, memakai default reasonable)
- ⚠️ ASUMSI: Login button disabled state untuk empty password (tidak eksplisit di PRD)
- ❓ KONFIRMASI: Apakah ada rate limiting untuk failed login attempts? (tidak disebutkan di PRD)
- ❓ KONFIRMASI: Apakah ada session timeout? (tidak disebutkan di PRD)

### Contoh 2: API — Endpoint Create User

**PRD Context:**
- Project: Customer Portal
- Module: 2 (User Management)
- SubModule: 2.1 (User API)
- API: POST /api/v1/users
- Auth: Bearer Token
- Roles: Admin (create), User (no access)
- Request body: `{ "name": string, "email": string, "role": "Admin" | "User" | "Viewer" }`
- Validasi: name required (1-100 chars), email required (valid format), role required (enum)
- Success: 201 Created
- Errors: 400 Bad Request, 401 Unauthorized, 403 Forbidden
- Version: v1.0

#### Baris API_Master:

| No | SubModul | TC_ID | Feature | Method | Endpoint URL | Priority | Auth | Test Type | Automated | Version | Role (RBAC) | Scenario | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
|----|----------|-------|---------|--------|-------------|----------|------|-----------|-----------|---------|-------------|----------|-----------------|-------------------|----------------|------------------|
| | 2.1 | API.USER.CRE.001 | User Management | POST | /api/v1/users | Critical | Bearer Token | Positive | To Do | v1.0 | Admin | Admin Successfully Creates User with Valid Data -- 201 | Then 201 Created<br>And body: { id, name, email, role, status: "active", created_at } | | REQ-USER-001 | Admin can create new user |
| | 2.1 | API.USER.CRE.002 | User Management | POST | /api/v1/users | Critical | Bearer Token | Negative | To Do | v1.0 | Admin | Admin Failed to Create User with Missing Required Field -- 400 | Then 400 Bad Request<br>And body: { error: "name is required" } | | REQ-USER-002 | System validates required fields |
| | 2.1 | API.USER.CRE.003 | User Management | POST | /api/v1/users | High | Bearer Token | Negative | To Do | v1.0 | Admin | Admin Failed to Create User with Invalid Email Format -- 400 | Then 400 Bad Request<br>And body: { error: "email format is invalid" } | | REQ-USER-002 | System validates email format |
| | 2.1 | API.USER.CRE.004 | User Management | POST | /api/v1/users | High | Bearer Token | Negative | To Do | v1.0 | Admin | Admin Failed to Create User with Invalid Role Value -- 400 | Then 400 Bad Request<br>And body: { error: "role must be one of: Admin, User, Viewer" } | | REQ-USER-002 | System validates role enum |
| | 2.1 | API.USER.CRE.005 | User Management | POST | /api/v1/users | Critical | Bearer Token | Negative | To Do | v1.0 | User | User Failed to Create User Without Admin Permission -- 403 | Then 403 Forbidden<br>And body: { error: "Insufficient permissions" } | | REQ-USER-003 | Only Admin can create users |
| | 2.1 | API.USER.CRE.006 | User Management | POST | /api/v1/users | Critical | None | Negative | To Do | v1.0 | Guest | Guest Failed to Create User Without Authentication -- 401 | Then 401 Unauthorized<br>And body: { message: "Token invalid or missing" } | | REQ-USER-004 | Authentication required |
| | 2.1 | API.USER.CRE.007 | User Management | POST | /api/v1/users | Medium | Bearer Token | Edge Case | To Do | v1.0 | Admin | Admin Successfully Creates User with Maximum Name Length -- 201 | Then 201 Created<br>And body: { name: "<100 chars>" } | | REQ-USER-001 | Admin can create new user |
| | 2.1 | API.USER.CRE.008 | User Management | POST | /api/v1/users | Medium | Bearer Token | Negative | To Do | v1.0 | Admin | Admin Failed to Create User with Name Exceeding Maximum Length -- 400 | Then 400 Bad Request<br>And body: { error: "name must be 1-100 characters" } | | REQ-USER-002 | System validates field length |

#### Ringkasan Coverage:

| AC | Positive | Negative | Edge | Total |
|----|----------|----------|------|-------|
| Create user valid | 1 | — | 1 | 2 |
| Required field validation | — | 1 | — | 1 |
| Format/Enum validation | — | 2 | — | 2 |
| Authorization (RBAC) | — | 1 | — | 1 |
| Authentication | — | 1 | — | 1 |
| **Total** | **1** | **5** | **1** | **7** |

| Priority | Count |
|----------|-------|
| Critical | 4 |
| High | 2 |
| Medium | 2 |

#### Asumsi & Gap:
- ⚠️ ASUMSI: Response body field names (id, name, email, role, status, created_at) — berdasarkan common REST API convention
- ⚠️ ASUMSI: Name field batas 1-100 karakter — tidak eksplisit di PRD
- ❓ KONFIRMASI: Apakah email uniqueness divalidasi? Response untuk duplicate email? (409 Conflict?)

## Data Validation & Dropdown Values

**WAJIB** menggunakan nilai dropdown yang tepat sesuai tab/field. Jangan pakai nilai di luar list ini — sheet akan reject atau agent akan generate data invalid.

### BugReport

| Field | Valid Values |
|-------|--------------|
| **Type** | `Web`, `Mobile`, `API` (BUKAN `Bug`/`Improvement`/`Functional`) |
| **Priority** | `Critical`, `High`, `Medium`, `Low` |
| **Status** | `Open`, `In Progress`, `Fixed`, `Verified`, `In Progress VAPT`, `Done VAPT`, `Closed`, `Won't Fix`, `Reopen` |
| **Environment** | `Dev`, `Staging / UAT`, `Production`, `All` |

### TC_Master & API_Master

| Field | Valid Values |
|-------|--------------|
| **Priority** | `Critical`, `High`, `Medium`, `Low`, `Lowest` |
| **Platform** | `Web`, `Mobile`, `Web & Mobile` |
| **Test Type** | `Positive`, `Negative`, `Edge Case` |
| **Automated** | `Automated`, `To Do`, `Manual`, `Cannot be Automated` |

### TC_Execution & API_Execution

| Field | Valid Values |
|-------|--------------|
| **Status** | `TODO`, `PASSED`, `FAILED`, `BLOCKED` |

**Note:** Status kolom tanggal harus diisi dengan nilai valid di atas. Jangan pakai placeholder seperti `[Menunggu eksekusi]`. Untuk baris yang belum dieksekusi, gunakan `TODO` atau kosongkan.

### External Test Report

| Field | Valid Values |
|-------|--------------|
| **Status** | `Not Started`, `In Review`, `Approved`, `Rejected`, `Not Applicable` |
| **Overall** | `Ready for Closure` |
| **Test Type** | `Functional`, `Performance`, `Security`, `Compatibility`, `Usability` |
| **Environment** | `Dev`, `Staging / UAT`, `Production`, `All` |

### PerfTest

| Field | Valid Values / Format | Validation Rules |
|-------|----------------------|------------------|
| **Scenario** | Teks deskriptif | Harus jelas dan spesifik |
| **Threshold** | `P95 < [X]ms` atau `P99 < [X]ms` | Harus specify percentile + latency |
| **RPS** | Number > 0 | Integer atau decimal |
| **Error Rate** | 0.00 - 100.00 | Percentage |
| **P50** | Number > 0 | Baseline latency (wajib untuk completeness) |
| **P90** | Number > 0 | Must be < P95 |
| **P95** | Number > 0 | Must be < P99, harus < Threshold |
| **P99** | Number > 0 | Must be > P95 |
| **VU** | Integer > 0 | Virtual Users (target vs aktual harus dibandingkan) |
| **CPU** | 0.00 - 100.00 | Percentage |
| **Memory** | 0.00 - 100.00 | Percentage |
| **Status** | `PASS`, `FAIL`, `INCONCLUSIVE` | Auto-determine atau manual |
| **Decision** | `PENDING`, `APPROVED`, `REJECTED`, `FIXED IN RETEST`, `NOT YET` | Wajib diisi |
| **Run ID** | Teks | Unique identifier untuk test run |
| **Duration** | Format waktu | Contoh: `5m`, `1h 30m` |
| **Total Requests** | Number > 0 | Total HTTP requests during test |

**Status Determination:**
- **PASS** jika: P95/P99 < Threshold, Error Rate ≤ 1%, CPU ≤ 80%, Memory ≤ 85%, dan semua field completeness terpenuhi
- **FAIL** jika: salah satu kondisi di atas tidak terpenuhi
- **INCONCLUSIVE** jika: data aktual tidak lengkap (missing actual data)

**⚠️ Completeness Validation:**

Untuk menandai Status = **PASS** (bukan INCONCLUSIVE), wajib lengkapi:
- ✅ Threshold untuk P90, P95, P99 (jika ada data)
- ✅ P50 sebagai baseline latency
- ✅ VU target vs VU aktual (bandingkan)
- ✅ Threshold success criteria (RPS, Error Rate, CPU, Memory)
- ✅ Scenario description, prerequisites, monitoring evidence
- ✅ Decision (PENDING/APPROVED/REJECTED/FIXED IN RETEST/NOT YET)
- ✅ Report URL (valid URL, bukan placeholder)
- ✅ Run ID (unique identifier)
- ✅ Duration (test duration)
- ✅ Total Requests (jumlah request)

**Tandai INCONCLUSIVE jika:**
- Data aktual tidak lengkap (missing actual data)
- P50 kosong (tidak ada baseline latency)
- VU aktual tidak dibandingkan dengan target
- Scenario/prerequisites/monitoring evidence kosong
- Notes hanya placeholder
- Report URL dummy/placeholder
- Run ID/Duration/Total Requests kosong

Agent harus validasi kelengkapan sebelum generate. Jika ada field kosong/placeholder, tandai output sebagai `⚠️ INCONCLUSIVE: Missing actual data` dan list field yang missing.

**Anti-fabrikasi:** Skill hanya format hasil, bukan generate metrics. Metrics harus dari hasil test aktual (K6, JMeter, dll).

### VAPT - Detail Finding

| Field | Valid Values |
|-------|--------------|
| **Status Fix (Dev/Pentester)** | `Todo`, `On Progress Remediation`, `Ready to Retest`, `On Progress Retest`, `Done`, `Accepted`, `False Positive`, `Duplicated`, `Out of Scope` |
| **Status Re-VAPT (Pentester)** | `Open`, `Closed` |
| **Security Tester** | `Peruri`, `BSSN`, `MII`, `Telkomsigma` |
| **Risk** | `Critical`, `High`, `Medium`, `Low`, `Info` |
| **Perban BSSN** | `Web - Validasi Input`, `Web - Autentikasi`, `Web - Penanganan Eror dan Pencatatan log`, `Mobile`, `N/A` |
| **Environment** | `Local`, `Development`, `Staging`, `Production` |
| **OWASP All Platform** | `A01:2025 - Broken Access Control`, `A02:2025 - Security Misconfiguration`, `A03:2025 - Software Supply Chain Failures`, `A04:2025 - Cryptographic Failures`, `A05:2025 - Injection`, `A06:2025 - Insecure Design`, `A07:2025 - Authentication Failures`, `A08:2025 - Software or Data Integrity Failures`, `A09:2025 - Security Logging & Alerting Failures`, `A10:2025 - Mishandling of Exceptional Conditions` |
| **OWASP API** | `API1: 2023 - Broken Object Level Authorization`, `API2: 2023 - Broken Authentication`, `API3: 2023 - Broken Object Property Level Authorization`, `API4: 2023 - Unrestricted Resource Consumption`, `API5: 2023 - Broken Function Level Authorization`, `API6: 2023 - Unrestricted Access to Sensitive Business Flows`, `API7: 2023 - Server Side Request Forgery`, `API8: 2023 - Security Misconfiguration`, `API9: 2023 - Improper Inventory Management`, `API10: 2023 - Unsafe Consumption of APIs` |
| **OWASP Mobile** | `M1: 2024 - Improper Credential Usage`, `M2: 2024 - Inadequate Supply Chain Security`, `M3: 2024 - Insecure Authentication/Authorization`, `M4: 2024 - Insufficient Input/Output Validation`, `M5: 2024 - Insecure Communication`, `M6: 2024 - Inadequate Privacy Controls`, `M7: 2024 - Insufficient Binary Protections`, `M8: 2024 - Security Misconfiguration`, `M9: 2024 - Insecure Data Storage`, `M10: 2024 - Insufficient Cryptography` |
| **OWASP LLM** | `LLM01: 2025 - Prompt Injection`, `LLM02: 2025 - Insecure Output Handling`, `LLM03: 2025 - Training Data Poisoning`, `LLM04: 2025 - Model Denial of Service`, `LLM05: 2025 - Supply Chain Vulnerabilities`, `LLM06: 2025 - Sensitive Information Disclosure`, `LLM07: 2025 - Insecure Plugin Design`, `LLM08: 2025 - Excessive Agency`, `LLM09: 2025 - Overreliance`, `LLM10: 2025 - Model Theft` |
| **OWASP ISR** | `ISR1 - Input Validation`, `ISR2 - Authentication`, `ISR3 - Session Management`, `ISR4 - Access Control`, `ISR5 - Cryptographic Practices`, `ISR6 - Error Handling`, `ISR7 - Data Protection`, `ISR8 - Communication Security`, `ISR9 - System Configuration`, `ISR10 - Database Security` |

### Summary

| Field | Valid Values |
|-------|--------------|
| **Environment** | `Dev`, `Staging / UAT`, `Production`, `All` |

**⚠️ Summary Auto-Calculation Rules:**

Summary tab metrics MUST be calculated from actual data in other tabs. Do NOT fabricate or estimate.

**TC_Execution Summary:**
- **Total TC** = count rows in TC_Execution (exclude header)
- **Passed** = count rows where Status = `PASSED`
- **Failed** = count rows where Status = `FAILED`
- **Blocked** = count rows where Status = `BLOCKED`
- **TODO** = count rows where Status = `TODO`
- **Pass Rate %** = (Passed / Total TC) × 100, round to 1 decimal

**API_Execution Summary:**
- **Total API** = count rows in API_Execution (exclude header)
- **Passed** = count rows where Status = `PASSED`
- **Failed** = count rows where Status = `FAILED`
- **TODO** = count rows where Status = `TODO`
- **Pass Rate %** = (Passed / Total API) × 100, round to 1 decimal

**BugReport Summary:**
- **Total Bugs** = count rows in BugReport (exclude header)
- **Open Bugs** = count rows where Status = `Open`
- **Closed Bugs** = count rows where Status = `Closed`
- **Critical/High** = count rows where Priority = `Critical` OR `High`
- **Blocker Bugs** = count rows where Priority = `Critical` AND Status = `Open`

**Example:** If TC_Execution has 6 rows (5 PASSED, 0 FAILED, 1 BLOCKED), then:
- Total TC = 6
- Passed = 5
- Failed = 0
- Blocked = 1
- Pass Rate = (5/6) × 100 = 83.3%

**⚠️ API_Execution Completeness:**
All rows in API_Master MUST have corresponding execution rows in API_Execution. If API_Master has 8 test cases, API_Execution must have 8 rows (even if some are TODO).

### Validation Rules

1. **Case-sensitive** — gunakan exact case (e.g., `Critical` bukan `critical`)
2. **No custom values** — jangan invent nilai baru (e.g., `Functional` bukan valid untuk BugReport Type)
3. **Cross-tab consistency** — Status values harus konsisten antar-tab (e.g., VAPT Status Re-VAPT di Detail Finding dan Evidence harus sama)
4. **Priority alignment** — TC_Master/API_Master pakai 5 nilai (`Critical/High/Medium/Low/Lowest`), BugReport pakai 4 nilai (`Critical/High/Medium/Low`) — jangan tertukar

## Batasan

1. **Tidak mengarang requirement.** Semua scenario harus grounded di PRD/AC. Gap dan asumsi ditandai eksplisit.
2. **Tidak menandai hasil eksekusi.** Skill ini menghasilkan master scenario, bukan hasil test. Kolom eksekusi (TODO/PASSED/FAILED/BLOCKED) dan [AUTO] tidak boleh difabrikasi.
3. **Tidak mengedit Google Sheet.** Skill ini menghasilkan baris QATM yang siap di-copy-paste. Kecuali pengguna secara eksplisit meminta dan akses Google Sheets API tersedia, jangan menyentuh sheet.
4. **Tidak menggantikan test-manager.** test-manager = planning/monitoring/control/GO-NO-GO. Skill ini = generate skenario QATM.
5. **Tidak menggantikan test-reporting.** test-reporting = membaca QATM untuk laporan. Skill ini = menulis input ke QATM.
6. **Tidak mencakup BugReport, PerfTest, VAPT.** Scope terbatas pada TC_Master dan API_Master.
7. **Tidak membuat script automation.** Script Playwright/Cucumber adalah ranah `qa-web-automation` / `qa-web-automation-peruri`.
8. **Tidak membuat Test Plan.** Test Plan adalah ranah `test-plan-doc`.
9. **API_Master misalignment.** Output memakai header 09_QATM.md; QA yang mengisi sheet menyesuaikan posisi kolom.
10. **Keputusan akhir di QA.** Skill ini adalah asisten generate; QA Lead/PIC QA yang memutuskan final scenario, priority, dan coverage.

## Template Defects & Validation Rules

**⚠️ PENTING:** Agent WAJIB memvalidasi dan flag defect template berikut saat generate content untuk QATM. Jangan abaikan defect ini.

### 1. Summary Smoke API Formula — Column Reference Defect

**Defect:** Summary tab formula untuk menghitung "Smoke API" count merujuk ke kolom yang salah di API_Execution.

**Current (WRONG):**
- Summary formula menghitung Smoke API dari `API_Execution` kolom **E (Endpoint)**
- Hasil: Smoke API count = 0 (karena kolom E berisi endpoint URL, bukan priority)

**Should Be (CORRECT):**
- Summary formula HARUS menghitung Smoke API dari `API_Execution` kolom **D (Priority)**
- Kolom D berisi Priority values (Critical/High/Medium/Low/Lowest)
- Smoke = Critical/High/Medium, Regression = Low/Lowest

**Validation Rule:**
```
Saat agent generate Summary atau melihat Summary metrics:
1. Cek formula Smoke API count
2. Pastikan merujuk ke kolom D (Priority), BUKAN kolom E (Endpoint)
3. Bila Smoke API = 0 padahal ada API test cases → FLAG DEFECT
4. Laporkan: "Summary Smoke API formula salah kolom referensi (E→D)"
```

**Impact:** Smoke API count di Summary akan selalu 0 jika formula salah. Agent WAJIB flag ini.

---

### 2. Coverage SubModul — Date Format Issue

**Defect:** Coverage SubModul di Summary menampilkan tanggal aneh seperti `1899-12-31` karena format tanggal salah.

**Root Cause:**
- Coverage field di Summary menggunakan format tanggal Excel/Google Sheets
- Bila cell kosong atau format salah, Google Sheets menampilkan default date `1899-12-31`
- Ini terjadi karena cell dikosongkan atau diisi dengan format yang tidak sesuai

**Validation Rule:**
```
Saat agent generate Coverage SubModul:
1. Pastikan format tanggal DD-MM-YYYY (contoh: 10-12-2026)
2. JANGAN biarkan cell kosong bila Coverage ada
3. Bila melihat tanggal 1899-12-31 atau tahun aneh → FLAG DEFECT
4. Laporkan: "Coverage SubModul format tanggal salah (1899-12-31 → DD-MM-YYYY)"
```

**Impact:** Coverage SubModul akan menampilkan tanggal tidak valid. Agent WAJIB flag ini.

---

### 3. HPA (High Priority Alert) — String Format Required

**Defect:** HPA field harus diisi dengan string "true" atau "false" dalam format RAW, bukan boolean TRUE/FALSE.

**Validation Rule:**
```
Saat agent generate content yang melibatkan HPA field:
1. HPA WAJIB diisi dengan string: "true" atau "false" (lowercase, quoted)
2. JANGAN pakai boolean TRUE/FALSE (uppercase, unquoted)
3. JANGAN pakai angka 1/0
4. Format RAW: cell harus berisi text "true" atau "false", bukan formula
5. Bila HPA kosong atau format salah → FLAG DEFECT
6. Laporkan: "HPA format salah (harus string 'true'/'false' RAW)"
```

**Example:**
```
✅ CORRECT: "true" (string, lowercase, RAW format)
❌ WRONG: TRUE (boolean, uppercase)
❌ WRONG: 1 (number)
❌ WRONG: =TRUE() (formula)
```

**Impact:** HPA yang tidak dalam format string RAW tidak akan terdeteksi oleh automation/validation script. Agent WAJIB flag ini.

---

### Validation Checklist (Wajib Sebelum Generate)

**Status Template (10 Des 2026):** ✅ Template fixes verified by Pingu

**Fix yang sudah diterapkan dan diverifikasi:**
1. ✅ **Summary Smoke API M19:T19** — Formula merujuk API_Execution kolom D (Priority)
   - **Verified:** Web smoke 6 total, 5 passed, 1 blocked, 83%
   - **Verified:** API smoke 5 total, 4 passed, 1 failed, 80%
2. ✅ **Auto Rate API S19** — Pakai API_Master J (Automated) + G (Priority)
3. ✅ **Auto Rate Web H19** — Pakai TC_Master H (Automated) + E (Priority)
4. ✅ **Coverage A51:A62, L51:L62** — Format TO_TEXT + TEXT
   - **Verified:** SubModul 1.1 tampil sebagai text "1.1" (bukan 1899-12-31)
   - **Verified:** Web 6/83%, API 5/80%
5. ✅ **API_Master Notes A2:L2** — Selaras dengan header tanpa memindah kolom

**Dummy untuk testing:** `1ObLo2CkIMCcAZkIrElLf2izaigm9mTEsv829nLvyz-g`

**Agent tetap WAJIB validasi saat generate:**

- [ ] **Summary Smoke API:** Verifikasi formula merujuk kolom D (Priority), bukan E (Endpoint)
- [ ] **Auto Rate Web/API:** Verifikasi formula pakai Automated + Priority
- [ ] **Coverage SubModul:** Verifikasi format DD-MM-YYYY, tidak ada 1899-12-31
- [ ] **HPA field:** String "true"/"false" lowercase, RAW format, bukan boolean/number/formula
- [ ] **Empty fields:** Jangan biarkan cell kosong bila ada data yang harus diisi
- [ ] **Date format:** Semua tanggal pakai DD-MM-YYYY, bukan YYYY-MM-DD atau format lain
- [ ] **API_Master notes:** Verifikasi selaras dengan header

**Audit Status (Koreksi 10 Des 2026):**

✅ **PASS (scope Samuel validasi):**
- Template fixes: 5/5 verified
- Summary formulas: Smoke API, Auto Rate Web/API correct
- Coverage dates: DD-MM-YYYY format, no 1899-12-31
- Duplicate TC_ID: 0
- Broken Bug references: 0
- Placeholder values: 0

⚠️ **PENDING (edge/negative final):**
- Dummy clone truncated at 200 rows (PerfTest tab)
- Summary A113:J161 shows #REF errors (clone artifact, NOT template defect)
- Formula references PerfTest rows beyond 200, but clone only has 200 rows
- Need full clone (not truncated) to complete edge/negative validation
- This is NOT a template defect — template asli `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0` is correct

**Bila agent menemukan defect baru:** Laporkan ke user sebelum generate. Jangan abaikan defect template.

## Template yang Dipakai

- **09_QATM.md** — standar QATM (struktur test case, execution status, bug lifecycle, metrik)
- **QATM-COLUMNS.md** — detail per-kolom QATM (96 kolom, 10 tab) + API_Master misalignment
- **QATM_SHEET_NOTES.md** (Google Sheets `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`) — note per cell, sumber paling otoritatif

📄 [09_QATM.md](../../docs/templates/09_QATM.md) (v2.1 — salinan in-repo)
📄 [QATM-COLUMNS.md](../../docs/templates/QATM-COLUMNS.md) — detail per-kolom + misalignment
📄 [QATM Sheet Notes](https://docs.google.com/spreadsheets/d/1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0) — sumber otoritatif

## Rules Reference

Skill ini mengikuti rules dari `qa-agent-skills/rules/`:

| Rule ID | Category | Deskripsi |
|---------|----------|-----------|
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development standards — coverage criteria, priority mapping, step format, expected results, grounding in PRD |
| [SCENARIO-GEN-002](../../rules/scenario-generation/prd-review-guidelines.md) | scenario-generation | PRD review guidelines — readiness assessment sebelum generate scenarios |
| [QA-GEN-001](../../rules/qa-generation/api-test-generation.md) | qa-generation | API test generation standards — tags, credential format, scenario naming, HTTP methods, status codes |
| [QA-GEN-002](../../rules/qa-generation/test-case-standards.md) | qa-generation | Test case development standards — komponen test case, input validation matrix, security testing, testing techniques |
| [QA-SEC-001](../../rules/security-privacy/input-validation.md) | security-privacy | Input validation standards |
| [QA-SEC-002](../../rules/security-privacy/authentication.md) | security-privacy | Authentication testing standards |
| [QA-SEC-003](../../rules/security-privacy/authorization.md) | security-privacy | Authorization testing standards |
| [QA-SEC-004](../../rules/security-privacy/data-protection.md) | security-privacy | Data protection standards |
| [QA-SEC-005](../../rules/security-privacy/api-security.md) | security-privacy | API security standards |

**Cara pakai:**
- SCENARIO-GEN-001: acuan utama untuk coverage (Positive/Negative/Edge), priority mapping, scenario naming, step format, expected results
- SCENARIO-GEN-002: gerbang wajib — review PRD sebelum generate
- QA-GEN-001: acuan untuk API scenario naming, status code mapping, credential format
- QA-GEN-002: acuan untuk komponen test case, input validation matrix, security testing techniques
- QA-SEC-001 s/d 005: acuan untuk security scenario coverage

## Cara Verifikasi

1. **PRD Review:** Pastikan PRD review (SCENARIO-GEN-002) sudah dilakukan dan hasilnya terdokumentasi
2. **Coverage:** Pastikan setiap AC memiliki minimal 1 Positive + 1 Negative scenario
3. **Scenario Naming:** Pastikan semua scenario mengikuti `[Role] Successfully/Failed to [Verb] [Object]`
4. **Steps:** Pastikan semua steps dalam format Given/When/And — **TIDAK BOLEH ada Then di Steps**
5. **Steps format:** Pastikan **TIDAK BOLEH** pakai semicolon (;) — tiap langkah newline sendiri, di tabel markdown pakai `<br>`
6. **Expected Result:** Pastikan semua Expected Result **WAJIB dimulai dengan Then** — tiap baris newline sendiri, **TIDAK BOLEH** pakai semicolon
7. **Priority:** Pastikan priority sesuai severity mapping (SCENARIO-GEN-001)
8. **Grounding:** Pastikan semua scenario grounded di PRD/AC — tidak ada yang dikarang
9. **TC_ID:** Pastikan TC_ID unique, format konsisten, tidak ada duplikasi
10. **Kolom AUTO:** Pastikan kolom [AUTO] Test Level tidak diisi manual
11. **Asumsi:** Pastikan semua asumsi dan gap terdokumentasi eksplisit
12. **API_Master:** Pastikan output API_Master memakai header 09_QATM.md; misalignment terdokumentasi
13. **Self-check:** Baca ulang output terhadap SCENARIO-GEN-001 dan SCENARIO-GEN-002 untuk memastikan kepatuhan

## Format Laporan Akhir

```text
QATM Scenario Generation: [selesai]
PRD Review: [READY | CONDITIONAL | NOT_READY]
Project: [nama project]
Module: [nama modul]
SubModule: [kode submodul]
Total Scenarios: [X] (TC_Master: [Y], API_Master: [Z])
Coverage: [Positive: A, Negative: B, Edge: C]
Priority: [Critical: D, High: E, Medium: F, Low: G, Lowest: H]
Gap/Asumsi: [jumlah gap yang perlu dikonfirmasi]
Output: [tabel markdown siap copy-paste ke QATM]
```

## References

Skill ini diadaptasi dari:
- QATM Google Sheet `[Submodul] QA Test Management [Template]` (ID `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`) — sumber otoritatif struktur sheet dan note per kolom
- `docs/templates/09_QATM.md` (v2.1) — template utama QATM
- `docs/templates/QATM-COLUMNS.md` — detail per-kolom QATM (96 kolom, 10 tab)
- `/Users/qainadigital/QATM_SHEET_NOTES.md` — note sheet QATM (dibaca 8 Des 2026)
- SCENARIO-GEN-001: Scenario Development Standards
- SCENARIO-GEN-002: PRD Review Guidelines
- QA-GEN-001: API Test Generation Standards
- QA-GEN-002: Test Case Development Standards
- QA-SEC-001 s/d 005: Security & Privacy rules
- ISTQB CTFL Syllabus (2018) — test case design techniques
- ISTQB CTAL-TM Syllabus (2019) — test monitoring & control
- QA Platform Internal Guidelines — scenario-guidelines.ts, prd-review-service.ts
