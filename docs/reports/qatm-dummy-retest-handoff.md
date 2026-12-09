# QATM Dummy Input Handoff

**Date:** 2026-12-09 22:50 WIB
**Skill Version:** qatm-content-generator v1.3.2
**Status:** Ready for Input

---

## Objective

Create a dummy clone of QATM sheet and input all 12 tabs with the generated scenario data. Validate that all dropdown values, formulas, and cross-tab references work correctly.

---

## Files Generated

### Main Documentation
- **`QATM-DUMMY-SCENARIO.md`** - Complete scenario with all 12 tabs (markdown + TSV format)

### Individual TSV Files (Ready for Copy-Paste)
1. **`qatm-dummy-output/03_TC_Master.tsv`** - 10 test cases
2. **`qatm-dummy-output/04_API_Master.tsv`** - 8 API test cases
3. **`qatm-dummy-output/05_BugReport.tsv`** - 3 bugs
4. **`qatm-dummy-output/06_VAPT_Detail_Finding.tsv`** - 3 findings
5. **`qatm-dummy-output/07_VAPT_Evidence.tsv`** - 3 evidences
6. **`qatm-dummy-output/08_PerfTest.tsv`** - 2 scenarios
7. **`qatm-dummy-output/09_External_Test_Report.tsv`** - 1 report
8. **`qatm-dummy-output/10_TC_Execution.tsv`** - 10 rows (waiting for execution)

### Reference Files
- **`skills/qatm-content-generator/SKILL.md`** - Skill definition v1.3.2
- **`docs/templates/QATM-COLUMNS.md`** - Column definitions
- **`docs/templates/09_QATM.md`** - QATM template reference

---

## Step 1: Create Dummy Clone Sheet

### Instructions for Pingu

1. **Open Google Sheets**
   - Go to https://sheets.google.com
   - Create new spreadsheet: `QATM-DUMMY-CLONE-v1.3.2`

2. **Copy Original QATM Structure**
   - Open original QATM: `https://docs.google.com/spreadsheets/d/1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`
   - Copy all 12 tabs to new spreadsheet:
     - Summary
     - External Test Report
     - Appendix
     - TC_Master
     - TC_Execution
     - BugReport
     - VAPT - Helper
     - VAPT - Detail Finding
     - VAPT - Evidence
     - API_Execution
     - API_Master
     - PerfTest

3. **Verify Structure**
   - Ensure all columns match original
   - Ensure all data validation dropdowns are preserved
   - Ensure all formulas are preserved

---

## Step 2: Input Data by Tab

### Tab Order (Recommended)

Input in this order to ensure cross-tab references work:

1. **TC_Master** (03_TC_Master.tsv)
   - 10 rows of test cases
   - Columns A-P (skip No and [AUTO] Test Level)
   - Verify: All dropdown values accepted

2. **API_Master** (04_API_Master.tsv)
   - 8 rows of API test cases
   - Columns A-Q (skip No and [AUTO] Test Level)
   - Verify: All dropdown values accepted

3. **BugReport** (05_BugReport.tsv)
   - 3 rows of bugs
   - Columns A-V
   - Verify: Type, Priority, Status, Environment dropdowns
   - Verify: Related TC_ID references work (1.1.003, 1.1.008, API.AUTH.LOG.002)

4. **VAPT - Detail Finding** (06_VAPT_Detail_Finding.tsv)
   - 3 rows of findings
   - Columns A-Z
   - Verify: Status Fix, Status Re-VAPT, Risk, Security Tester, Perban BSSN, Environment, OWASP dropdowns

5. **VAPT - Evidence** (07_VAPT_Evidence.tsv)
   - 3 rows of evidences
   - Columns A-Z (26 columns)
   - Verify: Finding Name references match Detail Finding

6. **PerfTest** (08_PerfTest.tsv)
   - 2 rows of scenarios
   - Verify: P50, P90, P95, P99, VU, CPU, Memory values
   - Verify: Status calculation (PASS, PARTIAL)

