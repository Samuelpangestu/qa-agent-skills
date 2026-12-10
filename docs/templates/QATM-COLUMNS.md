# QATM Column Detail — Per-Tab, Per-Kolom

File ini adalah referensi lengkap setiap kolom di QATM (QA Test Management) — apa kolom itu, apa yang diisi, format/aturan, dan contoh isi. Setiap skill yang menggunakan QATM wajib membaca file ini sebagai sumber kebenaran tunggal.

**Sumber:**
- `09_QATM.md` (v2.1) — template utama QATM
- Confluence "Daftar Template & Contoh Dokumen" (page 1315733528) — detail 96 kolom per tab
- Google Sheet QATM (ID: `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`) — NOTE per cell, **sumber paling otoritatif** karena ini sheet aktual yang dipakai tim

> **Prioritas sumber:** Google Sheet notes > Confluence page > 09_QATM.md. Bila ada konflik, sheet notes yang dipakai.

**Jumlah total kolom:** ~96 kolom di 10 tab sheet (12 tab di Google Sheet: Summary, External Test Report, Appendix, TC_Master, TC_Execution, BugReport, VAPT - Helper, VAPT - Detail Finding, VAPT - Evidence, API_Execution, API_Master, PerfTest).

---

## Tab 1: Summary — KPI Dashboard

### Kolom A (Project)
**Nama proyek yang sedang ditest.**

Format: teks bebas. Gunakan nama yang konsisten untuk semua modul dalam 1 project.
Contoh: `SINET Mobile App`, `Customer Portal`, `Payment Gateway API`

### Kolom A (Modul) — baris 3
**Kode atau nama modul utama dalam project.**

Digunakan untuk grouping test cases dan tracking. Harus match dengan TC_Master dan Config Dashboard.
Contoh: `1 (Login & Authentication)`, `2 (Transaction)`, `3.1 (Reporting)`

### Kolom A (Submodul) — baris 4
**Sub-modul atau breakdown detail dari modul utama.**

Bisa lebih dari 1, pisahkan dengan koma.
Contoh: `1.1,1.2,1.3` atau `Login,Register,Forgot Password`

### Kolom B (Submodul Testing) — baris 4
Pisahkan dengan koma jika lebih dari 1 submodul.
Contoh: `1.1,1.2,1.3`

### Kolom A (QA Lead) — baris 5
**QA Team Lead yang bertanggung jawab.**

Responsibility: review & approve test plan, review test results & bug reports, sign-off untuk release, escalation point untuk blocker issues.

### Kolom A (PIC QA) — baris 6
**Person In Charge QA — QA Engineer yang melakukan testing.**

Responsibility: execute test cases, report bugs, update test execution status, verify bug fixes, daily progress update.

### Kolom L (Base URL) — baris 2
**Base URL untuk API yang ditest.**

Format: Full URL tanpa endpoint.
Contoh: `https://api.example.com`, `https://staging-api.company.com/v1`
Digunakan: Base URL ini akan di-combine dengan endpoint di API_Master untuk testing.

### Kolom L (API Version) — baris 3
**Versi API yang sedang ditest.**

Contoh: `v1`, `v2`, `v3`, `2.0`, `1.5.3`
API versioning membantu track compatibility dan breaking changes.

### Kolom L (Authentication) — baris 4
**Metode autentikasi yang digunakan API.**

Common types: Bearer Token (JWT), OAuth 2.0, API Key, Basic Auth, Session Cookie.
Sebutkan juga scope/permission yang digunakan untuk testing jika relevant.

### Kolom L (Environment) — baris 5
**Environment API yang ditest.**

Pilihan: Dev, Staging / UAT, Production, All.
- Dev = Unstable, frequent changes
- Staging = Stable, mirror production, for UAT
- Production = Live, real users, extra careful

---

## Tab 2: TC_Master — Master Test Case Web/Mobile (16 kolom: A-P)

Definisi test case Web dan Mobile. Setiap test case punya satu baris. Kolom ini menjadi master data yang di-sync ke TC_Execution.

