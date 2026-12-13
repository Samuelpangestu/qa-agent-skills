---
name: test-manager
description: Plan, monitor, and control testing (scope, schedule, risks, defects, GO/NO-GO) according to ISTQB CTAL-TM, with evidence-based trustworthy decisions.
version: 1.1.0
last_updated: 2026-12-13
status: PASS
validated_by: Samuel
validated_date: 2026-12-13
---

# Test Manager

Plan, monitor, and control testing according to ISTQB CTAL-TM. The real product of a test manager is not the test plan itself, but **trustworthy decisions** based on evidence.

## When to Use

- When you need to plan testing from scratch (Test Plan)
- When you need to monitor testing progress and compare actual vs planned
- When you need to control testing: re-prioritize when risks become issues, defect management, GO/NO-GO decisions
- When you need to create monitoring & control reports
- When you need to archive testing results (completion)

## When NOT to Use

This skill is **NOT** a QATM scenario generator. This skill **reads** QATM data for monitoring reports, but **does not generate** TC_Master or API_Master rows to QATM. If you need to:

- **Generate scenarios into QATM rows** (fill TC_Master, API_Master): use skill `qatm-content-generator` (10th skill, being developed separately)
- **Generate Playwright scripts from scenarios**: use `qa-web-automation` or `qa-web-automation-peruri`
- **Generate reports from existing QATM data**: use `test-reporting`

## Required Input

- Requirements or acceptance criteria to be tested
- Testing scope: modules, features, requirements to be tested (and NOT tested)
- Testing schedule and timeline
- Available resources (QA, environment, tools)
- Known risks and mitigations
- Test execution data (for monitoring & control)
- Defect list (for monitoring & control)

## Workflow

### 1. Understand Project Context

- Read requirements or acceptance criteria
- Identify stakeholders and roles (QA Lead, PM, developer, business user)
- Understand testing environment (environment, test data, tools)
- Identify constraints and assumptions

### 2. Test Planning

Create a Test Plan containing:

**Testing Objectives:**
- What to achieve (e.g., verify functional requirements, ensure no critical defects)

**Scope:**
- What is tested (modules, features, requirements)
- What is NOT tested (and why)

**Testing Approach:**
- Levels: unit, integration, system, acceptance
- Types: functional, non-functional, regression
- Techniques: black-box, white-box, experience-based

**Schedule and Estimates:**
- When to start, when to finish
- Required resources (number of QA, effort per module)
- Milestones and deliverables

**Testing Environment:**
- Environment: development, staging, production
- Test data: source, volume, characteristics
- Tools: test management, automation, defect tracking

**Entry and Exit Criteria:**
- Entry: when testing can start (requirements finalized, environment ready, test data available, test cases approved)
- Exit: when testing is considered complete (0 open critical, pass rate ≥ 95%, coverage ≥ 90%)

**Risks and Mitigations:**
- Identify risks (likelihood × impact)
- Prioritize high risks
- Mitigation plan for each risk
- Risk-based testing: high risk = test earlier and more thoroughly

**Defect Management:**
- How defects are recorded (template, mandatory fields)
- How defects are prioritized (severity, priority)
- How defects are followed up (assign, fix, verify, close)
- SLA for each severity

**Roles and Responsibilities:**
- Who does what (QA Lead, QA Engineer, PM, developer, business user)

### 3. Monitoring and Control

Monitor testing progress periodically:

**Execution Progress:**
- Total test cases executed
- Pass/fail/blocked/skipped
- Actual progress vs planned (timeline)

**Defects:**
- Number of defects by severity and status
- Defect trend (increasing or decreasing)
- Defect density per module/feature

**Risks:**
- Risks that have become issues
- Impact of issues on testing
- Re-prioritization of testing

**Reported Metrics:**
- Requirement coverage (% of requirements that have test cases)
- Pass rate (% of test cases that pass from total executed)
- Defect density (defects per module/feature)
- Defects by severity and status
- Actual progress vs planned (timeline)

### 4. GO/NO-GO Decision

Make decisions based on evidence:

**GO (proceed to next phase):**
- Exit criteria met
- 0 open critical defects
- Pass rate ≥ 95%
- Requirement coverage ≥ 90%
- Stakeholder approval