7. **External Test Report** (09_External_Test_Report.tsv)
   - 1 row of report
   - Verify: Status, Test Type, Environment dropdowns

8. **TC_Execution** (10_TC_Execution.tsv)
   - 10 rows (matching TC_Master)
   - Leave status columns as "[Menunggu eksekusi]"
   - Verify: TC_ID references match TC_Master

9. **API_Execution** (Format Referensi)
   - 8 rows (matching API_Master)
   - Leave status columns as "[Menunggu eksekusi]"
   - Verify: TC_ID references match API_Master

10. **VAPT Helper** (Format Referensi)
    - Counts calculated automatically from VAPT Detail Finding
    - Verify: Total Findings = 3, Open = 2, Closed = 1

11. **Summary** (Calculated)
    - Fill in project info manually
    - Verify: Test case counts, bug counts, VAPT counts, PerfTest counts
    - Leave execution status as "[Menunggu data eksekusi]"

12. **Appendix** (Reference Only)
    - No data input needed
    - Reference documentation only

---

## Step 3: Validation Checklist

### Dropdown Validation

For each tab, verify dropdown values are accepted:

#### TC_Master & API_Master
- [ ] Priority: Critical, High, Medium, Low, Lowest
- [ ] Platform: Web, Mobile, Web & Mobile
- [ ] Test Type: Positive, Negative, Edge Case
- [ ] Automated: Automated, To Do, Manual, Cannot be Automated

#### BugReport
- [ ] Type: Web, Mobile, API (NOT Bug/Improvement/Functional)
- [ ] Priority: Critical, High, Medium, Low (4 values)
- [ ] Status: Open, In Progress, Fixed, Verified, In Progress VAPT, Done VAPT, Closed, Won't Fix, Reopen
- [ ] Environment: Dev, Staging / UAT, Production, All (4 values, "Staging / UAT" combined)

#### VAPT - Detail Finding
- [ ] Status Fix: Todo, On Progress Remediation, Ready to Retest, On Progress Retest, Done, Accepted, False Positive, Duplicated, Out of Scope
- [ ] Status Re-VAPT: Open, Closed (only 2 values)
- [ ] Security Tester: Peruri, BSSN, MII, Telkomsigma
- [ ] Risk: Critical, High, Medium, Low, Info
- [ ] Perban BSSN: Web, Mobile, N/A
- [ ] Environment: Dev, Staging / UAT, Production, All (4 values)
- [ ] OWASP All: A01:2025 to A10:2025
- [ ] OWASP API: API1:2023 to API10:2023
- [ ] OWASP Mobile: M1:2024 to M10:2024
- [ ] OWASP LLM: LLM01:2025 to LLM10:2025
- [ ] OWASP ISR: ISR1 to ISR10

#### PerfTest
- [ ] Status: PASS, FAIL, PARTIAL

#### External Test Report
- [ ] Status: In Review, Approved, Rejected, Completed
- [ ] Test Type: Functional, Performance, Security, Compatibility, Usability
- [ ] Environment: Dev, Staging / UAT, Production, All (4 values)

#### TC_Execution & API_Execution
- [ ] Status: TODO, PASSED, FAILED, BLOCKED, IN PROGRESS

#### Summary
- [ ] Environment: Dev, Staging / UAT, Production, All (4 values)

---

### Cross-Tab Reference Validation

#### Bug ID References
- [ ] BugReport has: BUG-001, BUG-002, BUG-003
- [ ] Related TC_ID in BugReport: 1.1.003, 1.1.008, API.AUTH.LOG.002
- [ ] All referenced TC_IDs exist in TC_Master/API_Master

#### TC_ID References
- [ ] TC_Master: 1.1.001 to 1.1.010
- [ ] TC_Execution: 1.1.001 to 1.1.010 (matches TC_Master)
- [ ] API_Master: API.AUTH.LOG.001 to API.AUTH.RST.002
- [ ] API_Execution: API.AUTH.LOG.001 to API.AUTH.RST.002 (matches API_Master)

