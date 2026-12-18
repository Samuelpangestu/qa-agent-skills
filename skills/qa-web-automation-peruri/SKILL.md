---
name: qa-web-automation-peruri
description: Generate Playwright test code for Peruri's internal framework with predefined structure and conventions.
version: 1.0.0
last_updated: 2026-12-13
status: Not validated by Samuel
priority: P0
---

# QA Web Automation — Peruri Speed Lane

Create, fix, or run Playwright Speed lane tests in INADigital repositories that pass `speed doctor` + `speed check` + `speed run`, following existing naming standards, tagging, and helpers.

This skill is **specific to INADigital Playwright repositories** using Speed lane. For general Playwright (other projects), use the `qa-web-automation` skill.

## When to Use

- When INADigital QA needs to create new Speed tests in Playwright repositories
- When QA needs to fix Speed tests that fail `speed check` or `speed run`
- When QA needs to run Speed tests and report results
- When QA needs to understand Speed lane naming standards, tagging, and helpers

## When NOT to Use

- When you need to generate tests for non-INADigital projects — use `qa-web-automation`
- When you need to generate QATM scenarios — use `qatm-content-generator`
- When you need to review test code compliance — use `ai-review-compliance`
- When you need to create documents (Test Plan, SIT Report, UAT) — use `test-plan-doc`, `test-reporting`, or `uat-doc`

## Prerequisites

**This skill REQUIRES access to INADigital internal repositories:**

1. **INADigital Playwright Repository** using Speed lane (example: `inadigital-web-test-automation-playwright`)
2. **Package `@peruri-qa/web-test-core`** — internal package providing Speed lane helpers and utilities
3. **Test data sheet** — contains test credentials and required data (usually in internal Google Sheets)
4. **Access to staging/production environments** — URLs and network access to applications being tested

**If you don't have access to the above resources:**
- Use the `qa-web-automation` (general) skill instead
- Or request access from your QA Lead team

This skill cannot be used without those internal resources as it depends on INADigital-specific packages and configurations.

### Setup Before Verification

After cloning the repository, run `npm install` before any speed commands. Without it, `speed run` fails with `ERR_MODULE_NOT_FOUND` for `@peruri-qa/web-test-core`.

```bash
git clone <repo-url>
cd <repo-dir>
npm install
```

The `.npmrc` must contain the GitHub Packages registry config for `@peruri-qa` scope.

## Required Input

- Test scenarios or TC IDs to be automated
- Project, module, submodule, feature (according to Speed structure)
- Target URL or environment base URL
- Actor/role to be used (username/password from test data sheet)
- Environment (staging, production, etc.)

## Workflow

### 1. Bind Request to Repository

- Read `docs/AI_SPEED_CONTEXT.md` in target repository (if exists)
- Read `AGENTS.md` in target repository
- Inspect package scripts, test configuration, and nearby tests before choosing path, tag, command, or framework
- Don't assume every repo uses Speed — ensure this repository actually uses Speed lane

### 2. Confirm Requested Mode

**Create, extend, or repair:** implement and verify the requested scope without routine confirmation at each step. For repair, reproduce or inspect failure evidence before making the smallest supported correction.

**Run unchanged:** execute the selected source without edits. Failure authorizes diagnosis, not unrequested rewrites.

**Add steps:** maintain existing steps, Examples, and assertions while adding requested coverage.

**Review/report:** provide the requested assessment; don't run or publish just to get a pass.

### 3. Speed File Structure

**Path:** `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario-name>.spec.ts`

**Example with complete labels (5 segments):**
```
tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts
             │          │       │          │        │
             │          │       │          │        └─ scenario: login-success
             │          │       │          └─ feature: login
             │          │       └─ submodule: pertamina
             │          └─ module: cots
             └─ project: inadigital
```

**Other examples:**
```
tests/speed/inadigital/digidoc/digidoc2/auth/otp-verification.spec.ts
             │          │        │         │        │
             │          │        │         │        └─ scenario: otp-verification
             │          │        │         └─ feature: auth
             │          │        └─ submodule: digidoc2
             │          └─ module: digidoc
             └─ project: inadigital
```

Rules:
- Use lowercase kebab-case for names
- Avoid generic segments like `module-1` or `new-test`
- Maintain existing spec paths during repair — naming suggestions are not reasons to move verified scenarios

### 4. Tagging and Title

Use this complete format for new Speed tests:

```typescript
test('@speed @<positive|negative> @<critical|high|medium|low> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID> <business scenario>', async ({ page }) => {
  // ...
});
```

