---
name: product-knowledge
description: Guide for creating, maintaining, and organizing product knowledge documentation for QA/Peruri products in Confluence. Use when gathering product information, creating new documents, updating existing documents, or searching for existing product knowledge.
version: 1.1.1
author: QA Platform Team
last_updated: 2026-12-13
status: PARTIAL
priority: P2
---

# Product Knowledge Documentation

This skill guides agents to gather, organize, update, and place product knowledge so it's easily discoverable, has clear sources, and follows the Confluence Quality Assurance structure.

## When to Use / When to Use This Skill

- Gathering information about QA products/projects
- Creating new product knowledge documents
- Updating existing product knowledge documents
- Searching for existing product knowledge before creating new documents
- Ensuring documentation follows QA Confluence structure and standards

## When NOT to Use

- When you need to generate test code — use `qa-web-automation` or `qa-web-automation-peruri`
- When you need to generate QATM scenarios — use `qatm-content-generator`
- When you need to create Test Plans or test reports — use `test-plan-doc` or `test-reporting`
- When you need to review code compliance — use `ai-review-compliance`

## Core Principles

1. **One topic, one main page** — easy to find, no duplication
2. **Clear sources** — link to Jira, PRD, commits, and evidence
3. **Facts vs plans** — distinguish clearly, don't fabricate
4. **Security** — don't include credentials, tokens, OTP, customer data
5. **Verify structure** — guides and folders can change, always check latest
6. **Visuals required** — every document MUST have diagrams/visuals/matrices. Text alone is not enough. Readers must be able to understand architecture, flows, and component relationships from visuals without reading all text. Documents without diagrams/visuals are considered INCOMPLETE.

## Workflow

1. **Search Existing Documents** — Check Confluence for duplicates or related pages
2. **Choose Folder** — Determine location based on content type (Standards, Products, Test Results, etc.)
3. **Gather Information** — PRD, Jira, commit history, architecture diagrams
4. **Create Diagrams/Visuals** — Must have at least 1 diagram (archify, mermaid, or images)
5. **Write Document** — Follow appropriate template (Product Overview, Feature, Integration)
6. **Verify Structure** — Ensure 7 minimum fields are met
7. **Add References** — Links to Jira, PRD, commits, and evidence
8. **Report** — Notify team that documentation is ready

## Mandatory Flow Before Creating Pages

### 1. Search for Existing Documents

**Before creating new documents, MUST search:**

```
Search steps:
1. Search for titles, synonyms, product names, features, and Jira numbers in Confluence space
2. Check content and parent pages of candidates, including archives if relevant
3. If same page already exists:
   - Update that page, or
   - Add sections and links, or
   - Create child page if topic requires standalone document
4. Avoid cross-folder duplication
```

**Search examples:**
- Product names: "QA Platform", "Speed Agent", "Automation Portal"
- Features: "AI Review", "Test Generator", "Execution Dashboard"
- Jira numbers: "TEST-3452", "TEST-7409"
- Synonyms: "product documentation", "agent guide", "product knowledge"

### 2. Choose Folder Based on Content Type

**Placement map (VERIFY LATEST before choosing):**

| Folder | Content Type | Examples |
|--------|--------------|----------|
| **Standards & Templates** | Cross-product standards, guidelines, templates, reusable references | Guidelines, Templates, Skills |
| **Products & Projects** | Product/project information, application documentation, timelines | App Information, product branches |
| **Test Results & Reviews** | Execution results, reports, analysis, test reviews | Test Result, Test Result Review |
| **Releases, Incidents & Support** | Deployments, releases, incident RCA, troubleshooting | Deployment, RCA |
| **Team Knowledge & Improvement** | Lessons learned, retrospectives, sharing sessions, meeting notes, research | Lesson Learned, Meeting Notes |

**Classification rules:**
- Product-specific documents → appropriate product branch
- Cross-team SOPs and standards → Standards & Templates first
- Lessons learned → Team Knowledge & Improvement
- Test results and reports → Test Results & Reviews
- Releases and incidents → Releases, Incidents & Support
- QA Platform documents → trace Products & Projects, link epic TEST-3452

### 3. Check Parent and Subfolders

