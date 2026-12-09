# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-09

### Added
- **qa-skills-testing** skill (v1.1.0) - Loop MR test per rule, positif/negatif/edge verification
- **product-knowledge** skill (v1.1.0) - Product documentation with mandatory visuals (architecture, user journey, capability matrix)
- **qatm-content-generator** skill (v1.0.0) - Generate TC_Master and API_Master from PRD
- **qa-application-review** skill (v1.0.0) - Static analysis for application-level QA rules (QA-PRD-002/004, QA-SEC-001..005)
- Comprehensive test evidence package for all 11 skills
- Workaround analysis for 7 FAIL rules (QA-PRD-002/004, QA-SEC-001..005)
- SAST implementation proposal document
- Validation scripts: `validate-qa-prd-rules.sh`, `validate-qa-sec-rules.sh`
- Example specs for all automation skills
- Demo application for qa-web-automation testing

### Changed
- **test-plan-doc** v0.5.0 → v1.0.0 - Added comprehensive workflow and verification steps
- **test-manager** v0.5.0 → v1.0.0 - Enhanced GO/NO-GO decision framework
- **test-reporting** v0.5.0 → v1.0.0 - Improved SIT Report and Execution Summary generation
- **uat-doc** v0.5.0 → v1.0.0 - Added sourceQuote verbatim enforcement
- **qa-web-automation** v0.5.0 → v1.0.0 - Added demo app integration and test.step() enforcement
- **qa-web-automation-peruri** v0.5.0 → v1.0.0 - Documented PARTIAL status with explicit blockers
- **ai-review-compliance** v0.7.0 → v1.0.0 - Added 5 audit clarifications (R1-R21 enforcement)
- plugin.json now includes all 11 skills with version tracking
- Confluence documentation: 11 child pages (1:1 with SKILL.md), parent v:13
- Jira TEST-7409 updated with complete handoff (commentId 32538)

### Fixed
- qa-web-automation demo test: 3/3 PASS (2.5s) after fixing demo-test.spec.ts → demo-login.spec.ts
- uat-doc examples: Full 10-section 03_UAT_REPORT.md template compliance
- qa-application-review: Static analysis patterns for 7 FAIL rules documented

### Documented
- 10 DONE, 1 PARTIAL (qa-web-automation-peruri)
- External blockers: SAST installation, 5 stale MRs, 501!546 BLOCKER, peruri live run
- Recommendation: tag v1.0.0, pin consumer 501/281 to v1.0.0 (awaiting approval)

## [0.7.0] - 2026-12-07

### Added
- ai-review-compliance skill (v0.7.0) - R1-R21 review policy enforcement
- review.py script for automated compliance checking
- Rule test checklist (47 rules tracked)
- MR test methodology documentation

### Changed
- 6 rules tested OK via MR loop: CODE-QUAL-001..004, AUTO-CONT-001..002
- 1 rule PARTIAL: QA-PRD-003 (enforcement via qa-application-review)
- 7 rules FAIL via MR: QA-PRD-002/004, QA-SEC-001..005 (workaround documented)

## [0.6.0] - 2026-12-06

### Added
- test-plan-doc skill (v0.5.0)
- test-manager skill (v0.5.0)
- test-reporting skill (v0.5.0)
- uat-doc skill (v0.5.0)
- qa-web-automation skill (v0.5.0)
- qa-web-automation-peruri skill (v0.5.0)

### Changed
- Initial 6 skills published
- Confluence parent page created with skill status table
- Jira TEST-7409 created for skill validation tracking

## [0.5.0] - 2026-12-05

### Added
- Initial repository structure
- Skill template framework
- Documentation standards

[1.0.0]: https://github.com/Samuelpangestu/qa-agent-skills/compare/v0.7.0...v1.0.0
[0.7.0]: https://github.com/Samuelpangestu/qa-agent-skills/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/Samuelpangestu/qa-agent-skills/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Samuelpangestu/qa-agent-skills/releases/tag/v0.5.0
