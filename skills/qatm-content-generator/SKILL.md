---
name: qatm-content-generator
description: Generate content for all 12 QATM tabs (QA Test Management) — Summary, External Test Report, Appendix, TC_Master, TC_Execution, BugReport, VAPT Helper, VAPT Detail Finding, VAPT Evidence, API_Execution, API_Master, PerfTest. Output covers test case scenarios (TC_Master + API_Master) with Positive/Negative/Edge coverage, priority mapping, scenario naming standard, Steps/Gherkin, measurable Expected Results, requirement traceability, bug reports, VAPT findings, performance test results, and final validation.
version: 1.3.7
last_updated: 2026-12-24
status: PASS
priority: P0
validated_by: Samuel
---

# QATM Content Generator

Generates ready-to-use content for **all 12 QATM tabs** (Google Sheets `[Submodul] QA Test Management [Template]`). This skill's output covers:

- **TC_Master** (columns A-P) — Web/Mobile master test cases
- **API_Master** (columns A-Q) — API master test cases
- **BugReport** (columns A-V) — defect tracking
- **VAPT - Detail Finding** (columns A-AF, 32 columns) — security findings
- **VAPT - Evidence** (columns A-Z) — VAPT evidence & PoC
- **PerfTest** — performance test results
- **External Test Report** — external test reports
- **Summary, TC_Execution, API_Execution, VAPT - Helper, Appendix** — format references and rules

This skill does **NOT** replace `test-manager` (planning/monitoring/control) or `test-reporting` (reading QATM for reports). This skill is a **content generator** for QATM — producing rows and data that QA will later populate into the sheet.

> **Migration note:** This skill was previously named `qatm-scenario-generator` (TC_Master + API_Master only). Scope expanded on Dec 8, 2026 to cover all 12 QATM tabs.

## When to Use

- When you need to generate test scenarios from PRD (Product Requirements Document), Acceptance Criteria (AC), User Stories, or Use Cases
- When you need to generate API test scenarios from API documentation, Swagger/OpenAPI spec, or Postman collection
- When you need to generate complete scenarios with Positive/Negative/Edge coverage for QATM input
- When you need to generate scenarios with priority mapping, scenario naming, Steps/Gherkin, and measurable Expected Results already covered
- When you need to generate bug reports from defect input
- When you need to generate VAPT findings/evidence from security testing reports
- When you need to generate PerfTest results from performance testing output
- When you need to generate External Test Reports from external evidence
- When you need to generate content for Summary, Appendix, VAPT - Helper tabs from given data
- When there are new or changed requirements that need new test cases

## When NOT to Use

- When you need to create a Test Plan — use `test-plan-doc`
- When you need to create test reports (SIT Report, Execution Summary) — use `test-reporting`
- When you need monitoring & control — use `test-manager`
- When you need to generate test code — use `qa-web-automation` or `qa-web-automation-peruri`
- When you need to review test code compliance — use `ai-review-compliance`

## Who Are the Users

- QA Engineer / QA PIC who will populate QATM
- QA Lead who reviews test scenarios before entering them into the sheet
- Anyone who needs to produce QATM rows from requirements

## Input

### Required
- **PRD / AC / User Story / Use Case** — requirement source. Can be:
  - Full PRD document (markdown file, Confluence page, PDF)
  - List of Acceptance Criteria (text, table, checklist)
  - User Stories in "As a [role], I want [goal], so that [benefit]" format
  - API documentation / Swagger / OpenAPI spec
- **Project** — project name (e.g., `SINET Mobile App`, `Customer Portal`)
- **Module** — main module name or code (e.g., `1 (Login & Authentication)`, `2 (Transaction)`)
- **SubModule** — SubModule code or name (e.g., `1.1`, `Talenta`)

### Optional (will be assumed or marked if missing)
- **Version** — application version (default: `v1.0`)
- **Platform** — target platform (default: determined from PRD context; Web, Mobile, Web & Mobile, or API)
- **Role list** — list of relevant roles (default: from PRD/AC, minimum `User`)
- **Base URL** — for API testing (default: `[Base URL not specified]`)
- **API Version** — API version (default: `v1`)
- **Auth method** — API authentication method (default: `Bearer Token`)
- **RTM requirement IDs** — if using Requirements Traceability Matrix

### If Input Is Insufficient

**DO NOT fabricate requirements.** If the PRD is incomplete:
1. Run PRD review per SCENARIO-GEN-002
2. Report gaps: what is missing, impact on coverage, recommendations
3. Mark fields that cannot be filled as `[Needs confirmation]`
4. Mark assumptions explicitly with prefix `⚠️ ASSUMPTION:`
5. Generate only scenarios with sufficient requirements; do not fill gaps with guesses

## Workflow Steps

### 1. PRD Readiness Review (SCENARIO-GEN-002)

Before generating scenarios, **mandatory** PRD readiness review:

- Is the PRD READY / NOT_READY / CONDITIONAL?
- Identify blockers: ambiguous AC, missing validation rules, missing error handling
- Identify rule gaps: unclear business rules, missing edge cases
- Identify missing: user roles, data format, API contract, UI flow
- Identify risks: high-risk areas that need extra coverage

**If NOT_READY:** report blockers, do not generate. **If CONDITIONAL:** generate with gap notes.

### 2. Identify Hierarchy

Determine Project > Module > SubModule > Feature from PRD:

| Level | Layered Example (SIPGN) | Flat Example (INAGOV) |
|-------|------------------------|----------------------|
| Project | SIPGN | INAGOV |
| Module | 1 (Nutrition Management) | — |
| SubModule | 1.1 (Nutritionist App) | Talenta |
| Feature | Meal Plan, Patient Record | Login, Dashboard |

**Platform** is determined from PRD context: `Web`, `Mobile`, `Web & Mobile`, or `API` (for API_Master).

**Role (RBAC)** is identified from PRD. Standard roles: `Admin`, `Super Admin`, `User`, `Viewer`, `Operator`, `Supervisor`, `Guest`.

### 3. Coverage Planning per AC/UC

For **every** Acceptance Criteria / Use Case / User Story, create:

1. **Minimum 1 Positive path** — happy path scenario (MANDATORY)
2. **Minimum 1 Negative path** — for every validation rule defined in PRD (MANDATORY)
3. **Minimum 1 Edge case** — if PRD/API context supports it (conditional)

**DO NOT** create negative/edge scenarios not grounded in the PRD. Every scenario must be traceable back to an AC/requirement.

### 4. Priority Mapping (SCENARIO-GEN-001)

Determine Priority based on impact:

| Priority | Release Impact | Auto Test Level | When to Use |
|----------|---------------|-----------------|---------------|
| Critical | FAIL = release BLOCKED | Smoke | Auth token, RBAC, data loss, payment failure, security bypass |
| High | FAIL = needs PM approval | Smoke | Major flow broken, validation failure, permission error |
| Medium | Potential blocker, fix before UAT | Smoke | Negative/edge cases, boundary, error handling |
| Low | Non-blocker, next sprint | Regression | Minor usability, cosmetic, rare condition |
| Lowest | Optional, nice to have | Regression | Improvement suggestion, cosmetic polish |

**Mapping Priority to testing severity matrix:**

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
- DO NOT use: success/succeed, do, perform, process

Examples:
- `Nutritionist Successfully Creates Meal Plan`
- `Admin Successfully Deletes User`
- `User Successfully Views Dashboard`

**Negative:**
```
[Role] Failed to [Verb] [Object] with [Condition]
```
Examples:
- `Admin Failed to Delete User with Invalid ID`
- `User Failed to Log In with Expired Session`
- `User Failed to Submit Form with Empty Required Field`

**Scenario Outline:** Use when steps are the same, outcome type is the same, but data differs.
All Examples must be Positive-only or Negative-only.

Negative Outline Example:
```
User Failed to Log In with <invalid_credential>
Examples:
- Invalid password
- Empty password
- Expired session
```