**Before choosing parent:**
- Check most specific subfolder
- Don't put regular documents in space root
- Read parent content and access boundaries
- Follow space instructions and organization rules
- Don't expand access or mass-move content without instructions

### 4. If Ambiguous, Request Guidance

If choice is still ambiguous:
- Check index/related pages and owner
- If cannot determine, **request guidance from owner**
- **Don't guess or create parallel folders**

## Information to Collect

When creating product knowledge, collect the following information:

### Identity and Purpose
- [ ] Product/project name
- [ ] Product purpose (why this product exists)
- [ ] Target audience (who uses it)
- [ ] Owner/PIC (if known)

### Business Context
- [ ] Problem being solved
- [ ] Value proposition
- [ ] Related stakeholders
- [ ] Priority and timeline

### Features and Capabilities
- [ ] List of main features
- [ ] Core functionality
- [ ] Integrations with other systems
- [ ] Limitations and constraints

### Architecture and Technical
- [ ] Technology stack
- [ ] Environments (staging, production)
- [ ] External dependencies
- [ ] Important configurations

### Main Flows
- [ ] Main user journey / workflow
- [ ] Actors/roles involved
- [ ] Decision points
- [ ] Error handling

### Data and State
- [ ] Main data models
- [ ] State transitions
- [ ] Data flows
- [ ] Storage and persistence

### Risks and Mitigations
- [ ] Technical risks
- [ ] Business risks
- [ ] Existing mitigations
- [ ] Known issues

### QA Scope
- [ ] Current test coverage
- [ ] Test strategy
- [ ] Testing environment
- [ ] Test data requirements

### Sources and Evidence
- [ ] Jira links (epic, story, task)
- [ ] PRD/requirements document links
- [ ] Repository/code links
- [ ] Deployment links
- [ ] Test result links
- [ ] Date and version of information
- [ ] Information status (Draft, In Review, Approved, Archived)

## Required Diagrams & Visuals

Every product knowledge document **MUST** include relevant diagrams/visuals/matrices. Text alone is not enough — readers must be able to understand architecture, flows, and component relationships from visuals.

### Diagram Mapping per Document Type

| Document Type | REQUIRED Diagrams (minimum) | REQUIRED Matrices (Confluence tables) |
|---|---|---|
| Product Overview | 1. Architecture diagram (components + integrations + boundaries) 2. User journey / main flow flowchart | Capability matrix (features × status/owner) |
| Feature Documentation | 1. Workflow flowchart OR sequence diagram of feature flow | Input/Output matrix + Error matrix |
| Integration Documentation | 1. Dataflow diagram (system A → B, format, protocol) 2. Sequence diagram of 1 representative flow | Endpoint matrix (method, URL, auth, rate limit) |
| Test Report / Review | 1. Test coverage visual (table + simple chart if data available) | Test results matrix (cases × status) |
| RCA / Incident | 1. Event timeline 2. Simple cause-effect / fishbone | Impact matrix |

### Diagram Rules

- Every diagram **MUST** have title + data source (where facts come from: repo, Jira, observation) + date
- **DO NOT** draw diagrams from guesses. If architecture/flow facts are not verified, write "not verified — diagram to follow" and DO NOT fabricate nodes/relationships
- If one page needs >3 diagrams, separate detailed diagrams to child pages and link them

### Diagram Creation Tools

**Primary — Archify** (trending repo tt-a1i/archify, Apache-2.0). Produces validated diagrams (architecture, workflow, sequence, dataflow, lifecycle, ERD, class, tree, timeline, waterfall) as standalone HTML + image export (PNG/SVG/WebM).
- Archify skill available at `~/.agents/skills/archify/SKILL.md`
- Run `node bin/archify.mjs finalize <type> <candidate.json> <output.html> --quality showcase --json`
- **MUST** pass Archify validation (finalize) before using diagram
- Export to PNG/SVG, then attach to Confluence page as image — Confluence CANNOT display Archify standalone HTML directly

**Fallback — Mermaid.** For simple diagrams that must remain editable in Confluence, write Mermaid (flowchart, sequenceDiagram, erDiagram, stateDiagram, classDiagram) in Mermaid code blocks on the page (Confluence Mermaid macro renders it). Use Mermaid when diagram is simple and team needs to edit it directly in Confluence.