| Part | Rules |
|------|-------|
| `@speed` | Required for new Speed specs |
| Polarity | `@positive` or `@negative` according to business scenario |
| Severity | `@critical`, `@high`, `@medium`, or `@low` — choose according to risk |
| Run-suite | Registered combined tag, e.g., `@cots-pertamina-smoke-staging`. Match module/submodule to approved repo scope and environment to actual config |
| Feature | **Required.** Clear business feature tag, e.g., `@login`, `@manage-notifications`. `speed check` BLOCKS if missing — TC ID alone is not enough |
| TC ID | Registered identifier exactly like `TC-LOGIN-001`, `HCDPN.013`. Don't fabricate IDs |
| Scenario | Clear business outcome, not just "test" or tool action |

Example title (illustrative, not registered test identity):

```typescript
test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful', async ({ page }) => {
  // ...
});
```

**Common `speed check` blocker:** Missing feature tag. The title `@speed @positive @critical @peruriid-smoke-staging @EXT.001 User access menu` fails because `@EXT.001` is a TC ID, not a feature tag. Fix: add `@dashboard` or similar feature tag before the TC ID.

### 5. ENV Variables

**Google Sheet pattern (for CI/CD):** `ACCOUNT_<ENV>_<PROJECT>_USERNAME_[OPTIONAL]`
- Examples: `ACCOUNT_STG_COTS_USERNAME_1`, `ACCOUNT_STG_PERISAI_USERNAME_ADMIN`
- Also applies to: `BASE_URL_<ENV>_<PROJECT>`, `ACCOUNT_<ENV>_<PROJECT>_PASSWORD`

**Test code pattern (source files):** `{ACCOUNT_<PROJECT>_USERNAME_[OPTIONAL]}`
- Examples: `{ACCOUNT_COTS_USERNAME_1}`, `{ACCOUNT_PERISAI_USERNAME_ADMIN}`
- Also: `{BASE_URL_COTS}`, `{ACCOUNT_PERTAMINA_PASSWORD}`

**Data source:**
- CI/CD: Google Sheet with ENV prefix
- Local: `.env` file with ENV prefix
- Test code: without ENV prefix (resolveUtils auto-adds based on ENV variable)

❌ Deprecated: `GMAIL_*_USERNAME`, `<ROLE>_<PROJECT>_USERNAME`

### 6. Helpers and Configuration

- Reuse existing login/OTP helpers in the repo — don't duplicate in specs
- Use already-inspected resolvers and approved key references exactly
- In team normal resolvers, source uses `{BASE_URL_PRODUCT}`/`{ACCOUNT_PRODUCT_EMAIL}` and runtime adds environment prefix. Inspect actual helper contracts before key transformation
- Reuse repo OTP/email flow. If supported, get mailbox baseline before triggering email and exclude old messages
- Use stable semantic locators: test ID, role/name, label, then scoped stable CSS; XPath is last resort

### 7. Code Quality

- Every test must have at least one meaningful `expect(...)`
- Don't commit `test.only`
- Don't use `waitForTimeout` — use Playwright auto-waiting and web-first assertions
- Prefer `getByTestId`, `getByRole`, `getByLabel`, then stable CSS. XPath is last resort

### 8. Verification

Run the following checks:

```bash
# 0. Install dependencies (required after clone)
npm install

# 1. Check prerequisites
npm run speed -- doctor

# 2. Check standards
npm run speed -- check

# 3. Run full spec
npm run speed -- run <spec-path>
```

Verification rules:
- Run full spec, including all relevant Examples
- For shared helper changes, include relevant dependent coverage
- Don't blindly run business suites against shared accounts
- Read actual results and failure evidence
- Fix proven script defects, then repeat full verification after last source edit
- Previous passes don't verify later revisions

**Dummy test for environment verification:**

When verifying the environment works (not business tests), create a temporary dummy spec:

```typescript
import { test, expect } from '@playwright/test';

test('@speed @positive @low @dummy-smoke-staging @dummy DUMMY-001 Dummy sanity check', async ({ page }) => {
  await page.goto('data:text/html,<html><body><h1>Dummy</h1></body></html>');
  await expect(page.getByRole('heading', { name: 'Dummy' })).toBeVisible();
});
```

Run with `npm run speed -- run tests/speed/inadigital/dummy/dummy/dummy/dummy-check.spec.ts`, then delete the dummy folder. This confirms the toolchain works without touching business data or accounts.

