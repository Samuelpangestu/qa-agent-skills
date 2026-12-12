---
name: test-plan-doc
description: Generate test plan documents with predefined structure and templates.
version: 1.2.0
last_updated: 2026-12-12
status: Not validated by Samuel
priority: P1
---

# Test Plan Document Generator

Create a complete Test Plan document that follows ISTQB CTAL-TM standards using the 01_TEST_PLAN.md template. This skill fills the template with real project data, not just copying the format.

## Users

- QA Engineer (primary)
- QA Lead (reviewer)
- Other agents that need to create Test Plans

## When to Use

- When you need to create a new Test Plan from existing requirements
- When you need to fill a Test Plan template with specific project data
- When you need to ensure the Test Plan contains all necessary components
- When you need to verify the Test Plan follows ISTQB CTAL-TM standards

## When NOT to Use

- When you need to create QATM scenarios/test cases — use `qatm-content-generator`
- When you need to create Playwright automation scripts — use `qa-web-automation` or `qa-web-automation-peruri`
- When you need to create reports from QATM execution data — use `test-reporting`
- When you need to create UAT documents — use `uat-doc`
- When you need monitoring & control (not a document) — use `test-manager`

## Quick Start Guide — Minimum Viable Test Plan

**For small projects (< 10 test cases), use this minimal template (1-2 pages):**

```markdown
# TEST PLAN — [Project Name]

## 1. Objectives
- Verify [main feature] works according to requirements
- Ensure no critical/major defects are blocking

## 2. Scope
**In Scope:**
- [Feature 1]
- [Feature 2]

**Out of Scope:**
- [Features not tested + reasons]

## 3. Entry Criteria
- Requirements finalized and approved
- Test environment ready
- Test data available

## 4. Exit Criteria
- 0 open Critical defects
- Max 2 open Major defects
- Pass rate ≥ 95%
- All critical/high test cases executed

## 5. Test Cases
| ID | Feature | Scenario | Priority | Status |
|----|---------|----------|----------|--------|
| TC-001 | [Feature 1] | [Scenario 1] | Critical | [ ] |
| TC-002 | [Feature 1] | [Scenario 2] | High | [ ] |
| TC-003 | [Feature 2] | [Scenario 3] | High | [ ] |

## 6. Risks
| Risk | Mitigation |
|------|------------|
| [Risk 1] | [Mitigation 1] |

## 7. Timeline
- Start: [DD-MM-YYYY]
- End: [DD-MM-YYYY]
```

**When to use minimal vs full template (01_TEST_PLAN.md):**
- **Minimal (1-2 pages):** Small projects, < 10 test cases, short timeline (< 2 weeks), small team (1-2 QA)
- **Full (10+ pages):** Medium-large projects, > 10 test cases, long timeline, large team, many stakeholders

## Mandatory vs Optional Fields by Project Scale

### Small Projects (< 10 test cases)
**Mandatory (REQUIRED):**
- Testing objectives
- Scope (in scope & out of scope)
- Entry & exit criteria (measurable)
- Minimal test case list (ID, feature, scenario, priority)
- Timeline

**Optional (can skip):**
- Detailed testing approach
- Complete risk matrix
- Detailed defect management process
- Formal roles & responsibilities

### Medium Projects (10-50 test cases)
**Mandatory:**
- All small project fields +
- Testing approach (levels, types, techniques)
- Risks & mitigations
- Defect management process
- Roles & responsibilities

**Optional:**
- Detailed traceability matrix
- Performance/security testing plan (if not relevant)

### Large Projects (> 50 test cases)
**Mandatory:**
- All above fields +
- Complete traceability matrix (requirement → test case)
- Environment details
- Test data management
- Tool & automation strategy
- Communication plan

## Test Management — QATM or Manual Tracking?

**QATM (QA Test Management) is NOT mandatory for all projects.** Choose based on needs:

