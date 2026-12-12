---
name: test-reporting
description: Create test reports v1 (SIT Report + Test Execution Summary) from QATM execution data with coverage metrics, pass/fail, defects, and traceable GO/NO-GO recommendations.
version: 1.1.0
last_updated: 2026-12-13
status: Partial — awaiting Samuel validation
priority: Not determined
---

# Test Reporting Generator

Create test reports v1 consisting of SIT Report (template 02) and Test Execution Summary (template 05) based on existing QATM execution data. This report separates facts (execution result numbers) from recommendations (GO/NO-GO + conditions).

**Note:** Closure Report (template 06) is DEFERRED — not part of v1. Performance/Security/Regression reports are also not part of v1.

## When to Use

- When you need to create a SIT Report after System Integration Test execution
- When you need to create a Test Execution Summary to report testing progress
- When you need to calculate test metrics: coverage, pass/fail/blocked/skipped, defects by severity
- When you need to provide GO/NO-GO recommendations based on execution data
- When you need to compare actual progress vs plan

## When NOT to Use

- When you need to generate QATM scenarios — use `qatm-content-generator`
- When you need to create a Test Plan — use `test-plan-doc`
- When you need monitoring & control (not a report) — use `test-manager`
- When you need to create UAT documents — use `uat-doc`
- When you need to review test code compliance — use `ai-review-compliance`

## Required Input

- QATM execution data (scenarios, results, defects) — source of truth
- Test Plan as reference (entry/exit criteria, scope, schedule)
- Defect list with severity and status
- Actual progress vs plan (timeline)
- Coverage requirement (what % of requirements have been tested)

## Workflow

### 1. Understand Execution Context

**Read and understand:**
- QATM execution data (scenarios, results, defects) — source of truth
- Test Plan as reference
- Defect list with severity and status
- Actual progress vs plan

**Reading order:**
1. QATM execution data first (source of truth)
2. Test Plan as reference (entry/exit criteria)
3. Defect list with severity and status
4. Actual progress vs plan

**If context is insufficient:**
- Ask user for incomplete execution data
- Ask user for unclear defects
- Mark fields as `[Needs confirmation]` — do not fabricate

### 2. Read Templates

Download and read required templates:
- SIT Report: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/02_SIT_REPORT.md
- Test Execution Summary: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/05_TEST_EXECUTION_SUMMARY.md
- See also: docs/LINKS.md for dynamic link registry

### 3. Calculate Test Metrics

From QATM execution data, calculate the following metrics:

**Requirement Coverage:**
- What % of requirements have test cases
- What % of requirements have been executed
- Formula: (number of requirements tested / total requirements) × 100%

**Pass/Fail/Blocked/Skipped:**
- Total test cases executed
- Number of PASS
- Number of FAIL
- Number of BLOCKED (tests could not be executed due to blockers)
- Number of SKIPPED (tests not executed for certain reasons)
- Pass rate: (number of PASS / total executed) × 100%

**Defects by Severity:**
- Critical: how many open, resolved, closed
- Major: how many open, resolved, closed
- Minor: how many open, resolved, closed
- Cosmetic: how many open, resolved, closed

**Defects by Status:**
- Open: defects not yet worked on
- In Progress: defects being worked on
- Resolved: defects fixed but not yet verified
- Closed: defects verified and closed
- Rejected: defects rejected (not a defect or duplicate)

**Actual Progress vs Plan:**
- Planned timeline: when to start, when to finish
- Actual timeline: when started, when finished (or current progress)
- Deviation: how many days/weeks deviation from plan

### 4. Fill SIT Report Template

Fill each section of 02_SIT_REPORT.md template with real project data:

**1. Introduction**
- SIT Report purpose: report System Integration Test results
- Scope: modules/features tested
- Period: start date to end date
- References: Test Plan, requirement documents

**2. Executive Summary**
- Total test cases: how many test cases planned
- Test cases executed: how many have been executed
- Pass: how many PASS
- Fail: how many FAIL
- Blocked: how many BLOCKED
- Skipped: how many SKIPPED
- Pass rate: (PASS / executed) × 100%

