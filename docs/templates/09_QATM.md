# QA TEST MANAGEMENT (QATM)

**PROYEK:** [Nama Proyek]
**MODUL:** [Nama Modul]
**SUBMODUL:** [Kode SubModul] - [Nama SubModul]

---

## INFORMASI DOKUMEN

| Field | Value |
|-------|-------|
| Nomor Dokumen | QATM/[KodeProyek]/[Modul]/[Tahun] |
| Versi | 1.0 |
| Tanggal | [DD-MM-YYYY] |
| Status | [ ] Draft [ ] Review [ ] Approved |
| Klasifikasi | Internal |

## HISTORY PERUBAHAN

| Versi | Tanggal | Perubahan | Oleh |
|-------|---------|-----------|------|
| 1.0 | [DD-MM-YYYY] | Dokumen awal | Tim QA |

## PERSETUJUAN

| Role | Nama | Tanggal | Tanda Tangan |
|------|------|---------|--------------|
| QA Lead | [Nama] | | |
| Project Manager | [Nama] | | |
| Technical Lead | [Nama] | | |

---

## DAFTAR ISI

1. Pendahuluan
2. Struktur QATM
3. Test Case Standard
4. Execution Status Standard
5. Bug Report Standard
6. Priority & Severity Standard
7. Testing Matrix
8. Automation Standard
9. Evidence Standard
10. Referensi

---

## 1. PENDAHULUAN

### 1.1 Tujuan

Dokumen ini menjelaskan standar QA Test Management (QATM) untuk [Nama SubModul] dalam project [Nama Proyek].

QATM adalah:
- Standar pengelolaan test case, eksekusi, dan defect tracking
- Acuan konsistensi penulisan test case dan pelaporan
- Integrasi dengan automation dan QA Dashboard

### 1.2 Ruang Lingkup

**SubModul:** [Deskripsi fungsi SubModul dalam 2-3 kalimat]

**Cakupan QATM:**
- Test case management (Web/Mobile/API)
- Test execution tracking
- Defect management
- Performance testing
- Security testing (VAPT)
- Automation integration

### 1.3 Prinsip Dasar

- **Separation of Concerns:** Master tab untuk definisi test case, Execution tab untuk hasil eksekusi
- **Traceability:** Setiap test case terhubung ke requirement, setiap defect terhubung ke test case
- **Evidence-Based:** Setiap hasil eksekusi wajib dilengkapi evidence
- **Automation-Ready:** Test case dirancang agar mudah diotomasi

---

## 2. STRUKTUR QATM

### 2.1 Tab Sheet Standard

QATM terdiri dari tab-tab berikut:

| Tab | Tujuan | Key Columns |
|-----|--------|-------------|
| Summary | KPI dashboard (auto-calculated) | Project, Modul, PIC, Pass Rate, Open Blocker, Prod Bugs |
| TC_Master | Master test case Web/Mobile | SubModul, TC_ID, Feature, Priority, Platform, Test Type, Automation, Scenario, Steps, Expected Result |
| TC_Execution | Execution log Web/Mobile | Synced dari TC_Master + Status, Evidence, Date Executed, Tested By |
| API_Master | Master test case API | SubModul, TC_ID, Feature, Method, Endpoint, Priority, Auth, Scenario |
| API_Execution | Execution log API | Synced dari API_Master + Status, Evidence, Date Executed, Tested By |
| BugReport | Defect tracking | Bug ID, Type, Priority, Status, Feature, Title, Environment, Steps, Expected/Actual Result |
| PerfTest | Performance test results | Scenario, Threshold, RPS, Error Rate, P90, P95, P99, VU, CPU, Memory, Status |
| Detail Finding - VAPT | Security findings | Finding ID, Severity, Endpoint, Description, Impact, Remediation, Status |
| Evidence - VAPT | VAPT evidence & PoC | Finding ID, Screenshot/Video, Request/Response, Retest Evidence |
| Appendix | Documentation | Workflow guide, glossary, references |