**Matrices:** use regular Confluence tables (not images), so they're searchable and editable.

## Product Knowledge Document Templates

### Template 1: Product Overview

```markdown
# [Product Name] — Overview

**Status:** Draft | In Review | Approved | Archived  
**Owner:** [PIC/Team Name]  
**Last Updated:** YYYY-MM-DD  
**Version:** [version if any]

## Purpose

[Brief description of why this product exists and what problem it solves]

## Audience

[Who uses this product]

## Main Features

- Feature 1
- Feature 2
- Feature 3

## Architecture

[Technology stack, integrations, dependencies]

## Architecture Diagram

[Architecture diagram: components + integrations + boundaries]
_Source: [repo/Jira/observation] · Date: YYYY-MM-DD_

## Main Flow

[Main user journey or workflow]

## User Journey Diagram

[User journey / main flow flowchart]
_Source: [observation/Jira] · Date: YYYY-MM-DD_

## Environments

- **Staging:** [URL or access]
- **Production:** [URL or access]
- **Repository:** [repo link]

## QA Scope

- **Test Coverage:** [percentage or description]
- **Test Strategy:** [types of tests performed]
- **Test Environment:** [environment used]

## Risks and Known Issues

- Risk 1
- Known issue 1

## Related Sources

- **Jira Epic:** [TEST-XXXX]
- **PRD:** [document link]
- **Repository:** [repo link]
- **Deployment:** [deployment link]

## Notes

[Additional information, disclaimers, or important notes]
```

### Template 2: Feature Documentation

```markdown
# [Feature Name] — [Product Name]

**Status:** Draft | In Review | Approved  
**Owner:** [PIC/Team Name]  
**Last Updated:** YYYY-MM-DD  
**Jira:** [TEST-XXXX]

## Description

[What this feature does and why it's needed]

## User Stories

- As a [role], I want [action], so that [goal]

## Workflow

1. Step 1
2. Step 2
3. Step 3

## Workflow Diagram

[Workflow flowchart or sequence diagram]
_Source: [repo/Jira/observation] · Date: YYYY-MM-DD_

## Input/Output

**Input:**
- [Parameter 1]
- [Parameter 2]

**Output:**
- [Result 1]
- [Result 2]

## Validation and Error Handling

- **Validation:** [validation rules]
- **Errors:** [error types and messages]

## Dependencies

- [Dependency 1]
- [Dependency 2]

## Test Coverage

- **Unit Test:** [status]
- **Integration Test:** [status]
- **E2E Test:** [status]

## Screenshots/Demo

[Screenshots or demo link if available]

## Notes

[Additional information or limitations]
```

### Template 3: Integration Documentation

```markdown
# [System Name] Integration — [Product Name]

**Status:** Draft | Approved  
**Owner:** [PIC/Team Name]  
**Last Updated:** YYYY-MM-DD

## Overview

[Integration description and purpose]

## Related Systems

- **System A:** [description]
- **System B:** [description]

## Protocol and Format

- **Protocol:** REST API | GraphQL | gRPC | etc
- **Data Format:** JSON | XML | etc
- **Authentication:** [auth method]

## Dataflow Diagram

[Dataflow diagram: system A → B, format, protocol]
_Source: [repo/Jira/observation] · Date: YYYY-MM-DD_

## Sequence Diagram

[Sequence diagram of one representative flow]
_Source: [repo/Jira/observation] · Date: YYYY-MM-DD_

## Endpoints

### Endpoint 1

**Method:** POST  
**URL:** `/api/v1/endpoint`  
**Description:** [endpoint function]

**Request:**
```json
{
  "field1": "value1",
  "field2": "value2"
}
```

**Response:**
```json
{
  "status": "success",
  "data": {}
}
```

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| 400 | Bad Request | [description] |
| 401 | Unauthorized | [description] |
| 500 | Internal Error | [description] |

## Rate Limiting

- [Limit per minute/hour]
- [Quota per user]

## Testing

- **Test Environment:** [environment]
- **Test Data:** [how to get test data]
- **Test Cases:** [test cases link]

## Troubleshooting

[Common issues and solutions]

## Notes

[Additional information or limitations]
```