Positive Outline Example:
```
Admin Successfully Creates User with Role <role>
Examples:
- Viewer
- Operator
- Supervisor
```

### 6. Steps / Gherkin (SCENARIO-GEN-001)

Use BDD format **Given/When/And ONLY** in the Steps column. **Then MUST NOT appear in the Steps column.**

```gherkin
Given [initial context / precondition]
And [additional context]
When [action taken]
And [additional action]
```

Rules:
- MANDATORY Given/When/And in Steps column
- **DO NOT write Then in the Steps column** — Then goes in the Expected Result column
- **DO NOT combine steps with semicolons (;)** — each step on its own newline
- Write from user/business perspective, not technical implementation
- In markdown tables, use `<br>` for line breaks between steps

**CORRECT example in markdown table:**

```
| Steps / Gherkin |
|-----------------|
| Given user is on forgot password page<br>When user enters registered email address<br>And clicks "Send Reset Link" button |
```

**INCORRECT examples:**
- ❌ `Given user is on login page; When user enters credentials; Then user is redirected` (Then in Steps, uses semicolons)
- ❌ `Given user is on login page When user enters credentials` (no newline/<br>)

### 7. Expected Result (Measurable)

Expected Results must be **specific and measurable**. **MANDATORY** to start with `Then`:

```
Then [expected outcome]
And [additional outcome]
```

Rules:
- **MANDATORY to start with Then** — Expected Result is an assertion, not an action
- **Each line on its own newline** — do not combine with semicolons (;)
- In markdown tables, use `<br>` for line breaks between lines

✅ Correct:
- `Then system displays generic success message<br>And password reset email containing a token is sent to the registered email address`
- `Then response status code is 201<br>And body: { id, status: "active", created_at }`
- `Then user is redirected to dashboard<br>And welcome message displays "Welcome, Admin"`

❌ Incorrect:
- `User sees success message: "Account created successfully"` (does not start with Then)
- `It works`
- `Success`
- `System responds correctly; user logged in` (uses semicolons)

### 8. Requirement Traceability (RTM)

If the PRD provides Requirement IDs, fill column O (TC_Master) or P (API_Master):
- Format: `REQ-[MODULE]-[NUMBER]`, e.g., `REQ-AUTH-001`, `REQ-DASH-002`
- Requirement Desc column (P/Q) is optional — leave blank if Feature is sufficient

### 9. Automated / Test Type / Version

- **Test Type:** `Positive`, `Negative`, or `Edge Case`
- **Automated:** `Automated` (script exists), `To Do` (planned), `Manual` (stay manual), `Cannot be Automated`
  - Default: `To Do` — QA decides after review
- **Version:** application version when TC was created, e.g., `v1.0`, `v2.3.1`

### 10. Final Validation

Before output, check:
- [ ] Every AC has at least 1 Positive + 1 Negative scenario
- [ ] Scenario naming follows standard (Role Successfully/Failed to Verb Object)
- [ ] Steps in Given/When/And format — **Then MUST NOT appear in Steps**
- [ ] Steps **MUST NOT** use semicolons (;) — each step on its own newline
- [ ] Expected Result **MANDATORY** to start with Then — each line on its own newline
- [ ] Expected Result **MUST NOT** use semicolons (;)
- [ ] In markdown tables, use `<br>` for line breaks between steps
- [ ] Expected Result is specific and measurable
- [ ] Priority matches severity mapping
- [ ] All scenarios grounded in PRD/AC (none fabricated)
- [ ] TC_ID is unique and format is consistent
- [ ] [AUTO] columns are not filled manually
- [ ] Assumptions and gaps are documented

## Output

### Main Output: QATM-Ready Content

This skill produces content for **all 12 QATM tabs**. Each tab has output appropriate to its purpose and data source:

#### A. TC_Master (Web/Mobile) — Columns A-P

Presented in a **markdown table** with explicit headers:

```
| No | SubModul | TC_ID | Feature | Priority | Platform | Test Type | Automated | Version | Role (RBAC) | Scenario | Steps / Gherkin | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
```

Column `No` (A) and `[AUTO] Test Level` (N) **are not filled** — auto-generated by the sheet.

#### B. API_Master — Columns A-Q

Presented in a **markdown table** with explicit headers. **⚠️ API_Master header and note are NOT aligned 1:1** (see API_Master Misalignment section below). Output uses headers from `09_QATM.md` as reference:

```
| No | SubModul | TC_ID | Feature | Method | Endpoint URL | Priority | Auth | Test Type | Automated | Version | Role (RBAC) | Scenario | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
```

#### C. BugReport — Columns A-U (21 columns)

Presented in a **markdown table** for defect tracking:

```
| Bug ID | Type | Priority | Status | Feature | SubModul | Title / Summary | Description | Environment | Steps to Reproduce | Expected Result | Actual Result | Related TC_ID | Reported By | Assigned To | Date Found | Date Fixed | Sprint | Jira / Link | Notes | Screenshot / Evidence |
```

**IMPORTANT:** BugReport is only 21 columns (A-U), NOT 22-23 columns. The `(Screenshot URL)` column does NOT exist in the sheet.

**Source:** Only from actual defect input. **DO NOT fabricate bugs.**

#### D. VAPT - Detail Finding — Columns A-AF (32 columns)

Presented in a **markdown table** for security findings:

```
| No | App | Ver | Scp | Status Fix | Status Re-VAPT | Risk | Adjusted Risk | Finding Name | Report Document | Description | Impact | Recommendation | Affected Target | Report Date | Finding Closed Date | Target Remediation Date | Time to Remediate | Security Tester | Perban BSSN | OWASP (All) | OWASP (Specific) | Tested By | Reporter | Envi | System PIC |
```

**IMPORTANT:** VAPT Detail Finding is 32 columns (A-AF), NOT 26 columns.

**Source:** Only from VAPT input reports. **DO NOT fabricate findings.**

#### E. VAPT - Evidence — Columns A-Z (26 columns)

Presented in a **markdown table** for VAPT evidence & PoC. Complete 26-column structure:

```
| No | App | Scp | Finding Name | Proof of Concept (PoC) Description | PoC Evidence 1 | PoC Evidence 2 | PoC Evidence 3 | PoC Evidence 4 | PoC Evidence 5 | PoC Evidence 6 | PoC Evidence 7 | PoC Evidence 8 | PoC Evidence 9 | PoC Evidence 10 | Re-VAPT Description | Re-VAPT Evidence 1 | Re-VAPT Evidence 2 | Re-VAPT Evidence 3 | Re-VAPT Evidence 4 | Re-VAPT Evidence 5 | Re-VAPT Evidence 6 | Re-VAPT Evidence 7 | Re-VAPT Evidence 8 | Re-VAPT Evidence 9 | Re-VAPT Evidence 10 |
```

**IMPORTANT:** VAPT Evidence must be exactly 26 columns (A-Z). Re-VAPT Description is MANDATORY in column P (16th column). If PoC Evidence is less than 10, leave the rest empty with blank tabs.

**Column Structure:**
- **A (No):** Finding code (e.g., vapt-bgn-ds-001)
- **B (App):** Application/platform name
- **C (Scp):** Application version/build number
- **D (Finding Name):** Platform/scope of VAPT feature
- **E (Proof of Concept Description):** Systematic reproduction steps, parameters, payloads, exploitation flow
- **F-O (PoC Evidence 1-10):** 10 columns for PoC screenshot/evidence (image URLs, video, or evidence links). If evidence < 10, leave remaining columns EMPTY (blank tabs).
- **P (Re-VAPT Description):** Analysis results after Developer fix — whether the vulnerability is closed, new vulnerabilities appeared, or accepted
- **Q-Z (Re-VAPT Evidence 1-10):** 10 columns for re-test screenshot/evidence (image URLs, video, or evidence links). If evidence < 10, leave remaining columns EMPTY (blank tabs).

**IMPORTANT:** VAPT Evidence tab does NOT have a Status Re-VAPT column. Status Re-VAPT is only in VAPT - Detail Finding. Do not claim consistency between Evidence and Detail Finding for Status Re-VAPT — Evidence only tracks PoC and Re-VAPT evidence.