### 2.2 Naming Convention

**Tab Sheet Name Pattern:**
```
[MODULE]-[SUBMODULE]
```

Rules:
- Uppercase module dan submodule
- Hapus spasi, hyphen, underscore
- Gabungkan dengan hyphen

Contoh:
| Module | Submodule | Tab Sheet Name |
|--------|-----------|----------------|
| [Module] | [SubModule] | [MODULE]-[SUBMODULE] |

---

## 3. TEST CASE STANDARD

### 3.1 TC_Master Columns (Web/Mobile)

| Kolom | Deskripsi | Format | Example |
|-------|-----------|--------|---------|
| SubModul | Kode SubModul | [Kode] | 1.1 |
| TC_ID | Test case ID | [SubModul].[3-digit] | 1.1.001 |
| Feature | Nama feature | [Nama] | Authentication |
| Priority | Prioritas test | Critical/High/Medium/Low/Lowest | High |
| Platform | Target platform | Web/Mobile/Web & Mobile | Web |
| Test Type | Jenis test | Functional/Regression/Smoke/Sanity/Security/Performance/Accessibility | Functional |
| Automated | Status automation | Automated/Manual/To Do/Cannot be Automated | Manual |
| Automation Tool | Tool yang dipakai | Playwright/Appium/K6/Postman/Cucumber | Playwright |
| Version | Versi test case | v[X.Y.Z] | v1.0.0 |
| Role (RBAC) | User role | Admin/User/Guest/Viewer | Admin |
| Test Environment | Environment test | Dev/Staging/Prod/All | Staging |
| Scenario | Skenario test | [Deskripsi] | Verify user can login with valid credentials |
| Preconditions | Setup yang diperlukan | [Kondisi] | User exists and is active |
| Steps | Langkah test | Given-When-Then format | Given user on login page; When user enters credentials; Then dashboard shown |
| Test Data | Data yang diperlukan | [Data] | Email, password, token |
| Expected Result | Hasil yang diharapkan | [Assertion] | User redirected to dashboard |

### 3.2 API_Master Columns

| Kolom | Deskripsi | Format | Example |
|-------|-----------|--------|---------|
| SubModul | Kode SubModul | [Kode] | API |
| TC_ID | Test case ID | API.[SVC].[FEAT].[3-digit] | API.AUTH.LOG.001 |
| Feature | Nama feature | [Nama] | Login |
| Method | HTTP method | GET/POST/PUT/DELETE/PATCH | POST |
| Endpoint URL | API endpoint | [URL] | /api/v1/auth/login |
| Priority | Prioritas test | Critical/High/Medium/Low/Lowest | Critical |
| Auth Required | Authentication | Bearer Token/Basic Auth/None | Bearer Token |
| Test Type | Jenis test | Functional/Regression/Smoke/Sanity/Security/Performance | Functional |
| Automated | Status automation | Automated/Manual/To Do/Cannot be Automated | Automated |
| Version | Versi test case | v[X.Y.Z] | v1.0.0 |
| Role (RBAC) | User role | Admin/User/Guest | User |
| Scenario | Skenario test | [Deskripsi] | Verify login with valid credentials |
| Request Body | Request payload | JSON format | {"email": "user@example.com", "password": "pass123"} |
| Expected Status | HTTP status code | 200/201/400/401/500 | 200 |
| Expected Response | Struktur response | JSON format | {"token": "xxx", "user": {...}} |
| SLA | Performance SLA | P95 < [X]ms, Error < [Y]% | P95 < 1500ms, Error < 1% |

### 3.3 Test Case Writing Rules

**Struktur Test Case:**
- Gunakan format Given-When-Then (Gherkin-style)
- Tulis dari perspektif user/business
- Setiap test case harus unik dan identifiable
- Cover positive, negative, boundary, dan security paths
- Hindari duplikasi - reference existing cases bila perlu
- Include expected result dengan assertion spesifik
- Mark obsolete cases (jangan hapus diam-diam)
- Review dengan peer QA, lead, dan stakeholder