## Writing Rules

### Page Naming

**Correct patterns:**
- ✅ `[QA Platform] AI Speed Agent Guide`
- ✅ `[Product Name] Performance Test Report — 2026-12-07`
- ✅ `[Automation Portal] API Integration Guide`

**Avoid:**
- ❌ Generic titles like "Documentation" or "Info"
- ❌ Random numbers like "Doc 123"
- ❌ Repeated copies marked "final"

### Minimum Content for Every Document

Every document **MUST** include:

1. **Purpose** — why this document exists
2. **Scope** — what is and is not covered
3. **Audience** — who should read it
4. **Owner/PIC** — if known
5. **Status** — Draft, In Review, Approved, Archived
6. **Update date** — when last updated
7. **Source/Jira links** — references and evidence
8. **Diagram/visual/matrix** — required for the document type (Principle 6)

### Evidence and Verification

**For implementations and testing:**
- ✅ Include version/commit
- ✅ Include environment
- ✅ Include steps or scope
- ✅ Include execution time
- ✅ Include pass/fail/blocked results
- ✅ Include limitations
- ✅ Link to artifacts/evidence
- ❌ If not available, write "not verified"

**For plans/decisions:**
- ✅ Separate plans from approved decisions
- ✅ Include actions and responsible parties
- ✅ Include follow-ups
- ❌ Don't turn inferences into decisions

**For meetings/periodic reports:**
- ✅ Include date and context
- ✅ Update parent index if available
- ✅ Follow existing labels and templates

### Security and Privacy

**DO NOT include:**
- ❌ Passwords
- ❌ Tokens
- ❌ OTP
- ❌ Service account keys
- ❌ Customer data
- ❌ Other sensitive information

**Use:**
- ✅ Secure references (links to vault/secret manager)
- ✅ Sanitized summaries
- ✅ Dummy data examples
- ✅ Follow organization classification and access

### Distinguishing Facts from Inferences

**Facts (with evidence):**
- ✅ "Commit abc123 deployed to staging on 2026-12-07 10:00 WIB"
- ✅ "Test suite X has 95% coverage"
- ✅ "API endpoint /users returns 200 OK"

**Plans (not yet happened):**
- ✅ "Feature X is planned for release next week"
- ✅ "Database migration will happen next month"

**Inferences (conclusions from data):**
- ✅ "Based on logs, there's likely a memory leak"
- ⚠️ Clearly mark as inference, not fact

**Prohibited:**
- ❌ Fabricating status, dates, PIC, KPI numbers
- ❌ Stating pass/release without evidence
- ❌ Turning inferences into decisions

## Updating Existing Documents

### Before Changing

1. **Read latest version** — don't overwrite others' work
2. **Preserve relevant information** — don't delete without reason
3. **Explain changes** — use version control or changelog
4. **Respect other contributors** — don't delete attachments/comments without being asked

### While Changing

1. **One main source** — don't create copies that need syncing
2. **Change history** — record what changed and why
3. **Others' contributions** — preserve and respect
4. **Verify after changing** — reopen page and ensure content and links are readable

### After Changing

1. **Report:**
   - Page URL
   - Location (parent folder)
   - Changes made
   - Parts not yet verified
   - Evidence links if available

## Pre-Completion Checklist

**Final checklist:**

- [ ] Parent and links are correct
- [ ] Title is unique and description is easy to find
- [ ] Scope, status, owner, date are filled
- [ ] Environments, evidence, and limitations are included
- [ ] Page has been reopened and content/links are readable
- [ ] No credentials or sensitive information
- [ ] Facts and inferences are clearly distinguished
- [ ] Sources and evidence are linked
- [ ] **Visuals/diagrams included** — text alone is INCOMPLETE (Principle 6)
- [ ] **Priority determined** — P1/P2/P3 based on product criticality
- [ ] **Status is accurate** — Draft, In Review, Approved, Archived, or Partial; matches Confluence

## Changelog