### Option 1: QATM (for medium-large projects)
**Suitable for:**
- Projects with > 50 test cases
- QA team > 3 people
- Need formal defect tracking
- Need stakeholder reporting
- Need automation integration

**Tools:**
- QATM Spreadsheet (Google Sheets)
- QA Dashboard
- Jira integration

### Option 2: Manual Tracking (for small projects)
**Suitable for:**
- Projects < 50 test cases
- QA team 1-2 people
- Short timeline (< 1 month)
- No need for formal reporting

**Simple tools:**
- **Simple spreadsheet** (Google Sheets / Excel):
  - Tab "Test Cases": ID, Feature, Scenario, Priority, Status
  - Tab "Execution": Date, Tester, Result, Notes
  - Tab "Defects": ID, Description, Severity, Status, Assigned To

**Minimal spreadsheet template:**
```
Sheet 1: Test Cases
| ID | Feature | Scenario | Priority | Status |
|----|---------|----------|----------|--------|
| TC-001 | Login | Successful login | Critical | TODO |

Sheet 2: Execution Log
| Date | Tester | TC_ID | Result | Notes |
|------|--------|-------|--------|-------|
| 02-12-2026 | [Name] | TC-001 | PASS | - |

Sheet 3: Defects
| ID | Description | Severity | Status | Assigned To |
|----|-------------|----------|--------|-------------|
| BUG-001 | [Description] | High | Open | [Name] |
```

### Option 3: No Tracking Tool (for very small projects)
**Suitable for:**
- Projects < 10 test cases
- Solo QA
- One-time testing
- No need for audit trail

**Tools:**
- Test Plan document (Markdown/Word) + manual checklist
- Screenshots as evidence
- Email/chat for defect communication

## Minimal Test Plan Example (Copy-Paste Ready)

**File: `test-plan-minimal.md`**
```markdown
# TEST PLAN — Demo Login App

## 1. Objectives
- Verify login feature works according to requirements
- Ensure no critical/major defects are blocking

## 2. Scope
**In Scope:**
- Login with valid credentials
- Login with invalid credentials
- Form validation (required fields)

**Out of Scope:**
- Registration (will be tested in next sprint)
- Forgot password (not in requirements yet)

## 3. Entry Criteria
- Requirements finalized and approved
- Test environment ready (localhost:3000)
- Test data available (admin/password123)

## 4. Exit Criteria
- 0 open Critical defects
- Max 2 open Major defects
- Pass rate ≥ 95%
- All 4 test cases executed

## 5. Test Cases
| ID | Feature | Scenario | Priority | Status |
|----|---------|----------|----------|--------|
| TC-001 | Login | Successful login with valid credentials | Critical | [ ] |
| TC-002 | Login | Failed login with wrong username | High | [ ] |
| TC-003 | Login | Failed login with wrong password | High | [ ] |
| TC-004 | Login | Failed login with empty credentials | Medium | [ ] |

## 6. Risks
| Risk | Mitigation |
|------|------------|
| Server not running during test | Use webServer config in Playwright |

## 7. Timeline
- Start: 02-12-2026
- End: 03-12-2026
```

## Required Input

- Requirement document or user stories to be tested
- Testing scope: modules, features, requirements to be tested (and NOT tested)
- Testing schedule and timeline
- Available resources (QA, environment, tools)
- Known risks and mitigations
- Measurable entry and exit criteria
- Involved stakeholders (QA Lead, PM, developers, business users)

## Workflow

### 1. Understand Project Context

**Read and understand:**
- Requirement document or user stories
- Requested testing scope
- Schedule and timeline
- Available resources
- Known risks

**Reading order:**
1. Requirement document first
2. Testing scope
3. Schedule and timeline
4. Available resources
5. Known risks

**If context is insufficient:**
- Ask user for unclear requirements
- Ask user for unclear scope
- Mark fields as `[Needs confirmation]` — do not fabricate

### 2. Read Template