**Source:** Only from actual evidence input. **DO NOT fabricate evidence.**

#### F. PerfTest

**Actual Schema:** PerfTest tab uses API blocks (Prerequisites/Runs/Review sections), not a flat Scenario/Threshold table. Each API test case has its own block with 50 APIs total in the template.

**HPA (Horizontal Pod Autoscaler):** Prerequisite field uses raw lowercase string `true` or `false`, not boolean TRUE/FALSE.

Presented in a **markdown table** for performance test results:

```
| Scenario | Threshold | RPS | Error Rate | P50 | P90 | P95 | P99 | VU | CPU | Memory | Status |
```

**Source:** Only from input performance testing results. **DO NOT fabricate metrics.**

**⚠️ P50 Discrepancy Note:** Template Run result formula does NOT check P50 for PASS/FAIL determination. Dummy run3 missing P50 still shows PASS. Therefore:
- Agent must manually flag INCONCLUSIVE if P50 is missing
- Note the discrepancy in output: "⚠️ P50 missing but template shows PASS — manual review required"
- Template auto-check is incomplete; human validation mandatory

**⚠️ P99 Limitation:** This template includes a P99 column, but **not all performance testing tools** produce P99. If P99 data is unavailable:
- Mark P99 column as `[N/A - tool does not provide]`
- **DO NOT** fabricate P99 values from P95
- PASS/FAIL status must be based on thresholds that are **actually measured** — if P99 threshold exists but P99 data is missing, mark as `⚠️ PARTIAL: P99 threshold cannot be validated`
- QA must manually validate whether Peak P99 exceeds threshold before marking Status = PASS

**⚠️ PerfTest Completeness Validation:**

To mark Status = **PASS** (not PARTIAL), the following must be complete:
- ✅ Thresholds for P50, P90, P95, P99 (if data available)
- ✅ VU target vs actual VU (compare)
- ✅ Success criteria thresholds (RPS, Error Rate, CPU, Memory)
- ✅ Scenario description, prerequisites, monitoring evidence
- ✅ Decision/Recommendation (GO/NO-GO)
- ✅ Report URL (valid URL, not placeholder)

**Mark as PARTIAL if:**
- P50 is empty (no baseline latency)
- P99 does not determine PASS/FAIL (P99 threshold missing)
- Actual VU not compared with target
- Scenario/prerequisites/monitoring evidence empty
- Notes are only placeholders
- Report URL is dummy/placeholder

**Agent must:** Validate completeness before generating. If any field is empty/placeholder, mark output as `⚠️ PARTIAL: PerfTest incompletely filled` and list missing fields.

#### G. External Test Report

Presented in a **markdown table** or format matching the given external evidence.

**Source:** Only from input external evidence. **DO NOT fabricate reports.**

#### H. Summary

Presented as **summary metrics** calculated from other tab data:

- Project info, Module, Submodule
- QA Lead, QA PIC
- Base URL, API Version, Authentication, Environment
- Pass rate, blocker count, open bug count (calculated from TC_Execution, API_Execution, BugReport)

**⚠️ IMPORTANT:** Summary metrics are **formulas/data**, not fabrication. Calculate from existing data in other tabs.

**Summary Auto-Calculation Rules:**
- **Pass/Fail/Blocked count** = direct count from TC_Execution + API_Execution (Latest Status column)
- **Open Blocker/Bug count** = count from BugReport (Status = Open + Priority = Critical/High)
- **DO NOT claim manually** — if no execution data exists, write `[Awaiting execution data]`
- **Cross-check mandatory:** Total Passed + Failed + Blocked must = total executed test cases
- If Summary numbers do not match execution data, **reject and request correction**

#### Cross-Tab Reference Validation

**Before generating output, mandatory cross-tab consistency validation:**

1. **Bug ID references:** API_Execution and TC_Execution may only reference Bug IDs that exist in BugReport
   - Example: If BugReport only has BUG-001, BUG-002 → execution tabs must not reference BUG-003
   
2. **TC_ID references:** TC_Execution and API_Execution may only reference TC_IDs that exist in TC_Master and API_Master
   - Example: If TC_Master only has 1.1.001 through 1.1.006 → execution must not reference 1.1.007
   
3. **VAPT Finding references:** VAPT - Helper may only count findings that exist in VAPT - Detail Finding
   - Example: If Detail Finding only has 3 findings → Helper must not claim 5 findings
   
4. **Status consistency:** Status values must be consistent across tabs
   - VAPT - Detail Finding and VAPT - Evidence must have the same Status Re-VAPT for the same finding
   - BugReport Status and execution tabs Latest Status must be synchronized for the same bug

**Validate before generating:**
- Read all data from source tabs (TC_Master, API_Master, BugReport, VAPT - Detail Finding)
- Build reference lists: Bug IDs, TC IDs, VAPT Finding IDs
- When generating execution/helper tabs, **reject** if any reference points to an ID not in the reference list
- Report mismatches: "BugReport only has BUG-001, BUG-002 — cannot generate BUG-003 reference in API_Execution"

#### I. TC_Execution & API_Execution

**NOT generated** — execution status comes only from actual execution results. Format reference:

```
| TC_ID | SubModul | Feature | Priority | Platform | Scenario | [AUTO] Test Level | [Date 1] | [Date 2] | ... | [AUTO] Latest Status |
```

Status values: `TODO`, `PASSED`, `FAILED`, `BLOCKED`, `IN PROGRESS`

**DO NOT fabricate PASSED/FAILED** — only from user input after execution.

#### J. VAPT - Helper

Format reference for VAPT helper data. **DO NOT fabricate counts/metrics.**

**Valid Status Re-VAPT values for Helper:** `Open` or `Closed`
- `Open` = vulnerability not yet closed, still active
- `Closed` = vulnerability has been fixed and verified
- ❌ **DO NOT** use `Pending`, `In Progress`, `TBD` — Helper formulas only count Open/Closed

**Validate before generating:** Ensure all Status Re-VAPT values in VAPT - Detail Finding are `Open` or `Closed`. If other values exist, ask user to confirm before generating Helper.

#### K. Appendix

Presented as **supplementary documentation**:

- Workflow guide
- Glossary
- References

**Source:** From PRD/AC context and QATM standards.

#### L. Coverage Summary (TC_Master + API_Master)

Summary table showing:
- Number of scenarios per AC/Feature
- Positive / Negative / Edge breakdown
- Priority breakdown
- Coverage gaps (ACs without scenarios due to incomplete PRD)

#### M. Assumptions & Gaps

Explicit list:
- Assumptions used (with prefix `⚠️ ASSUMPTION:`)
- Requirement gaps needing confirmation (with prefix `❓ CONFIRMATION:`)
- Recommendations for completing the PRD

#### N. Validation Checklist

Checklist items from the final validation step above.

### Output Format for Import

For copy-paste to Google Sheets, output is presented in **markdown tables** that can be directly copied to the sheet. Column headers are written explicitly (header names, not column letters) to avoid ambiguity.

If requested, can also be in **TSV (tab-separated values)** format for direct import.

## Column Details — TC_Master (A-P)

Every column must be filled (except those marked AUTO). Detailed rules per column:

### Column A — No
- **Filled:** ❌ DO NOT fill
- **Description:** Row number, auto-filled by Google Sheets when data is entered
- **Source:** Auto

### Column B — SubModul
- **Filled:** SubModule code or name
- **Format:** 
  - Layered project: `1.1`, `1.2`, `2.1`
  - Flat project: `Talenta`, `e-Office`, `SIMPEG`
- **Rules:** 
  - Must be IDENTICAL with SubModul in Summary and API_Master
  - Smallest standalone unit in hierarchy Project > Module > SubModule > Feature
- **Examples:** `1.1`, `1.2`, `Talenta`
- **Validation:** Cannot be empty; must be consistent across all rows in one SubModule

