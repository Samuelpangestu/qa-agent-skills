# QATM v1.3.7 — Pingu Sheet Evidence & Edge/Negative Test Instructions

**Date:** 2026-12-10  
**Status:** ✅ Template fixes verified by Pingu  
**Dummy ID:** `1ObLo2CkIMCcAZkIrElLf2izaigm9mTEsv829nLvyz-g`  
**Template ID:** `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`

---

## Part 1: Pingu's Sheet Evidence (Read-Back Results)

**Source:** Pingu (with editor access)  
**Dummy:** `1ObLo2CkIMCcAZkIrElLf2izaigm9mTEsv829nLvyz-g`  
**Date:** 10 Des 2026

### Summary Tab Read-Back

#### Web Smoke (H19)
- **Formula:** `=COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "Critical") + COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "High") + COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "Medium")`
- **Result:** ✅ PASS
- **Metrics:**
  - Total: 6
  - Passed: 5
  - Blocked: 1
  - Pass Rate: 83%

#### API Smoke (M19:T19)
- **Formula:** `=COUNTIF(API_Execution!D:D, "Critical") + COUNTIF(API_Execution!D:D, "High") + COUNTIF(API_Execution!D:D, "Medium")`
- **Result:** ✅ PASS
- **Metrics:**
  - Total: 5
  - Passed: 4
  - Failed: 1
  - Pass Rate: 80%

#### Coverage SubModul (A51:A62, L51:L62)
- **Format:** TO_TEXT + TEXT format
- **Result:** ✅ PASS
- **Display:** SubModul 1.1 tampil sebagai text "1.1" (bukan 1899-12-31)
- **Metrics:**
  - Web: 6/83%
  - API: 5/80%

### Auto Rate Read-Back

#### Auto Rate Web (H19)
- **Formula:** `=COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "Critical") + COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "High") + COUNTIFS(TC_Master!H:H, "Automated", TC_Master!E:E, "Medium")`
- **Result:** ✅ PASS

#### Auto Rate API (S19)
- **Formula:** `=COUNTIFS(API_Master!J:J, "Automated", API_Master!G:G, "Critical") + COUNTIFS(API_Master!J:J, "Automated", API_Master!G:G, "High") + COUNTIFS(API_Master!J:J, "Automated", API_Master!G:G, "Medium")`
- **Result:** ✅ PASS

### Verdict from Pingu

**Status:** ✅ ALL PASS  
**Invalid Count:** 0  
**Defects Found:** 0

---

## Part 2: Edge/Negative Test Instructions for Pingu

**Objective:** Test edge cases and data variations on dummy `1ObLo2CkIMCcAZkIrElLf2izaigm9mTEsv829nLvyz-g`

### Test Case 1: Duplicate TC_ID Detection

**Action:**
1. Buka TC_Master tab
2. Copy row dengan TC_ID `1.1.001`
3. Paste di row baru (duplicate TC_ID)
4. Check apakah ada error/warning

**Expected:**
- Google Sheets tidak auto-detect duplicate
- Agent harus flag ini saat generate

**Read-back:**
- Berapa banyak TC_ID yang duplicate?
- Apakah ada error message?

---

### Test Case 2: Cross-Tab Reference Validation

**Action:**
1. Buka TC_Execution tab
2. Tambah row baru dengan TC_ID `9.9.999` (tidak ada di TC_Master)
3. Check apakah Summary terpengaruh

**Expected:**
- Summary tidak crash
- Agent harus flag broken reference

**Read-back:**
- Apakah Summary masih calculate dengan benar?
- Apakah ada error di formula?

---

### Test Case 3: Invalid Dropdown Values

**Action:**
1. Buka TC_Master tab
2. Di kolom E (Priority), ketik manual: `Urgent` (bukan Critical/High/Medium/Low/Lowest)
3. Di kolom F (Platform), ketik manual: `Desktop` (bukan Web/Mobile/Web & Mobile)
4. Di kolom G (Test Type), ketik manual: `Regression` (bukan Positive/Negative/Edge Case)

**Expected:**
- Google Sheets tidak validasi dropdown
- Agent harus flag invalid values

**Read-back:**
- Apakah formula masih calculate?
- Apakah ada error?

---

### Test Case 4: Priority → Test Level Mapping

**Action:**
1. Buka TC_Master tab
2. Ubah Priority (kolom E) dari `Critical` ke `Low`
3. Check kolom N ([AUTO] Test Level)

**Expected:**
- Test Level auto-change dari `Smoke` ke `Regression`

**Read-back:**
- Apakah Test Level berubah otomatis?
- Apakah formula correct?

---

### Test Case 5: Multiple Run Latest Status

**Action:**
1. Buka TC_Execution tab
2. Di row dengan TC_ID `1.1.001`, isi:
   - Kolom tanggal 1: `PASSED`
   - Kolom tanggal 2: `FAILED`
   - Kolom tanggal 3: `PASSED`
3. Check kolom [AUTO] Latest Status

**Expected:**
- Latest Status = `PASSED` (last non-empty status)

**Read-back:**
- Apakah Latest Status = `PASSED`?
- Apakah formula correct?

---

### Test Case 6: VAPT Lifecycle Validation

**Action:**
1. Buka VAPT - Detail Finding tab
2. Tambah row baru dengan:
   - Status Fix: `Fixed`
   - Status Re-VAPT: `Closed`
   - Risk: `High`
3. Check VAPT - Helper tab

**Expected:**
- VAPT Helper count updated
- Open/Closed counts correct

**Read-back:**
- Apakah VAPT Helper counts correct?
- Apakah ada error?

---

### Test Case 7: PerfTest Boundary Validation

