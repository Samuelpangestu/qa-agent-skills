---
name: uat-doc
description: Generate User Acceptance Test (UAT) documentation with predefined structure and templates.
version: 1.1.0
last_updated: 2026-12-13
status: PASS
priority: P2
validated_by: Samuel
validated_date: 2026-12-13
---

# UAT Document Generator

Create complete User Acceptance Test (UAT) documents and reports using the 03_UAT_REPORT.md template. UAT passes only when acceptance criteria are met — not when "already tested".

## When to Use

- When you need to create UAT documents from existing requirements
- When you need to fill a UAT Report template with specific project data
- When you need to create acceptance criteria per journey/feature
- When you need to create UAT scenarios that can be executed by business users
- When you need to create UAT reports with execution evidence and sign-off

## When NOT to Use

- When you need to generate QATM scenarios — use `qatm-content-generator`
- When you need to create a Test Plan — use `test-plan-doc`
- When you need to create a SIT Report — use `test-reporting`
- When you need monitoring & control — use `test-manager`
- When you need to review test code compliance — use `ai-review-compliance`

## Required Input

- Requirement document or user stories to be tested (source of truth)
- Acceptance criteria per journey/feature (if available)
- List of UAT scenarios to be executed
- Execution evidence (screenshots, logs, etc.)
- List of UAT defects + decisions
- Involved stakeholders (QA Lead, PM, business users)

## Workflow

### 1. Understand Business Context

**Read and understand:**
- Requirement document or user stories (source of truth)
- Acceptance criteria per journey/feature
- UAT scenarios to be executed
- Available execution evidence

**Reading order:**
1. Requirement document first (source of truth)
2. Acceptance criteria per journey/feature
3. UAT scenarios to be executed
4. Available execution evidence

**If context is insufficient:**
- Ask user for unclear requirements
- Ask user for unclear acceptance criteria
- Mark fields as `[Needs confirmation]` — do not fabricate

### 2. Read Template

Download and read the UAT Report template:
- URL: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/03_UAT_REPORT.md
- See also: docs/LINKS.md for dynamic link registry

### 3. Create Acceptance Criteria

For each journey/feature, create acceptance criteria that are:
- **Specific** — explains what is expected
- **Measurable** — can be verified (pass/fail)
- **Traceable** — can be traced back to requirements

Correct acceptance criteria examples:
- ✅ "User can login with valid username and password, and is redirected to dashboard"
- ✅ "System displays error message 'Username or password incorrect' when login fails"
- ✅ "User can add items to cart and total price updates automatically"

Incorrect acceptance criteria examples:
- ❌ "User can login" (too general, not measurable)
- ❌ "System works well" (not specific, not measurable)

### 4. Create UAT Scenarios

For each acceptance criteria, create UAT scenarios that:
- **Requirement-based** — each scenario MUST have `sourceQuote` verbatim from requirement document
- **Clear steps** — steps that can be executed by business users
- **Clear expected result** — expected result can be verified
- **Clear test data** — data needed to execute the scenario

**IMPORTANT:** Each scenario MUST have `sourceQuote` verbatim from requirement document. Do not fabricate requirements, UI elements, credentials, endpoints, limits, account roles, business rules, or success evidence.

### 5. Fill Template

Fill each template section with real project data:

**1. Introduction**
- UAT purpose: verify acceptance criteria per journey/feature
- Scope: journeys/features to be tested
- References: requirement documents, user stories, acceptance criteria

**2. Acceptance Criteria**
- List of acceptance criteria per journey/feature
- Each criteria must be specific, measurable, and traceable

**3. UAT Scenarios**
- List of UAT scenarios per journey/feature
- Each scenario must have sourceQuote verbatim from requirements
- Each scenario must have steps, expected result, and test data

**4. Execution Results**
- List of executed scenarios
- Status: PASS/FAIL/BLOCKED
- Execution evidence (screenshots, logs)
- Defects found (if any)

**5. UAT Defect List**
- List of defects found during UAT
- Severity and priority
- Status: open, in progress, resolved, closed
- Decision: whether defect is a blocker or not