### Column C — TC_ID
- **Filled:** Test Case ID — unique identifier
- **Format (from 09_QATM.md v2.1):** `[SubModul].[3-digit]`
  - Web/Mobile: `1.1.001`, `1.1.002`, `1.2.001`
  - Flat project: `Talenta.001`, `e-Office.001`
- **Alternative format (from sheet notes):** `TC001`, `TC-LOGIN-001` — used when team convention differs
- **Rules:**
  - Must be unique within 1 module
  - DO NOT change after creation (traceability)
  - Use consistent format across entire SubModule
  - 3-digit numbering starts from 001, increment per scenario
  - API prefix for API_Master (see API_Master section)
- **How to avoid duplicates:**
  - If generating for a SubModule that already has TCs in sheet: check last ID, continue numbering
  - If generating new: start from 001
  - If last ID unknown: use `[SubModul].XXX` and mark `⚠️ ASSUMPTION: Continuing ID, needs check against existing sheet`
- **Examples:** `1.1.001`, `1.1.002`, `Talenta.005`
- **Validation:** Format `[SubModul].[3-digit]`; must not be duplicated in one output set

### Column D — Feature
- **Filled:** Feature name or specific page
- **Format:** Free text, consistent
- **Rules:** Used for Coverage grouping per Feature in Summary
- **Examples:** `Login Page`, `Checkout Flow`, `User Management`, `Meal Plan`
- **Validation:** Cannot be empty; naming must be consistent (one feature = one name)

### Column E — Priority
- **Filled:** Priority & Impact
- **Allowed values:** `Critical`, `High`, `Medium`, `Low`, `Lowest`
- **Rules (from sheet notes):**
  - Critical → Must PASS before release. FAIL = release BLOCKED
  - High → Must PASS in same sprint. FAIL = needs PM approval
  - Medium → Potential blocker. Fix before UAT
  - Low → Non-blocker. Fix in next sprint
  - Lowest → Nice to have. Optional
- **Auto Test Level:** Critical/High/Medium → Smoke; Low/Lowest → Regression
- **Derivation source:** SCENARIO-GEN-001 priority definitions + severity mapping
- **Examples:** `Critical`, `High`, `Medium`
- **Validation:** Must be one of 5 allowed values; case-sensitive

### Column F — Platform
- **Filled:** Target platform
- **Allowed values:** `Web`, `Mobile`, `Web & Mobile`
- **Rules:** Determined from PRD context
- **Examples:** `Web`, `Mobile`
- **Validation:** Must be one of 3 values; cannot be empty

### Column G — Test Type
- **Filled:** Scenario category — NOT Functional/Regression (that is Test Level)
- **Allowed values:** `Positive`, `Negative`, `Edge Case`
- **Rules:**
  - Positive = happy path (valid data, expected flow)
  - Negative = error case (invalid input, rejected action)
  - Edge Case = boundary condition
- **Examples:** `Positive`, `Negative`, `Edge Case`
- **Validation:** Must be one of 3 values; case-sensitive

### Column H — Automated
- **Filled:** Automation status
- **Allowed values:** `Automated`, `To Do`, `Manual`, `Cannot be Automated`
- **Rules:**
  - Automated = script exists and runs
  - To Do = planned, not yet done
  - Manual = decided to stay manual
  - Cannot be Automated = technically not possible
- **Default:** `To Do` — QA decides after review
- **Examples:** `To Do`, `Automated`, `Manual`
- **Validation:** Must be one of 4 values

### Column I — Version
- **Filled:** App version when TC was created
- **Format:** `v[major].[minor]` or `v[major].[minor].[patch]`
- **Examples:** `v1.0`, `v2.3`, `v1.0.0`
- **Validation:** Format v + numbers; cannot be empty

### Column J — Role (RBAC)
- **Filled:** User role executing the scenario
- **Allowed values:** `Admin`, `Super Admin`, `User`, `Viewer`, `Operator`, `Supervisor`, `Guest` (and PRD-specific roles)
- **Rules:**
  - Used to verify test coverage per role
  - To confirm access control (RBAC) is correct
  - To ensure 403 Forbidden for unauthorized roles
- **Examples:** `Admin`, `User`, `Nutritionist`
- **Validation:** Cannot be empty; role must exist in PRD

### Column K — Scenario
- **Filled:** Scenario title following Scenario Naming Standard
- **Format:**
  - Happy Path: `[Role] Successfully [Verb] [Object]`
  - Negative: `[Role] Failed to [Verb] [Object] with [Condition]`
  - Scenario Outline: use `<variable>` for varying data + Examples list
- **Rules:**
  - Role, Object → Title Case
  - Verb → active (Create, Pick Up, Confirm, Submit)
  - DO NOT: success/succeed, do, perform, process
  - For Outline: all Examples must be Positive-only or Negative-only
- **Examples:** `Nutritionist Successfully Creates Meal Plan`, `Admin Failed to Delete User with Invalid ID`
- **Validation:** Must follow standard format; must not use forbidden verbs

### Column L — Steps / Gherkin
- **Filled:** Test steps in BDD format — **ONLY Given/When/And**
- **Format:**
  ```
  Given [initial context]
  And [additional context]
  When [action taken]
  And [additional action]
  ```
- **Rules:**
  - MANDATORY Given/When/And
  - **Then MUST NOT appear in this column** — Then goes in column M (Expected Result)
  - **DO NOT combine steps with semicolons (;)** — each step on its own newline
  - Write from user/business perspective
  - In markdown tables, use `<br>` for line breaks between steps
- **CORRECT example:**
  ```
  Given user is on forgot password page
  When user enters registered email address
  And clicks "Send Reset Link" button
  ```
- **INCORRECT example:**
  - ❌ `Given user is on login page; When user enters credentials; Then user is redirected` (Then in Steps, uses semicolons)
- **Validation:** Given/When/And format; **REJECT if Then present**; **REJECT if semicolons present**

### Column M — Expected Result
- **Filled:** What should happen if test PASSES — **MANDATORY to start with Then**
- **Format:**
  ```
  Then [expected outcome]
  And [additional outcome]
  ```
- **Rules:**
  - **MANDATORY to start with Then** — Expected Result is an assertion
  - **DO NOT combine with semicolons (;)** — each line on its own newline
  - In markdown tables, use `<br>` for line breaks between lines
- **CORRECT examples:**
  - `Then system displays generic success message<br>And password reset email containing a token is sent to the registered email address`
  - `Then error message "Invalid credentials" is displayed<br>And user remains on login page`
  - `Then user is redirected to dashboard<br>And welcome message displays "Welcome, Admin"`
- **INCORRECT examples:**
  - ❌ `User sees success message` (does not start with Then)
  - ❌ `It works; success` (does not start with Then, uses semicolons)
- **Validation:** Cannot be empty; must start with Then; must contain concrete assertion; REJECT if semicolons used

### Column N — [AUTO] Test Level
- **Filled:** ❌ DO NOT fill
- **Description:** Auto-calculated by sheet based on Priority:
  - Critical/High/Medium → `Smoke`
  - Low/Lowest → `Regression`
- **Validation:** Must be empty in output

### Column O — Requirement ID
- **Filled:** Link test case to requirement (RTM)
- **Format:** `REQ-[MODULE]-[NUMBER]`
- **Rules:** Leave blank if not using RTM or PRD does not provide
- **Examples:** `REQ-AUTH-001`, `REQ-DASH-002`
- **Validation:** Format REQ-[MODULE]-[NUMBER] if filled

### Column P — Requirement Desc
- **Filled:** Brief requirement description
- **Format:** Free text, 1 sentence
- **Rules:** Optional — leave blank if Feature column is sufficient
- **Examples:** `User can login with email & password`, `System validates email format`
- **Validation:** May be empty

## Column Details — API_Master (A-Q)

### ⚠️ API_Master Misalignment (MUST READ)