**Action:**
1. Buka PerfTest tab
2. Tambah row baru dengan:
   - P90: `300`
   - P95: `250` (P90 > P95 = boundary violation)
   - P99: `400`
   - Status: `PASS`
3. Check apakah ada warning

**Expected:**
- Google Sheets tidak validasi boundary
- Agent harus flag P90 > P95

**Read-back:**
- Apakah ada error?
- Apakah formula masih calculate?

---

### Test Case 8: Data Variation — Empty Fields

**Action:**
1. Buka TC_Master tab
2. Kosongkan kolom D (Feature) di salah satu row
3. Kosongkan kolom K (Scenario) di row lain
4. Check Summary

**Expected:**
- Summary masih calculate
- Agent harus flag empty required fields

**Read-back:**
- Apakah Summary masih calculate?
- Apakah ada error?

---

### Test Case 9: Data Variation — Special Characters

**Action:**
1. Buka TC_Master tab
2. Di kolom K (Scenario), ketik: `User Successfully Logs In with <script>alert('xss')</script>`
3. Di kolom D (Feature), ketik: `Login & Authentication (Special: @#$%)`

**Expected:**
- Google Sheets terima special characters
- Agent harus sanitize output

**Read-back:**
- Apakah data tersimpan dengan benar?
- Apakah ada error?

---

### Test Case 10: Data Variation — Unicode Characters

**Action:**
1. Buka TC_Master tab
2. Di kolom K (Scenario), ketik: `User Successfully Logs In with `
3. Di kolom D (Feature), ketik: `Login dengan emoji 🎉🚀`

**Expected:**
- Google Sheets terima unicode
- Agent harus handle unicode dengan benar

**Read-back:**
- Apakah data tersimpan dengan benar?
- Apakah ada error?

---

## Part 3: Validation Framework (For Pingu to Run)

### Validation Script

**File:** `/tmp/qatm-v1.3.7-pingu-validation.py`

**Instructions:**
1. Copy script ke local machine
2. Install dependencies: `pip3 install gspread google-auth`
3. Setup credentials di `~/.config/gspread/service_account.json`
4. Run: `python3 /tmp/qatm-v1.3.7-pingu-validation.py`
5. Share output ke opencode via handoff

### Expected Output

```
QATM v1.3.7 Validation Report
================================

Dummy ID: 1ObLo2CkIMCcAZkIrElLf2izaigm9mTEsv829nLvyz-g
Template ID: 1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0

Summary Tab:
  Web Smoke: PASS (6 total, 5 passed, 1 blocked, 83%)
  API Smoke: PASS (5 total, 4 passed, 1 failed, 80%)
  Coverage: PASS (1.1, Web 6/83%, API 5/80%)

Auto Rate:
  Web: PASS
  API: PASS

Edge/Negative Tests:
  Duplicate TC_ID: [PASS/FAIL]
  Cross-Tab Refs: [PASS/FAIL]
  Invalid Dropdowns: [PASS/FAIL]
  Priority Mapping: [PASS/FAIL]
  Latest Status: [PASS/FAIL]
  VAPT Lifecycle: [PASS/FAIL]
  PerfTest Boundary: [PASS/FAIL]
  Empty Fields: [PASS/FAIL]
  Special Characters: [PASS/FAIL]
  Unicode: [PASS/FAIL]

Total Invalid: [count]
Total Errors: [count]
Total Warnings: [count]

Verdict: [CLEAN/DEFECTS FOUND]
```

---

## Part 4: Handoff Instructions

### Untuk Pingu

**Action Required:**
1. Jalankan 10 edge/negative test cases di atas
2. Read-back hasil tiap test case
3. Jalankan validation script (bila bisa)
4. Share output ke opencode via handoff

**Format Laporan:**
```markdown
## Pingu Validation Report - [Date]

### Test Case 1: Duplicate TC_ID
- Action: [what you did]
- Result: [what happened]
- Read-back: [formula/value]
- Verdict: [PASS/FAIL]

### Test Case 2: Cross-Tab Refs
- Action: [what you did]
- Result: [what happened]
- Read-back: [formula/value]
- Verdict: [PASS/FAIL]

... (repeat for all 10 test cases)

### Summary
- Total Tests: 10
- Passed: [count]
- Failed: [count]
- Total Invalid: [count]
- Verdict: [CLEAN/DEFECTS FOUND]
```

### Untuk opencode

**Action Required:**
1. Terima laporan dari Pingu
2. Analisis hasil edge/negative tests
3. Bila ada defect: buat PR fix skill/docs/Confluence
4. Bila bersih: update handoff dengan verdict final
5. Laporkan ke Samuel

---

## Part 5: Verdict Criteria

### CLEAN (No Defects)
- ✅ All 10 edge/negative tests PASS
- ✅ Total Invalid = 0
- ✅ Total Errors = 0
- ✅ Summary calculations correct
- ✅ Auto Rates correct
- ✅ Coverage dates correct

### DEFECTS FOUND
- ❌ Any test FAIL
- ❌ Total Invalid > 0
- ❌ Total Errors > 0
- ❌ Summary calculations wrong
- ❌ Auto Rates wrong
- ❌ Coverage dates wrong

**Action bila DEFECTS FOUND:**
1. Document defect di handoff
2. Buat PR fix skill/docs/Confluence
3. Merge langsung bila bersih
4. Laporkan ke Samuel

---

## Status

**✅ Pingu Evidence:** Template fixes verified (Summary PASS)  
**⏳ Edge/Negative Tests:** Waiting for Pingu to run 10 test cases  
**⏳ Final Verdict:** Pending Pingu's report

**Next:** Pingu jalankan 10 edge/negative test cases dan share hasil ke opencode.