**6. Sign-Off**
- Decision: UAT PASS or FAIL
- QA Lead: name, date, signature
- PM: name, date, signature
- Business: name, date, signature

### 6. Verify Document

Ensure UAT Report contains:
- [ ] Specific and measurable acceptance criteria per journey/feature
- [ ] UAT scenarios with sourceQuote verbatim from requirements
- [ ] Execution evidence (screenshots, logs)
- [ ] UAT defect list + decisions
- [ ] Stakeholder sign-off (QA Lead, PM, business)

### 7. Report Results

Provide concise report:
- Path of created UAT Report document
- Number of acceptance criteria
- Number of UAT scenarios
- Number of scenarios PASS/FAIL/BLOCKED
- Number of defects found
- Decision: UAT PASS or FAIL
- Blockers or fields needing confirmation

## Expected Output

- Complete UAT Report document following 03_UAT_REPORT.md template
- Specific and measurable acceptance criteria per journey/feature
- UAT scenarios with sourceQuote verbatim from requirements
- Clear execution evidence
- UAT defect list + decisions
- Stakeholder sign-off

## Templates Used

This skill uses the **03_UAT_REPORT.md** template:

📄 [03_UAT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/03_UAT_REPORT.md) (v2.0)

See also [`docs/LINKS.md`](../../docs/LINKS.md) for dynamic link registry.

## Per-Field Details for 03_UAT_REPORT.md Template

Below are details for each field/section in the 03_UAT_REPORT.md template — what the field is, what to fill in, format/rules, and correct vs incorrect examples.

### Document Information (Header)

| Field | What to Fill | Format | Correct Example |
|-------|--------------|--------|-----------------|
| Document Number | Document identity | `UAT/[ProjectCode]/[Module]/[Year]` | `UAT/QA-PLATFORM/AI-REVIEW/2026` |
| Version | Document version | `1.0`, `1.1` | `1.0` |
| UAT Period | UAT range | `DD-MM-YYYY to DD-MM-YYYY` | `08-12-2026 to 12-12-2026` |
| Report Date | Report date | `DD-MM-YYYY` | `15-12-2026` |
| Status | UAT status | `APPROVED`, `CONDITIONAL`, `REJECTED` | `APPROVED` |

### UAT Approvals

| Field | What to Fill | Format |
|-------|--------------|--------|
| Business Owner | Name + decision | `[x] Approved` or `[x] Rejected` |
| Product Manager | Name + decision | `[x] Approved` or `[x] Rejected` |
| Stakeholder | Name + decision | `[x] Approved` or `[x] Rejected` |

### Section 1: Introduction

| Field | What It Is | What to Fill | Format | Correct Example | Incorrect Example |
|-------|------------|--------------|--------|-----------------|-------------------|
| Document Purpose | Purpose of UAT report | Context: what, in which project, for what | 2-3 sentences | `This document records UAT results for Login module, ensuring features meet PRD before Production release` | `UAT Report` |
| UAT Objectives | Purpose of UAT itself | 3 objectives: PRD compliance, business flow validation, release readiness | 3 points with sub-bullets | `1. Ensure feature compliance with PRD - Validate all business requirements are met` | `UAT Testing` |
| UAT Participants | Who is involved | Role, Name, Responsibility | Table: Business Owner, Product Manager, End User Rep, QA Lead, QA Engineer | `Business Owner: [Name], Final approval` | — |

### Section 2: UAT Scope

| Field | What to Fill | Format | Correct Example |
|-------|--------------|--------|-----------------|
| In Scope | Features tested in UAT | Table: No, Feature, Sub-Feature, User Role, Priority | `Login, Login with email, Admin/User, Critical` |
| Business Flow | Business flows validated | Per flow: step 1, step 2, expected outcome | `Login Flow: 1. Open app, 2. Enter credentials, 3. Click Login → Enter dashboard` |
| User Roles | Roles to be tested | Checklist: Super Admin, Admin, User, Guest | `[x] Admin, [x] User` |
| Out of Scope | What is NOT included in UAT | Features + reasons | `Performance Testing - already covered in Perf Test Report` |