#### VAPT Finding References
- [ ] VAPT Detail Finding: vapt-demo-001, vapt-demo-002, vapt-demo-003
- [ ] VAPT Evidence: vapt-demo-001, vapt-demo-002, vapt-demo-003 (matches)
- [ ] VAPT Helper counts: Total 3, Open 2, Closed 1

#### Status Consistency
- [ ] VAPT Detail Finding Status Re-VAPT matches VAPT Evidence
- [ ] BugReport Status values are valid
- [ ] Execution status values are valid

---

### Formula Validation

#### Summary Tab
- [ ] Total Test Cases = TC_Master count + API_Master count (18)
- [ ] Total Bugs = BugReport count (3)
- [ ] Open Blocker = Critical + High bugs with Status = Open (2)
- [ ] Total VAPT Findings = VAPT Detail Finding count (3)
- [ ] Open VAPT Findings = Status Re-VAPT = Open (2)
- [ ] Closed VAPT Findings = Status Re-VAPT = Closed (1)
- [ ] PerfTest PASS count (1)
- [ ] PerfTest PARTIAL count (1)

#### VAPT Helper Tab
- [ ] Total Findings = 3
- [ ] Open = 2
- [ ] Closed = 1
- [ ] Risk distribution accurate
- [ ] Status Fix distribution accurate

#### TC_Execution & API_Execution
- [ ] [AUTO] Test Level calculated from Priority
- [ ] [AUTO] Latest Status calculated from date columns

---

### Format Validation

#### Steps / Gherkin
- [ ] All steps use Given/When/And format
- [ ] No "Then" in Steps column
- [ ] No semicolons in Steps
- [ ] Line breaks with `<br>` preserved

#### Expected Result
- [ ] All Expected Results start with "Then"
- [ ] No semicolons in Expected Result
- [ ] Line breaks with `<br>` preserved
- [ ] Specific and measurable assertions

#### Scenario Naming
- [ ] Positive: "[Role] Successfully [Verb] [Object]"
- [ ] Negative: "[Role] Failed to [Verb] [Object] with [Condition]"
- [ ] API scenarios include status code suffix: "-- [status]"

---

## Step 4: Read-Back Grid

After input, create a read-back document showing:

1. **Grid Layout**
   - Row count per tab
   - Column count per tab
   - Cell range (e.g., A1:P11 for TC_Master with header + 10 rows)

2. **Data Validation**
   - List all dropdown values per field
   - Verify all values match skill v1.3.2 specification

3. **Formulas**
   - List all formula cells
   - Verify calculations are correct

4. **Cross-Tab References**
   - List all cross-tab references
   - Verify all references are valid

---

## Step 5: Report Results

### Expected Results

- **0 invalid cells** in dummy sheet
- **All dropdown values accepted**
- **All cross-tab references valid**
- **All formulas calculating correctly**
- **All format rules followed**

### If Defects Found

1. **Document the defect:**
   - Tab name
   - Cell reference
   - Expected value
   - Actual value
   - Error message (if any)

2. **Categorize the defect:**
   - Dropdown value mismatch
   - Formula error
   - Cross-tab reference error
   - Format violation
   - Other

3. **Report to T3:**
   - Create issue in qa-agent-skills repo
   - Tag with `skill/qatm-content-generator`
   - Provide reproduction steps

---

## Step 6: Cleanup

After successful validation:

1. **Archive dummy sheet** (do not delete)
2. **Update handoff report** with results
3. **No need to update skill** if all validations pass
4. **If defects found:**
   - Fix skill via PR
   - Sync Confluence
   - Re-test with new dummy sheet

---

## Contact

**Questions?** Contact T3 via:
- GitHub issue: https://github.com/Samuelpangestu/qa-agent-skills/issues
- Confluence: https://digitalperuri.atlassian.net/wiki/spaces/TEST/pages/1317404675

---

**Generated by:** qatm-content-generator v1.3.2
**Date:** 2026-12-09 22:50 WIB
**Status:** Ready for Pingu to create dummy clone and input data