**Contoh Format Given-When-Then:**
```
Given [precondition/kondisi awal]
When [action/langkah]
Then [expected result/hasil yang diharapkan]
```

**Contoh:**
```
Given user is on login page
When user enters valid email and password
Then user is redirected to dashboard
And welcome message is displayed
```

---

## 4. EXECUTION STATUS STANDARD

### 4.1 Status Values

Gunakan status berikut secara konsisten di TC_Execution dan API_Execution. JANGAN campur dengan lowercase atau label custom seperti Pass, Failed Test, Done, Skip.

| Status | Owner | Arti | Required Follow-up |
|--------|-------|------|-------------------|
| TODO | QA | Skenario belum dieksekusi di run saat ini | Eksekusi atau keep as pending dengan note |
| IN PROGRESS | QA | Beberapa skenario sudah dieksekusi, tapi belum selesai | Lanjutkan eksekusi sampai status final |
| PASSED | QA | Actual result match expected result | Tambahkan evidence bila diperlukan untuk release/audit |
| FAILED | QA | Actual result tidak match expected result | Buat/update BugReport atau Jira issue dan attach evidence |
| BLOCKED | QA/Dev/PM | Test tidak bisa dieksekusi karena environment, dependency, data, atau access belum ready | Tambahkan blocking reason, owner, dan target resolution |

### 4.2 Execution Notes

- Failed dan blocked tests WAJIB punya evidence dan defect/blocking reference
- Latest Status adalah sumber yang dipakai QATM summary dan automation history
- Gunakan STAGING secara konsisten untuk staging environment naming
- Production validation harus dibatasi ke agreed smoke/sanity scope kecuali release plan memerlukan lebih

---

## 5. BUG REPORT STANDARD

### 5.1 Bug Status Lifecycle

| Status | Owner | Arti | Next Action |
|--------|-------|------|-------------|
| Open | QA | Bug baru ditemukan dan belum ditangani | Dev mulai kerja dan update ke In Progress |
| In Progress | Dev | Fix sedang dikerjakan | Dev update ke Fixed saat siap untuk retest |
| Fixed | Dev | Dev mengklaim issue sudah diperbaiki | QA retest dan update ke Verified atau Reopen |
| Verified | QA | QA konfirmasi fix bekerja | Move ke VAPT jika perlu, jika tidak langsung Closed |
| In Progress VAPT | Security | Security/VAPT validation sedang berjalan | Security update ke Done VAPT atau Reopen |
| Done VAPT | Security | VAPT validation selesai | QA final retest, lalu Closed atau Reopen |
| Closed | QA/Lead | Status final selesai | Tidak lagi dihitung sebagai blocker |
| Won't Fix | Lead | Issue sengaja tidak diperbaiki | Harus ada alasan bisnis/teknis yang jelas |
| Reopen | QA | Bug masih ada setelah fix atau VAPT | Dev investigasi ulang |

**Standard Lifecycle:**
```
Open -> In Progress -> Fixed -> Verified -> Closed
```

**Dengan VAPT:**
```
Verified -> In Progress VAPT -> Done VAPT -> Closed
```

**Exception Rules:**
- Status manapun bisa move ke Reopen jika issue masih terjadi
- Status manapun bisa move ke Won't Fix hanya dengan alasan yang jelas
- Dev TIDAK BOLEH move bug langsung ke Verified atau Closed
- QA own Verified, Reopen, dan final Closed setelah retest

### 5.2 BugReport Required Fields