### 9. Report Results

Use this concise result contract:

```text
Outcome: draft | verified locally | blocked | failed
Source: repo, branch, commit/revision, uncommitted changes
Scope: spec paths, TC IDs, Examples, environment and actor reference (no secrets)
Change: requested behavior and minimal correction
Browser: command, counts passed/failed/skipped/expected-failed and duration
Quality: command/version, blocking findings and advisory findings separately
Evidence: same-run sanitized report/trace paths; CI/MR link only if actually created
Remaining: unavailable checks, expected/actual blocker, next owner action
```

Don't fabricate counts, timing, source hashes, evidence links, or CI status.

## Expected Output

- Speed tests that pass `speed doctor` + `speed check` + `speed run`
- Tests following existing naming standards, tagging, and helpers
- Stable and maintainable tests
- Concise and reviewable result reports

## Templates Used

This skill doesn't use document templates. Output is test automation source code (`.spec.ts`).

For Speed spec examples, see [`examples/qa-web-automation-peruri/login-success.spec.ts`](../../examples/qa-web-automation-peruri/login-success.spec.ts).

## Verification Steps

1. Run `npm run speed -- doctor` — ensure all prerequisites are met
2. Run `npm run speed -- check` — ensure no standard violations
3. Run `npm run speed -- run <spec-path>` — ensure all Examples pass
4. Read actual results and failure evidence
5. Repeat verification after last source edit

## Limitations

- This skill is an agent guide, not an automatic QA Platform worker
- This skill doesn't provide automatic repair guards, hosted browsers, or Platform reporting
- This skill doesn't authorize merges or deployments
- This skill doesn't provide credentials or access to test environments — users must provide them through test data sheets
- This skill doesn't guarantee test passes — test passes depend on application quality and test data
- This skill is specific to INADigital Playwright repositories using Speed lane — for other projects, use `qa-web-automation`

## How to Understand Context

**Context sources to read:**
1. `docs/AI_SPEED_CONTEXT.md` in target repository
2. `AGENTS.md` in target repository
3. Playwright configuration (`playwright.speed.config.ts`)
4. Existing helpers/fixtures (login, OTP, etc.)
5. Existing Speed tests in the same scope
6. Environment variables and test data sheet

**Reading order:**
1. Read `AI_SPEED_CONTEXT.md` first
2. Read `AGENTS.md`
3. Read Speed Playwright configuration
4. Read relevant helpers/fixtures
5. Read existing Speed tests in the same scope
6. Read environment variables and test data sheet

**If context is insufficient:**
- Ask user for unclear requirements
- Ask user for unavailable test data
- Mark fields as `[Needs confirmation]` — don't fabricate

## Purpose of Each Field (in Speed Tests)

| Field | Purpose | Correct Example | Incorrect Example |
|-------|---------|-----------------|-------------------|
| Test title | Identify test completely | `@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful` | `test login` |
| File path | Organize tests according to Speed structure | `tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts` | `tests/login.spec.ts` |
| Run-suite tag | Group tests for combined execution | `@cots-pertamina-smoke-staging` | `@smoke` |
| TC ID | Registered identifier for traceability | `TC-LOGIN-001` | `TC001` |
| Locator | Identify UI elements stably | `page.getByRole('button', { name: 'Login' })` | `page.locator('div > button:nth-child(2)')` |
| Assertion | Verify expected results | `await expect(page).toHaveURL('/dashboard')` | `await page.waitForTimeout(3000)` |
| ENV variable | Provide test data securely | `{ACCOUNT_COTS_USERNAME_1}` | `'admin123'` |

## Standards Enforced by This Skill

### INADigital Speed Lane Standards

**What standards:**
- File paths MUST follow pattern: `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts`
- Tagging MUST be complete: `@speed`, `@positive`/`@negative`, severity (`@critical`/`@high`/`@medium`/`@low`), run-suite tag (`@<module>-<submodule>-<suite>-<env>`), feature tag, and TC ID
- Environment variables MUST follow pattern: `{BASE_URL_[PROJECT]}`, `{ACCOUNT_[PROJECT]_USERNAME}`, `{ACCOUNT_[PROJECT]_PASSWORD}` — resolved with `resolveUtils.resolvedValue()`
- Verification REQUIRED before commit: `speed doctor` + `speed check` + `speed run <spec-path>`
- FORBIDDEN to hardcode credentials, FORBIDDEN `waitForTimeout`, FORBIDDEN `test.only`
- Every test MUST have at least one meaningful `expect(...)`

