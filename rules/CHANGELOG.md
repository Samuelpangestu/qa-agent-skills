# Changelog

## v1.5.12 — 2026-12-17

- R17 clarifies meaningful assertions on local variables are not vacuous (fixes FP on `expect(value).toBeGreaterThan(0)` patterns).
- CODE-QUAL-001 adds explicit verification procedure for unused imports to prevent false positives on framework imports (test, expect, hooks).
- Adds out-of-scope guidance: compiler warnings and deprecation notices are not review findings unless they cause runtime errors.

## v1.5.11 — 2026-12-17

- R15 ignores pattern text in titles, strings and comments while preserving executable action detection.
- R25 excludes reserved example-domain static email inputs; real tenant data and credential gates remain enforced.
- Remove unruled cosmetic test.step() findings; add negative and recall regression controls.

## 2026-12-15 — Review evidence and measurement clarification

- Existing R3/R14 evidence must cover each changed scenario and shared-helper branch.
- Trace fresh/cached authentication into the actual request manager; reproduce capture races
  before using existing SCOPE-ERROR / R19-FLAKY classifications.
- Keep dormant-open re-review in the cohort; separate project totals, summaries, inline and
  historical SHA findings. Non-rule recommendations receive no precision TP credit.
- Local empty-catch mapping is corrected from legacy R11 to existing R23 WARNING. Rule
  severity and release gates are unchanged. Reported to Pingu before merge.


All notable changes to the QA Agent Skills rules will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.8.0] - 2026-12-11

### Added
- **R23: Error Handling in Test Code** — Catch blocks must log with context, re-throw, or handle explicitly. Empty catch blocks or silent swallowing = WARNING. Detection patterns: empty catch, catch without re-throw, try-catch around assertions that swallow errors.
- **R24: Schema Validation Enforcement** — When JSON schema files exist in repo, tests must validate responses against them. Missing schema validation = WARNING. Detection patterns: schema files present but no `matchesJsonSchema()` calls, manual field checks instead of schema validation.
- **R25: Test Data Management** — Test data should come from fixtures/factories/environment variables, not hardcoded. Hardcoded user data, IDs, dates, or duplicate data = WARNING. Detection patterns: hardcoded user data, hardcoded IDs, duplicate test data across files.
- **R26: SQL Injection Prevention in Test Helpers** — SQL queries must use parameterized queries or ORM, never string concatenation. String concatenation in SQL = BLOCKER. Detection patterns: template literals with variables in SQL, string concatenation for SQL queries.

### Changed
- **R15: Locator Unik** — Added explicit detection patterns to catch missed violations: `.first()` on action locators (click/fill/check/selectOption/hover/dblclick/focus/press/type/tap), `nth()` on action locators, positional CSS selectors (td:nth-child, tr:nth-of-type), locator chains without scope narrowing.
- **Severity table** — Updated to include R23-R26 severity mappings.
- **Web review prompt** — Added R15 detection patterns, R23 error handling checks, R25 test data management checks.
- **API review prompt** — Added R23 error handling checks, R24 schema validation checks, R25 test data management checks.