**3. Requirement Coverage**
- Total requirements: how many requirements to be tested
- Requirements tested: how many requirements have been tested
- Coverage: (requirements tested / total requirements) × 100%

**4. Defect Summary**
- Total defects: how many defects found
- Defects by severity: Critical, Major, Minor, Cosmetic (open/resolved/closed)
- Defects by status: Open, In Progress, Resolved, Closed, Rejected
- Defect density: defects per module/feature

**5. Actual Progress vs Plan**
- Planned timeline: when to start, when to finish
- Actual timeline: current progress
- Deviation: how many days/weeks deviation

**6. GO/NO-GO Recommendation**
- Decision: GO (proceed to UAT) or NO-GO (delay or cancel)
- Conditions: what must be met before proceeding
- Decision basis: metrics + defects (must be traceable to data)

Correct recommendation examples:
- ✅ "GO: exit criteria met (0 open critical, pass rate 97%, coverage 95%)"
- ✅ "NO-GO: still have 2 open critical defects, pass rate 89%, need to fix first"

Incorrect recommendation examples:
- ❌ "Proceed" (no decision basis)
- ❌ "Done" (no metrics)

### 5. Fill Test Execution Summary Template

Fill each section of 05_TEST_EXECUTION_SUMMARY.md template with real project data:

**1. Executive Summary**
- Total test cases: how many test cases planned
- Test cases executed: how many have been executed
- Pass/Fail/Blocked/Skipped
- Pass rate

**2. Requirement Coverage**
- Total requirements
- Requirements tested
- Coverage %

**3. Defect Summary**
- Total defects
- Defects by severity
- Defects by status
- Defect density per module

**4. Actual Progress vs Plan**
- Planned timeline
- Actual timeline
- Deviation

**5. Recommendation**
- GO/NO-GO decision
- Conditions
- Decision basis (metrics + defects)

### 6. Verify Report

Ensure report contains:
- [ ] Correct test metrics (coverage, pass/fail, defects by severity/status)
- [ ] Actual progress vs plan
- [ ] GO/NO-GO recommendation traceable to data
- [ ] No fabricated numbers (all based on execution data)
- [ ] Separation of facts (numbers) from recommendations (GO/NO-GO)

### 7. Report Results

Provide concise report:
- Path of created SIT Report document
- Path of created Test Execution Summary document
- Key metrics: coverage, pass rate, defect count
- GO/NO-GO decision
- Blockers or fields needing confirmation

## Expected Output

- Complete SIT Report document following 02_SIT_REPORT.md template
- Complete Test Execution Summary document following 05_TEST_EXECUTION_SUMMARY.md template
- Correct test metrics traceable to execution data
- GO/NO-GO recommendation based on metrics + defects (not assumptions)
- Separation of facts (numbers) from recommendations (GO/NO-GO)

## Templates Used

This skill uses templates:
- **02_SIT_REPORT.md** — for SIT Report
- **05_TEST_EXECUTION_SUMMARY.md** — for Test Execution Summary
- **09_QATM.md** — for QATM standard (test case structure, execution status, bug lifecycle, metrics)

📄 [02_SIT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/02_SIT_REPORT.md) (v2.0)
📄 [05_TEST_EXECUTION_SUMMARY.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/05_TEST_EXECUTION_SUMMARY.md) (v2.0)
📄 [09_QATM.md](../../docs/templates/09_QATM.md) (v2.1 — in-repo copy)
📄 [QATM-COLUMNS.md](../../docs/templates/QATM-COLUMNS.md) — QATM per-column details (96 columns, 10 tabs)

See also [`docs/LINKS.md`](../../docs/LINKS.md) for dynamic link registry.

## QATM — Columns Read by This Skill (Input Data)

The test-reporting skill READS data from QATM as the source of truth. Here are the columns that must be understood:

### TC_Execution (Tab 3) — Source of Execution Metrics Data

| Column | Description | How to Calculate Metrics |
|--------|-------------|-------------------------|
| A-G | [AUTO] Sync from TC_Master | — |
| H-Z (date columns) | [INPUT] Status per run: `TODO`/`PASSED`/`FAILED`/`BLOCKED` | Pass rate = PASSED / Total × 100% |
| Z | [AUTO] Latest Status; FAILED > BLOCKED > IN PROGRESS > PASSED > TODO | Use directly |

