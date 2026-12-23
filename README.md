# QA Agent Skills

Public repository containing **AI agent skills for QA** that can be used directly by QA teams. These skills are agent guides for creating, fixing, and running test automation and test documentation (Test Plan, SIT Report, UAT Report, etc.).

## Prerequisites

| Requirement | Minimum Version | For Skills |
|-------------|-----------------|------------|
| Node.js | v18+ | `qa-web-automation`, `qa-web-automation-peruri` |
| Playwright | v1.40+ | `qa-web-automation`, `qa-web-automation-peruri` |
| Python | v3.8+ | `ai-review-compliance` (review.py) |
| Git | v2.30+ | All skills |

**Important note:** The automation skills (`qa-web-automation`) provide a simple demo login application in `examples/qa-web-automation/demo-app/` for end-to-end testing. For real projects, QA must provide their own application.

## Decision Tree — What Do You Need? Use This Skill

```
Do you need to...

├─ 📄 PLANNING DOCUMENTS
│  ├─ Create a new Test Plan from scratch?
│  │  └─ → use test-plan-doc
│  └─ Manage scope, schedule, risks, test monitoring?
│     └─ → use test-manager
│
├─ 🎯 QATM SCENARIOS / TEST CASES
│  └─ Generate QATM-ready scenarios/test cases from PRD/AC/requirements?
│     └─ → use qatm-content-generator
│
├─ 📚 PRODUCT KNOWLEDGE
│  └─ Product knowledge documentation (architecture, user journey, capability matrix)?
│     └─ → use product-knowledge
│
├─ 📊 REPORTS & EXECUTION DOCUMENTS
│  ├─ Create SIT Report from test results?
│  ├─ Create Execution Summary?
│  │  └─ → use test-reporting
│  └─ Create UAT Report for user acceptance?
│     └─ → use uat-doc
│
├─ 🤖 TEST AUTOMATION (PLAYWRIGHT)
│  ├─ General projects (not INADigital)?
│  │  └─ → use qa-web-automation
│  └─ INADigital repos with Speed lane?
│     └─ → use qa-web-automation-peruri
│
├─ ✅ REVIEW & COMPLIANCE
│  ├─ Check code before MR to minimize AI reviewer feedback?
│  │  └─ → use ai-review-compliance
│  └─ Review application code for security & data integrity?
│     └─ → use qa-application-review
│
├─ 🔒 DOCUMENT SECURITY
│  └─ Classify & protect PDF documents with labels/watermarks/passwords?
│     └─ → use document-classifier
│
└─ 🧪 TESTING SKILLS
   └─ Validate & test QA agent skills (loop MR, verify)?
      └─ → use qa-skills-testing
```

## Skills That Are Often Confused

### qatm-content-generator vs test-manager

| Aspect | qatm-content-generator | test-manager |
|--------|------------------------|--------------|
| **Focus** | Generate QATM scenario rows from PRD/AC | Planning + monitoring + GO/NO-GO |
| **Output** | Markdown tables ready to copy-paste to TC_Master/API_Master | Monitoring reports & recommendations |
| **When to use** | "Generate login scenarios from this PRD" | "Are we ready for release? GO/NO-GO?" |
| **Relationship** | Produces INPUT for QATM | Reads QATM for monitoring & decisions |

### test-plan-doc vs test-manager

| Aspect | test-plan-doc | test-manager |
|--------|---------------|--------------|
| **Focus** | Generate Test Plan document | Planning + monitoring + GO/NO-GO |
| **Output** | Markdown file (Test Plan) | Monitoring reports & recommendations |
| **When to use** | Need Test Plan document from template | Need metrics analysis, risks, decisions |
| **Example** | "Create a test plan for the login feature" | "Are we ready for release? GO/NO-GO?" |

### qa-web-automation vs qa-web-automation-peruri