| Field | Required | Standard |
|-------|----------|----------|
| Bug ID / Jira Key | Yes | BUG-WEB-001, BUG-API-001, atau Jira key [PROJ-123] |
| Type | Yes | Web/Mobile/API |
| Priority | Yes | Critical/High/Medium/Low |
| Status | Yes | Gunakan standard lifecycle di atas |
| Feature | Yes | Main impacted feature |
| SubModul | Yes | Harus match QATM submodule naming |
| Title / Summary | Yes | Short clear bug summary |
| Description | Recommended | Tambahkan context, affected role, data, frequency |
| Environment | Yes | `Dev`, `Staging / UAT`, `Production`, `All` (4 values, "Staging / UAT" is single combined value) |
| Steps to Reproduce | Yes | Clear reproducible steps |
| Expected Result | Yes | Apa yang seharusnya terjadi |
| Actual Result | Yes | Apa yang sebenarnya terjadi |
| Related TC_ID | Recommended | Link ke TC_Master/API_Master ID |
| Reported By | Yes | Nama QA |
| Assigned To | Recommended | Developer atau owner |
| Date Found | Yes | Tanggal ditemukan |
| Date Fixed | Required saat Fixed/Verified/Closed | Tanggal fix/retest selesai |
| Sprint | Recommended | Sprint atau release identifier |
| Jira / Link | Required jika synced ke Jira | Jira issue URL atau key |
| Screenshot / Evidence | Required untuk Failed/Blocked/Verified | Drive URL, Jira attachment, video, logs, API request/response, automation report |
| Notes | Optional | Extra context atau Won't Fix reason |

---

## 6. PRIORITY & SEVERITY STANDARD

### 6.1 Priority Levels

| Priority | Arti | Release Impact |
|----------|------|----------------|
| Critical | Main function unusable, system down, data loss, severe security issue | Release diblokir |
| High | Important function broken atau major flow blocked | Release perlu fix atau explicit approval |
| Medium | Function degraded atau ada workaround tapi affects user journey | Potential blocker, harus di-review |
| Low | Minor issue, cosmetic issue, small edge case | Tidak memblokir release |
| Lowest | Nice to have atau improvement | Optional |

### 6.2 Severity vs Priority

- **Priority** = urgency dan release impact (dipakai di QATM)
- **Severity** = technical impact (dipakai di Jira/workflow jika ada)

Jika keduanya ada, keep konsisten tapi gunakan Priority untuk QATM blocker reporting.

### 6.3 Open Blocker Calculation

**Dashboard Open Blocker:**

| Counted as Open Blocker | Not Counted as Open Blocker |
|-------------------------|----------------------------|
| Status: Open, In Progress, Reopen, Fixed, Verified, In Progress VAPT, Done VAPT + Priority: Critical, High, Medium | Status: Closed atau Won't Fix |

**Target sebelum production release:** 0 open blockers

**Note:** Fixed, Verified, dan Done VAPT masih dihitung sampai bug finally Closed.

---

## 7. TESTING MATRIX

### 7.1 API Testing Checklist

| Priority | Category | Test Type | What to Check | Example Test Cases | Expected Result |
|----------|----------|-----------|---------------|-------------------|-----------------|
| P1 | Authentication | Security | Token validation | No token, expired token, invalid token, wrong user token | 401/403 response |
| P1 | Authorization | Security | Access control | User A accesses User B data; regular user accesses admin endpoint | 403 Forbidden |
| P1 | Input Validation | Security | Injection attacks | SQL injection, XSS, HTML/script payloads | Input rejected or sanitized |
| P1 | Required Fields | Functional | Mandatory parameters | Empty fields, null values, missing parameters | 400 with clear error |
| P1 | Data Format | Functional | Request/response format | Invalid JSON, wrong data type, malformed request | 400 Bad Request |
| P2 | Rate Limiting | Security | API throttling | Rapid requests, OTP flooding, concurrent calls | 429 or throttled response |
| P2 | Boundary Values | Functional | Input limits | Min-1, Min, Max, Max+1 | Proper validation |
| P2 | Error Handling | Functional | Error responses | Invalid request, server error, timeout | Proper status code and message |
| P3 | Performance | Performance | Response time | Load test, concurrent users, large payload | Meets SLA |
| P3 | Data Security | Security | Sensitive data | PII in response/logs, token exposure | No sensitive leakage |