**Headers and notes in the API_Master Google Sheet are NOT aligned 1:1.** Based on analysis of QATM-COLUMNS.md and QATM_SHEET_NOTES.md, per-cell notes appear shifted 1 position to the right from headers for columns C-L, then M-Q realign.

| Column | Header in Sheet | Note in Sheet (possibly shifted) |
|--------|-----------------|----------------------------------|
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

**Decision for this skill:** Output uses **headers from `09_QATM.md` v2.1** (columns A-Q established in the template) as reference, NOT raw sheet headers and NOT raw sheet notes. QA filling the sheet must adjust columns according to actual sheet headers during input.

**DO NOT silently assume the sheet has been fixed.** If sheet headers differ from this output, QA adjusts column positions during input.

### Column A — No (API Test ID)
- **Filled:** ❌ DO NOT fill (auto row number) OR fill API Test ID if sheet uses this column
- **Format (if filled manually):** `API001`, `API002`, `API003`
- **Rules:** Unique identifier; format depends on actual sheet convention
- **Description:** Due to misalignment, this column may function as API Test ID in the sheet

### Column B — SubModul
- **Filled:** SubModule code — MUST BE IDENTICAL with TC_Master
- **Format:** Same as TC_Master (layered: `1.1`, flat: `Talenta`)
- **Rules:** Match Summary > Module; used by Dashboard to merge coverage
- **Examples:** `1.1`, `API`
- **Validation:** Cannot be empty; must match TC_Master

### Column C — TC_ID
- **Filled:** API Test Case ID
- **Format (from 09_QATM.md v2.1):** `API.[SVC].[FEAT].[3-digit]`
  - `API.AUTH.LOG.001` — Auth service, Login feature, scenario 001
  - `API.USER.CRUD.001` — User service, CRUD feature, scenario 001
  - `API.PAYMENT.TRX.005` — Payment service, Transaction feature, scenario 005
- **Alternative format (from sheet notes):** `API001`, `API002`
- **Rules:**
  - Unique within 1 module
  - DO NOT change after creation
  - `API` prefix distinguishes from TC_Master
  - [SVC] = service/microservice (3-4 letters), [FEAT] = feature (3-4 letters)
- **Examples:** `API.AUTH.LOG.001`, `API.USER.PROF.003`
- **Validation:** Format API.[SVC].[FEAT].[3-digit]

### Column D — Feature
- **Filled:** API feature name
- **Format:** Free text, consistent
- **Examples:** `Login`, `User Management`, `Payment Gateway`
- **Validation:** Cannot be empty

### Column E — Method
- **Filled:** HTTP Method
- **Allowed values:** `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`, `OPTIONS`
- **Examples:** `POST`, `GET`, `PUT`
- **Validation:** Must be valid HTTP method, UPPERCASE

### Column F — Endpoint URL
- **Filled:** API endpoint path (RELATIVE from Base URL)
- **Format:** `/api/v1/[resource]`, `/api/v1/[resource]/{id}`
- **Rules:**
  - Relative path, without Base URL
  - Base URL taken from Summary tab
  - Use path parameter `{id}` for specific resources
- **Examples:** `/api/v1/auth/login`, `/api/v1/users/{id}`, `/api/v1/products`
- **Validation:** Must start with `/`; must not contain Base URL

### Column G — Priority
- **Filled:** Priority — same rules as TC_Master
- **Allowed values:** `Critical`, `High`, `Medium`, `Low`, `Lowest`
- **Rules:** Based on endpoint importance
- **Examples:** `Critical`, `High`
- **Validation:** Must be one of 5 values

### Column H — Auth
- **Filled:** Authentication required by endpoint
- **Allowed values:** `Bearer Token`, `Basic Auth`, `API Key`, `OAuth 2.0`, `Session Cookie`, `None`
- **Examples:** `Bearer Token`, `None`
- **Validation:** Must specify auth type; `None` for public endpoints

### Column I — Test Type
- **Filled:** Scenario category — same rules as TC_Master
- **Allowed values:** `Positive`, `Negative`, `Edge Case`
- **Examples:** `Positive`, `Negative`

### Column J — Automated
- **Filled:** Automation status — same rules as TC_Master
- **Allowed values:** `Automated`, `To Do`, `Manual`, `Cannot be Automated`
- **Default:** `To Do`
- **Note:** API tests are easier to automate; recommendation: `Automated` for positive cases

### Column K — Version
- **Filled:** API version when TC was created
- **Format:** `v[major].[minor]`
- **Examples:** `v1.0`, `v2.0`
- **Validation:** Format v + numbers

### Column L — Role (RBAC)
- **Filled:** User role — same rules as TC_Master
- **Examples:** `Admin`, `User`, `Guest`

### Column M — Scenario
- **Filled:** Scenario title with status code suffix
- **Format:**
  - Happy Path: `[Role] Successfully [Verb] [Object] -- [status]`
  - Negative: `[Role] Failed to [Verb] [Object] with [Condition] -- [status]`
  - Scenario Outline: same rules as TC_Master, with status code
- **Rules:** Include HTTP status code at end after `--`
- **Examples:**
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
  Rule: all Examples = same type and same status. Separate Outline for 401 vs 403 — different scenarios.

### Column N — Expected Result
- **Filled:** Expected Result in Gherkin Then format — **MANDATORY to start with Then**
- **Format:**
  ```
  Then [HTTP status code] [status text]
  And body: { key_fields }
  ```
- **Rules:**
  - MANDATORY to include HTTP status code + key response body fields
  - **DO NOT combine with semicolons (;)** — each line on its own newline
  - In markdown tables, use `<br>` for line breaks between lines
- **CORRECT examples:**
  - Positive: `Then 201 Created<br>And body: { id, status: "active", created_at }`
  - Negative: `Then 400 Bad Request<br>And body: { error: "field X is required" }`
  - Auth: `Then 401 Unauthorized<br>And body: { message: "Token invalid or expired" }`
- **INCORRECT example:**
  - ❌ `201 Created; body: { id, status: "active" }` (does not start with Then, uses semicolons)
- **Validation:** Must start with Then; must contain status code + response body assertion; REJECT if semicolons used

### Column O — [AUTO] Test Level
- **Filled:** ❌ DO NOT fill
- **Description:** Auto-calculated, same as TC_Master column N

### Column P — Requirement ID
- **Filled:** Same as TC_Master column O
- **Format:** `REQ-[MODULE]-[NUMBER]`

### Column Q — Requirement Desc
- **Filled:** Same as TC_Master column P
- **Rules:** Optional

## Relationship with Execution Tabs (IMPORTANT BOUNDARY)

### TC_Execution / API_Execution — DO NOT FABRICATE

This skill produces **master scenarios** (TC_Master / API_Master). Execution columns (TC_Execution / API_Execution) are a separate domain:

- **[AUTO] sync columns:** TC_ID, SubModul, Feature, Priority, Platform, Scenario, Test Level — auto-synced by sheet from master; **DO NOT fill manually**
- **Execution status columns (dates):** TODO/PASSED/FAILED/BLOCKED — filled after execution; **DO NOT fabricate by this skill**
- **Latest Status:** Auto-calculated; **DO NOT fill**

### Summary — DO NOT FABRICATE

Summary is an auto-calculated KPI dashboard. This skill does **not** produce Summary content.

### BugReport, PerfTest, VAPT — OUT OF SCOPE

This skill specifically generates scenarios in TC_Master and API_Master. Does not cover:
- BugReport (defect tracking)
- PerfTest (performance testing)
- VAPT (security testing)
- External Test Report

## Complete Output Examples

### Example 1: Web/Mobile — Login Feature

**PRD Context:**
- Project: SINET Mobile App
- Module: 1 (Authentication)
- SubModule: 1.1 (Login)
- AC-001: User can login with valid email and password
- AC-002: System rejects login with invalid credentials
- AC-003: System validates email format
- AC-004: User cannot access without login
- Roles: User, Admin
- Platform: Web & Mobile
- Version: v2.3.1

#### TC_Master Rows:

| No | SubModul | TC_ID | Feature | Priority | Platform | Test Type | Automated | Version | Role (RBAC) | Scenario | Steps / Gherkin | Expected Result | [AUTO] Test Level | Requirement ID | Requirement Desc |
|----|----------|-------|---------|----------|----------|-----------|-----------|---------|-------------|----------|-----------------|-----------------|-------------------|----------------|------------------|
| | 1.1 | 1.1.001 | Login Page | Critical | Web & Mobile | Positive | To Do | v2.3.1 | User | User Successfully Logs In with Valid Credentials | Given user is on login page<br>When user enters valid email and password<br>And clicks login button | Then user is redirected to dashboard<br>And welcome message displays user name | | REQ-AUTH-001 | User can login with email & password |
| | 1.1 | 1.1.002 | Login Page | High | Web & Mobile | Negative | To Do | v2.3.1 | User | User Failed to Log In with Invalid Password | Given user is on login page<br>When user enters valid email and invalid password<br>And clicks login button | Then error message "Invalid credentials" is displayed<br>And user remains on login page | | REQ-AUTH-002 | System rejects login with invalid credentials |
| | 1.1 | 1.1.003 | Login Page | High | Web & Mobile | Negative | To Do | v2.3.1 | User | User Failed to Log In with Empty Password | Given user is on login page<br>When user enters valid email and leaves password field empty<br>And clicks login button | Then error message "Password is required" is displayed<br>And login button is disabled | | REQ-AUTH-003 | System validates required fields |
| | 1.1 | 1.1.004 | Login Page | Medium | Web & Mobile | Negative | To Do | v2.3.1 | User | User Failed to Log In with Invalid Email Format | Given user is on login page<br>When user enters email without "@" symbol and valid password<br>And clicks login button | Then error message "Invalid email format" is displayed | | REQ-AUTH-003 | System validates email format |
| | 1.1 | 1.1.005 | Login Page | Critical | Web & Mobile | Negative | To Do | v2.3.1 | Guest | Guest Failed to Access Dashboard Without Login | Given guest user is not authenticated<br>When guest navigates to dashboard URL directly | Then guest is redirected to login page<br>And message "Please log in to continue" is displayed | | REQ-AUTH-004 | User cannot access without login |
| | 1.1 | 1.1.006 | Login Page | Medium | Web & Mobile | Edge Case | To Do | v2.3.1 | User | User Successfully Logs In with Maximum Password Length | Given user has account with 128-character password<br>When user enters valid email and 128-character password<br>And clicks login button | Then user is redirected to dashboard<br>And login succeeds with maximum valid password length | | REQ-AUTH-001 | User can login with valid credentials |

#### Coverage Summary:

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

#### Assumptions & Gaps:
- ⚠️ ASSUMPTION: Maximum password length is 128 characters (not mentioned in PRD, using reasonable default)
- ⚠️ ASSUMPTION: Login button disabled state for empty password (not explicit in PRD)
- ❓ CONFIRMATION: Is there rate limiting for failed login attempts? (not mentioned in PRD)
- ❓ CONFIRMATION: Is there a session timeout? (not mentioned in PRD)

### Example 2: API — Create User Endpoint

**PRD Context:**
- Project: Customer Portal
- Module: 2 (User Management)
- SubModule: 2.1 (User API)
- API: POST /api/v1/users
- Auth: Bearer Token
- Roles: Admin (create), User (no access)
- Request body: `{ "name": string, "email": string, "role": "Admin" | "User" | "Viewer" }`
- Validation: name required (1-100 chars), email required (valid format), role required (enum)
- Success: 201 Created
- Errors: 400 Bad Request, 401 Unauthorized, 403 Forbidden
- Version: v1.0

#### API_Master Rows:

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

#### Coverage Summary:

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

#### Assumptions & Gaps:
- ⚠️ ASSUMPTION: Response body field names (id, name, email, role, status, created_at) — based on common REST API convention
- ⚠️ ASSUMPTION: Name field limit is 1-100 characters — not explicit in PRD
- ❓ CONFIRMATION: Is email uniqueness validated? Response for duplicate email? (409 Conflict?)

## Data Validation & Dropdown Values

**MANDATORY** to use correct dropdown values per tab/field. Do not use values outside this list — the sheet will reject or the agent will generate invalid data.

### BugReport

| Field | Valid Values |
|-------|--------------|
| **Type** | `Web`, `Mobile`, `API` (NOT `Bug`/`Improvement`/`Functional`) |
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

**Note:** Date column status must be filled with valid values above. Do not use placeholders like `[Awaiting execution]`. For rows not yet executed, use `TODO` or leave blank. `IN PROGRESS` is an auto-calculated run status only, NOT a valid input dropdown value.

### External Test Report

| Field | Valid Values |
|-------|--------------|
| **Status** | `Not Started`, `In Review`, `Approved`, `Rejected`, `Not Applicable` |
| **Overall** | `Ready for Closure` |

**Note:** External Test Report does NOT have Test Type or Environment fields. These are not part of the authoritative schema.

### PerfTest

| Field | Valid Values / Format | Validation Rules |
|-------|----------------------|------------------|
| **Scenario** | Descriptive text | Must be clear and specific |
| **Threshold** | `P95 < [X]ms` or `P99 < [X]ms` | Must specify percentile + latency |
| **RPS** | Number > 0 | Integer or decimal |
| **Error Rate** | 0.00 - 100.00 | Percentage |
| **P50** | Number > 0 | Baseline latency (required for completeness) |
| **P90** | Number > 0 | Must be < P95 |
| **P95** | Number > 0 | Must be < P99, must be < Threshold |
| **P99** | Number > 0 | Must be > P95 |
| **VU** | Integer > 0 | Virtual Users (target vs actual must be compared) |
| **CPU** | 0.00 - 100.00 | Percentage |
| **Memory** | 0.00 - 100.00 | Percentage |
| **Status** | `PASS`, `FAIL`, `INCONCLUSIVE` | Auto-determine or manual |
| **Decision** | `PENDING`, `APPROVED`, `REJECTED`, `FIXED IN RETEST`, `NOT YET` | Mandatory |
| **Run ID** | Text | Unique identifier for test run |
| **Duration** | Time format | Examples: `5m`, `1h 30m` |
| **Total Requests** | Number > 0 | Total HTTP requests during test |

**Status Determination:**
- **PASS** if: P95/P99 < Threshold, Error Rate ≤ 1%, CPU ≤ 80%, Memory ≤ 85%, and all completeness fields are met
- **FAIL** if: any of the above conditions are not met
- **INCONCLUSIVE** if: actual data is incomplete (missing actual data)

**⚠️ Completeness Validation:**

To mark Status = **PASS** (not INCONCLUSIVE), the following must be complete:
- ✅ Thresholds for P90, P95, P99 (if data available)
- ✅ P50 as baseline latency
- ✅ VU target vs actual VU (compare)
- ✅ Success criteria thresholds (RPS, Error Rate, CPU, Memory)
- ✅ Scenario description, prerequisites, monitoring evidence
- ✅ Decision (PENDING/APPROVED/REJECTED/FIXED IN RETEST/NOT YET)
- ✅ Report URL (valid URL, not placeholder)
- ✅ Run ID (unique identifier)
- ✅ Duration (test duration)
- ✅ Total Requests (request count)

**Mark as INCONCLUSIVE if:**
- Actual data is incomplete (missing actual data)
- P50 is empty (no baseline latency)
- Actual VU not compared with target
- Scenario/prerequisites/monitoring evidence empty
- Notes are only placeholders
- Report URL is dummy/placeholder
- Run ID/Duration/Total Requests empty

Agent must validate completeness before generating. If any field is empty/placeholder, mark output as `⚠️ INCONCLUSIVE: Missing actual data` and list missing fields.

**Anti-fabrication:** Skill only formats results, does not generate metrics. Metrics must come from actual test results (K6, JMeter, etc.).

### VAPT - Detail Finding