**NO-GO (delay or cancel):**
- Exit criteria not met
- Open critical defects exist
- Pass rate < 95%
- Requirement coverage < 90%
- High risks not yet mitigated

### 5. Completion

Archive testing results:
- Final Test Plan
- Test cases and execution results
- Defect report
- Monitoring & control report
- Lessons learned (for Phase 2)

## Expected Output

- Complete Test Plan following ISTQB CTAL-TM
- Monitoring & control report comparing actual vs planned
- Evidence-based trustworthy GO/NO-GO decisions
- Complete archive of testing results

## Templates Used

This skill uses template **01_TEST_PLAN.md** for Test Plan documents, and **reads** **09_QATM.md** for monitoring & control data. This skill does NOT generate new rows to QATM.

📄 [01_TEST_PLAN.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md) (v2.0)
📄 [09_QATM.md](../../docs/templates/09_QATM.md) (v2.1 — in-repo copy, read for monitoring)
📄 [QATM-COLUMNS.md](../../docs/templates/QATM-COLUMNS.md) — QATM per-column details (96 columns, 10 tabs)

See also [`docs/LINKS.md`](../../docs/LINKS.md) for dynamic link registry.

## QATM — Columns Used by This Skill

The test-manager skill uses QATM for monitoring & control. The following columns must be understood when reading/filling QATM:

### TC_Master (Tab 2) — Test Case Definition (16 columns: A-P)

| Column | Header | What to Fill | Format |
|--------|--------|--------------|--------|
| B | SubModule | Smallest standalone unit; 3rd level hierarchy | `1.1`, `Talenta` |
| C | TC_ID | Unique identifier; do not change | `TC001`, `TC-LOGIN-001` |
| D | Feature | Feature/page name | Free text, consistent |
| E | Priority | Urgency + release impact | `Critical`/`High`/`Medium`/`Low`/`Lowest` |
| F | Platform | Target platform | `Web`/`Mobile`/`Web & Mobile` |
| G | Test Type | Scenario category | `Positive`/`Negative`/`Edge Case` |
| H | Automated | Automation status | `Automated`/`To Do`/`Manual`/`Cannot be Automated` |
| I | Version | App version when TC created | `v1.0`, `v2.3` |
| J | Role (RBAC) | User role | `Admin`/`Super Admin`/`User`/`Viewer`/`Operator`/`Supervisor`/`Guest` |
| K | Scenario | Scenario title | `[Role] Successfully [Verb] [Object]` or `[Role] Failed to [Verb] [Object] with [Condition]` |
| L | Steps / Gherkin | BDD steps | Given-When-Then |
| M | Expected Result | Specific & measurable assertion | `User sees success message: Account created` |
| N | [AUTO] Test Level | Auto from Priority | `Smoke` (Critical/High/Medium), `Regression` (Low/Lowest) |
| O | Requirement ID | RTM link | `REQ-AUTH-001` |
| P | Requirement Desc | Requirement description | Optional |

### TC_Execution (Tab 3) — Execution Log

| Column | Description |
|--------|-------------|
| A-G | [AUTO] Sync from TC_Master; DO NOT edit |
| H-Z | [INPUT] Status per date: `TODO`/`PASSED`/`FAILED`/`BLOCKED` |
| Z | [AUTO] Latest Status: `FAILED > BLOCKED > IN PROGRESS > PASSED > TODO` |

### BugReport (Tab 6) — Defect Tracking (22 columns: A-V)

| Key Column | What to Fill | Format |
|------------|--------------|--------|
| A (Bug ID) | Unique identifier | `BUG-WEB-001`, `SQA-2026` |
| B (Type) | `Bug` or `Improvement` | Dropdown |
| C (Priority) | Business impact | `Critical`/`High`/`Medium`/`Low` |
| D (Status) | Lifecycle | `Open → In Progress → Fixed → Verified → Closed` |
| I (Environment) | Bug location | `Dev`/`Staging/UAT`/`Production` |
| J (Steps to Reproduce) | Repro steps; REQUIRED | Numbered list + test data |
| K/L (Expected/Actual) | Expectation vs reality | REQUIRED; both must be filled |

