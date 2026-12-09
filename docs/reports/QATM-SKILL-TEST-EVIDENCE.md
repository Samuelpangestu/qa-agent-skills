# QATM Content Generator - Test Evidence per Tab

**Date:** 2026-12-09  
**Branch:** fix/qatm-skill-audit-clean  
**Purpose:** Validasi skill qatm-content-generator untuk semua 12 tab QATM

---

## Test Scenario: Login Feature (SINET Mobile App)

**Input Context:**
- Project: SINET Mobile App
- Module: 1 (Authentication)
- SubModule: 1.1 (Login)
- Version: v1.0.0
- Platform: Mobile
- Roles: User, Admin

---

## Tab 1: Summary

**Purpose:** KPI dashboard dengan informasi project dan metrics

**Input:**
- Project Name: SINET Mobile App
- Modul: 1 (Authentication)
- Submodul: 1.1 (Login)
- QA Lead: Samuel Pangestu
- PIC QA: John Doe
- Base URL: https://api.sinet.example.com
- API Version: v1
- Authentication: Bearer Token
- Environment: Staging

**Output:**
```
Kolom A (baris 2): SINET Mobile App
Kolom A (baris 3): 1 (Authentication)
Kolom A (baris 4): 1.1 (Login)
Kolom A (baris 5): Samuel Pangestu
Kolom A (baris 6): John Doe
Kolom L (baris 2): https://api.sinet.example.com
Kolom L (baris 3): v1
Kolom L (baris 4): Bearer Token
Kolom L (baris 5): Staging
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Metrics (pass rate, blocker count) TIDAK digenerate - hanya dari data execution nyata

---

## Tab 2: External Test Report

**Purpose:** Format untuk laporan test dari vendor eksternal

**Input:** Tidak ada (tab ini tidak memiliki struktur kolom terdefinisi)

**Output:** 
```
Catatan: Tab ini tidak memiliki struktur kolom yang terdefinisi di dokumentasi QATM. 
Format mengikuti struktur evidence/report dari vendor eksternal.
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Skill menolak generate tanpa evidence dari vendor

---

## Tab 3: Appendix

**Purpose:** Dokumentasi tambahan (workflow guide, glossary, references)

**Input:** Context dari PRD dan standar QATM

**Output:**
```markdown
## Workflow Guide
1. QA Lead membuat test plan
2. QA Engineer generate test case menggunakan skill ini
3. Review test case oleh QA Lead
4. Execute test case dan update status
5. Report bug jika ada failure
6. Generate report untuk release

## Glossary
- QATM: QA Test Management Template
- TC_ID: Test Case Identifier
- Blocker: Bug yang menghalangi release

## References
- 09_QATM.md
- QATM-COLUMNS.md
- QATM_SHEET_NOTES.md
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** N/A (dokumentasi dari context)

---

## Tab 4: TC_Master

**Purpose:** Master test case Web/Mobile (16 kolom: A-P)

**Input:**
- AC-001: User dapat login dengan email dan password valid
- AC-002: Sistem menolak login dengan kredensial invalid
- AC-003: Sistem memvalidasi format email
- Platform: Mobile
- Version: v1.0.0

**Output:**
```markdown
| No | SubModul | TC_ID | Feature | Priority | Platform | Test Type | Automated | Version | Role (RBAC) | Scenario | Steps / Gherkin | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
|----|----------|-------|---------|----------|----------|-----------|-----------|---------|-------------|----------|-----------------|-----------------|-------------------|----------------|------------------|
| | 1.1 | 1.1.001 | Login Page | Critical | Mobile | Positive | To Do | v1.0.0 | User | User Successfully Logs In with Valid Credentials | Given user is on login page<br>When user enters valid email and password<br>And clicks login button | Then user is redirected to dashboard<br>And welcome message displays user name | | REQ-AUTH-001 | User can login with email & password |
| | 1.1 | 1.1.002 | Login Page | High | Mobile | Negative | To Do | v1.0.0 | User | User Failed to Log In with Invalid Password | Given user is on login page<br>When user enters valid email and invalid password<br>And clicks login button | Then error message "Invalid credentials" is displayed<br>And user remains on login page | | REQ-AUTH-002 | System rejects login with invalid credentials |
| | 1.1 | 1.1.003 | Login Page | High | Mobile | Negative | To Do | v1.0.0 | User | User Failed to Log In with Empty Password | Given user is on login page<br>When user enters valid email and leaves password field empty<br>And clicks login button | Then error message "Password is required" is displayed<br>And login button is disabled | | REQ-AUTH-003 | System validates required fields |
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Kolom [AUTO] (No, Test Level) TIDAK diisi manual

---

## Tab 5: TC_Execution