**Sources:**
- `docs/AI_SPEED_CONTEXT.md` in `inadigital-web-test-automation-playwright` repo (261 lines)
- `.agents/skills/qa-web-automation/SKILL.md` in `inadigital-web-test-automation-playwright` repo (259 lines)
- `skills/` in `qa-automation-agent` repo (11 skills)
- `docs/AI_SPEED_AGENT_LATEST.md` in `qa-automation-agent` repo
- `docs/AI_SPEED_AGENT_TECHNICAL_REFERENCE.md` in `qa-automation-agent` repo
- `AGENTS.md` in `qa-automation-agent` repo

**Verification steps:**
1. Check file paths follow pattern `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts`
2. Check complete tagging: `@speed`, polarity, severity, run-suite, feature, TC ID
3. Check environment variables follow pattern `{BASE_URL_[PROJECT]}`, `{ACCOUNT_[PROJECT]_*}`
4. Check no hardcoded credentials
5. Check no `waitForTimeout` or `test.only`
6. Run `npm run speed -- doctor` — ensure all prerequisites are met
7. Run `npm run speed -- check` — ensure no standard violations
8. Run `npm run speed -- run <spec-path>` — ensure all Examples pass

### Playwright Best Practices Standards (General)

**What standards:**
- Locators must be stable and semantic: `getByTestId`, `getByRole`, `getByLabel` (priority), then stable CSS. XPath only as last resort.
- Assertions must be web-first: `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveValue()`, etc.
- Playwright auto-waiting — FORBIDDEN `waitForTimeout`
- One test = one clear business scenario

**Sources:**
- Playwright official documentation
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) (MIT)

**Verification steps:**
1. Check all locators use `getByRole`, `getByLabel`, `getByTestId`, or stable CSS
2. Check all assertions use web-first assertions
3. Check no `waitForTimeout` in code
4. Check every test has at least one meaningful `expect(...)`

## Rules Reference

This skill follows rules from `qa-agent-skills/rules/`:

| Rule ID | Category | Description |
|---------|----------|-------------|
| [AUTO-CONT-001](../../rules/automation-contract/execution-tags.md) | automation-contract | Execution tags — format `@speed @<polarity> @<severity> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID>` |
| [AUTO-CONT-002](../../rules/automation-contract/environment-config.md) | automation-contract | Environment configuration — ENV variable patterns `{BASE_URL_<PROJECT>}`, `{ACCOUNT_<PROJECT>_<FIELD>}` |
| [CODE-QUAL-001](../../rules/code-quality/centralized-config.md) | code-quality | Centralized configuration — use ENV variables, not hardcoded values |
| [CODE-QUAL-002](../../rules/code-quality/dry-principle.md) | code-quality | DRY principle — reuse login/OTP helpers, don't duplicate in specs |
| [CODE-QUAL-003](../../rules/code-quality/assertion-quality.md) | code-quality | Assertion quality — web-first assertions, no `waitForTimeout`, minimum 1 meaningful `expect()` |
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development — 1 Positive + 1 Negative + 1 Edge per AC |

**How to use:** When creating or repairing Speed tests, ensure all above rules are met. Especially for AUTO-CONT-001, Speed lane tagging is more specific than general web automation.

## Skill Details

### Who Are the Users

| User | How this skill helps them |
|------|---------------------------|
| INADigital QA Engineer | Create/fix Speed tests in INADigital Playwright repositories |
| INADigital QA Lead | Ensure Speed tests follow naming standards, tagging, and helpers |
| Speed lane Agent | Agent in `inadigital-web-test-automation-playwright` repository |
| `qa-automation-agent` Agent | Agent in `qa-automation-agent` repository (11 Speed skills) |

**Not for:** QA outside INADigital — use `qa-web-automation` (general).

### Input — What's Needed

| Input | Required/Optional | Source |
|-------|-------------------|--------|
| Test scenarios / TC IDs | Required | User, QATM |
| Project, module, submodule, feature | Required | Speed lane structure |
| Target URL / base URL | Required | Staging/production environment |
| Actor/role (username/password) | Required | Test data sheet (internal Google Sheets) |
| INADigital repo access | Required | `inadigital-web-test-automation-playwright` |
| Package `@peruri-qa/web-test-core` | Required | Internal npm registry |
| Environment (staging/production) | Required | User |

### Workflow — Detailed Steps