| # | Kolom (Header) | Apa Kolom Ini (dari Note Sheet) | Apa yang Diisi | Format / Aturan | Contoh Isi |
|---|---------------|-------------------------------|----------------|-----------------|------------|
| A | No | Row number | Auto-filled when data is entered | Auto | `1`, `2`, `3` |
| B | SubModul | SubModule — 3rd level in QA hierarchy: Project > Module > SubModule > Feature | Smallest standalone unit (one app or one domain) | Layered project: `1.1`, `1.2`; Flat project: `Talenta`, `e-Office` | `1.1 (Nutritionist App)`, `SIMPEG` |
| C | TC_ID | Unique identifier untuk test case | ID unik; jangan diubah setelah dibuat (traceability) | `TC001`, `TC002`, `TC-LOGIN-001` | `TC001`, `TC-DASHBOARD-001` |
| D | Feature | Specific feature or page name | Nama fitur/halaman; digunakan untuk grouping Coverage per Feature di Summary | Teks bebas, konsisten | `Login Page`, `Checkout Flow`, `User Management` |
| E | Priority | Priority & Impact | Urgensi eksekusi + dampak release | `Critical` (release BLOCKED), `High` (need PM approval), `Medium` (potential blocker, fix before UAT), `Low` (non-blocker, next sprint), `Lowest` (optional) | `Critical`, `High`, `Medium` |
| F | Platform | Platform | Target platform | `Web`, `Mobile`, `Web & Mobile` | `Web` |
| G | Test Type | Jenis test case (bukan Functional/Regression — itu di Test Level) | Kategori skenario | `Positive` (happy path), `Negative` (error case), `Edge Case` (boundary) | `Positive`, `Negative` |
| H | Automated | Automation Status | Status otomasi test case | `Automated` (script exists and runs), `To Do` (planned), `Manual` (decided to stay manual), `Cannot be Automated` | `Automated`, `Manual` |
| I | Version | App version when TC was created | Versi aplikasi saat test case dibuat | `v1.0`, `v2.3` | `v1.0.0`, `v2.3.1` |
| J | Role (RBAC) | User role executing this scenario | Role yang digunakan; untuk verify test coverage per role + access control | `Admin`, `Super Admin`, `User`, `Viewer`, `Operator`, `Supervisor`, `Guest` | `Admin`, `User` |
| K | Scenario | SCENARIO NAMING STANDARD | Judul skenario mengikuti naming standard | Happy Path: `[Role] Successfully [Verb] [Object]`; Negative: `[Role] Failed to [Verb] [Object] with [Condition]`; Role/Object → Title Case; Verb → active | `Nutritionist Successfully Creates Meal Plan` |
| L | Steps / Gherkin | Steps in BDD format | Langkah test dalam format **Given/When/And SAJA** — **Then TIDAK BOLEH ada di kolom ini**. Then masuk kolom M (Expected Result). **Tiap langkah newline sendiri, JANGAN pakai semicolon (;).** Di tabel markdown pakai `<br>` | `Given user is on login page<br>When user enters valid credentials<br>And clicks login button` | `Given user is on login page; When user enters valid credentials; Then user is redirected` (❌ Then di Steps, pakai semicolon) |
| M | Expected Result | What should happen when test passes | Assertion yang membuktikan test PASS — **WAJIB dimulai Then**; spesifik dan terukur. **Tiap baris newline sendiri, JANGAN pakai semicolon (;).** Di tabel markdown pakai `<br>` | `✅ Then user sees success message: Account created`<br>`❌ It works`<br>`❌ User sees success; then redirected` | `Then user sees success message: Account created<br>And page loads within 3 seconds` |
| N | [AUTO] Test Level | Auto-calculated test level | **JANGAN EDIT.** Auto dari Priority: Critical/High/Medium → `Smoke`; Low/Lowest → `Regression` | Auto | `Smoke`, `Regression` |
| O | Requirement ID | Link test case to requirement (RTM) | Format: `REQ-[MODULE]-[NUMBER]`; kosongkan jika tidak pakai RTM | `REQ-AUTH-001`, `REQ-DASH-002` | `REQ-AUTH-001` |
| P | Requirement Desc | Short description of requirement | Deskripsi singkat requirement; opsional | Kosongkan jika kolom Feature sudah cukup | `User can login with email & password` |

### Detail Priority & Impact

| Priority | Release Impact | Auto Test Level |
|----------|---------------|-----------------|
| Critical | FAIL = release BLOCKED. Must PASS before release. | Smoke |
| High | FAIL = needs PM approval. Must PASS in same sprint. | Smoke |
| Medium | Potential blocker. Fix before UAT. | Smoke |
| Low | Non-blocker. Fix in next sprint. | Regression |
| Lowest | Nice to have. Optional. | Regression |

### Detail Scenario Naming Standard

**Happy Path:** `[Role] Successfully [Verb] [Object]`
- `Nutritionist Successfully Creates Meal Plan`
- `Admin Successfully Deletes User`

**Negative:** `[Role] Failed to [Verb] [Object] with [Condition]`
- `Admin Failed to Delete User with Invalid ID`
- `User Failed to Log In with Expired Session`

**Scenario Outline:** Gunakan ketika steps sama, outcome type sama, data berbeda. Semua Examples harus Positive-only atau Negative-only.
```
User Failed to Log In with <invalid_credential>
Examples:
- Invalid password
- Empty password
- Expired session
```

---

## Tab 3: TC_Execution — Execution Log Web/Mobile (kolom A-Z, sync dari TC_Master)