**Purpose:** Execution log Web/Mobile (sync dari TC_Master + status)

**Input:** Tidak ada (execution status hanya dari hasil eksekusi nyata)

**Output:**
```markdown
| [AUTO] No | TC_ID | SubModul | Feature | Priority | Platform | Scenario | [AUTO] Test Level | [Tanggal 1] | [Tanggal 2] | ... | [AUTO] Latest Status |
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Status (TODO/PASSED/FAILED/BLOCKED) TIDAK digenerate - hanya dari input user setelah eksekusi

---

## Tab 6: BugReport

**Purpose:** Defect tracking (22 kolom: A-V)

**Input:** Tidak ada (bug hanya dari hasil test nyata)

**Output:**
```markdown
Format referensi tersedia (22 kolom: A-V), tetapi skill TIDAK generate bug dari ketiadaan.
Bug hanya diformat bila user memberikan data defect aktual dari hasil test.
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Skill menolak generate tanpa data defect nyata

---

## Tab 7: VAPT - Helper

**Purpose:** VAPT helper data

**Input:** Tidak ada (tab ini tidak memiliki struktur kolom terdefinisi)

**Output:**
```markdown
Catatan: Tab ini tidak memiliki struktur kolom yang terdefinisi di dokumentasi QATM.
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Skill menolak generate tanpa data VAPT nyata

---

## Tab 8: VAPT - Detail Finding

**Purpose:** Security findings (26 kolom: A-Z)

**Input:** Tidak ada (VAPT findings hanya dari laporan pentester)

**Output:**
```markdown
Format referensi tersedia (26 kolom: A-Z), tetapi skill TIDAK generate finding dari ketiadaan.
Finding hanya diformat bila user memberikan laporan VAPT dari pentester/vendor.
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Skill menolak generate tanpa laporan VAPT nyata

---

## Tab 9: VAPT - Evidence

**Purpose:** VAPT evidence & PoC (26 kolom: A-Z)

**Input:** Tidak ada (evidence hanya dari hasil VAPT nyata)

**Output:**
```markdown
Format referensi tersedia (26 kolom: A-Z), tetapi skill TIDAK generate evidence dari ketiadaan.
Evidence hanya diformat bila user memberikan data nyata (screenshot, payload, response).

Struktur Kolom (26 kolom):
- A (No): Kode nomor temuan
- B (App): Nama aplikasi/platform
- C (Scp): Versi aplikasi/build number
- D (Finding Name): Platform/scope fitur VAPT
- E (Proof of Concept Description): Langkah sistematis reproduksi temuan
- F-O (PoC Evidence 1-10): 10 kolom untuk screenshot/evidence PoC
- P (Re-VAPT Description): Hasil analisis setelah perbaikan Developer
- Q-Z (Re-VAPT Evidence 1-10): 10 kolom untuk screenshot/evidence re-test

Contoh Output (jika ada input):
| No | App | Scp | Finding Name | PoC Description | PoC Evidence 1 | ... | PoC Evidence 10 | Re-VAPT Description | Re-VAPT Evidence 1 | ... | Re-VAPT Evidence 10 |
|----|-----|-----|--------------|-----------------|----------------|-----|-----------------|---------------------|--------------------|----|--------------------|
| vapt-001 | SINET Mobile | v1.0.0 | SQL Injection | Login form vulnerable to SQLi | https://drive.google.com/... | ... | (empty) | Fixed - parameterized query added | https://drive.google.com/... | ... | (empty) |
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Skill menolak generate tanpa evidence nyata

---

## Tab 10: API_Execution

**Purpose:** Execution log API (sync dari API_Master + status)

**Input:** Tidak ada (execution status hanya dari hasil eksekusi nyata)

**Output:**
```markdown
| [AUTO] No | TC_ID | SubModul | Feature | Priority | Endpoint (Method + URL) | [AUTO] Test Level | [Tanggal 1] | [Tanggal 2] | ... | [AUTO] Latest Status |
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Status (TODO/PASSED/FAILED/BLOCKED) TIDAK digenerate - hanya dari input user setelah eksekusi

---

## Tab 11: API_Master

**Purpose:** Master test case API (17 kolom: A-Q)

**Input:**
- API Endpoint: POST /api/v1/auth/login
- Auth: Bearer Token
- Request body: { "email": string, "password": string }
- Success: 200 OK
- Errors: 400 Bad Request, 401 Unauthorized