### API_Execution (Tab 5) — Source of API Metrics Data

| Column | Description |
|--------|-------------|
| A-F | [AUTO] Sync from API_Master |
| G-Y (date columns) | [INPUT] Status per run |
| Z | [AUTO] Latest Status |

### BugReport (Tab 6) — Source of Defect Data (22 columns: A-V)

| Column | Header | Meaning for Reporting | How to Calculate Metrics |
|--------|--------|----------------------|-------------------------|
| A | Bug ID | Unique identifier | — |
| C | Priority | `Critical`/`High`/`Medium`/`Low` | Defects by severity = count per Priority |
| D | Status | `Open`/`In Progress`/`Fixed`/`Verified`/`Closed`/`Reopen`/`Won't Fix` | Defects by status = count per Status |
| E | Feature | Impacted feature | Defect density = defects per Feature |
| I | Environment | `Dev`/`Staging/UAT`/`Production` | Filter defects per env |
| M | Related TC_ID | Link to test case | Traceability defect → test case |

**Open Blocker:** Status Open/In Progress/Reopen/Fixed/Verified/In Progress VAPT/Done VAPT + Priority Critical/High/Medium. Target: 0 before production release.

### Summary (Tab 1) — Source of Dashboard KPIs

| Column | Meaning for Reporting |
|--------|----------------------|
| Pass Rate | (PASSED / Total) × 100% — use directly |
| Open Blocker | Bugs blocking release — target 0 |
| Prod Bugs | Bugs in Production |

### TC_Master (Tab 2) — Source of Coverage

| Column | Header | Meaning for Reporting |
|--------|--------|----------------------|
| B | SubModule | Coverage per submodule |
| C | TC_ID | Total test cases planned |
| D | Feature | Coverage per feature |
| E | Priority | Filter by priority |
| N | [AUTO] Test Level | Smoke vs Regression |

> **Complete details of all columns (with note sheet):** [`docs/templates/QATM-COLUMNS.md`](../../docs/templates/QATM-COLUMNS.md)

## Per-Field Details for 02_SIT_REPORT.md Template

Below are details for each field/section in the 02_SIT_REPORT.md template — what the field is, what to fill in, format/rules, and correct vs incorrect examples.

### Document Information (Header)

| Field | What to Fill | Format | Correct Example |
|-------|--------------|--------|-----------------|
| Document Number | Document identity | `SIT/[ProjectCode]/[Module]/[Year]` | `SIT/QA-PLATFORM/AI-REVIEW/2026` |
| Version | Document version | `1.0`, `1.1` | `1.0` |
| Testing Period | Testing range | `DD-MM-YYYY to DD-MM-YYYY` | `01-12-2026 to 05-12-2026` |
| Report Date | Report date | `DD-MM-YYYY` | `08-12-2026` |
| Status | SIT status | `PASS`, `CONDITIONAL`, `NOT PASS` | `PASS` |

### Section 1: Executive Summary

| Field | What to Fill | Format | Correct Example | Incorrect Example |
|-------|--------------|--------|-----------------|-------------------|
| Summary | SIT context | Period, environment, integrated components | `SIT for Login module conducted Dec 1-5, 2026 in Staging` | `SIT done` |
| Key Results | Metrics vs target table | Total TC, Execution Rate, Pass Rate, Open Blocker, Prod Bugs | Pass Rate 97% (target >= 95%) → PASS | — |
| Overall Status | PASS/CONDITIONAL/NOT PASS + reasons | Status + justification based on metrics | `PASS: Pass rate 97%, zero blocker` | `OK` |
| Main Highlights | Key numbers summary | Total executed, pass rate, total bugs, critical/high bugs | `45/45 executed, 97% pass, 3 bugs (0 critical)` | — |

### Section 2: SIT Objectives

| Field | What to Fill | Format |
|-------|--------------|--------|
| Testing Objectives | Integration objectives | Validate integration between components, data flow, API contracts, error handling |
| Success Criteria | When SIT PASS | Measurable checklist: Pass rate >= 95%, zero Critical/High blocker, all integration points working |