1. **Bind request to repo**: read `docs/AI_SPEED_CONTEXT.md`, `AGENTS.md`, inspect package scripts, test config, nearby tests
2. **Confirm mode**: create/extend/repair (implementation + verification), run unchanged (execution without edits), add steps (add coverage), review/report (assessment only)
3. **Determine file path**: `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts` — lowercase kebab-case
4. **Write complete tagging**: `@speed @<polarity> @<severity> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID> <business scenario>`
5. **Setup ENV variables**: pattern `{BASE_URL_[PROJECT]}`, `{ACCOUNT_[PROJECT]_USERNAME}`, `{ACCOUNT_[PROJECT]_PASSWORD}` — resolve via `resolveUtils.resolvedValue()`
6. **Reuse helpers**: existing login/OTP — don't duplicate in specs
7. **Code quality**: web-first assertions, no `waitForTimeout`, no `test.only`, semantic locators
8. **Verify**: `npm run speed -- doctor` → `npm run speed -- check` → `npm run speed -- run <spec-path>`
9. **Report**: outcome, source, scope, change, browser, quality, evidence, remaining

### Output — What's Expected

| Output | Format |
|--------|--------|
| Speed test file | `.spec.ts` at path `tests/speed/<project>/<module>/<submodule>/<feature>/` |
| Result report | Outcome + source + scope + change + browser + quality + evidence + remaining |
| Tests passing 3 gates | `speed doctor` + `speed check` + `speed run` — all pass |

### Rules/Standards Enforced

| Standard | Rule ID | Description |
|----------|---------|-------------|
| Execution tags (Speed) | AUTO-CONT-001 | Format `@speed @<polarity> @<severity> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID>` |
| Environment config (Speed) | AUTO-CONT-002 | ENV variable patterns `{BASE_URL_<PROJECT>}`, `{ACCOUNT_<PROJECT>_<FIELD>}` |
| Centralized config | CODE-QUAL-001 | ENV variables via resolveUtils, NO hardcode |
| DRY principle | CODE-QUAL-002 | Reuse login/OTP helpers, don't duplicate |
| Assertion quality | CODE-QUAL-003 | Web-first assertions, no `waitForTimeout`, minimum 1 meaningful `expect()` |
| Scenario standards | SCENARIO-GEN-001 | 1 Positive + 1 Negative + 1 Edge per AC |
| Speed path structure | (INA Digital) | `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts` |
| Speed verification gates | (INA Digital) | `speed doctor` + `speed check` + `speed run` |

### Example Results

**Compliant Speed test — ready to commit:**
```typescript
import { test, expect } from '@playwright/test';
import { resolveUtils } from '@peruri-qa/web-test-core';

test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful', async ({ page }) => {
  const baseUrl = resolveUtils.resolvedValue('{BASE_URL_COTS}');
  const username = resolveUtils.resolvedValue('{ACCOUNT_COTS_USERNAME_1}');
  const password = resolveUtils.resolvedValue('{ACCOUNT_COTS_PASSWORD}');

  await test.step('Navigate to login', async () => {
    await page.goto(`${baseUrl}/login`);
  });

  await test.step('Input credentials', async () => {
    await page.getByLabel('Username').fill(username);
    await page.getByLabel('Password').fill(password);
  });

  await test.step('Submit and verify', async () => {
    await page.getByRole('button', { name: 'Login' }).click();
    await expect(page).toHaveURL(/.*dashboard/);
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible();
  });
});
```

**Speed verification report:**
```text
Outcome: verified locally
Source: inadigital-web-test-automation-playwright, branch feat/login-pertamina, commit def456
Scope: tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts, TC-LOGIN-001
Change: new spec — login positive scenario
Browser: npm run speed -- run tests/speed/.../login-success.spec.ts, 1 passed, 0 failed, 8.3s
Quality: npm run speed -- check, 0 violations
Evidence: test-results/speed/ (sanitized)
Remaining: none
```

### Limitations

| Limitation | Description |
|------------|-------------|
| INADigital-specific | Only for INADigital Playwright repositories with Speed lane — other projects use `qa-web-automation` |
| Requires internal access | INADigital repository, package `@peruri-qa/web-test-core`, test data sheet, staging access |
| Doesn't provide credentials | Users must provide through test data sheet |
| Cannot be tested via MR loop | qa-skills-testing cannot loop-test this skill because it requires internal repository |
| Agent guide, not worker | Doesn't provide automatic repair guards, hosted browsers, or Platform reporting |

### Mapping to Templates & References