| Aspect | qa-web-automation | qa-web-automation-peruri |
|--------|-------------------|--------------------------|
| **Scope** | Any project | Specific to INADigital Speed lane repos |
| **Helper** | Standard Playwright | `@peruri-qa/web-test-core` + resolveUtils |
| **Structure** | Free-form | `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts` |
| **Prerequisites** | Node.js + Playwright | Access to INADigital internal repos + internal packages |
| **Demo app** | Available (examples/qa-web-automation/demo-app/) | Not available (requires internal repos) |

## Quick Start — End-to-End

### Scenario: QA receives a login feature to test

**Step 1: Create Test Plan**
```
Prompt: "Create a test plan for the login feature based on this requirement: [paste requirement]"
Skill used: test-plan-doc
```

**Step 2: Create Test Automation**
```
Prompt: "Create Playwright test automation for the login scenarios in the test plan"
Skill used: qa-web-automation
```

**Step 3: Run Tests**
```bash
# Setup demo app (for practice)
cd examples/qa-web-automation/demo-app && npm install && npm start &

# Run tests
cd examples/qa-web-automation && npm install && npx playwright test
```

**Step 4: Review Code Before Commit**
```bash
python3 scripts/review.py --self tests/
```

**Step 5: Create Report**
```
Prompt: "Create a SIT report from these test results: [paste results]"
Skill used: test-reporting
```

**Step 6: Monitoring & GO/NO-GO**
```
Prompt: "Based on the test results, are we ready for release?"
Skill used: test-manager
```

## Skills List

| Skill | Description | Output |
|-------|-------------|--------|
| `qa-web-automation` | General Playwright automation — create/fix/run web automation tests | Source code `.spec.ts` |
| `qa-web-automation-peruri` | Playwright automation specific to Peruri Speed lane | Source code `.spec.ts` |
| `qatm-content-generator` | Generate content for all 12 QATM tabs from PRD/AC/API docs | TC_Master, API_Master, BugReport, VAPT rows, etc. (markdown tables) |
| `test-manager` | Test planning and monitoring according to ISTQB CTAL-TM | Monitoring reports + GO/NO-GO |
| `test-plan-doc` | Test Plan document generator from template | Markdown Test Plan file |
| `uat-doc` | UAT document generator (modes A/B/C, AC traceability, reconciled metrics, checker) — v1.2.7 awaiting Samuel revalidation | Markdown or fixed-layout Word UAT report with register |
| `test-reporting` | SIT Report + Execution Summary generator | Markdown report files |
| `ai-review-compliance` | AI review rules (R1-R21) + CLI self-check (review.py) | Compliant code + review reports |
| `qa-application-review` | Static analysis of application-level QA rules (QA-PRD-002/004, QA-SEC-001..005) | Markdown compliance report |
| `product-knowledge` | Product knowledge documentation with mandatory visuals (architecture, user journey, capability matrix) | Markdown documentation file + diagrams |
| `qa-skills-testing` | Validate & test QA agent skills — loop MR test per rule | Test report + checklist |
| `document-classifier` | Classify & protect PDF documents with labels/watermarks/passwords (FixHub replica) | Protected PDF with classification labels |

## How to Use

### Format 1: Agent Skills (SKILL.md)

1. Clone this repository:
   ```bash
   git clone https://github.com/Samuelpangestu/qa-agent-skills.git
   ```

2. Copy the skills you need to your project:
   ```bash
   cp -r qa-agent-skills/skills/test-manager /path/to/your-project/.agents/skills/
   ```

3. Verify the skill has been copied correctly:
   ```bash
   ls /path/to/your-project/.agents/skills/test-manager/
   ```

4. AI agents (Claude Code, Codex, Cursor, etc.) will automatically read SKILL.md when working in that project.

5. Use the skill by providing appropriate instructions, such as:
   - "Create a test plan for the login feature"
   - "Generate UAT report from test results"
   - "Create test automation for the checkout page"

### Format 2: Plugin

1. Install as a plugin:
   ```bash
   cd /path/to/your-project
   git clone https://github.com/Samuelpangestu/qa-agent-skills.git .qa-agent-skills
   ```