### Section 3: Testing Scope

| Field | What to Fill | Format |
|-------|--------------|--------|
| Internal Component Integration | Integrated components | Table: Component A, Component B, Integration Type, Test Coverage |
| Data Flow Scenarios | Data flows | Create/Read/Update/Delete flows |
| Error Handling | Errors tested | 400, 401, 403, 404, 500 |
| Out of Scope | What is NOT tested | External integration, Performance, Security, UI/UX |
| Test Environment | Environment details | URL, database, services, test data |

### Section 4: Test Execution Summary

| Field | What to Fill | Format | How to Calculate |
|-------|--------------|--------|------------------|
| Overall Statistics | Total, Executed, Passed, Failed, Blocked | Table: metric, count, percentage | From TC_Execution Latest Status |
| Execution per Component | Per component: total, passed, failed, blocked, pass rate | Table | Group by SubModule |
| Execution per Priority | Per priority: total, passed, failed, blocked, pass rate | Table | Group by Priority |
| Execution Timeline | Daily timeline | Day 1: Setup & Smoke, Day 2-3: Core, Day 4: Error, Day 5: Fix & Retest | — |

### Section 5: Bug Analysis

| Field | What to Fill | Format |
|-------|--------------|--------|
| Bug Summary | Total, Resolved, Open | From BugReport |
| Per Severity | Found, Resolved, Open per Critical/High/Medium/Low | Group by Priority |
| Blocker Status | Open Blocker, Prod Bugs | Target: 0 |
| Distribution per Component | Critical/High/Medium/Low per component | Group by SubModule + Priority |
| Critical & High Bugs | Details per bug | Bug ID, Severity, Status, Component, Description, Impact, Workaround, Resolution |

### Section 6: QATM Metrics

| Field | What to Fill | Format |
|-------|--------------|--------|
| QATM Spreadsheet URL | Sheet link | Full URL |
| Spreadsheet ID | Sheet ID | 44-character ID |
| Key Metrics | Pass Rate, Open Blocker, Prod Bugs, Execution Rate | From Summary tab |

### Section 7: Conclusions & Recommendations

| Field | What to Fill | Format | Correct Example | Incorrect Example |
|-------|--------------|--------|-----------------|-------------------|
| Conclusion | SIT results summary | 2-3 sentences | `SIT PASS: all integrations working, pass rate 97%, zero blocker` | `Done` |
| Recommendation | GO/NO-GO to UAT | GO or NO-GO + conditions | `GO: proceed to UAT as scheduled` or `NO-GO: fix 2 critical bugs first` | `Proceed` |
| Additional Notes | Additional information | Known issues, workarounds, lessons learned | `Bug MED-003 has workaround: refresh page` | — |

## Per-Field Details for 05_TEST_EXECUTION_SUMMARY.md Template

Below are details for each field/section in the 05_TEST_EXECUTION_SUMMARY.md template.

### Document Information (Header)

| Field | What to Fill | Format |
|-------|--------------|--------|
| Document Number | Identity | `TES/[ProjectCode]/[Module]/[Year]` |
| Version | Version | `1.0` |
| Testing Period | Range | `DD-MM-YYYY to DD-MM-YYYY` |
| Report Date | Date | `DD-MM-YYYY` |
| UAT Readiness | Status | `READY` or `NOT READY` |

### Executive Summary

| Field | What to Fill | Format | Correct Example | Incorrect Example |
|-------|--------------|--------|-----------------|-------------------|
| Overall Status | Completion, Pass Rate, UAT Readiness | 3 numbers + status | `100% complete, 97% pass, READY FOR UAT` | `OK` |
| Key Metrics | Total TC, Executed, Passed, Failed, Blocked, Bugs, Open Blocker, Prod Bugs | Table: metric, value, status | `Open Blocker: 0 → PASS` | — |
| UAT Readiness Decision | READY or NOT READY + criteria | Measurable checklist | `READY: pass rate 97% >= 95%, Open Blocker 0` | `READY` (no justification) |

### Test Execution Status