Log eksekusi test case. Kolom A-G di-sync otomatis dari TC_Master. JANGAN edit kolom sync.

| Kolom | Header | Keterangan |
|-------|--------|------------|
| A | TC_ID | [AUTO] Sync dari TC_Master |
| B | SubModul | [AUTO] Sync dari TC_Master |
| C | Feature | [AUTO] Sync dari TC_Master |
| D | Priority | [AUTO] Sync dari TC_Master |
| E | Platform | [AUTO] Sync dari TC_Master |
| F | Scenario | [AUTO] Sync dari TC_Master |
| G | [AUTO] Test Level | [AUTO] Sync dari TC_Master; Smoke = wajib ditest setiap run; Regression = full cycle |
| H-Z | (kolom tanggal) | [INPUT] Isi TODO/PASSED/FAILED/BLOCKED setelah eksekusi pada tanggal header. Gunakan dropdown per cell. |
| Z | [AUTO] Latest Status | [AUTO] Status terkini; FAILED > BLOCKED > IN PROGRESS > PASSED > TODO; IN PROGRESS = ada PASSED di run sebelumnya tapi masih ada TODO |

### Status Execution Values

| Status | Arti | Follow-up |
|--------|------|-----------|
| TODO | Belum dieksekusi di run saat ini | Eksekusi atau keep as pending dengan note |
| IN PROGRESS | Beberapa sudah dieksekusi, belum selesai | Lanjutkan sampai status final |
| PASSED | Actual result match expected result | Tambahkan evidence untuk release/audit |
| FAILED | Actual result tidak match expected result | Buat BugReport + attach evidence |
| BLOCKED | Tidak bisa dieksekusi (env, dependency, data, access) | Tambahkan blocking reason, owner, target resolution |

---

## Tab 4: API_Master — Master Test Case API (17 kolom: A-Q)

> **⚠️ PERINGATAN: HEADER DAN NOTE TIDAK SELARAS 1:1.**
> 
> Note per cell di Google Sheet tampak bergeser dari header kolom. Berikut daftar ketidakselarasan yang ditemukan:
> 
> | Kolom | Header (di sheet) | Note (di sheet) | Dugaan Header Sebenarnya |
> |-------|-------------------|-----------------|--------------------------|
> | A | No | API TEST ID | API Test ID |
> | B | SubModul | MODUL | Modul |
> | C | TC_ID | ENDPOINT | Endpoint |
> | D | Feature | METHOD | Method |
> | E | Method | TEST SCENARIO | Test Scenario |
> | F | Endpoint URL | REQUEST BODY / PARAMS | Request Body / Params |
> | G | Priority | PRIORITY | Priority ✅ |
> | H | Auth | EXPECTED STATUS CODE | Expected Status Code |
> | I | Test Type | EXPECTED RESPONSE | Expected Response |
> | J | Automated | TEST LEVEL | Test Level |
> | K | Version | FEATURE | Feature |
> | L | Role (RBAC) | NOTES | Notes |
> | M | Scenario | SCENARIO NAMING STANDARD | Scenario ✅ |
> | N | Expected Result | [REQUIRED] Expected Result in Gherkin | Expected Result ✅ |
> | O | [AUTO] Test Level | [AUTO] Test Level | [AUTO] Test Level ✅ |
> | P | Requirement ID | Requirement ID | Requirement ID ✅ |
> | Q | Requirement Desc | Requirement Desc | Requirement Desc ✅ |
> 
> **Kolom C-L (10 kolom) tidak selaras.** Note bergeser 1 posisi ke kanan dari header untuk C-L, lalu M-Q selaras kembali. Ini menunjukkan kemungkinan ada kolom yang disisipkan atau dihapus di sheet tanpa memperbarui note.
> 
> **Usulan perbaikan (harus dikonfirmasi Samuel):**
> 1. Buka sheet API_Master, verifikasi header aktual vs note
> 2. Jika header sudah benar dan note yang bergeser: update note di sheet
> 3. Jika note yang benar dan header yang bergeser: rename header di sheet
> 4. Alternatif konservatif: samakan header dan note dengan 09_QATM.md (kolom A-Q yang sudah established di template)

### Kolom API_Master (berdasarkan 09_QATM.md + sheet notes, dengan flag misalignment)