| Field | Valid Values |
|-------|--------------|
| **Status Fix (Dev/Pentester)** | `Todo`, `On Progress Remediation`, `Ready to Retest`, `On Progress Retest`, `Done`, `Accepted`, `False Positive`, `Duplicated`, `Out of Scope` |
| **Status Re-VAPT (Pentester)** | `Open`, `Closed` |
| **Security Tester** | `Peruri`, `BSSN`, `MII`, `Telkomsigma` |
| **Risk** | `Critical`, `High`, `Medium`, `Low`, `Informational` |
| **Perban BSSN** | `Web - Autentikasi`, `Web - Manajemen Sesi`, `Web - Persyaratan Kontrol Akses`, `Web - Validasi Input`, `Web - Penanganan Error dan Logging`, `Web - Kriptografi`, `Web - Keamanan Data Sensitif`, `Mobile`, `API`, `N/A` |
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

1. **Case-sensitive** — use exact case (e.g., `Critical` not `critical`)
2. **No custom values** — do not invent new values (e.g., `Functional` is not valid for BugReport Type)
3. **Cross-tab consistency** — Status values must be consistent across tabs (e.g., VAPT Status Re-VAPT in Detail Finding and Evidence must match)
4. **Priority alignment** — TC_Master/API_Master uses 5 values (`Critical/High/Medium/Low/Lowest`), BugReport uses 4 values (`Critical/High/Medium/Low`) — do not mix up

## Limitations

1. **Do not fabricate requirements.** All scenarios must be grounded in PRD/AC. Gaps and assumptions are marked explicitly.
2. **Do not mark execution results.** This skill produces master scenarios, not test results. Execution columns (TODO/PASSED/FAILED/BLOCKED) and [AUTO] must not be fabricated.
3. **Do not edit Google Sheets.** This skill produces QATM rows ready for copy-paste. Unless the user explicitly requests it and Google Sheets API access is available, do not touch the sheet.
4. **Do not replace test-manager.** test-manager = planning/monitoring/control/GO-NO-GO. This skill = generate QATM scenarios.
5. **Do not replace test-reporting.** test-reporting = reading QATM for reports. This skill = writing input to QATM.
6. **Does not cover BugReport, PerfTest, VAPT.** Scope is limited to TC_Master and API_Master.
7. **Does not create automation scripts.** Playwright/Cucumber scripts are the domain of `qa-web-automation` / `qa-web-automation-peruri`.
8. **Does not create Test Plans.** Test Plans are the domain of `test-plan-doc`.
9. **API_Master misalignment.** Output uses 09_QATM.md headers; QA filling the sheet adjusts column positions.
10. **Final decision rests with QA.** This skill is a generation assistant; QA Lead/QA PIC makes the final decision on scenarios, priority, and coverage.

## Template Defects & Validation Rules

**⚠️ IMPORTANT:** Agent MUST validate and flag the following template defects when generating content for QATM. Do not ignore these defects.

### 1. Summary Smoke API Formula — Column Reference Defect

**Defect:** Summary tab formula for counting "Smoke API" refers to the wrong column in API_Execution.

**Current (WRONG):**
- Summary formula counts Smoke API from `API_Execution` column **E (Endpoint)**
- Result: Smoke API count = 0 (because column E contains endpoint URLs, not priority)

**Should Be (CORRECT):**
- Summary formula MUST count Smoke API from `API_Execution` column **D (Priority)**
- Column D contains Priority values (Critical/High/Medium/Low/Lowest)
- Smoke = Critical/High/Medium, Regression = Low/Lowest

**Validation Rule:**
```
When agent generates Summary or sees Summary metrics:
1. Check Smoke API count formula
2. Ensure it refers to column D (Priority), NOT column E (Endpoint)
3. If Smoke API = 0 despite having API test cases → FLAG DEFECT
4. Report: "Summary Smoke API formula references wrong column (E→D)"
```

**Impact:** Smoke API count in Summary will always be 0 if formula is wrong. Agent MUST flag this.

---

### 2. Coverage SubModul — Date Format Issue

**Defect:** Coverage SubModul in Summary displays strange dates like `1899-12-31` due to incorrect date format.

**Root Cause:**
- Coverage field in Summary uses Excel/Google Sheets date format
- If cell is empty or format is wrong, Google Sheets displays default date `1899-12-31`
- This happens because cells are left empty or filled with incorrect format

**Validation Rule:**
```
When agent generates Coverage SubModul:
1. Ensure date format is DD-MM-YYYY (e.g., 10-12-2026)
2. DO NOT leave cells empty when Coverage data exists
3. If seeing date 1899-12-31 or strange year → FLAG DEFECT
4. Report: "Coverage SubModul date format wrong (1899-12-31 → DD-MM-YYYY)"
```

**Impact:** Coverage SubModul will display invalid dates. Agent MUST flag this.

---

### 3. HPA (High Priority Alert) — String Format Required

**Defect:** HPA field must be filled with string "true" or "false" in RAW format, not boolean TRUE/FALSE.

**Validation Rule:**
```
When agent generates content involving HPA field:
1. HPA MUST be filled with string: "true" or "false" (lowercase, quoted)
2. DO NOT use boolean TRUE/FALSE (uppercase, unquoted)
3. DO NOT use numbers 1/0
4. RAW format: cell must contain text "true" or "false", not formula
5. If HPA is empty or wrong format → FLAG DEFECT
6. Report: "HPA wrong format (must be string 'true'/'false' RAW)"
```

**Example:**
```
✅ CORRECT: "true" (string, lowercase, RAW format)
❌ WRONG: TRUE (boolean, uppercase)
❌ WRONG: 1 (number)
❌ WRONG: =TRUE() (formula)
```

**Impact:** HPA not in RAW string format will not be detected by automation/validation scripts. Agent MUST flag this.

---

### 4. API_Execution Latest Status — Column Reference Defect

**Defect:** API_Execution Latest Status formula (Z9:Z508) used INDEX(H:Y) but API runs start at column G, not H.

**Root Cause:**
- API execution date columns start at G (first run date)
- Formula referenced H:Y, which skips the first run column
- Result: First-run-only PASSED/FAILED showed TODO (missed first execution)

**Fix Applied (Dec 10, 2026):**
- Formula corrected to G:Y (includes all API run columns from first run)
- Verified in template and clone

**Validation Rule:**
```
When agent generates or validates API_Execution:
1. Check Latest Status formula refers to G:Y (not H:Y)
2. Verify first run column (G) is included
3. If first-run PASSED/FAILED shows TODO → FLAG DEFECT
4. Report: "API_Execution Latest Status formula missing first run column (H:Y → G:Y)"
```

**Impact:** First-run-only executions would show TODO instead of actual status. Agent MUST validate this.

---

### Validation Checklist (Mandatory Before Generating)

**Template Status (Dec 10, 2026):** ✅ Template fixes verified by Pingu

**Fixes applied and verified:**
1. ✅ **Summary Smoke API M19:T19** — Formula refers to API_Execution column D (Priority)
   - **Verified:** Web smoke 6 total, 5 passed, 1 blocked, 83%
   - **Verified:** API smoke 5 total, 4 passed, 1 failed, 80%
2. ✅ **Auto Rate API S19** — Uses API_Master J (Automated) + G (Priority)
3. ✅ **Auto Rate Web H19** — Uses TC_Master H (Automated) + E (Priority)
4. ✅ **Coverage A51:A62, L51:L62** — TO_TEXT + TEXT format
   - **Verified:** SubModul 1.1 displays as text "1.1" (not 1899-12-31)
   - **Verified:** Web 6/83%, API 5/80%
5. ✅ **API_Master Notes A2:L2** — Aligned with headers without shifting columns

**Dummy for testing:** `1ObLo2CkIMCcAZkIrElLf2izaigm9mTEsv829nLvyz-g`

**Agent MUST still validate when generating:**