Download and read the Test Plan template:
- URL: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md
- See also: docs/LINKS.md for dynamic link registry

**Important:** The 01_TEST_PLAN.md template is in Bahasa Indonesia (with English technical terms). This is intentional — the template follows the organization's standard. When filling the template, use Bahasa Indonesia for narrative sections and English for technical terms, PASS/FAIL, and GO/NO-GO decisions.

**Language rules (aligned with Confluence QA SOP 1315209328):**
- Narrative sections (Purpose, Scope Description, Business Value, Risk descriptions): **Bahasa Indonesia**
- Technical terms (API, SLA, P95, RBAC, Critical/High/Medium/Low, PASS/FAIL, GO/NO-GO): **English**
- Field names in tables: **English** (matching the Per-Field Details below)
- Example values in Per-Field Details: **English** (for consistency with field names and technical terms)
- Date format: **DD-MM-YYYY** (e.g., 12-12-2026) — consistent across all sections

### 3. Fill Template

Fill each template section with real project data:

**1. Introduction**
- Testing objectives: what to achieve (e.g., verify functional requirements, ensure no critical defects)
- Scope: what is tested and what is NOT tested (with reasons)
- References: requirement documents, user stories, acceptance criteria

**2. Testing Approach**
- Levels: unit, integration, system, acceptance
- Types: functional, non-functional, regression
- Techniques: black-box, white-box, experience-based
- Traceability: requirement → module → scenario (ensure every requirement has test cases)

**3. Schedule and Estimates**
- When to start, when to finish
- Required resources (number of QA, effort per module)
- Milestones and deliverables

**4. Test Environment**
- Environment: development, staging, production
- Test data: source, volume, characteristics
- Tools: test management, automation, defect tracking

**5. Entry and Exit Criteria**
- Entry criteria: when testing can start (must be measurable)
  - Example: "Requirements finalized, staging environment ready, test data available"
- Exit criteria: when testing is considered complete (must be measurable)
  - Example: "0 open critical, max 3 open major, pass rate ≥ 95%, coverage ≥ 90%"

**6. Risks and Mitigations**
- Identify risks (likelihood × impact)
- Prioritize high risks
- Mitigation plan for each risk
- Risk-based testing: high risk = test earlier and more thoroughly

**7. Defect Management**
- How defects are recorded (template, mandatory fields)
- How defects are prioritized (severity, priority)
- How defects are followed up (assign, fix, verify, close)
- SLA for each severity

**8. Roles and Responsibilities**
- Who does what (QA Lead, QA Engineer, PM, developers, business users)

### 4. Verify Document

Ensure Test Plan contains:
- [ ] Clear testing objectives
- [ ] Clear scope (what is tested and NOT tested)
- [ ] Traceability requirement → module → scenario
- [ ] Measurable entry and exit criteria
- [ ] Risks and mitigations
- [ ] Defect management process
- [ ] Roles and responsibilities

### 5. Report Results

Provide concise report:
- Path of created Test Plan document
- Number of requirements covered
- Number of test cases planned
- Entry and exit criteria established
- High risks identified
- Blockers or fields needing confirmation

## Expected Output

- Complete Test Plan document following 01_TEST_PLAN.md template
- Test Plan contains all ISTQB CTAL-TM components
- Measurable entry and exit criteria (not just "ready to test")
- Clear traceability requirement → module → scenario
- Identified risks and mitigations
- Document ready for stakeholder review

## Templates Used

This skill uses the **01_TEST_PLAN.md** template:

📄 [01_TEST_PLAN.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md) (v2.0)

See also [`docs/LINKS.md`](../../docs/LINKS.md) for dynamic link registry.

## Per-Field Details for 01_TEST_PLAN.md Template

Below are details for each field/section in the 01_TEST_PLAN.md template — what the field is, what to fill in, format/rules, and correct vs incorrect examples.

### Document Information (Header)