| Skill Component | Template/Reference | Location |
|-----------------|-------------------|----------|
| AI_SPEED_CONTEXT.md | 261 lines — main Speed guide | `inadigital-web-test-automation-playwright` |
| qa-web-automation SKILL.md | 259 lines — internal Playwright skill | `.agents/skills/` in INADigital repo |
| 11 qa-automation-agent skills | generate-script, repair-test-step, extend-existing, etc. | `skills/` in `qa-automation-agent` |
| AI_SPEED_AGENT_LATEST.md | Latest Speed agent guide | `docs/` in `qa-automation-agent` |
| AI_SPEED_AGENT_TECHNICAL_REFERENCE.md | Speed technical reference | `docs/` in `qa-automation-agent` |
| AGENTS.md | Agent configuration | Root `qa-automation-agent` |
| Speed spec example | `examples/qa-web-automation-peruri/login-success.spec.ts` | This repo |
| Rules | AUTO-CONT-001..002, CODE-QUAL-001..003, SCENARIO-GEN-001 | `rules/` |
| Core package | `@peruri-qa/web-test-core` | Internal npm registry |

## Live Verification Results (2026-12-12)

**Environment:** `inadigital-web-test-automation-playwright` repo, local clone at `/Users/qainadigital/WebstormProjects/inadigital-web-test-automation-playwright`

**Git access:** `git ls-remote` OK (GITLAB_HOST=git.inadigital.co.id)
**npm install:** OK (423 packages, `.npmrc` configured for GitHub Packages)
**@peruri-qa/web-test-core:** v2.47.2 installed

**speed doctor:**
```
[OK] Node.js: v22.19.0
[OK] npm: 10.9.3
[OK] Playwright: Version 1.65.1
[OK] @peruri-qa/web-test-core: 2.47.2
[OK] Speed config: playwright.speed.config.ts found
[OK] Speed folder: tests/speed found
Speed doctor passed.
```

**speed check:** 867 files checked, 19 blocking errors, 61 warnings, 22 suggestions
- 18 blocking: missing feature tag (TC ID present but no separate `@feature` tag)
- 1 blocking: naming violation
- 61 warnings: excessive `.nth()` usage (should use `getByRole`/`getByTestId`/`filter()`)

**speed run (dummy spec):** 1 passed (5.7s) — toolchain works end-to-end

**Status:** PARTIAL — toolchain verified live. Skill docs updated with gaps found. Not validated by Samuel.

## MR Compliance (Shared Guideline)

Before creating an MR, this skill MUST ensure the MR draft complies with the shared MR guideline at [`references/mr-guideline.md`](../../references/mr-guideline.md).

### What This Skill Checks
1. **Title format:** Conventional commit format with valid Module-Submodule
2. **Label:** Exactly one label (New Test / Improvement / Fix)
3. **Assignee:** Self-assigned to MR creator
4. **Description template:** Complete with Summary, Changes, Test Result, Screenshots
5. **Test evidence:** Mandatory for code changes
6. **Screenshots:** Mandatory for UI changes

### AI-Generated MR Workflow
1. Generate draft MR (title, label, assignee, description, evidence)
2. Show draft to human for review
3. Create MR in GitLab ONLY after human approval

**Never auto-create MR without human approval.**

### Source of Truth
All MR rules come from [`references/mr-guideline.md`](../../references/mr-guideline.md) — do not duplicate rules here.

## References

This skill is adapted from INADigital internal sources:
- `docs/AI_SPEED_CONTEXT.md` in `inadigital-web-test-automation-playwright` repo (261 lines)
- `.agents/skills/qa-web-automation/SKILL.md` in `inadigital-web-test-automation-playwright` repo (259 lines)
- `skills/` in `qa-automation-agent` repo (11 skills: generate-script, repair-test-step, extend-existing, local-browser-assistance, author-fixture, explain-stuck, explain-setup-failure, ai-review-precheck, generate-uat, generate-ui-contract, senior-qa-manager)
- `docs/AI_SPEED_AGENT_LATEST.md` in `qa-automation-agent` repo
- `docs/AI_SPEED_AGENT_TECHNICAL_REFERENCE.md` in `qa-automation-agent` repo
- `AGENTS.md` in `qa-automation-agent` repo
- **MR Guideline:** [`references/mr-guideline.md`](../../references/mr-guideline.md) — single source of truth for MR hygiene

This skill has no equivalent in trending GitHub repositories — it's specific to INADigital/QA Platform.