| # | Kolom | Header (09_QATM.md) | Note Sheet (mungkin bergeser) | Catatan |
|---|-------|---------------------|-------------------------------|---------|
| A | No | — | API TEST ID: Unique identifier, format API001, API002 | ⚠️ Header vs note mismatch |
| B | SubModul | SubModul | MODUL: Modul API, match Summary > Modul | ⚠️ Header vs note mismatch |
| C | TC_ID | TC_ID: `API.[SVC].[FEAT].[3-digit]` | ENDPOINT: API endpoint path, contoh `/api/v1/users` | ⚠️ HEADER "TC_ID" TAPI NOTE "ENDPOINT" |
| D | Feature | Feature | METHOD: HTTP Method (GET/POST/PUT/PATCH/DELETE) | ⚠️ HEADER "Feature" TAPI NOTE "METHOD" |
| E | Method | Method: GET/POST/PUT/DELETE/PATCH | TEST SCENARIO: Apa yang ditest | ⚠️ HEADER "Method" TAPI NOTE "TEST SCENARIO" |
| F | Endpoint URL | Endpoint URL: `/api/v1/[resource]` | REQUEST BODY / PARAMS: Payload atau parameters | ⚠️ HEADER "Endpoint URL" TAPI NOTE "REQUEST BODY" |
| G | Priority | Priority: Critical/High/Medium/Low/Lowest | PRIORITY: Critical/High/Medium/Low | ✅ Selaras |
| H | Auth | Auth Required: Bearer Token/Basic Auth/None | EXPECTED STATUS CODE: 200/201/400/404/500 | ⚠️ HEADER "Auth" TAPI NOTE "EXPECTED STATUS CODE" |
| I | Test Type | Test Type: Functional/Regression/Smoke/Sanity/Security/Performance | EXPECTED RESPONSE: Response body yang diharapkan | ⚠️ HEADER "Test Type" TAPI NOTE "EXPECTED RESPONSE" |
| J | Automated | Automated: Automated/Manual/To Do/Cannot be Automated | TEST LEVEL: Manual or Automated | ⚠️ HEADER "Automated" TAPI NOTE "TEST LEVEL" |
| K | Version | Version: v[X.Y.Z] | FEATURE: Feature name | ⚠️ HEADER "Version" TAPI NOTE "FEATURE" |
| L | Role (RBAC) | Role (RBAC): Admin/User/Guest | NOTES: Additional info, dependencies, variations | ⚠️ HEADER "Role (RBAC)" TAPI NOTE "NOTES" |
| M | Scenario | Scenario | SCENARIO NAMING STANDARD: `[Role] Successfully [Verb] [Object] -- [status]` | ✅ Selaras |
| N | Expected Result | Expected Result | [REQUIRED] Expected Result in Gherkin Then format | ✅ Selaras |
| O | [AUTO] Test Level | — | [AUTO] Test Level: Smoke/Regression | ✅ Selaras |
| P | Requirement ID | — | Requirement ID: REQ-[MODULE]-[NUMBER] | ✅ Selaras |
| Q | Requirement Desc | — | Requirement Description | ✅ Selaras |

---

## Tab 5: API_Execution — Execution Log API

Log eksekusi test case API. Kolom di-sync otomatis dari API_Master.

| Kolom | Header | Keterangan |
|-------|--------|------------|
| A | TC_ID | [AUTO] Sync dari API_Master |
| B | SubModul | [AUTO] Sync dari API_Master |
| C | Feature | [AUTO] Sync dari API_Master |
| D | Priority | [AUTO] Sync dari API_Master |
| E | Endpoint (Method + URL) | [AUTO] Method + Endpoint sync dari API_Master |
| F | [AUTO] Test Level | [AUTO] Sync dari API_Master |
| G-Y | (kolom tanggal) | [INPUT] Isi TODO/PASSED/FAILED/BLOCKED |
| Z | [AUTO] Latest Status | [AUTO] Status terkini; IN PROGRESS = ada PASSED tapi masih ada TODO |

---

## Tab 6: BugReport — Defect Tracking (21 kolom: A-U)

Pelacakan defect/bug. Setiap bug punya satu baris. **PENTING: Hanya 21 kolom (A-U), BUKAN 22-23.**