### 7.2 UI/Web Testing Checklist

| Priority | Category | Test Type | What to Check | Example Test Cases | Expected Result |
|----------|----------|-----------|---------------|-------------------|-----------------|
| P1 | Form Validation | Functional | Required fields | Empty fields, whitespace only, missing selection | Error shown |
| P1 | Input Security | Security | Injection prevention | XSS in input field, malicious file upload | Input sanitized or blocked |
| P1 | Authentication | Security | Login/logout | Invalid credentials, session timeout, brute force | Proper access control |
| P1 | Cross-browser | Compatibility | Browser support | Chrome, Firefox, Safari, Edge | Consistent behavior |
| P2 | User Experience | Functional | Navigation and flow | Form submit, page transition, error recovery | Smooth user journey |
| P2 | Responsive Design | UI/UX | Device compatibility | Mobile, tablet, desktop, orientation change | Proper layout |
| P2 | Performance | Performance | Page load and interaction | Load time, image loading, form submission speed | Fast and responsive |
| P3 | Accessibility | Accessibility | WCAG coverage | Keyboard navigation, screen reader, color contrast | Accessible to users |
| P3 | File Upload | Functional/Security | Upload validation | File type, size limit, malicious file | Proper validation |

### 7.3 Mobile Testing Checklist

| Priority | Category | Scenario | Test Action | Expected Result |
|----------|----------|----------|-------------|-----------------|
| P1 | Installation | Fresh install/update/reinstall | Install, update, uninstall-reinstall | App installs correctly; data behavior as expected |
| P1 | Authentication | Login/logout/session | Invalid login, timeout, logout | Proper access control |
| P1 | Permissions | Permission denied/accepted | Camera, location, storage permission flow | App handles permission state |
| P1 | Data Security | Local sensitive data | Inspect local storage/session data | Sensitive data protected |
| P2 | Offline Mode | No or poor network | Airplane mode, throttled network | Proper offline/error state |
| P2 | Orientation | Portrait/landscape | Rotate during form/media/navigation | State preserved |
| P2 | Device Compatibility | Multiple devices | Android/iOS, screen sizes | UI and behavior consistent |
| P3 | Push/Notification | Notification behavior | Receive, open, dismiss notification | Correct routing and state |

### 7.4 Performance Testing Checklist

| Priority | Category | Scenario | Example Test | Expected Result |
|----------|----------|----------|--------------|-----------------|
| P1 | API Response | Critical API latency | Login, payment, submit, search | Meets SLA |
| P1 | Load | Expected user load | Normal concurrent users | Stable response |
| P2 | Stress | Beyond expected load | Increase users until degradation | Graceful degradation |
| P2 | Spike | Sudden traffic burst | Rapid user increase | No crash |
| P2 | Soak | Long-running load | Run for extended period | No memory/resource leak |
| P3 | Frontend | Page performance | Page load, image load, interaction | Fast and usable |

### 7.5 Security Testing Checklist

| Priority | Area | Scenario | Test Action | Expected Result |
|----------|------|----------|-------------|-----------------|
| P1 | Authentication | Missing/invalid auth | Send request without token or with expired token | 401/403 |
| P1 | Authorization | Broken object access | Modify resource ID to another user's data | Access denied |
| P1 | Authorization | Privilege escalation | Regular user accesses admin API/page | Access denied |
| P1 | Input Validation | XSS | Stored/reflected/DOM payloads | Encoded or rejected |
| P1 | Input Validation | SQL/NoSQL injection | Injection payloads in request body/query | Parameterized/safe handling |
| P1 | Session | Session expiry | Use expired session/cookie | Re-auth required |
| P2 | Rate Limiting | Request flooding | Rapid login/OTP/API calls | Throttled or locked |
| P2 | Data Protection | Sensitive data exposure | Inspect response, cache, logs | PII/token masked |
| P2 | File Upload | Malicious upload | Upload executable/script/polyglot file | Rejected |
| P3 | Security Headers | Browser hardening | Check CSP, HSTS, cache headers | Required headers configured |