| Field | What It Is | What to Fill | Format / Rules | Correct Example | Incorrect Example |
|-------|------------|--------------|----------------|-----------------|-------------------|
| Document Number | Document ID | Document identity | `TP/[ProjectCode]/[Module]/[Year]` | `TP/QA-PLATFORM/AI-REVIEW/2026` | `Test Plan 1` |
| Version | Document version | Version number, increments on major revision | `1.0`, `1.1`, `2.0` | `1.0` | `final`, `latest` |
| Date | Creation date | When document was created | `DD-MM-YYYY` | `08-12-2026` | `December 2026` |
| Status | Approval status | Position in review workflow | `Draft`, `Review`, `Approved` | `Draft` | `OK`, `Done` |
| Classification | Document classification | Always `Internal` | `Internal` | `Internal` | `Public` |

### Change History

| Field | What to Fill | Format |
|-------|--------------|--------|
| Version | Changed version | `1.0`, `1.1` |
| Date | Change date | `DD-MM-YYYY` |
| Change | Brief description | `Initial document`, `Add scope feature X` |
| By | Change author name | `QA Team`, individual name |

### Approvals

| Field | What to Fill | Format |
|-------|--------------|--------|
| Role | Signer role | `QA Lead`, `Project Manager`, `Technical Lead` |
| Name | Signer name | Full name |
| Date | Signature date | `DD-MM-YYYY` |
| Signature | Signature (can be digital) | — |

### Section 1: Introduction

| Field | What It Is | What to Fill | Format | Correct Example | Incorrect Example |
|-------|------------|--------------|--------|-----------------|-------------------|
| Purpose | Purpose of Test Plan document | What to achieve + project/module context | 2-3 sentences: which module, in which project | `This document outlines the testing plan for the Login module in the QA Platform project` | `Test Plan Document` |
| Project Structure | Project hierarchy | Project → Module → SubModule → Feature | Tree diagram | `Project: QA Platform → Module: AI Review → SubModule: 1.1 - Code Review` | — |
| Scope Description | Description of submodule function | What this submodule does | 2-3 sentences | `This submodule handles user login and authentication...` | `Login module` |
| Business Value | Business value | Business benefits of this submodule | 1-2 sentences | `Ensures only authenticated users can access the system` | `Important` |
| Key Features | Feature list | Features in submodule | Bullet list: name + brief description | `Login - User authentication with email/password` | `Login, Register` (no description) |

### Section 2: Testing Strategy

| Field | What It Is | What to Fill | Format | Correct Example | Incorrect Example |
|-------|------------|--------------|--------|-----------------|-------------------|
| Test Levels | Testing levels | Unit, Integration, System, UAT | Per level: responsibility, target coverage, tools | `Unit Testing: Developer, 80% min, Jest` | `All levels` |
| Testing Types | Testing types | Functional, Performance, Security, Regression | Per type: scope, tools, frequency | `Functional: Positive/Negative/Boundary` | `Functional testing` |
| Automation | Automation strategy (optional) | Tool, target coverage, scope | Per platform: tool, target, scope | `Web: Playwright, 60% coverage, critical path` | `Automated` |
| Performance SLA | Performance targets | P95 response time + error rate per API category | Table: category, P95, error rate, priority | `Critical API: P95 < 1500ms, Error < 0.1%` | `Fast` |

### Section 3: Testing Scope

| Field | What It Is | What to Fill | Format | Correct Example | Incorrect Example |
|-------|------------|--------------|--------|-----------------|-------------------|
| In Scope | Features to be tested | List of features + sub-features + priority + test type | Table: No, Feature, Sub-Feature, Priority, Test Type | `Login, Login with email, Critical, Functional` | `All features` |
| RBAC Roles | Roles to be tested | User roles to be tested | Checklist: Super Admin, Admin, User, Guest | `[x] Admin, [x] User` | — |
| Environments | Environments to use | Dev, Staging, Production | Checklist | `[x] Staging` | — |
| Out of Scope | What is NOT tested | Features + reasons | Table: Feature, Reason | `Payment, not yet implemented` | `None` |