**Blocker definition:** Status Open/In Progress/Reopen/Fixed/Verified/In Progress VAPT/Done VAPT + Priority Critical/High/Medium. NOT blockers: Closed, Won't Fix.

### Summary (Tab 1) — KPI Dashboard

| Column | Meaning |
|--------|---------|
| Project | Project name |
| Module | Module name |
| Submodule | Comma-separated if >1 |
| QA Lead | QA Team Lead |
| PIC QA | QA Engineer |
| Pass Rate | Auto-calculated |
| Open Blocker | Bugs blocking release; target 0 |
| Prod Bugs | Bugs in Production |

> **Complete details of all columns (with sheet notes):** [`docs/templates/QATM-COLUMNS.md`](../../docs/templates/QATM-COLUMNS.md)

For filled Test Plan examples, see [`examples/test-plan-contoh.md`](../../examples/test-plan-contoh.md).

## Verification Steps

1. Ensure Test Plan contains all components: objectives, scope, approach, schedule, environment, entry/exit criteria, risks, defect management, roles
2. Ensure entry and exit criteria are measurable (e.g., "0 open Critical", "pass rate ≥ 95%")
3. Ensure GO/NO-GO decisions are based on metrics and evidence (not assumptions)
4. Ensure monitoring & control reports separate facts (numbers) from recommendations (GO/NO-GO)

## Limitations

- This skill is an agent guide, not an automatic QA Platform worker
- This skill does not provide detailed Risk Matrix (likelihood × impact, 3×3 matrix) — that's a Phase 2 QA Platform feature
- This skill does not provide detailed Lesson Learned — that's a Phase 2 feature
- This skill does not provide dynamic QATM — that's a Phase 2 feature
- This skill does not provide closure report — that's DEFERRED (not part of v1)
- This skill does not authorize GO/NO-GO decisions — final decision is with stakeholders

## Final Report Format

```text
Test Plan: [complete | needs revision]
Scope: [modules/features tested]
Entry Criteria: [met | not met]
Exit Criteria: [met | not met]
Progress: [X% test cases executed, Y% pass rate]
Defects: [Z open defects, by severity]
Risks: [high risks that became issues]
Recommendation: [GO | NO-GO] + conditions
Blockers: [if any]
```

## How to Understand Context

**Context sources to read:**
1. Requirements or acceptance criteria
2. Testing scope (modules, features, requirements)
3. Schedule and timeline
4. Available resources
5. Known risks
6. Test execution data (for monitoring)
7. Defect list (for monitoring)

**Reading order:**
1. Read requirements/acceptance criteria first
2. Read testing scope
3. Read schedule and timeline
4. Read available resources
5. Read known risks
6. Read test execution data (for monitoring)
7. Read defect list (for monitoring)

**If context is insufficient:**
- Ask user for unclear requirements
- Ask user for unclear scope
- Mark fields as `[Needs confirmation]` — do not fabricate

## Purpose of Each Field (in Test Plan)

| Field | Purpose | Correct Example | Incorrect Example |
|-------|---------|-----------------|-------------------|
| Objectives | Explain what to achieve | "Verify functional requirements of login module and ensure no critical defects" | "Test login module" |
| Scope | Explain what is and is not tested | "Login, register, and forgot password modules. Profile module NOT tested because not yet stable" | "All modules" |
| Entry criteria | Explain when testing can start | "Requirements finalized, staging environment ready, test data available" | "Ready to test" |
| Exit criteria | Explain when testing is considered complete | "0 open critical, max 3 open major, pass rate ≥ 95%" | "Testing done" |
| Risks | Explain risks and mitigations | "Risk: unstable environment. Mitigation: prepare backup environment" | "There are risks" |
| GO/NO-GO | Evidence-based decision | "GO: exit criteria met, 0 open critical, pass rate 97%" | "Proceed" |

## Standards Enforced by This Skill

### ISTQB CTAL-TM Standards (Test Manager)