### 7.6 Accessibility Testing Checklist

| Priority | Category | Scenario | Test Action | Expected Result |
|----------|----------|----------|-------------|-----------------|
| P1 | Keyboard | Keyboard navigation | Navigate using Tab, Enter, Arrow keys | All controls reachable |
| P1 | Focus | Focus visibility | Move focus across elements | Focus indicator visible |
| P1 | Forms | Labels and errors | Trigger validation errors | Error announced and visible |
| P2 | Contrast | Text and UI contrast | Check normal, hover, disabled, error states | Meets WCAG target |
| P2 | Screen Reader | Semantic structure | Test headings, labels, roles | Content understandable |
| P3 | Responsive/Zoom | Zoom and text spacing | Zoom up to 200%, adjust text spacing | Content usable |

### 7.7 Universal Validation Matrix

| Priority | Category | Field Type | Scenario | Test Data / Example | Expected Result |
|----------|----------|------------|----------|---------------------|-----------------|
| P1 | Required Validation | All | Empty value | `""`, whitespace only | Required error |
| P1 | Security | All | XSS payload | `<script>alert('x')</script>` | Script not executed |
| P1 | Security | All | SQL injection | `' OR 1=1--` | Query safe, request rejected |
| P1 | Boundary | All | Min/max values | Min-1, Min, Max, Max+1 | Proper boundary behavior |
| P1 | Format | Text/Numeric | Invalid format | Wrong type, malformed value | Format error |
| P1 | Space Handling | Text | Leading/trailing spaces | `" input"`, `"input "` | Trimmed or rejected |
| P1 | Special Characters | Text | Special/unicode chars | `@#$%`, unicode, emoji | Proper handling |
| P2 | Date | Date | Date range | Past, today, future, leap year | Valid range enforced |
| P2 | Email | Email | Email format | Missing `@`, invalid domain, multiple `@` | Format error |
| P2 | Password | Password | Password policy | Too short, common password, missing char type | Policy error |
| P2 | File Upload | File | Type/size validation | Wrong extension, oversized file, malicious content | Rejected or sanitized |
| P3 | Performance | All | Large input | Max length, large payload | No crash, meets SLA |

---

## 8. AUTOMATION STANDARD

### 8.1 Automation Recommendations

| Test Area | Recommended Tool | Notes |
|-----------|------------------|-------|
| Web UI | Playwright / Speed Web | Gunakan standardized tags dan Jenkins job pattern |
| API Functional | Cucumber / REST client / Postman | Include auth, validation, dan response assertions |
| API Performance | K6 | Gunakan untuk load, stress, spike, dan soak testing |
| Mobile | Appium | Validate permission, device, dan offline behavior |
| Security | OWASP-based checklist + manual validation | Prioritize authentication, authorization, input validation |
| Accessibility | Manual keyboard + automated scan | Automated scan saja tidak cukup |

### 8.2 Automation Contract

Automation mapping dipelihara di QA Dashboard `Config` tab under `AUTOMATION CONTRACT`, starting from column `Y`.

**Columns:**

| Column | Header | Purpose |
|--------|--------|---------|
| Y | Tab Sheet Name | Normalized QATM tab/sheet name |
| Z | Webhook Env Key | Env var key untuk Google Chat webhook URL |
| AA | Webhook URL | Actual Google Chat webhook URL value |
| AB | Test Env | Environment coverage dropdown |
| AC | Web Job Pattern | Jenkins web job naming pattern |
| AD | API Job Pattern | Jenkins API job naming pattern |
| AE | Web Tag Pattern | Web automation tag pattern |
| AF | API Tag Pattern | API automation tag pattern |
| AG | Web Enabled | Apakah dashboard menerima web automation result |
| AH | API Enabled | Apakah dashboard menerima API automation result |
| AI | Automation Owner | Owner/PIC name |
| AJ | Automation Notes | Notes untuk exceptions atau custom mapping |
| AK | Report Channel | Simple report channel name |