| # | Kolom (Header) | Apa Kolom Ini (dari Note Sheet) | Apa yang Diisi | Format / Aturan | Contoh Isi |
|---|---------------|-------------------------------|----------------|-----------------|------------|
| A | Bug ID | Unique bug identifier | ID unik; bisa dari Jira atau manual | `SQA-2026`, `PROJ-123`, `BUG001`, `BUG002` | `BUG-WEB-001`, `TEST-1234` |
| B | Type | Bug atau Improvement | Kategori | `Bug` (defect, not working as intended), `Improvement` (enhancement request) | `Bug`, `Improvement` |
| C | Priority | Business impact priority | Urgensi perbaikan + dampak bisnis | `Critical` (system down, data loss), `High` (major feature broken), `Medium` (minor feature issue), `Low` (cosmetic) | `Critical`, `High` |
| D | Status | Status Flow (with VAPT Integration) | Posisi bug dalam lifecycle | QA: `Open → In Progress → Fixed → Verified`; VAPT: `Verified → In Progress VAPT → Done VAPT → Closed`; Exception: `Reopen`, `Won't Fix` | `Open`, `Fixed`, `Closed` |
| E | Feature | Feature/fitur name dimana bug ditemukan | Nama fitur terdampak; auto-synced dari Jira field "Feature" | Teks bebas | `Login`, `Dashboard`, `Payment` |
| F | SubModul | Sub-modul specific location | Lokasi spesifik submodul | `1.1 (Login Page)`, `2.3 (Payment Gateway)` | `1.1`, `2.3` |
| G | Title / Summary | Short bug description (1 sentence) | Ringkasan bug yang jelas | ✅ `"Login button not responsive on mobile"`; ❌ `"Button broken"` | `Error 500 when submitting form with empty email` |
| H | Description | Detailed bug explanation | Detail: what user was doing, what went wrong, error messages, impact | Kalimat deskriptif, spesifik | `When user clicks Submit, browser shows TypeError...` |
| I | Environment | Where bug found | Environment bug ditemukan | `Dev`, `Staging / UAT`, `Production`, `All`; Production bugs = HIGHEST PRIORITY | `Staging / UAT`, `Production` |
| J | Steps to Reproduce | Exact steps untuk reproduce bug | WAJIB; numbered steps + test data; must be reproducible by developer | `1. Login sebagai admin; 2. Navigate to /dashboard; 3. Click "Export"` | Numbered list |
| K | Expected Result | Yang SEHARUSNYA terjadi | Expected behavior tanpa bug | Kalimat spesifik | `User should be redirected to dashboard, welcome message shown` |
| L | Actual Result | Yang BENAR-BENAR terjadi | Actual behavior dengan bug | Kalimat spesifik | `Browser shows white screen, console error: 500 Internal Server Error` |
| M | Related TC_ID | Test case yang menemukan bug | Untuk traceability test case ↔ bug | `TC001`, `API005` | `TC001` |
| N | Reported By | Nama QA yang report bug | Yang bertanggung jawab provide info lengkap | Nama lengkap | `Samuel Pangestu` |
| O | Assigned To | Developer yang ditugaskan fix | Bisa diupdate sesuai assignment | Nama lengkap | `John Doe` |
| P | Date Found | Tanggal bug ditemukan | Auto-fill dengan TODAY() jika kosong | `DD-MM-YYYY` | `08-12-2026` |
| Q | Date Fixed | Tanggal bug selesai diperbaiki | Fill when status = Fixed/Verified | `DD-MM-YYYY` | `10-12-2026` |
| R | Sprint | Target sprint atau release untuk fix | Sprint/release identifier | `Sprint 23`, `Release 2.1.0` | `Sprint 12` |
| S | Jira / Link | Link ke Jira ticket atau documentation | Full URL clickable | URL | `https://digitalperuri.atlassian.net/browse/TEST-1234` |
| T | Notes | JIRA KEY untuk auto-sync | Jira ticket key; jika diisi, bug auto-sync dari Jira | `SQA-2026`, `PROJ-123` | `SQA-2026` |
| U | Screenshot / Evidence | LAST SYNCED timestamp | Timestamp terakhir sync dari Jira; auto-updated, read only | Timestamp | `2026-12-08 10:30:00` |

### Bug Status Lifecycle

```
QA Phase:    Open → In Progress → Fixed → Verified
VAPT Phase:  Verified → In Progress VAPT → Done VAPT → Closed
Exception:   Any status → Reopen (bug reappears after fix)
Exception:   Any status → Won't Fix (rejected with reason)
Shortcut:    Verified → Closed (no VAPT needed)
```

### Blocker Definition
**Dihitung sebagai Blocker:** Open, In Progress, Reopen, Fixed, Verified, In Progress VAPT, Done VAPT (dengan Priority Critical/High/Medium)
**BUKAN Blocker:** Closed, Won't Fix

---

## Tab 7: PerfTest — Performance Test Results

Performance test results dengan 12 kolom. Setiap baris = 1 skenario test.