### Fixed
- 12 missed violations from audit report (PR #46, audit `ai-review-accuracy-audit-dec2026`):
  - Audit R15 (Locator specificity, 4 instances) → enhanced R15 detection patterns
  - Audit R22 (Error handling, 3 instances) → new R23
  - Audit R18 (Schema validation, 2 instances) → new R24
  - Audit R08 (Test data management, 1 instance) → new R25
  - Audit R25 (SQL injection, 1 instance) → new R26
  - Audit "other" (1 instance) → covered by existing rules

## [0.7.0] - 2026-12-08

### Added
- **CODE-QUAL-004** — Trailing Newline. Every text file must end with a newline character (`\n`). This is a POSIX standard and ensures consistency across different tools and platforms. Applies to all text-based files (`.md`, `.ts`, `.js`, `.java`, `.py`, `.yml`, `.yaml`, `.json`, etc.). Excludes binary files, auto-generated files, and minified files. Severity: SUGGESTION (cosmetic/formatting).

### Changed
- **R1-R21 Review Policy** — 5 audit clarifications (PR #10):
  - R15: `.first()` exception for deterministic locators
  - R19: `speed-check-allow` marker for performance exceptions
  - Truncated diff disclosure policy
  - Stale rules re-review requirement
  - R4/R7 severity alignment with R1-R21 framework

## [0.4.0] - 2026-12-04

### Added
- **QA-SEC-001** — Input Validation Standards. Comprehensive input validation to prevent injection attacks (SQL injection, XSS, command injection). Covers server-side validation, parameterized queries, input sanitization, whitelist validation, type validation, and length validation.
- **QA-SEC-002** — Authentication Standards. Secure authentication implementation including password storage (bcrypt/Argon2), session management, brute force protection, multi-factor authentication, password reset flows, and JWT best practices.
- **QA-SEC-003** — Authorization Standards. Role-based access control (RBAC), resource ownership validation, principle of least privilege, protection against horizontal and vertical privilege escalation, and API endpoint authorization.
- **QA-SEC-004** — Data Protection Standards. Data classification, encryption at rest and in transit, data masking in logs, data retention and deletion policies, and GDPR compliance (right to access, right to erasure).
- **QA-SEC-005** — API Security Standards. Rate limiting, CORS configuration, JWT security, input validation, API versioning, security headers, error handling, and API documentation security.
- **QA-FE-001** — Component Structure Standards. Props validation, default values, component composition, separation of concerns, and component naming conventions for React/Vue/Angular.
- **QA-FE-002** — State Management Standards. Local vs global state decisions, state normalization, immutable state updates, derived state, and state colocation patterns.
- **QA-FE-003** — Accessibility Standards. Semantic HTML, ARIA labels, keyboard navigation, color contrast (WCAG 2.1 AA), focus indicators, and form accessibility.
- **QA-FE-004** — Performance Standards. Code splitting, memoization (React.memo/useMemo/useCallback), lazy loading images, virtualization for large lists, and bundle size optimization.
- **QA-FE-005** — Frontend Security Standards. XSS prevention, secure token storage, Content Security Policy, CSRF protection, secure API communication, and dependency security.
- **QA-PRD-001** — Business Logic Validation Standards. Workflow validation, state machine implementation, business rule enforcement, and edge case handling.
- **QA-PRD-002** — Data Integrity Standards. Foreign key constraints, cascade rules, audit trails, data validation, and transaction management.
- **QA-PRD-003** — User Experience Standards. Error handling, loading states, empty states, user feedback, and progressive disclosure.
- **QA-PRD-004** — Integration Patterns Standards. Retry logic with exponential backoff, circuit breaker pattern, timeout handling, graceful degradation, idempotency keys, and rate limiting awareness.

All security-privacy rules are BLOCKER severity. Frontend-stack and product-rules are WARNING severity (except where noted as BLOCKER). All rules are based on industry standards (OWASP, WCAG 2.1, React best practices). Public-safe — no internal content.

## [0.3.0] - 2026-12-03

### Added
- **QA-GEN-002** — new rule: Test Case Development Standards. Extracted from QA Platform guideline (standar-test-case.pdf). Covers test case components, best practices (Gherkin format, user-centric), universal input validation matrix (Priority 1-6), login credential validation, testing techniques (BVA, EP, State Transition, Decision Table, Exploratory, Error Guessing), security testing techniques (XSS, SQLi, Broken Access Control, Unauthenticated API), and mobile-specific testing. Public-safe — no internal content.
- **REVIEW-SCOPE** — new rule: AI review must only review the current diff (MR vs target branch). Never flag pre-existing code that is already in main. After rebase/push, resolve stale inline threads whose files or lines are no longer in the current diff. Based on MR !528 case where thread 85355 remained open after rebase made the file identical to main.

## [0.2.0] - 2026-12-03

Reviewer behaviour changes: two rules were tightened so a false positive cannot
recur. No existing rule was removed or redefined.

### Added
- **CODE-QUAL-001 §4a/4b** — magic-string findings must count *literal* occurrences in
  the diff, not references to the variable holding them. A string declared once as
  `const` and reused through its variable is compliant: do not flag it, and do not
  suggest "declare it as a const" when the const already exists.
- **REVIEW-POLICY** — "Setiap Temuan Wajib Mengutip Bukti": every finding must cite
  file, line number, and the exact code snippet, and any stated count must be
  verifiable from that snippet. A finding without supporting evidence cannot be a
  BLOCKER or WARNING.

### Changed
- `prompts/mr-review/*` regenerated from the updated rules (magic-string clause plus
  the evidence requirement), with the review instruction list renumbered.

### Fixed
- False positive on web consumer MR !528: the reviewer reported a string literal as
  hardcoded 10x when the literal appeared once and the remaining uses were references
  to the `const` holding it.

## [0.1.0] - 2026-12-03

### Added
- Initial release of QA Agent Skills rules
- 10 rule files across 6 domains:
  - `review-checklist/r01-r21-review-policy.md` — 21 review rules from AI review prompts
  - `commit-versioning/conventional-commit.md` — Conventional commit standards
  - `qa-generation/api-test-generation.md` — API test generation rules with 8 contradictions resolved
  - `scenario-generation/scenario-development-standards.md` — Scenario development guidelines
  - `scenario-generation/prd-review-guidelines.md` — PRD review checklist
  - `code-quality/centralized-config.md` — Centralized configuration rules
  - `code-quality/dry-principle.md` — DRY principle guidelines
  - `code-quality/assertion-quality.md` — Assertion quality standards
  - `automation-contract/execution-tags.md` — Execution tag format and placement
  - `automation-contract/environment-config.md` — Environment configuration standards
- `knowledge/` link registry (`README.md` + `index.json`) fetched by the cores at
  review time. Holds standards metadata only, never document bodies.
- `checks/no-internal-content.py` plus its CI workflow.
- Resolved 8 contradictions in PromptBuilder.java (documented in QA-GEN-001)
- Established baseline for AI review integration

### Notes
- All rules are public-safe (no internal product names, credentials, or sensitive data)
- Rules extracted from existing AI review prompts and QA Platform standards
- Severity mappings aligned with R1-R21 review policy