2. Configure the plugin in your agent config file (if needed):
   ```json
   {
     "plugins": [
       {
         "name": "qa-agent-skills",
         "path": ".qa-agent-skills/plugins/plugin.json"
       }
     ]
   }
   ```

3. Verify the plugin has been loaded:
   ```bash
   cat .qa-agent-skills/plugins/plugin.json | grep -A 5 '"skills"'
   ```

## Self-Check CLI (review.py)

To check test code before MR:

```bash
# Check file or directory
python3 scripts/review.py --self <path>

# Check file from diff
python3 scripts/review.py --diff <file-diff>

# Summary output
python3 scripts/review.py --self <path> --quiet

# JSON output
python3 scripts/review.py --self <path> --json
```

Exit code: 0 = clean, 1 = BLOCKER or error found.

## Document Templates

All document skills point to templates in a separate repository:

📄 **[qa-document-templates](https://github.com/Samuelpangestu/qa-document-templates)** — standard templates for Test Plan, SIT Report, UAT Report, etc.

Dynamic link registry is in [`docs/LINKS.md`](docs/LINKS.md).

## Example Documents

Filled document examples are in the `examples/` folder:
- [`examples/test-plan-contoh.md`](examples/test-plan-contoh.md) — Test Plan example
- [`examples/uat-contoh.md`](examples/uat-contoh.md) — UAT Report example
- [`examples/sit-report-contoh.md`](examples/sit-report-contoh.md) — SIT Report example
- [`examples/execution-summary-contoh.md`](examples/execution-summary-contoh.md) — Execution Summary example
- [`examples/qa-web-automation/login-example.spec.ts`](examples/qa-web-automation/login-example.spec.ts) — general Playwright spec example
- [`examples/qa-web-automation-peruri/login-success.spec.ts`](examples/qa-web-automation-peruri/login-success.spec.ts) — Speed lane spec example

## Language Policy

- **English** for all skill content and documentation
- Technical terms remain in **English** (e.g., test plan, test case, defect, severity)
- PASS/FAIL and GO/NO-GO decisions remain in English
- **Exceptions**: Domain-specific terms, product names, user quotes, and templates that must remain in Bahasa Indonesia (e.g., QATM column names, specific Peruri terminology)

## Complete Documentation

Complete documentation map is in [`docs/README.md`](docs/README.md) — from architecture, skills, rules, templates, testing evidence, reports/archive, measurement, to contributions. Read that map first for full navigation.

## Versioning

This repository follows [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html). Complete versioning policy (when to bump MAJOR/MINOR/PATCH, relationship between tags vs plugin.json vs per-skill versions, release checklist + consumer pin) is in [`docs/VERSIONING.md`](docs/VERSIONING.md).

**Current:** v1.0.0 (tag v1.0.0@7272423) | Plugin: v1.0.0 | Rules: v0.7.0 | Skills: 8x v1.0.0, 2x v1.1.0

## Changelog

- [CHANGELOG.md](CHANGELOG.md) — Repo-level changelog
- [rules/CHANGELOG.md](rules/CHANGELOG.md) — Rule-level changelog

## Status

12 skills: 12/12 PASS (validated by Samuel). qa-skills-testing validated 2026-12-19 at 12:05 WIB. Synthetic execution UNVERIFIED; 0/6 FP paired control represents 1 unique control repeated; organic ai-review n=0 eligible remains separate. Full details in [`docs/reports/_AGGREGATOR.md`](docs/reports/_AGGREGATOR.md).

## License

[MIT License](LICENSE) — Copyright (c) 2026 Samuel Pangestu

## References

Skills in this repository are adapted from various sources with MIT license:
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) — General Playwright automation
- [fugazi/test-automation-skills-agents](https://github.com/fugazi/test-automation-skills-agents) — ISTQB-based test automation
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) — Playwright best practices
- [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) — Playwright best practices
- [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) — Test automation skill registry

Each SKILL.md lists its reference sources in the References section.