### Section 3: Execution Details

| Field | What to Fill | Format |
|-------|--------------|--------|
| Execution Period | Start date, end date, total days, number of sessions | Table |
| Environment | URL, database, VPN required | Table |
| Device & Browser | Hardware + software used | Table: type, model, OS version, resolution; software: browser, version |
| Test Accounts | Test accounts per role | Table: role, username, password, purpose |

### Section 4: UAT Risks

| Field | What to Fill | Format |
|-------|--------------|--------|
| Risk Assessment | UAT risks | Table: No, Risk Description, Probability, Impact, Mitigation |
| Example Risks | — | UAT failure (critical defects), Unstable environment, Requirement changes, Participant unavailable, PRD vs Implementation misalignment |

### Section 5: Entry & Exit Criteria

| Field | What It Is | What to Fill | Format | Correct Example | Incorrect Example |
|-------|------------|--------------|--------|-----------------|-------------------|
| Entry Criteria | When UAT can start | 6 conditions: development complete, SIT PASS, no critical blocker, test scenarios approved, environment ready, participants ready | Measurable checklist | `[x] SIT Report status = PASS, [x] Open Blocker = 0` | `Ready for UAT` |
| Exit Criteria (Mandatory) | When UAT APPROVED | 5 conditions: all scenarios executed, pass rate >= 95%, no critical blocker, medium/high bugs have workaround, stakeholder approval | Measurable checklist | `[x] Pass rate >= 95%, [x] Zero critical bugs open` | `UAT done` |
| Exit Criteria (Conditional) | Optional conditions | Low bugs can defer, max N low bugs open with approval | — | — |

### Section 6: Testing Results

| Field | What to Fill | Format |
|-------|--------------|--------|
| Overall Summary | Total, Executed, Passed, Failed, Blocked, Pass Rate | Table: metric, count, percentage |
| Results per Feature | Per feature: total, passed, failed, blocked, pass rate, status | Table |
| Results per Priority | Per priority: total, passed, failed, blocked, pass rate, status | Table |

### Section 7: Bug Summary

| Field | What to Fill | Format |
|-------|--------------|--------|
| Bug Statistics | Total, Resolved, Open | Table |
| Distribution per Severity | Per severity: found, resolved, open | Table |
| Distribution per Feature | Per feature: critical/high/medium/low, total, open | Table |
| Critical & High Bugs | Details per bug: ID, Severity, Status, Description, UAT Impact, Resolution | Per bug |

### Section 8: Feedback & Issues

| Field | What to Fill | Format |
|-------|--------------|--------|
| Positive Feedback | What went well | Bullet list |
| Issues & Concerns | Problems found | Bullet list + severity + action |
| Improvement Suggestions | Improvement suggestions | Bullet list + priority |

### Section 9: Conclusions & Decisions

| Field | What to Fill | Format | Correct Example | Incorrect Example |
|-------|--------------|--------|-----------------|-------------------|
| UAT Status | APPROVED / CONDITIONAL / REJECTED | Status + reasons based on metrics | `APPROVED: all acceptance criteria met, pass rate 98%, zero critical blocker` | `Done` |
| Conditions (if CONDITIONAL) | Conditions to be met | Checklist with PIC + deadline | `Bug MED-003 must be fixed before production release (PIC: John, ETA: 20-12-2026)` | — |
| Follow-up | Next steps | Action items with PIC + timeline | `Deploy to Production: 22-12-2026` | — |

### Section 10: Attachments

| Field | What to Fill | Format |
|-------|--------------|--------|
| Evidence | Screenshots, videos, logs | Link to drive/attachment |
| Related Documents | PRD, Test Plan, SIT Report, QATM | Link |
| Sign-off | Stakeholder signatures | Scan/photo/digital sign |

For filled UAT Report examples, see [`examples/uat-contoh.md`](../../examples/uat-contoh.md).
> **Note:** `examples/uat-contoh.md` uses the old v1 template structure and has not been updated to v2.0. For correct structure, follow the `03_UAT_REPORT.md` template (v2.0) and Per-Field Details above.