### 8.3 Naming Standards

**Webhook Env Key Pattern:**
```
WEBHOOK_URL_[MODULE]_[SUBMODULE]
```

Rules:
- Uppercase module dan submodule
- Hapus spasi, hyphen, underscore, separator
- Gabungkan dengan underscore
- Jangan tambah environment suffix
- One webhook key shared untuk DEV, STAGING, PROD kecuali ada explicit exception

Contoh:
| Module | Submodule | Webhook Env Key |
|--------|-----------|-----------------|
| [Module] | [SubModule] | WEBHOOK_URL_[MODULE]_[SUBMODULE] |

**Report Channel Pattern:**
```
qa-[module]-[submodule]
```

Rules:
- Lowercase
- Gunakan normalized Tab Sheet Name sebagai base
- Prefix dengan `qa-`

Contoh:
| Tab Sheet Name | Report Channel |
|----------------|----------------|
| [MODULE]-[SUBMODULE] | qa-[module]-[submodule] |

**Jenkins Job Pattern:**
```
qa-[type]-[project]-[module]-[submodule]-[suite]-[env]
```

Contoh:
```
qa-speedweb-[project]-[module]-[submodule]-daily-staging
qa-api-[project]-[module]-[submodule]-smoke-staging
qa-speedweb-[project]-[module]-[submodule]-regression-prod
```

**Automation Tag Pattern:**
```
@[module]-[submodule]-[suite]-[env]
```

Contoh:
```
@[module]-[submodule]-daily-staging
@[module]-[submodule]-regression-prod
```

### 8.4 Test Env Dropdown

Allowed values:

| Value | Meaning |
|-------|---------|
| All | Automation applies to all environments |
| Dev | Dev only |
| Staging | Staging only |
| Prod | Prod only |
| Dev & Staging | Dev and Staging |
| Dev & Prod | Dev and Prod |
| Staging & Prod | Staging and Prod |

---

## 9. EVIDENCE STANDARD

### 9.1 Evidence Requirements

Evidence harus accessible ke reviewers dan harus prove actual result, bukan hanya show test case title.

| Test Type | Minimum Evidence |
|-----------|------------------|
| UI/Web | Screenshot atau video showing page, input, dan result/error |
| API | Request URL/method, payload, response status, response body, dan headers when relevant |
| Mobile | Screenshot/video dengan device, OS/app version if relevant |
| Performance | K6/report link dengan SLA threshold, RPS, error rate, P90/P95/P99 |
| Security/VAPT | Finding evidence, payload/action used, affected endpoint/page, retest evidence |
| Automation | Jenkins/build URL, report URL, suite, environment, tag, dan result summary |

### 9.2 Evidence Best Practices

- Upload evidence ke shared drive atau attach ke Jira
- Gunakan naming convention yang jelas: `[TC_ID]_[Status]_[Date]`
- Include timestamp di screenshot/video
- Untuk API, include full request/response (headers + body)
- Untuk performance, include SLA threshold dan actual metrics
- Untuk security, include PoC (Proof of Concept) dan remediation evidence

---

## 10. REFERENSI

### 10.1 Dokumen Terkait