### Section 4: Test Environment

| Field | What to Fill | Format |
|-------|--------------|--------|
| Environment | Environment name | `Development`, `Staging`, `Production` |
| URL | Environment URL | Full URL |
| Database | Database name + version | `PostgreSQL 15` |
| Services | List of services + versions | `Auth Service v2.1` |
| Test Data | Location/description of test data | `Seed data from /tests/fixtures folder` |

### Section 5: Testing Schedule

| Field | What to Fill | Format |
|-------|--------------|--------|
| Start Date | When testing starts | `DD-MM-YYYY` |
| End Date | When testing ends | `DD-MM-YYYY` |
| Milestone | Testing phases + dates | Per milestone: description, date, deliverable |
| Resources | Required resources | Number of QA, effort per module |

### Section 6: QATM Integration

| Field | What to Fill | Format |
|-------|--------------|--------|
| QATM Spreadsheet URL | Link to QATM sheet | Full Google Sheets URL |
| Spreadsheet ID | Spreadsheet ID | 44-character ID |
| Dashboard URL | QA Dashboard link | URL if registered |
| Tab Sheet Name | Tab name in QATM | `[MODULE]-[SUBMODULE]` |

### Section 7: Entry & Exit Criteria

| Field | What It Is | What to Fill | Format | Correct Example | Incorrect Example |
|-------|------------|--------------|--------|-----------------|-------------------|
| Entry Criteria | When testing can start | Conditions that must be met BEFORE testing | Measurable checklist | `[x] Requirements finalized, [x] Staging environment ready` | `Ready to test` |
| Exit Criteria | When testing is considered complete | Conditions that must be met for testing to be complete | Measurable checklist with numbers | `[x] 0 open Critical, [x] Pass rate >= 95%` | `Testing done` |

### Section 8: Defect Management

| Field | What to Fill | Format |
|-------|--------------|--------|
| Defect Workflow | Defect flow | `Open → In Progress → Fixed → Verified → Closed` |
| Severity Classification | Severity classification | `Critical/High/Medium/Low` + definition per level |
| Defect Template | Mandatory defect fields | Bug ID, Type, Priority, Status, Steps, Expected/Actual |
| SLA per Severity | Fix time targets | Critical: 1 day, High: 3 days, Medium: 7 days |

### Section 9: Risk Management

| Field | What to Fill | Format |
|-------|--------------|--------|
| Risk | Risk description | Specific sentence |
| Probability | Likelihood of occurrence | `High`, `Medium`, `Low` |
| Impact | Impact if occurs | `High`, `Medium`, `Low` |
| Mitigation | Handling plan | Actionable sentence |

### Section 10: References

| Field | What to Fill | Format |
|-------|--------------|--------|
| Related Documents | Referenced documents | Name + link: PRD, SIT Report, UAT Report, QATM |
| Standards | Standards used | ISTQB, OWASP, WCAG + link |
| Glossary | Term list | Term + definition |

For filled Test Plan examples, see [`examples/test-plan-contoh.md`](../../examples/test-plan-contoh.md).
> **Note:** `examples/test-plan-contoh.md` uses the old v1 template structure and has not been updated to v2.0. For correct structure, follow the `01_TEST_PLAN.md` template (v2.0) and Per-Field Details above.

## Verification Steps

1. Ensure Test Plan contains all components: objectives, scope, approach, schedule, environment, entry/exit criteria, risks, defect management, roles
2. Ensure entry and exit criteria are measurable (e.g., "0 open Critical", "pass rate ≥ 95%")
3. Ensure traceability requirement → module → scenario is clear
4. Ensure risks and mitigations are identified
5. Ensure no fields are fabricated (if context is insufficient, ask user)

## Limitations