| Field | What to Fill | Format |
|-------|--------------|--------|
| Execution per Test Type | Functional (Web), Functional (Mobile), API, Integration | Table per type: total, executed, passed, failed, blocked, pass rate |
| Execution per Feature | Per feature | Table: total, executed, passed, failed, pass rate, status |
| Execution per Priority | Critical, High, Medium, Low | Table: total, executed, passed, failed, pass rate |

### Bug Summary

| Field | What to Fill | Format |
|-------|--------------|--------|
| Bug Statistics | Total, Resolved, Open | From BugReport |
| Distribution per Severity | Per Critical/High/Medium/Low: Total, Open, In Progress, Fixed, Verified, Closed | Group by Priority + Status |
| Distribution per Feature | Per feature: Critical/High/Medium/Low, Total, Open | Group by Feature + Priority |
| Critical & High Bugs | Details per bug + UAT impact | Bug ID, Severity, Status, Description, Impact, Resolution, UAT Impact |
| Bug Trend | Bug timeline | Date, New Bugs, Resolved, Open Cumulative + trend analysis |

### Environment Status

| Field | What to Fill | Format |
|-------|--------------|--------|
| Environment Readiness | Dev, Staging, UAT: URL, Status, Issues, Ready | Table per env |
| UAT Environment Checklist | Deployed, test data, test accounts, integration, infrastructure | Checklist |

### Outstanding Items

| Field | What to Fill | Format |
|-------|--------------|--------|
| Critical Items | What MUST be completed before UAT | Table: item, PIC, ETA, status |
| Non-Critical Items | Can defer to post-UAT | Table: item, PIC, target, notes |

### QATM Metrics

| Field | What to Fill | Format |
|-------|--------------|--------|
| QATM URL + ID | Sheet link | Full URL + 44-char ID |
| Key Metrics | Web/API/Mobile Pass Rate, Open Blocker, Prod Bugs, Execution Rate | Table: metric, value, target, status |
| Data Source | TC_Master, API_Master, BugReport count | Count per tab |

### Recommendation

| Field | What to Fill | Format | Correct Example |
|-------|--------------|--------|-----------------|
| Recommendation | GO/NO-GO + conditions | `READY FOR UAT` or `NOT READY` + metrics justification | `READY FOR UAT: pass rate 97%, 0 open blocker, environment stable` |

For filled report examples, see:
- [`examples/sit-report-contoh.md`](../../examples/sit-report-contoh.md)
- [`examples/execution-summary-contoh.md`](../../examples/execution-summary-contoh.md)

## Verification Steps

1. Ensure test metrics are correct (coverage, pass/fail, defects by severity/status)
2. Ensure actual progress vs plan is clear
3. Ensure GO/NO-GO recommendation is traceable to data (metrics + defects)
4. Ensure no fabricated numbers (all based on execution data)
5. Ensure separation of facts (numbers) from recommendations (GO/NO-GO)
6. Ensure no fabricated fields (if context is insufficient, ask user)

## Limitations

- This skill is an agent guide, not an automatic QA Platform worker
- This skill does not provide detailed Risk Matrix — that's a Phase 2 QA Platform feature
- This skill does not provide detailed Lesson Learned — that's a Phase 2 feature
- This skill does not provide dynamic QATM — that's a Phase 2 feature
- This skill does not provide closure report (template 06) — that's DEFERRED (not part of v1)
- This skill does not provide performance/security/regression reports — those are not part of v1
- This skill does not authorize GO/NO-GO decisions — final decision is with stakeholders
- This skill only uses existing QATM — not dynamic QATM (Phase 2)

## Final Report Format

```text
SIT Report: [document path]
Execution Summary: [document path]
Coverage: [X%]
Pass rate: [Y%]
Defects: [Z total, A critical, B major, C minor]
Progress: [actual vs plan]
Decision: [GO | NO-GO]
Blockers: [if any]
```

## Standards Enforced by This Skill

### ISTQB CTAL-TM Standards (Monitoring & Control)

**What standards:**
- Test reports must separate facts (execution result numbers) from recommendations (GO/NO-GO + conditions)
- GO/NO-GO recommendations must be based on metrics + defects (not assumptions)
- Test metrics must be traceable to execution data (not fabricated)
- Actual progress vs plan must be reported
- Defects must be reported by severity and status
- Requirement coverage must be calculated