- [ ] **Summary Smoke API:** Verify formula refers to column D (Priority), not E (Endpoint)
- [ ] **Auto Rate Web/API:** Verify formula uses Automated + Priority
- [ ] **Coverage SubModul:** Verify DD-MM-YYYY format, no 1899-12-31
- [ ] **HPA field:** String "true"/"false" lowercase, RAW format, not boolean/number/formula
- [ ] **Empty fields:** Do not leave cells empty when data should be filled
- [ ] **Date format:** All dates use DD-MM-YYYY, not YYYY-MM-DD or other formats
- [ ] **API_Master notes:** Verify alignment with headers

**Audit Status (Final Validation Dec 10, 2026):**

✅ **PASS (complete edge/negative validation):**
- Template fixes: 5/5 verified
- Summary formulas: Smoke API, Auto Rate Web/API correct
- Coverage dates: DD-MM-YYYY format, no 1899-12-31
- Duplicate TC_ID: 0
- Broken Bug references: 0
- Invalid dropdowns: 0
- Formula errors: 0/12 tabs
- Multi-submodule coverage: 1.1/1.2/2.1 OK
- Low/Lowest Regression: OK
- Automated all 4 values: OK
- TC Latest Status: OK
- API Latest Status: OK (after fix G:Y)
- VAPT lifecycle: Open x2, Closed x2, Helper counts match
- PerfTest: PASS/FAIL/PASS(missing P50 discrepancy)/NOT_RUN
- External Test Report: all status variations valid
- Anti-fabrication placeholders: 0
- Simulated pilot dummy only

**Defects Found & Fixed:**
1. API_Execution Latest Status Z9:Z508 used INDEX(H:Y) but API runs start col G → Fixed to G:Y
2. VAPT Risk valid value is `Informational`, not `Info` → Fixed
3. Perban BSSN list updated to authoritative values from validation col T
4. VAPT Detail Finding is 32 cols A-AF, not A-Z → Fixed
5. VAPT Evidence has no Status Re-VAPT column → Removed false consistency claim
6. External Test Report has no Test Type/Environment fields → Removed invented fields
7. Execution input dropdown = TODO|PASSED|FAILED|BLOCKED only; IN PROGRESS is auto run-status only → Fixed
8. PerfTest actual schema is API blocks (50 APIs), not flat table → Documented
9. PerfTest P50 discrepancy: template Run does NOT check P50, dummy run3 missing P50 still PASS → Added manual flag requirement

**Full Clone Validation:**
- Clone: `1IioKevb1NglVI10AFP6iOw-298elp7rNfVXAWa0uAMk`
- Tabs: 12
- PerfTest rows: 3511
- Formula errors: 0 (after rewriting cross-sheet formulas broken by copyTo)

**If agent finds new defects:** Report to user before generating. Do not ignore template defects.

## Templates Used

- **09_QATM.md** — QATM standard (test case structure, execution status, bug lifecycle, metrics)
- **QATM-COLUMNS.md** — QATM per-column details (96 columns, 10 tabs) + API_Master misalignment
- **QATM_SHEET_NOTES.md** (Google Sheets `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`) — per-cell notes, most authoritative source

📄 [09_QATM.md](../../docs/templates/09_QATM.md) (v2.1 — in-repo copy)
📄 [QATM-COLUMNS.md](../../docs/templates/QATM-COLUMNS.md) — per-column details + misalignment
📄 [QATM Sheet Notes](https://docs.google.com/spreadsheets/d/1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0) — authoritative source

## Rules Reference

This skill follows rules from `qa-agent-skills/rules/`:

| Rule ID | Category | Description |
|---------|----------|-----------|
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development standards — coverage criteria, priority mapping, step format, expected results, grounding in PRD |
| [SCENARIO-GEN-002](../../rules/scenario-generation/prd-review-guidelines.md) | scenario-generation | PRD review guidelines — readiness assessment before generating scenarios |
| [QA-GEN-001](../../rules/qa-generation/api-test-generation.md) | qa-generation | API test generation standards — tags, credential format, scenario naming, HTTP methods, status codes |
| [QA-GEN-002](../../rules/qa-generation/test-case-standards.md) | qa-generation | Test case development standards — test case components, input validation matrix, security testing, testing techniques |
| [QA-SEC-001](../../rules/security-privacy/input-validation.md) | security-privacy | Input validation standards |
| [QA-SEC-002](../../rules/security-privacy/authentication.md) | security-privacy | Authentication testing standards |
| [QA-SEC-003](../../rules/security-privacy/authorization.md) | security-privacy | Authorization testing standards |
| [QA-SEC-004](../../rules/security-privacy/data-protection.md) | security-privacy | Data protection standards |
| [QA-SEC-005](../../rules/security-privacy/api-security.md) | security-privacy | API security standards |

**How to use:**
- SCENARIO-GEN-001: primary reference for coverage (Positive/Negative/Edge), priority mapping, scenario naming, step format, expected results
- SCENARIO-GEN-002: mandatory gate — review PRD before generating
- QA-GEN-001: reference for API scenario naming, status code mapping, credential format
- QA-GEN-002: reference for test case components, input validation matrix, security testing techniques
- QA-SEC-001 to 005: reference for security scenario coverage

## How to Verify

1. **PRD Review:** Ensure PRD review (SCENARIO-GEN-002) has been performed and results are documented
2. **Coverage:** Ensure every AC has at least 1 Positive + 1 Negative scenario
3. **Scenario Naming:** Ensure all scenarios follow `[Role] Successfully/Failed to [Verb] [Object]`
4. **Steps:** Ensure all steps are in Given/When/And format — **Then MUST NOT appear in Steps**
5. **Steps format:** Ensure **MUST NOT** use semicolons (;) — each step on its own newline, in markdown tables use `<br>`
6. **Expected Result:** Ensure all Expected Results **MANDATORY start with Then** — each line on its own newline, **MUST NOT** use semicolons
7. **Priority:** Ensure priority matches severity mapping (SCENARIO-GEN-001)
8. **Grounding:** Ensure all scenarios are grounded in PRD/AC — none fabricated
9. **TC_ID:** Ensure TC_ID is unique, format consistent, no duplicates
10. **AUTO columns:** Ensure [AUTO] Test Level column is not filled manually
11. **Assumptions:** Ensure all assumptions and gaps are explicitly documented
12. **API_Master:** Ensure API_Master output uses 09_QATM.md headers; misalignment documented
13. **Self-check:** Re-read output against SCENARIO-GEN-001 and SCENARIO-GEN-002 to ensure compliance

## Final Report Format

```text
QATM Scenario Generation: [complete]
PRD Review: [READY | CONDITIONAL | NOT_READY]
Project: [project name]
Module: [module name]
SubModule: [submodule code]
Total Scenarios: [X] (TC_Master: [Y], API_Master: [Z])
Coverage: [Positive: A, Negative: B, Edge: C]
Priority: [Critical: D, High: E, Medium: F, Low: G, Lowest: H]
Gaps/Assumptions: [number of gaps needing confirmation]
Output: [markdown table ready for copy-paste to QATM]
```

## References

This skill is adapted from:
- QATM Google Sheet `[Submodul] QA Test Management [Template]` (ID `1Ewn7SYhlhAq0lIRE11tlPzj-VeiZxQNTO8j-oFc8gQ0`) — authoritative source for sheet structure and per-column notes
- `docs/templates/09_QATM.md` (v2.1) — main QATM template
- `docs/templates/QATM-COLUMNS.md` — QATM per-column details (96 columns, 10 tabs)
- `/Users/qainadigital/QATM_SHEET_NOTES.md` — QATM sheet notes (read Dec 8, 2026)
- SCENARIO-GEN-001: Scenario Development Standards
- SCENARIO-GEN-002: PRD Review Guidelines
- QA-GEN-001: API Test Generation Standards
- QA-GEN-002: Test Case Development Standards
- QA-SEC-001 to 005: Security & Privacy rules
- ISTQB CTFL Syllabus (2018) — test case design techniques
- ISTQB CTAL-TM Syllabus (2019) — test monitoring & control
- QA Platform Internal Guidelines — scenario-guidelines.ts, prd-review-service.ts