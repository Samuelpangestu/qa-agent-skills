# Documentation Map — QA Agent Skills v1.0.0

Peta dokumentasi lengkap. Mulai dari sini untuk memahami arsitektur, skills, rules, testing, dan kontribusi.

## Quick Navigation

| Area | Go To | Untuk |
|------|-------|-------|
| **Repo root** | [README.md](../README.md) | Overview, decision tree, quick start |
| **Skills (11)** | [skills/](../skills/) | SKILL.md per skill |
| **Rules** | [rules/README.md](../rules/README.md) | 47 QA rules across 10 domains |
| **Templates** | [docs/templates/](./templates/) | Template field docs |
| **Examples** | [examples/](../examples/) | Example specs, plans, reports |
| **Reports** | [docs/reports/](./reports/) | Aggregator + historical reports |
| **Test evidence** | [test/](../test/) | Skill testing evidence |
| **Versioning** | [docs/VERSIONING.md](./VERSIONING.md) | SemVer policy, release checklist |
| **Contribution** | [CONTRIBUTING.md](../CONTRIBUTING.md) | How to contribute |
| **Changelog** | [CHANGELOG.md](../CHANGELOG.md) | Repo-level changelog |

## Architecture

```
qa-agent-skills/
├── skills/          # 11 SKILL.md files (consumer-facing)
│   ├── qa-web-automation/        # General Playwright automation
│   ├── qa-web-automation-peruri/ # Peruri Speed lane automation
│   ├── test-plan-doc/            # Test Plan generator
│   ├── test-manager/             # Test management (ISTQB CTAL-TM)
│   ├── test-reporting/           # SIT Report + Execution Summary
│   ├── uat-doc/                  # UAT Report generator
│   ├── ai-review-compliance/     # AI review compliance (R1-R21)
│   ├── qa-skills-testing/        # Skill validation testing
│   ├── product-knowledge/        # Product documentation
│   ├── qatm-content-generator/   # QATM content from PRD
│   └── qa-application-review/    # Application-level static analysis
├── rules/           # 47 rules in 10 domains
├── plugins/         # plugin.json (consumer-facing)
├── prompts/         # MR review prompts (code-generation + mr-review)
├── scripts/         # Validation scripts
├── examples/        # Example specs, plans, reports, demo app
├── test/            # Test evidence, test plans, test reports
├── docs/
│   ├── reports/     # Aggregator + historical Phase 1 reports
│   ├── templates/   # Template field documentation
│   └── measurement/ # Q4 2026 measurement report
├── knowledge/       # Link registry (index.json + README)
├── checks/          # CI validation scripts
├── dashboard/       # MR monitoring dashboard
└── .ai/             # Internal agent tasks + SVG diagrams
```

## Key Documents

| Document | Path | Purpose |
|----------|------|---------|
| Decision Tree | [README.md](../README.md#decision-tree) | Which skill to use |
| Skill Comparison | [README.md](../README.md#perbedaan-skill-yang-sering-membingungkan) | qatm vs test-manager, etc. |
| Quick Start | [README.md](../README.md#quick-start) | End-to-end QA workflow |
| Rules Index | [rules/README.md](../rules/README.md) | All 47 rules |
| Rules Changelog | [rules/CHANGELOG.md](../rules/CHANGELOG.md) | Rule-level version history |
| Template Links | [docs/LINKS.md](./LINKS.md) | Single source of truth for template URLs |
| Aggregator | [docs/reports/_AGGREGATOR.md](./reports/_AGGREGATOR.md) | 11-skill status summary |
| SAST Proposal | [docs/SAST-IMPLEMENTATION.md](./SAST-IMPLEMENTATION.md) | Security rules enforcement plan |
| Fase 2 Plan | [docs/FASE2_PLAN.md](./FASE2_PLAN.md) | Adopsi & enforcement roadmap |
| Fase 3 Plan | [docs/FASE3_PLAN.md](./FASE3_PLAN.md) | Expansion & measurement roadmap |
| Developer Items | [docs/DEVELOPER-ACTION-ITEMS.md](./DEVELOPER-ACTION-ITEMS.md) | MR audit action items |
| Stale Rules Guide | [docs/STALE-RULES-REVIEW-GUIDE.md](./STALE-RULES-REVIEW-GUIDE.md) | Stale MR review process |
| AB Test Design | [docs/ab-test-design.md](./ab-test-design.md) | AB testing design |
| AB Test Exec | [docs/ab-test-execution.md](./ab-test-execution.md) | AB testing execution |
| ISTQB Notes | [docs/ISTQB_NOTES.md](./ISTQB_NOTES.md) | ISTQB CTAL-TM reference |
| Phase 1 Reports | [docs/reports/](./reports/) | Historical Phase 1 reports + aggregator |
| Versioning Policy | [docs/VERSIONING.md](./VERSIONING.md) | SemVer, release, consumer pin checklist |

## Diagrams

| Diagram | Path | Purpose |
|---------|------|---------|
| Architecture Overview | `.ai/architecture-overview.svg` | High-level architecture |
| Rule-Skill Matrix | `.ai/rule-skill-matrix.svg` | Which rule maps to which skill |
| Testing Flow | `.ai/testing-flow.svg` | Testing workflow diagram |

## Versioning

Repo: v1.0.0 (tag v1.0.0@7272423)
Plugin: plugins/plugin.json v1.0.0
Rules: rules/CHANGELOG.md (latest v0.7.0)
Skills: per-skill version in plugin.json (8x v1.0.0, 2x v1.1.0)

See [docs/VERSIONING.md](./VERSIONING.md) for full versioning policy.