**Sources:**
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager, chapter Monitoring & Control
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Confluence CTAL-TM materials: digitalperuri, space TEST, folder "Team Knowledge & Improvement"

**Verification steps:**
1. Check report separates facts (numbers) from recommendations (GO/NO-GO)
2. Check GO/NO-GO recommendation is based on metrics + defects (traceable)
3. Check test metrics are traceable to execution data (not fabricated)
4. Check actual progress vs plan is reported
5. Check defects are reported by severity and status
6. Check requirement coverage is calculated

### Test Reporting Metrics Standards

**What standards:**
- Requirement coverage: (requirements tested / total requirements) × 100%
- Pass rate: (PASS / executed) × 100%
- Defect density: defects per module/feature
- Defects by severity: Critical, Major, Minor, Cosmetic
- Defects by status: Open, In Progress, Resolved, Closed, Rejected
- Actual progress vs plan: deviation from timeline

**Sources:**
- ISTQB CTAL-TM Syllabus (2019) — chapter Monitoring & Control
- ISTQB CTFL Syllabus (2018) — chapter Test Measurement
- Existing QATM (QA Test Management) templates in internal repo

**Verification steps:**
1. Check requirement coverage is calculated correctly
2. Check pass rate is calculated correctly
3. Check defect density is calculated per module/feature
4. Check defects are reported by severity (Critical, Major, Minor, Cosmetic)
5. Check defects are reported by status (Open, In Progress, Resolved, Closed, Rejected)
6. Check actual progress vs plan is reported (deviation from timeline)

### qa-document-templates Standards

**What standards:**
- Documents must follow 02_SIT_REPORT.md and 05_TEST_EXECUTION_SUMMARY.md template formats (v2.0)
- English primary, technical terms in English
- PASS/FAIL and GO/NO-GO decisions remain in English

**Sources:**
- Template 02_SIT_REPORT.md in Samuelpangestu/qa-document-templates repo (v2.0)
- Template 05_TEST_EXECUTION_SUMMARY.md in Samuelpangestu/qa-document-templates repo (v2.0)

**Verification steps:**
1. Check documents follow templates 02 and 05 structure
2. Check English primary, technical terms in English
3. Check GO/NO-GO decisions in English

## References

This skill is adapted from:
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager, chapter Monitoring & Control
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level, chapter Test Measurement
- Confluence CTAL-TM materials: digitalperuri, space TEST, folder "Team Knowledge & Improvement"
- Existing QATM (QA Test Management) templates in internal repo
- Template 02_SIT_REPORT.md in Samuelpangestu/qa-document-templates repo (v2.0)
- Template 05_TEST_EXECUTION_SUMMARY.md in Samuelpangestu/qa-document-templates repo (v2.0)

## Confluence QA Documentation SOP

This skill aligns with Confluence QA SOP 1315209328:
- Test reports must separate facts (execution result numbers) from recommendations (GO/NO-GO + conditions)
- GO/NO-GO recommendations must be based on metrics + defects (not assumptions)
- Test metrics must be traceable to execution data (not fabricated)
- Actual progress vs plan must be reported
- Defects must be reported by severity and status
- Requirement coverage must be calculated

## Language Rules (Aligned with Confluence QA SOP 1315209328)

- Narrative sections (Executive Summary, Conclusions, Recommendations): English
- Technical terms (API, SLA, P95, Critical/High/Medium/Low, PASS/FAIL, GO/NO-GO): English
- Field names in tables: English
- Date format: DD-MM-YYYY

## Changelog

- **v1.1.0** (2026-12-13) - Phase 2 review fixes
  - Remove contradictory validated_by from frontmatter (status: Partial, awaiting Samuel validation)
  - Fix future date: 2026-12-24 → 2026-12-13
  - Fix broken example references: sit-report-example.md → sit-report-contoh.md, execution-summary-example.md → execution-summary-contoh.md
  - Add Confluence QA SOP 1315209328 alignment section
  - Add language rules section (aligned with Confluence QA SOP)
  - Add Changelog section
- **v1.0.0** (2026-12-08) - Initial version