- **v1.1.1** (2026-12-13) — Phase 2 review:
  - Removed contradictory `validated_by: Samuel` field.
  - Standardized `status` to `PARTIAL` and `priority` to `P2`.
  - Added checklist items for required visuals/diagrams and accurate status/priority.
  - Added diagram placeholders to all three templates and a diagram/visual requirement to minimum content.
  - Updated `last_updated` to 2026-12-13.

## This Skill's Limitations

**This skill does NOT:**
- ❌ Automatically change Confluence folder structure
- ❌ Move or delete old documents without authorization
- ❌ Access documents requiring special permissions
- ❌ Guarantee guides are always up-to-date (always verify directly)

**This skill REQUIRES:**
- ✅ Access to Confluence Quality Assurance space
- ✅ Permission to read and write in appropriate folders
- ✅ Manual verification of latest structure before creating documents
- ✅ Authorization from owner for major changes

## Skill Details

### Who Are the Users

| User | How this skill helps them |
|------|---------------------------|
| QA Engineer | Create and update product documentation they're responsible for |
| QA Lead / PIC | Ensure all products have complete, standardized documentation |
| New QA onboarding | Learn products through structured documentation |
| Other agents | Called by other agents when they need to find or create product knowledge |

### Input — What's Needed

| Input | Required/Optional | Source |
|-------|-------------------|--------|
| Product/feature name to document | Required | User |
| Access to Confluence QA space | Required | Agent environment |
| Product information (purpose, features, architecture, etc.) | Required | Jira, repo, PRD, interviews |
| Diagrams/visuals | Required (Principle 6) | Archify (`~/.agents/skills/archify/`) or Mermaid |
| Related Jira epic/story | Optional — highly recommended | Jira |
| Repository URL | Optional — highly recommended | Git provider |

### Workflow — Detailed Steps

1. **Search existing**: search titles, synonyms, product names, features, Jira numbers in Confluence — don't create duplicates
2. **Verify folder structure**: read `START HERE` guide and latest folder structure in Confluence
3. **Choose folder**: follow placement map (Standards & Templates / Products & Projects / Test Results & Reviews / Releases, Incidents & Support / Team Knowledge & Improvement)
4. **Gather information**: product identity, business context, features, architecture, main flows, data, risks, QA scope, sources
5. **Create diagrams**: Archify for complex diagrams (validate with `finalize`), Mermaid for simple diagrams, Confluence tables for matrices
6. **Write document**: follow template (Product Overview / Feature Documentation / Integration Documentation)
7. **Verify**: final checklist — parent, title, scope, status, owner, date, evidence, security, facts vs inferences
8. **Report**: page URL, location, changes, unverified parts, evidence links

### Output — What's Produced

| Output | Format |
|--------|--------|
| New or updated Confluence page | Confluence Markdown |
| Diagrams/visuals (minimum 1 per document) | PNG/SVG (Archify) or Mermaid |
| Matrices (Confluence tables) | Regular Confluence tables |
| Change report | URL + location + changes + unverified parts |

### Rules/Standards Enforced

| Standard | Description | Source |
|----------|-------------|--------|
| 6 Core Principles | One topic one page, clear sources, facts vs plans, security, verify structure, visuals required | SKILL.md § Core Principles |
| Naming Rules | `[Product Name] Descriptive Title` | SKILL.md § Page Naming |
| Minimum 7 Fields | Purpose, scope, audience, owner, status, date, source links | SKILL.md § Minimum Content |
| Security | NO credentials, tokens, OTP, service account keys, customer data | SKILL.md § Security |
| Facts vs Inferences | Distinguish clearly: facts (with evidence), plans (not yet happened), inferences (conclusions) | SKILL.md § Distinguishing Facts |
| Required Diagrams | Every document MUST have diagrams — text alone = INCOMPLETE | SKILL.md § Required Diagrams & Visuals |
| Evidence for implementation | Version/commit, environment, steps, time, results, limitations, artifact links | SKILL.md § Evidence |

### Example Results