## Verification Steps

1. Ensure acceptance criteria per journey/feature are specific and measurable
2. Ensure each UAT scenario has sourceQuote verbatim from requirements
3. Ensure execution evidence is clear (screenshots, logs)
4. Ensure UAT defect list + decisions are clear
5. Ensure stakeholder sign-off is complete (QA Lead, PM, business)
6. Ensure no fields are fabricated (if context is insufficient, ask user)

## Limitations

- This skill is an agent guide, not an automatic QA Platform worker
- This skill does not provide detailed Risk Matrix — that's a Phase 2 QA Platform feature
- This skill does not provide detailed Lesson Learned — that's a Phase 2 feature
- This skill does not provide dynamic QATM — that's a Phase 2 feature
- This skill does not provide closure report — that's DEFERRED (not part of v1)
- This skill does not authorize UAT PASS/FAIL decisions — final decision is with stakeholders
- This skill does not authorize sign-off — sign-off must be done by authorized stakeholders

## Final Report Format

```text
UAT Report: [document path]
Acceptance criteria: [X criteria]
UAT scenarios: [Y scenarios]
Results: [Z PASS, A FAIL, B BLOCKED]
Defects: [C defects found]
Decision: [UAT PASS | UAT FAIL]
Blockers: [if any]
```

## Standards Enforced by This Skill

### Language Rules (Aligned with Confluence QA SOP 1315209328)

**What rules:**
- Narrative sections (Purpose, Scope Description, Business Value, Risk descriptions): **Bahasa Indonesia**
- Technical terms (API, SLA, P95, RBAC, Critical/High/Medium/Low, PASS/FAIL, GO/NO-GO): **English**
- Field names in tables: **English** (matching the Per-Field Details below)
- Example values in Per-Field Details: **English** (for consistency with field names and technical terms)
- Date format: **DD-MM-YYYY** (e.g., 13-12-2026) — consistent across all sections

**Why:** Consistency with Confluence QA SOP 1315209328 and test-plan-doc v1.2.0 language rules.

### Acceptance Criteria-Based UAT Standards

**What standards:**
- UAT must be based on acceptance criteria per journey/feature
- Acceptance criteria must be specific, measurable, and traceable to requirements
- Each UAT scenario MUST have sourceQuote verbatim from requirement document
- UAT passes only when acceptance criteria are met — not when "already tested"
- Do not fabricate requirements, UI elements, credentials, endpoints, limits, account roles, business rules, or success evidence

**Sources:**
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level, chapter Acceptance Testing
- `generate-uat` skill in `qa-automation-agent` repo (each scenario MUST have `sourceQuote` verbatim)
- Template 03_UAT_REPORT.md in Samuelpangestu/qa-document-templates repo (v2.0)

**Verification steps:**
1. Check each acceptance criteria is specific, measurable, and traceable to requirements
2. Check each UAT scenario has sourceQuote verbatim from requirement document
3. Check no fabrication of requirements, UI elements, credentials, endpoints, etc.
4. Check UAT PASS/FAIL decision is based on acceptance criteria (not "already tested")
5. Check stakeholder sign-off is complete (QA Lead, PM, business)

### qa-document-templates Standards

**What standards:**
- Documents must follow 03_UAT_REPORT.md template format (v2.0)
- English primary, technical terms in English
- PASS/FAIL and GO/NO-GO decisions remain in English

**Sources:**
- Template 03_UAT_REPORT.md in Samuelpangestu/qa-document-templates repo (v2.0)

**Verification steps:**
1. Check document follows 03_UAT_REPORT.md structure
2. Check English primary, technical terms in English
3. Check PASS/FAIL decisions in English

## References

This skill is adapted from:
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level, chapter Acceptance Testing
- `generate-uat` skill in `qa-automation-agent` repo (each scenario MUST have `sourceQuote` verbatim, no fabrication)
- Template 03_UAT_REPORT.md in Samuelpangestu/qa-document-templates repo (v2.0)