- This skill is an agent guide, not an automatic QA Platform worker
- This skill does not provide detailed Risk Matrix (likelihood × impact, 3×3 matrix) — that's a Phase 2 QA Platform feature
- This skill does not provide detailed Lesson Learned — that's a Phase 2 feature
- This skill does not provide dynamic QATM — that's a Phase 2 feature
- This skill does not provide closure report — that's DEFERRED (not part of v1)
- This skill does not authorize GO/NO-GO decisions — final decision is with stakeholders

## Final Report Format

```text
Test Plan: [document path]
Requirements covered: [X requirements]
Test cases planned: [Y test cases]
Entry criteria: [measurable, specific]
Exit criteria: [measurable, specific]
High risks: [Z risks identified]
Blockers: [if any]
```

## Standards Enforced by This Skill

### Confluence QA Documentation SOP

This skill aligns with the Confluence QA documentation SOP (page 1315209328 — "MULAI DI SINI — Panduan Dokumentasi QA"). Key alignment points:

- **One topic, one page:** Test Plan documents are created as standalone pages under the appropriate product folder, not duplicated across folders
- **Folder placement:** Test Plan documents go under Standards & Templates > Template/ (for generic templates) or under the specific product folder (for product-specific Test Plans)
- **Minimum content:** Every Test Plan must include: purpose, scope, audience, owner/PIC, status (Draft/Review/Approved), update date, source/Jira links
- **Visual requirements:** Workflows must include diagrams (Mermaid or tables), status matrices, and timelines as specified in the SOP
- **No fabrication:** Fields marked `[Needs confirmation]` must not be fabricated — this aligns with the SOP rule "Jangan mengarang status, tanggal, PIC, angka KPI atau bukti"
- **Evidence linking:** Test Plans must link to Jira tickets, MR/commits, and test evidence per SOP requirements

### ISTQB CTAL-TM Standards (Test Manager)

**What standards:**
- Test Plan must contain all ISTQB CTAL-TM components: objectives, scope, approach, schedule, environment, entry/exit criteria, risks, defect management, roles
- Entry and exit criteria must be measurable (not just "ready to test" or "testing done")
- Traceability requirement → module → scenario must be clear
- Risks must be identified and mitigated (risk-based testing)

**Sources:**
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Confluence CTAL-TM materials: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "ISTQB CTAL-TM Summary" (5,214 lines)

**Verification steps:**
1. Check Test Plan document contains all ISTQB CTAL-TM components (objectives, scope, approach, schedule, environment, entry/exit criteria, risks, defect management, roles)
2. Check entry and exit criteria are measurable (e.g., "0 open Critical", "pass rate ≥ 95%", "coverage ≥ 90%")
3. Check traceability requirement → module → scenario is clear (every requirement has test cases)
4. Check risks and mitigations are identified
5. Check no fields are fabricated (if context is insufficient, ask user)

### qa-document-templates Standards

**What standards:**
- Documents must follow 01_TEST_PLAN.md template format (v2.0)
- English primary, technical terms in English
- PASS/FAIL and GO/NO-GO decisions remain in English

**Sources:**
- Template 01_TEST_PLAN.md in Samuelpangestu/qa-document-templates repo (v2.0)

**Verification steps:**
1. Check document follows 01_TEST_PLAN.md structure
2. Check English primary, technical terms in English
3. Check PASS/FAIL and GO/NO-GO decisions in English

## References

This skill is adapted from:
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Confluence CTAL-TM materials: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "ISTQB CTAL-TM Summary" (5,214 lines)
- [fugazi/test-automation-skills-agents](https://github.com/fugazi/test-automation-skills-agents) (MIT) — qa-manual-istqb skill
- [github/awesome-copilot](https://github.com/github/awesome-copilot) — breakdown-breakdown-test skill (9,269 installs)
- Template 01_TEST_PLAN.md in Samuelpangestu/qa-document-templates repo (v2.0)