**Compliant Product Overview document:**
```markdown
# [QA Platform] Product Overview

**Status:** Approved
**Owner:** QA Platform Team
**Last Updated:** 2026-12-07

## Purpose
Testing automation platform for Peruri QA teams — providing AI review, test generator, and execution dashboard.

## Audience
QA Engineer, QA Lead, Developers writing test automation

## Main Features
- AI Code Review (R1-R21)
- Test Generator (API, Web, Performance)
- Execution Dashboard & Reporting

## Architecture
[Archify diagram: components + integrations]

## Environments
- Staging: https://qa-platform.staging.peruri.digital
- Repository: https://github.com/Samuelpangestu/qa-agent-skills

## QA Scope
- Test Coverage: [percentage or description] (example — verify before use)
- Test Strategy: Unit test per rule, integration test per skill, MR test in consumer

## Related Sources
- Jira Epic: TEST-3452
- Repository: https://github.com/Samuelpangestu/qa-agent-skills
```

### Limitations

| Limitation | Description |
|------------|-------------|
| Doesn't change folder structure | This skill only guides placement, doesn't automatically create/move folders |
| Doesn't delete/move documents | Needs owner authorization for major changes |
| Doesn't access restricted documents | Documents with special permissions cannot be accessed |
| Guides can change | Folder structure and organization rules can change — always verify directly |
| Doesn't fabricate | If information is not available, write explicitly "not verified" or "[Needs confirmation]" |

### Mapping to Templates & References

| Skill Component | Template/Reference | Location |
|-----------------|-------------------|----------|
| QA Documentation Guide | `START HERE` (1315209328) | Confluence QA space |
| QA Platform Epic | TEST-3452 | Jira |
| Archify diagrams | `~/.agents/skills/archify/SKILL.md` | Local agent skills |
| Product Overview template | § Template 1 | This SKILL.md |
| Feature Documentation template | § Template 2 | This SKILL.md |
| Integration Documentation template | § Template 3 | This SKILL.md |
| Folder structure | 5-folder placement map | SKILL.md § Choose Folder |

## References

- **QA Documentation Guide:** https://digitalperuri.atlassian.net/wiki/spaces/TEST/pages/1315209328/START+HERE+QA+Documentation+Guide
- **QA Platform Epic:** https://digitalperuri.atlassian.net/browse/TEST-3452
- **Folder structure can change** — always verify directly in Confluence

## Usage Examples

### Scenario 1: Creating New Product Documentation

```
User: "Create documentation for QA Platform product"

Agent:
1. Search "QA Platform" in Confluence → no overview document found
2. Check Products & Projects → App Information folder exists
3. Gather information:
   - Purpose: Testing automation platform
   - Features: AI review, test generator, execution dashboard
   - Owner: QA Platform Team
   - Jira: TEST-3452
4. Create page "[QA Platform] Product Overview" in Products & Projects/App Information
5. Fill Product Overview template with gathered information
6. Add links to Jira, repository, deployment
7. Report URL and location to user
```

### Scenario 2: Updating Existing Documentation

```
User: "Update Speed Agent documentation with new features"

Agent:
1. Search "Speed Agent" in Confluence → finds existing page
2. Read latest version → documentation last updated 2026-11-15
3. Gather new feature information from Jira and repository
4. Update existing page:
   - Add "New Features" section
   - Update date
   - Add links to new feature Jira tickets
5. Verify page after update
6. Report changes to user
```

### Scenario 3: Searching Product Knowledge

```
User: "Find documentation about AI Review"

Agent:
1. Search "AI Review" in Confluence → finds 3 pages
2. List results:
   - "[QA Platform] AI Review Agent Guide" in Products & Projects
   - "AI Review Test Results — 2026-12-01" in Test Results & Reviews
   - "AI Review Integration Pattern" in Standards & Templates
3. Provide list to user with URLs and brief descriptions
4. Ask if they need to create new document or update existing one
```

### Scenario 4: Guide Cannot Be Accessed

```
User: "Create documentation for product X"

Agent:
1. Try to access QA documentation guide → FAILED (network error / permission denied)
2. Explain limitations:
   "Sorry, I cannot access the QA documentation guide at this time.
    I cannot confirm the latest folder structure and rules.
    
    Options:
    1. Try again later
    2. Provide access to the guide
    3. I create document at location I know, but needs manual verification
    
    I will NOT fabricate locations or rules."
3. Wait for user guidance
```