**What standards:**
- Test Plan must contain all ISTQB CTAL-TM components: objectives, scope, approach, schedule, environment, entry/exit criteria, risks, defect management, roles
- Entry and exit criteria must be measurable (not just "ready to test" or "testing done")
- Traceability requirement → module → scenario must be clear
- Risks must be identified and mitigated (risk-based testing)
- Monitoring & control must compare actual vs planned
- GO/NO-GO decisions must be based on metrics + evidence (not assumptions)
- Reports must separate facts (numbers) from recommendations (GO/NO-GO)

**Sources:**
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Confluence CTAL-TM materials: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "ISTQB CTAL-TM Summary" (5,214 lines)
- `skills/senior-qa-manager/SKILL.md` in `qa-automation-agent` repo

**Verification steps:**
1. Check Test Plan contains all ISTQB CTAL-TM components (objectives, scope, approach, schedule, environment, entry/exit criteria, risks, defect management, roles)
2. Check entry and exit criteria are measurable (e.g., "0 open Critical", "pass rate ≥ 95%", "coverage ≥ 90%")
3. Check traceability requirement → module → scenario is clear
4. Check risks and mitigations are identified
5. Check GO/NO-GO decisions are based on metrics + evidence
6. Check reports separate facts (numbers) from recommendations

### Test Management Metrics Standards

**What standards:**
- Requirement coverage: (requirements tested / total requirements) × 100%
- Pass rate: (PASS / executed) × 100%
- Defect density: defects per module/feature
- Defects by severity: Critical, Major, Minor, Cosmetic
- Defects by status: Open, In Progress, Resolved, Closed, Rejected
- Actual progress vs planned: deviation from timeline

**Sources:**
- ISTQB CTAL-TM Syllabus (2019) — chapter Monitoring & Control
- ISTQB CTFL Syllabus (2018) — chapter Test Measurement

**Verification steps:**
1. Check requirement coverage is calculated correctly
2. Check pass rate is calculated correctly
3. Check defect density is calculated per module/feature
4. Check defects are reported by severity and status
5. Check actual progress vs planned is reported

## Rules Reference

This skill follows rules from `qa-agent-skills/rules/`:

| Rule ID | Category | Description |
|---------|----------|-------------|
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development standards — coverage criteria, priority mapping |
| [SCENARIO-GEN-002](../../rules/scenario-generation/prd-review-guidelines.md) | scenario-generation | PRD review guidelines — readiness assessment before test planning |
| [COMMIT-001](../../rules/commit-versioning/conventional-commit.md) | commit-versioning | Conventional commit format — versioning and release management |

**How to use:** When planning testing, ensure test scenarios follow SCENARIO-GEN-001 for coverage and priority. Use SCENARIO-GEN-002 to assess PRD readiness before planning.

## Confluence QA Documentation SOP

This skill aligns with Confluence QA SOP 1315209328:

- **One topic, one page:** Test management documents are created as standalone pages under the appropriate product folder
- **Minimum content:** Every test management report must include: purpose, scope, audience, owner/PIC, status, update date, source/Jira links
- **No fabrication:** Fields marked `[Needs confirmation]` must not be fabricated
- **Evidence linking:** Reports must link to Jira tickets, MR/commits, and test evidence
- **Visual requirements:** Workflows must include diagrams, status matrices, and timelines as specified in the SOP

## Language Rules (Aligned with Confluence QA SOP 1315209328)

- **English primary:** All skill content, test plans, and reports are in English
- **Technical terms:** ISTQB terms (GO/NO-GO, pass rate, defect density) remain in English
- **Confluence page titles:** May be in Indonesian (reference only, not translated)
- **No fabrication:** Never fabricate status, dates, PIC, KPI numbers, or evidence

## Changelog

### v1.1.0 (2026-12-13)
- Fix broken example reference (test-plan-example.md -> test-plan-contoh.md)
- Remove contradictory validated_by field
- Correct future date (2026-12-24 -> 2026-12-13)
- Add Confluence QA SOP 1315209328 alignment section
- Add language rules section
- Add Changelog section

### v1.0.0 (2026-12-10)
- Initial release: ISTQB CTAL-TM test management skill

## References

This skill is adapted from:
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Confluence CTAL-TM materials: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "ISTQB CTAL-TM Summary" (5,214 lines)
- `skills/senior-qa-manager/SKILL.md` in `qa-automation-agent` repo