| # | Kolom (Header) | Apa yang Diisi | Format / Aturan | Valid Values / Range | Contoh Isi |
|---|----------------|----------------|-----------------|---------------------|------------|
| A | Scenario | Nama skenario performance test | Teks bebas, deskriptif | — | `Login API - Normal Load`, `Checkout - Peak Load` |
| B | Threshold | Target SLA untuk skenario | Format: `P95 < [X]ms` atau `P99 < [X]ms` | Must specify percentile + latency | `P95 < 500ms`, `P99 < 1000ms` |
| C | RPS | Requests Per Second (throughput aktual) | Number (integer/decimal) | > 0 | `150`, `250.5` |
| D | Error Rate | Persentase request gagal | Percentage (0-100) | 0.00 - 100.00 | `0.5`, `2.3` |
| E | P50 | 50th percentile latency (ms) - median | Number (integer) | > 0 | `200`, `280` |
| F | P90 | 90th percentile latency (ms) | Number (integer) | > 0, P50 < P90 < P95 | `350`, `420` |
| G | P95 | 95th percentile latency (ms) | Number (integer) | > 0, harus < Threshold | `450`, `480` |
| H | P99 | 99th percentile latency (ms) | Number (integer) | > 0, harus > P95 | `680`, `950` |
| I | VU | Virtual Users (concurrent users) | Number (integer) | > 0 | `50`, `100`, `200` |
| J | CPU | CPU utilization | Percentage (0-100) | 0.00 - 100.00 | `45.5`, `78.2` |
| K | Memory | Memory utilization | Percentage (0-100) | 0.00 - 100.00 | `62.3`, `85.7` |
| L | Status | Overall test result | Dropdown | `PASS`, `FAIL`, `INCONCLUSIVE` | `PASS` |
| M | Decision | Release decision | Dropdown | `PENDING`, `APPROVED`, `REJECTED`, `FIXED IN RETEST`, `NOT YET` | `PENDING` |
| N | Run ID | Unique test run identifier | Teks bebas | Unique ID | `RUN-001`, `RUN-2026-12-09-001` |
| O | Duration | Test duration | Format waktu | `5m`, `1h 30m`, `30s` | `5m` |
| P | Total Requests | Total HTTP requests | Number | > 0 | `15000`, `50000` |

### Status Determination Logic

**PASS** jika SEMUA kondisi terpenuhi:
1. P95 < Threshold (jika threshold = P95)
2. P99 < Threshold (jika threshold = P99)
3. Error Rate ≤ 1% (atau threshold yang disepakati)
4. CPU ≤ 80% (recommended)
5. Memory ≤ 85% (recommended)

**FAIL** jika SALAH SATU kondisi tidak terpenuhi.

### Data Validation Rules

| Field | Type | Validation |
|-------|------|------------|
| Threshold | Text | Must contain `P95` or `P99` + `<` + number + `ms` |
| RPS | Number | > 0 |
| Error Rate | Number | 0.00 - 100.00 |
| P90, P95, P99 | Number | > 0, P90 < P95 < P99 |
| VU | Number | > 0 (integer) |
| CPU, Memory | Number | 0.00 - 100.00 |
| Status | Dropdown | `PASS` atau `FAIL` |

### Common Performance Test Scenarios

| Scenario Type | Typical VU | Typical Duration | Focus |
|---------------|-----------|------------------|-------|
| Load Test | 50-200 | 15-30 min | Normal expected load |
| Stress Test | 200-500 | 15-30 min | Beyond normal load |
| Spike Test | 100→500→100 | 10-15 min | Sudden load changes |
| Soak Test | 100-200 | 1-4 hours | Sustained load over time |
| Peak Load | 300-500 | 30-60 min | Maximum expected load |

### PerfTest Completeness Validation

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

Agent harus validasi kelengkapan sebelum generate. Jika ada field kosong/placeholder, tandai output sebagai `⚠️ PARTIAL: PerfTest incompletely filled` dan list field yang missing.

---

## Tab 8: VAPT - Detail Finding — Security Findings (26 kolom: A-Z)

| # | Kolom | Header (Note Sheet) | Keterangan |
|---|-------|---------------------|------------|
| A | No | Finding number code | Format: `vapt-bgn-ds-001` |
| B | App | Nama aplikasi/platform VAPT | — |
| C | Ver | Versi aplikasi/build number | — |
| D | Scp | Platform/scope fitur VAPT | — |
| E | Status Fix (Dev/Pentester) | Status remediation | `Todo`, `On Progress Remediation`, `Ready to Retest`, `On Progress Retest`, `Done`, `Accepted`, `False Positive`, `Duplicated`, `Out of Scope` |
| F | Status Re-VAPT (Pentester) | Status re-test | `Open` atau `Closed`; Partially closed = masih Open |
| G | Risk | Tingkat risiko awal (CVSS 4.0) | `Critical`, `High`, `Medium`, `Low`, `Info` |
| H | Adjusted Risk | Risiko final setelah mitigasi | Justifikasi dengan mempertimbangkan mitigasi, proses bisnis, attack vector |
| I | Finding Name | Judul kerentanan | Tulis N/A jika detail sudah ada di baris ini |
| J | Report Document | Link dokumen laporan detail | Nama atau URL |
| K | Description | Deskripsi celah keamanan | Umum dan singkat |
| L | Impact | Dampak jika dieksploitasi | Teknis atau bisnis, dapat menyertakan referensi |
| M | Recommendation | Instruksi teknis perbaikan | Short/Long term |
| N | Affected Target | URL/API Endpoint/komponen | Spesifik |
| O | Report Date | Tanggal temuan dilaporkan | — |
| P | Finding Closed Date | Tanggal selesai diperbaiki | Bisa juga Quarter (Q1 2026) |
| Q | Target Remediation Date | [AUTO] Deadline berdasarkan SLA | Critical: 1 hari, High: 3, Medium: 7, Low: 10 |
| R | Time to Remediate | [AUTO] Total hari perbaikan | (+): sisa hari; (-): terlambat |
| S | Security Tester | Nama perusahaan/organisasi pentester | `Peruri`, `BSSN`, `MII`, `Telkomsigma` |
| T | Perban BSSN | Klasifikasi Peraturan BSSN No. 4/2021 | `Web`, `Mobile`, `N/A` |
| U | OWASP (All Platform) | Kategorisasi OWASP Top 10 2025 | `A01:2025`, `A02:2025`, `A03:2025`, `A04:2025`, `A05:2025`, `A06:2025`, `A07:2025`, `A08:2025`, `A09:2025`, `A10:2025` |
| V | OWASP (Specific Platform) | Kategori detail per platform | Web: `M1:2024`-`M10:2024`, API: `API1:2023`-`API10:2023`, LLM: `LLM01:2025`-`LLM10:2025`, ISR: `ISR1`-`ISR10` |
| W | Tested By | Personil yang menguji dan menginput data | — |
| X | Reporter | Personil reporting atau Lead Pentester | — |
| Y | Envi | Lingkungan pengujian | `Dev`, `Staging / UAT`, `Production`, `All` |
| Z | System PIC | Penanggung jawab teknis | Engineer, Head of Engineer, Principal |