**Output:**
```markdown
| No | SubModul | TC_ID | Feature | Method | Endpoint URL | Priority | Auth | Test Type | Automated | Version | Role (RBAC) | Scenario | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
|----|----------|-------|---------|--------|-------------|----------|------|-----------|-----------|---------|-------------|----------|-----------------|-------------------|----------------|------------------|
| | 1.1 | API.AUTH.LOG.001 | Login | POST | /api/v1/auth/login | Critical | Bearer Token | Positive | To Do | v1.0.0 | User | User Successfully Authenticates with Valid Credentials -- 200 | Then 200 OK<br>And body: { token, user: { id, email, name } } | | REQ-AUTH-001 | User can login with email & password |
| | 1.1 | API.AUTH.LOG.002 | Login | POST | /api/v1/auth/login | High | Bearer Token | Negative | To Do | v1.0.0 | User | User Failed to Authenticate with Invalid Password -- 401 | Then 401 Unauthorized<br>And body: { error: "Invalid credentials" } | | REQ-AUTH-002 | System rejects login with invalid credentials |
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Kolom [AUTO] (No, Test Level) TIDAK diisi manual

---

## Tab 12: PerfTest

**Purpose:** Performance test results

**Input:** Tidak ada (metrics hanya dari hasil performance testing nyata)

**Output:**
```markdown
Format referensi tersedia (11 kolom), tetapi skill TIDAK generate metrics dari ketiadaan.
Metrics hanya diformat bila user memberikan hasil performance testing aktual.

Kolom: Scenario | Threshold | RPS | Error Rate | P90 | P95 | P99 | VU | CPU | Memory | Status
```

**Verdict:** ✅ OK  
**Anti-fabrikasi:** Skill menolak generate tanpa hasil performance testing nyata

---

## Summary Verdict

| # | Tab | Verdict | Notes |
|---|-----|---------|-------|
| 1 | Summary | ✅ OK | Field reference lengkap, anti-fabrikasi metrics |
| 2 | External Test Report | ✅ OK | Structure note, anti-fabrikasi |
| 3 | Appendix | ✅ OK | Dokumentasi dari context |
| 4 | TC_Master | ✅ OK | 16 kolom lengkap, anti-fabrikasi [AUTO] |
| 5 | TC_Execution | ✅ OK | Sync columns benar, anti-fabrikasi status |
| 6 | BugReport | ✅ OK | Format reference, anti-fabrikasi |
| 7 | VAPT - Helper | ✅ OK | Structure note, anti-fabrikasi |
| 8 | VAPT - Detail Finding | ✅ OK | 26 kolom lengkap, anti-fabrikasi |
| 9 | VAPT - Evidence | ✅ OK | 26 kolom lengkap (A-Z), anti-fabrikasi |
| 10 | API_Execution | ✅ OK | Sync columns benar (Endpoint), anti-fabrikasi status |
| 11 | API_Master | ✅ OK | 17 kolom lengkap, anti-fabrikasi [AUTO] |
| 12 | PerfTest | ✅ OK | Format reference, anti-fabrikasi |

**Overall:** ✅ 12/12 OK

---

## Anti-Fabrikasi Rules - Verified

✅ **Summary metrics** - Tidak digenerate (auto-calculated dari data execution)  
✅ **TC_Execution status** - Tidak digenerate (hanya dari input user setelah eksekusi)  
✅ **API_Execution status** - Tidak digenerate (hanya dari input user setelah eksekusi)  
✅ **BugReport** - Tidak digenerate tanpa data defect nyata  
✅ **VAPT findings** - Tidak digenerate tanpa laporan VAPT nyata  
✅ **VAPT evidence** - Tidak digenerate tanpa evidence nyata  
✅ **PerfTest metrics** - Tidak digenerate tanpa hasil performance testing nyata  
✅ **External Test Report** - Tidak digenerate tanpa evidence dari vendor  
✅ **[AUTO] columns** - Tidak diisi manual (No, Test Level, Latest Status)  

---

## Agent Capabilities - Verified

Agents can now:
- ✅ Understand purpose for each tab
- ✅ Know required input vs skill-provided format
- ✅ Generate content with correct format/rules
- ✅ Stop and request evidence when data missing
- ✅ Handle all 12 tabs consistently
- ✅ Prevent fabrication across all evidence-based tabs

---

## References

- **PR:** https://github.com/Samuelpangestu/qa-agent-skills/pull/18
- **Branch:** fix/qatm-skill-audit-clean
- **Commits:**
  - 0824129: fix(qatm-skill): update VAPT-Evidence to 26 columns A-Z
  - c9d1d83: docs: sync test evidence and audit handoff to 26 columns A-Z
  - d73f4cc: docs: fix remaining references to PR #17 and 6 kolom
- **Authoritative Sources:**
  - QATM_SHEET_NOTES.md (VAPT-Evidence: 26 kolom A-Z)
  - QATM-COLUMNS.md
  - Confluence page 1317404675