| Dokumen | Link/Lokasi |
|---------|-------------|
| Test Plan | [Link ke Test Plan dokumen] |
| SIT Report | [Link ke SIT Report dokumen] |
| UAT Report | [Link ke UAT Report dokumen] |
| QATM Spreadsheet | [QATM Template](https://docs.google.com/spreadsheets/d/1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0) |
| QA Dashboard | [Dashboard URL] |

### 10.2 Standards & Guidelines

| Standard | URL |
|----------|-----|
| OWASP Web Security Testing Guide | https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/ |
| OWASP API Security Top 10 2023 | https://owasp.org/API-Security/editions/2023/en/0x00-header/ |
| W3C WCAG 2.2 | https://www.w3.org/TR/WCAG22/ |
| ISTQB CTAL-TM Syllabus | [Internal reference] |
| ISTQB CTFL Syllabus | [Internal reference] |

### 10.3 Glossary

| Term | Definisi |
|------|----------|
| QATM | QA Test Management Template (berbasis Google Sheets) |
| TC_ID | Test Case Identifier - unique ID untuk setiap test case |
| Blocker | Bug yang menghalangi release (Medium-Critical, BUKAN Closed/Won't Fix) |
| Smoke Test | Verifikasi cepat untuk critical functionality |
| Regression Test | Re-test existing features setelah code changes |
| VAPT | Vulnerability Assessment & Penetration Testing |
| SAST | Static Application Security Testing (code analysis) |
| SLA | Service Level Agreement (performance target) |
| P50/P95/P99 | Percentile metrics (50th, 95th, 99th percentile) |
| VU | Virtual User (simulated concurrent users di perf test) |
| RPS | Requests Per Second (throughput metric) |
| RBAC | Role-Based Access Control |
| PoC | Proof of Concept (untuk security findings) |

---

## APPENDIX

### A. Informasi Kontak

| Role | Nama | Email |
|------|------|-------|
| QA Lead | [Nama] | [Email] |
| QA Engineer | [Nama] | [Email] |
| Project Manager | [Nama] | [Email] |
| Technical Lead | [Nama] | [Email] |
| QATM Admin | [Nama] | [Email] |

### B. Definition of Done untuk Test Scenario Development

Test scenario set dianggap complete ketika:

- [ ] P1 scenarios covered untuk API/UI/Mobile (where applicable)
- [ ] Positive, negative, boundary, dan security cases included
- [ ] Test data jelas dan reusable
- [ ] Expected result contains specific assertions
- [ ] Automation candidate marked
- [ ] QATM tab sheet name follows standard naming
- [ ] Automation tag dan Jenkins job pattern aligned
- [ ] Webhook env key dan report channel mapped di QA Dashboard
- [ ] Evidence dan defect references updated setelah execution

### C. Functional Testing Techniques

**Boundary Value Analysis:**
Test values di sekitar minimum dan maximum constraints.

Contoh untuk NIK 16 digit:
| Case | Data | Expected Result |
|------|------|-----------------|
| Below boundary | 15 digits | Rejected |
| Valid boundary | 16 digits | Accepted |
| Above boundary | 17 digits | Rejected |

**Equivalence Partitioning:**
Group input values ke valid dan invalid partitions, lalu test representative values.

Contoh untuk age:
| Partition | Data | Expected Result |
|-----------|------|-----------------|
| Underage | 0-17 | Not eligible |
| Valid adult | 18-65 | Eligible |
| Senior | 66+ | Eligible with senior flow if applicable |

**State Transition:**
Test behavior across system states.

Contoh:
| State | Trigger | Expected Result |
|-------|---------|-----------------|
| Loading | Fetch data | Loading indicator shown |
| Empty | No data returned | Empty state shown |
| Data | Data returned | Content shown |
| Error | API fails | Error state shown |

**Error Guessing:**
Gunakan tester experience dan domain knowledge untuk identify likely defects:

- API: missing parameters, wrong HTTP method, expired token, wrong role
- UI: double submit, slow network, browser back, refresh mid-flow
- Mobile: rotation, background/foreground, denied permissions
- Upload: wrong type, oversized file, malicious content

---

**END OF DOCUMENT**

_Versi: 1.0_
_Template: QATM Standard v1.0_
_© QA INA Digital_