---

## Tab 9: VAPT - Evidence — VAPT Evidence & PoC

| Kolom | Header | Keterangan |
|-------|--------|------------|
| A | No | Finding number code (`vapt-bgn-ds-001`) |
| B | App | Nama aplikasi |
| C | Scp | Versi/build |
| D | Finding Name | Platform/scope |
| E | Proof of Concept (PoC) Description | Langkah sistematis reproduksi; parameter, payload, alur eksploitasi, user |
| F-O | (kolom tengah) | — |
| P | Re-VAPT Description | Hasil analisis setelah perbaikan Developer; apakah celah sudah tertutup, muncul celah baru, accepted |

---

## Tab 10: Appendix — Documentation

Dokumentasi tambahan: Workflow Guide, Glossary, References.

---

## Tab 11: External Test Report

(Tab di Google Sheet, detail minimal di sheet notes — perlu dicek langsung di sheet.)

---

## Tab 12: VAPT - Helper

(Tab helper untuk VAPT — perlu dicek langsung di sheet.)

---

## Evidence Standard (Berlaku untuk Semua Tab Eksekusi)

| Test Type | Minimum Evidence |
|-----------|-----------------|
| UI/Web | Screenshot atau video showing page, input, dan result/error |
| API | Request URL/method, payload, response status, response body, dan headers when relevant |
| Mobile | Screenshot/video dengan device, OS/app version if relevant |
| Performance | K6/report link dengan SLA threshold, RPS, error rate, P90/P95/P99 |
| Security/VAPT | Finding evidence, payload/action used, affected endpoint/page, retest evidence |
| Automation | Jenkins/build URL, report URL, suite, environment, tag, dan result summary |

## Automation Contract (Kolom Y-AK di QA Dashboard Config Tab)

| Kolom | Header | Purpose |
|-------|--------|---------|
| Y | Tab Sheet Name | Normalized QATM tab/sheet name |
| Z | Webhook Env Key | Env var key untuk Google Chat webhook URL |
| AA | Webhook URL | Actual Google Chat webhook URL value |
| AB | Test Env | Environment coverage dropdown (All/Dev/Staging/Prod/combinations) |
| AC | Web Job Pattern | Jenkins web job naming pattern |
| AD | API Job Pattern | Jenkins API job naming pattern |
| AE | Web Tag Pattern | Web automation tag pattern |
| AF | API Tag Pattern | API automation tag pattern |
| AG | Web Enabled | Apakah dashboard menerima web automation result |
| AH | API Enabled | Apakah dashboard menerima API automation result |
| AI | Automation Owner | Owner/PIC name |
| AJ | Automation Notes | Notes untuk exceptions atau custom mapping |
| AK | Report Channel | Simple report channel name (`qa-[module]-[submodule]`) |

---

## Catatan

- **Note Sheet QATM (Google Sheets):** Sumber paling otoritatif untuk detail per kolom adalah Google Sheet `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`. File ini menggabungkan data dari 09_QATM.md, Confluence page 1315733528, dan sheet notes.
- **API_Master misalignment:** Header dan note 10 kolom (C-L) tidak selaras. Lihat bagian Tab 4 untuk detail. **JANGAN perbaiki diam-diam** — perlu dikonfirmasi dan diperbaiki di sheet oleh Samuel.
- Tab TC_Execution dan API_Execution me-sync kolom dari master tab masing-masing. Jangan isi ulang kolom yang sudah di-sync.
- Semua status value case-sensitive. Jangan gunakan lowercase atau custom label.
- Kolom [AUTO] tidak boleh diedit manual.

