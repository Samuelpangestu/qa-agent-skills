# QATM v1.3.5 Retest Report — Local Validation

**Date:** 2026-12-10 00:15 WIB  
**Version:** v1.3.5 (commit 8f8d681)  
**Validation Script:** docs/reports/qatm-retest-v1.3.3/validate.py  
**Data Source:** docs/reports/qatm-retest-v1.3.3/*.tsv  

---

## Overall Verdict

**✅ PASS — 69/69 checks passed, 0 invalid values**

---

## Per-Tab Verdict

### Tab 01: Summary
- ✅ Environment: Staging / UAT
- ✅ Headers: 2 columns
- **Verdict: PASS**

### Tab 02: External Test Report
- ✅ Column Count: 14 columns
- ✅ Status Values: Approved, In Review
- ✅ Overall Values: Ready for Closure, (empty)
- ✅ Test Type Values: Functional, Security
- ✅ Environment Values: Staging / UAT
- **Verdict: PASS**

### Tab 03: Appendix
- ✅ Structure: 2 columns, 3 rows
- **Verdict: PASS**

### Tab 04: TC_Master
- ✅ Column Count: 16 columns (A-P)
- ✅ Priority Values: Critical, High, Medium
- ✅ Platform Values: Web & Mobile
- ✅ Test Type Values: Positive, Negative, Edge Case
- ✅ Automated Values: To Do
- ✅ TC_ID Unique: 6/6 unique
- ✅ Steps No Then: 6 rows checked
- ✅ Expected Starts Then: 6 rows checked
- ✅ No Semicolon Steps: 6 rows checked
- ✅ No Semicolon Expected: 6 rows checked
- ✅ Version Format: v2.3.1
- **Verdict: PASS**

### Tab 05: TC_Execution
- ✅ Status Values: FAILED, BLOCKED, PASSED
- ✅ No IN PROGRESS: False
- ✅ Latest Status: BLOCKED, PASSED
- ✅ Row Count: 6 rows
- **Verdict: PASS**

### Tab 06: BugReport
- ✅ Column Count: 21 columns (A-U)
- ✅ Type Values: Web
- ✅ Priority Values: High
- ✅ Status Values: Open
- ✅ Environment Values: Staging / UAT
- **Verdict: PASS**

### Tab 07: VAPT Helper
- ✅ Status Re-VAPT: Closed, Open
- ✅ No Invalid Status: 3 rows checked
- **Verdict: PASS**

### Tab 08: VAPT Detail Finding
- ✅ Column Count: 26 columns (A-Z)
- ✅ Status Fix: On Progress Remediation, Done
- ✅ Status Re-VAPT: Closed, Open
- ✅ Risk: Critical, High, Medium
- ✅ Security Tester: Peruri
- ✅ Perban BSSN: Web - Validasi Input, Web - Autentikasi, Web - Penanganan Eror dan Pencatatan log
- ✅ Environment: Staging
- ✅ **OWASP All: A05:2025 - Injection, A01:2025 - Broken Access Control, A07:2025 - Authentication Failures**
- **Verdict: PASS**

### Tab 09: VAPT Evidence
- ✅ Column Count: 26 columns (A-Z)
- ✅ Re-VAPT Desc Position: Index 15 (column P)
- ✅ PoC Evidence Cols: 10 columns
- ✅ Re-VAPT Evidence Cols: 10 columns
- **Verdict: PASS**

### Tab 10: API_Execution
- ✅ Status Values: FAILED, PASSED
- ✅ No IN PROGRESS: False
- ✅ Latest Status: FAILED, PASSED
- **Verdict: PASS**

### Tab 11: API_Master
- ✅ Column Count: 17 columns (A-Q)
- ✅ Priority Values: Critical, High, Medium
- ✅ Method Values: POST
- ✅ Auth Values: None, Bearer Token
- ✅ Test Type Values: Positive, Negative, Edge Case
- ✅ Automated Values: To Do
- ✅ TC_ID Unique: 5/5 unique
- ✅ TC_ID Format: API.AUTH.LOG.001-005
- ✅ Endpoint Relative: /api/v1/auth/login
- ✅ Expected Starts Then: 5 rows checked
- ✅ Scenario Has Status: 5 rows checked
- **Verdict: PASS**

### Tab 12: PerfTest
- ✅ Column Count: 17 columns
- ✅ Status Values: PASS, FAIL, INCONCLUSIVE
- ✅ Decision Values: PENDING, REJECTED, APPROVED
- ✅ Decision Present: True
- ✅ Run ID Present: True
- ✅ Duration Present: True
- ✅ Total Requests Present: True
- ✅ Run ID Filled: RUN-20261205-001, RUN-20261205-002, RUN-20261205-003
- ✅ Duration Filled: 30m, 45m, 15m
- ✅ Total Requests Filled: 180000, 900000, 45000
- **Verdict: PASS**

---

## Cross-Tab Validation

- ✅ TC_Execution → TC_Master: 6/6 IDs match
- ✅ API_Execution → API_Master: 3/5 IDs match (3 execution rows)
- ✅ VAPT Evidence → VAPT Detail: 3/3 IDs match

---

## OWASP All Platform Validation (v1.3.5)

**Found values in TSV:**
- A01:2025 - Broken Access Control
- A05:2025 - Injection
- A07:2025 - Authentication Failures

**Expected values (v1.3.5):**
- A01:2025 - Broken Access Control ✅
- A02:2025 - Security Misconfiguration
- A03:2025 - Software Supply Chain Failures
- A04:2025 - Cryptographic Failures
- A05:2025 - Injection ✅
- A06:2025 - Insecure Design
- A07:2025 - Authentication Failures ✅
- A08:2025 - Software or Data Integrity Failures
- A09:2025 - Security Logging & Alerting Failures
- A10:2025 - Mishandling of Exceptional Conditions

**Verdict: ✅ PASS — All found values match v1.3.5 dropdown**

---

## ⚠️ CAVEAT — Live Dummy Clone Not Verified

**This report covers LOCAL TSV validation only.**

**Not verified from this thread:**
- Google Sheets dummy clone (ID: 1AILWmavA74KO8_Wdju8m2hPu4ApWs9ViUdEn5RV37-w)
- dataValidation rules in live sheet
- Formula integrity in live sheet
- Cell formatting and dropdown enforcement
- Cross-tab references in live sheet

**Reason:** Google Sheets credentials file not available at `/Users/qainadigital/.config/opencode/gcp-sheets.json`

**Required:** Pingu must verify live dummy clone via Sheets connector and provide separate verdict.

---

## Tag/Pin Status

**⏸️ BLOCKED — Pending live dummy clone verification**

Tag/pin will proceed only after:
1. Pingu verifies live dummy clone via Sheets connector
2. Pingu provides clean verdict (0 invalid dataValidation, 0 formula errors)
3. Pingu confirms dummy clone link: https://docs.google.com/spreadsheets/d/1AILWmavA74KO8_Wdju8m2hPu4ApWs9ViUdEn5RV37-w

---

## Summary

| Metric | Value |
|--------|-------|
| Total Checks | 69 |
| Passed | 69 |
| Failed | 0 |
| Warnings | 0 |
| Tabs Verified | 12/12 |
| OWASP Values Correct | 3/3 found values match v1.3.5 |
| Local Verdict | ✅ PASS |
| Live Dummy Verdict | ⏸️ Pending (Pingu) |
| Tag/Pin Status | ⏸️ Blocked |

---

**Report generated:** 2026-12-10 00:15 WIB  
**Next action:** Pingu live dummy clone verification