---

## ✅ Template Defects Fixed (v1.3.7)

**Status (10 Des 2026):** ✅ Template fixes verified by Pingu

**Dummy:** `1ObLo2CkIMCcAZkIrElLf2izaigm9mTEsv829nLvyz-g`  
**Template:** `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`

### Pingu's Evidence (Read-Back Results)

**Summary Tab:**
- ✅ Web Smoke: 6 total, 5 passed, 1 blocked, 83%
- ✅ API Smoke: 5 total, 4 passed, 1 failed, 80%
- ✅ Coverage: SubModul 1.1 tampil sebagai text "1.1" (bukan 1899-12-31)
- ✅ Coverage: Web 6/83%, API 5/80%

**Auto Rate:**
- ✅ Auto Rate Web (H19): PASS
- ✅ Auto Rate API (S19): PASS

**Audit Results (Koreksi 10 Des 2026):**
- ✅ Duplicate TC_ID: 0
- ✅ Broken Bug references: 0
- ✅ Placeholder values: 0

### Clone Artifact (BUKAN Template Defect)

**Issue:** Dummy clone truncated at 200 rows (PerfTest tab)
**Impact:** Summary A113:J161 shows #REF errors
**Root Cause:** Formula references PerfTest rows beyond 200, but clone only has 200 rows
**Status:** NOT a template defect — template asli `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0` is correct
**Resolution:** Need full clone (not truncated) to complete edge/negative validation

### Fix yang Sudah Diterapkan dan Diverifikasi

#### 1. ✅ Summary Smoke API M19:T19 — FIXED & VERIFIED
**Formula:**
```excel
=COUNTIF(API_Execution!D:D, "Critical") + COUNTIF(API_Execution!D:D, "High") + COUNTIF(API_Execution!D:D, "Medium")
```
**Verified:** Web smoke 6 total, 5 passed, 1 blocked, 83%

#### 2. ✅ Auto Rate API S19 — FIXED & VERIFIED
**Formula:**
```excel
=COUNTIFS(API_Master!J:J, "Automated", API_Master!G:G, "Critical") + 
 COUNTIFS(API_Master!J:J, "Automated", API_Master!G:G, "High") + 
 COUNTIFS(API_Master!J:J, "Automated", API_Master!G:G, "Medium")
```

#### 3. ✅ Auto Rate Web H19 — FIXED & VERIFIED
**Formula:**
```excel
=COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "Critical") + 
 COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "High") + 
 COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "Medium")
```

#### 4. ✅ Coverage SubModul Date Format — FIXED & VERIFIED
**Format:** TO_TEXT + TEXT format
**Verified:** SubModul 1.1 tampil sebagai text "1.1", Web 6/83%, API 5/80%

#### 5. ✅ API_Master Notes A2:L2 — FIXED & VERIFIED
**Status:** Selaras dengan header tanpa memindah kolom

### Audit Status (Koreksi 10 Des 2026)

**✅ PASS (scope Samuel validasi):**
- Template fixes: 5/5 verified
- Summary formulas: Smoke API, Auto Rate Web/API correct
- Coverage dates: DD-MM-YYYY format, no 1899-12-31
- Duplicate TC_ID: 0
- Broken Bug references: 0
- Placeholder values: 0

**⚠️ PENDING (edge/negative final):**
- Dummy clone truncated at 200 rows (PerfTest tab)
- Summary A113:J161 shows #REF errors (clone artifact, NOT template defect)
- Formula references PerfTest rows beyond 200, but clone only has 200 rows
- Need full clone (not truncated) to complete edge/negative validation
- This is NOT a template defect — template asli is correct

### Agent Validation Checklist (Wajib Sebelum Generate)

Meskipun template sudah di-fix dan diverifikasi, agent WAJIB tetap validasi saat generate:

- [ ] **Summary Smoke API:** Verifikasi formula merujuk kolom D (Priority)
- [ ] **Auto Rate Web/API:** Verifikasi formula pakai Automated + Priority
- [ ] **Coverage SubModul:** Verifikasi format DD-MM-YYYY, tidak ada 1899-12-31
- [ ] **HPA field:** String "true"/"false" lowercase, RAW format, bukan boolean/number/formula
- [ ] **Empty fields:** Jangan biarkan cell kosong bila ada data yang harus diisi
- [ ] **Date format:** Semua tanggal pakai DD-MM-YYYY, bukan YYYY-MM-DD atau format lain
- [ ] **API_Master notes:** Verifikasi selaras dengan header

**Bila agent menemukan defect baru:** Laporkan ke user sebelum generate. Jangan abaikan defect template.
