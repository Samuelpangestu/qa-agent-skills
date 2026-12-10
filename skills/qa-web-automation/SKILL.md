---
name: qa-web-automation
description: Generate Playwright test code for web automation with best practices and standard structure.
version: 1.0.0
last_updated: 2026-12-24
status: Not validated by Samuel
priority: Not determined
validated_by: Samuel
---

# QA Web Automation (General)

Create, fix, or run stable, maintainable Playwright web automation tests that follow best practices. This skill is for any project — not specific to Peruri's internal framework.

## When to Use

- When QA needs to create new automation tests from existing scenarios
- When QA needs to fix failing or unstable automation tests
- When QA needs to run automation tests and report results
- When QA needs to review quality of existing automation tests

## When NOT to Use

- When you need to generate tests for INADigital Speed lane repositories — use `qa-web-automation-peruri`
- When you need to generate QATM scenarios — use `qatm-content-generator`
- When you need to review test code compliance — use `ai-review-compliance`
- When you need to create documents (Test Plan, SIT Report, UAT) — use `test-plan-doc`, `test-reporting`, or `uat-doc`

## Demo Application for Testing

This repo provides a simple login demo application at `examples/qa-web-automation/demo-app/` for end-to-end testing purposes.

### How to Run Demo App

```bash
cd examples/qa-web-automation/demo-app
npm install
npm start
```

The application will run at `http://localhost:3000`.

### Test Credentials

- **Valid:** username=`admin`, password=`password123`
- **Invalid:** any username/password other than above

### Example Test with Demo App

See `examples/qa-web-automation/demo-login.spec.ts` for an example Playwright test that can be run directly against this demo app.

```bash
# From repo root
cd examples/qa-web-automation
npm install
npx playwright test demo-login.spec.ts
```

## Quick Start Guide — Setup Project from Scratch

**For projects that don't have Playwright yet:**

```bash
# 1. Initialize Node.js project (if package.json doesn't exist)
npm init -y

# 2. Install Playwright Test
npm install --save-dev @playwright/test

# 3. Install browser (Chromium for web testing)
npx playwright install chromium

# 4. Create minimal folder structure
mkdir -p tests

# 5. Create playwright.config.ts configuration file
```

**Minimal folder structure:**
```
project-root/
├── package.json
├── playwright.config.ts
├── tests/
│   └── example.spec.ts
└── .env (optional, for test data)
```

**playwright.config.ts template:**
```typescript
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  timeout: 30000,
  expect: {
    timeout: 5000
  },
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
  },
  projects: [
    {
      name: 'chromium',
      use: { browserName: 'chromium' },
    },
  ],
});
```

## Setup Environment Variables

**To store test data (credentials, URLs, etc.):**

**1. Create `.env` file at project root:**
```bash
# .env
BASE_URL=http://localhost:3000
USERNAME_TEST=admin
PASSWORD_TEST=password123
```

**2. Install dotenv (optional, to load .env in Node.js):**
```bash
npm install --save-dev dotenv
```

**3. Load .env in playwright.config.ts:**
```typescript
import { defineConfig } from '@playwright/test';
import dotenv from 'dotenv';

dotenv.config(); // Load .env file

export default defineConfig({
  // ... other config
  use: {
    baseURL: process.env.BASE_URL,
  },
});
```

**4. Access in test files:**
```typescript
import { test, expect } from '@playwright/test';

test('login test', async ({ page }) => {
  const username = process.env.USERNAME_TEST;
  const password = process.env.PASSWORD_TEST;
  
  await page.goto('/login');
  await page.getByLabel('Username').fill(username);
  await page.getByLabel('Password').fill(password);
  await page.getByRole('button', { name: 'Login' }).click();
});
```

**5. Create `.env.example` for documentation (without actual values):**
```bash
# .env.example
BASE_URL=http://localhost:3000
USERNAME_TEST=
PASSWORD_TEST=
```

**Note:** Don't commit `.env` to git! Add it to `.gitignore`:
```
.env
```

## Complete Example — Login Test (Copy-Paste Ready)

**File: `tests/login.spec.ts`**
```typescript
import { test, expect } from '@playwright/test';

test.describe('Login Functionality', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
  });

  test('@positive @high @login TC-LOGIN-001 Login successful with valid credentials', async ({ page }) => {
    await test.step('Input username', async () => {
      await page.getByLabel('Username').fill(process.env.USERNAME_TEST || '');
    });

    await test.step('Input password', async () => {
      await page.getByLabel('Password').fill(process.env.PASSWORD_TEST || '');
    });

    await test.step('Click login button', async () => {
      await page.getByRole('button', { name: 'Login' }).click();
    });

    await test.step('Verify success message', async () => {
      const message = page.locator('#message');
      await expect(message).toBeVisible();
      await expect(message).toHaveClass(/success/);
      await expect(message).toContainText('Login successful');
    });
  });

  test('@negative @high @login TC-LOGIN-002 Login failed with wrong credentials', async ({ page }) => {
    await test.step('Input wrong credentials', async () => {
      await page.getByLabel('Username').fill('wronguser');
      await page.getByLabel('Password').fill('wrongpass');
    });

    await test.step('Click login button', async () => {
      await page.getByRole('button', { name: 'Login' }).click();
    });

    await test.step('Verify error message', async () => {
      const message = page.locator('#message');
      await expect(message).toBeVisible();
      await expect(message).toHaveClass(/error/);
      await expect(message).toContainText('Login failed');
    });
  });
});
```

**How to run:**
```bash
npx playwright test tests/login.spec.ts
```

## Required Input

- Test scenarios or test cases to be automated
- Target application URL to be tested
- Test environment (development, staging, production)
- Required test data (username, password, etc.) — provided by user or from test data sheet
- Requirements or acceptance criteria to be verified

## Workflow

### 1. Understand Scenario and Context

- Read requirements or acceptance criteria to be verified
- Identify main steps in the scenario
- Determine required test data
- Identify expected results for each step

### 2. Setup and Configuration

- Ensure Playwright is installed in the project
- Use existing Playwright configuration in the project (if any)
- Use existing helpers/fixtures for login, OTP, etc. — don't duplicate
- Use environment variables for URLs and credentials — don't hardcode

### 3. Write Test Automation

Follow these principles:

**Stable Locators:**
- Prefer `getByTestId`, `getByRole`, `getByLabel`, then stable CSS
- XPath is last resort
- Avoid locators that depend on changeable text
- Scope locator to appropriate container if there are duplicate labels

**Web-First Assertions:**
- Use `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveValue()`, etc.
- Avoid `isVisible()` or `count()` as assertions — they don't wait
- Use Playwright auto-waiting — don't add `waitForTimeout`

**Clear Test Structure:**
- One test = one business scenario
- Use `test.step()` to group steps
- Give clear and descriptive test names
- Include appropriate tags: `@positive` or `@negative`, severity (`@critical`, `@high`, `@medium`, `@low`)

**Test Data:**
- Use environment variables for credentials and URLs
- Generate unique data once per test if needed (e.g., new record name)
- Reuse generated values for assertions and cleanup
- Don't hardcode test data inside tests

**Cleanup:**
- Delete test data created by the test (if needed)
- Scope cleanup only to data created by that test itself
- Don't delete shared data or data belonging to other tests

### 4. Verify Test

- Run test in requested environment
- Read actual results and failure evidence (if any)
- Fix proven script defects — don't weaken assertions
- Repeat verification after last source edit
- Ensure all Examples/data rows have been tested

### 5. Report Results

Provide concise report:
- Spec paths changed/created
- Branch/revision source
- Environment and actor used
- Verification commands run
- Browser results (pass/fail/blocked)
- Quality check results (if any)
- Evidence paths (sanitized)
- Remaining blockers (if any)

## Expected Output

- Stable and maintainable Playwright automation tests
- Tests pass in requested environment
- Tests follow best practices (stable locators, web-first assertions, no `waitForTimeout`)
- Concise and reviewable result reports

## Templates Used

This skill doesn't use document templates. Output is automation test source code (`.spec.ts` or `.test.ts`).

For Playwright spec examples, see [`examples/qa-web-automation/login-example.spec.ts`](../../examples/qa-web-automation/login-example.spec.ts).

## Verification Steps

1. Run test in requested environment: `npx playwright test <spec-path>`
2. Read actual results and failure evidence
3. Ensure all assertions pass
4. Run quality check (if any): `npm run lint`, `npm run type-check`
5. Ensure no `test.only`, `waitForTimeout`, or hardcoded credentials

## Troubleshooting

### Browser not installed
**Problem:** Error "Executable doesn't exist" or "browser not found"

**Solution:**
```bash
# Install Chromium browser
npx playwright install chromium

# Install all browsers (Chromium, Firefox, WebKit)
npx playwright install

# Install with dependencies (Linux only)
npx playwright install --with-deps chromium
```

### Server not running during test
**Problem:** Error "net::ERR_CONNECTION_REFUSED" or "Failed to fetch"

**Solution:**
1. Ensure application server is running before tests
2. Or use `webServer` config in `playwright.config.ts`:
```typescript
export default defineConfig({
  webServer: {
    command: 'npm run dev',
    port: 3000,
    timeout: 120000,
    reuseExistingServer: !process.env.CI,
  },
});
```

### Element not found
**Problem:** Error "locator.click: Error: strict mode violation" or "waiting for locator"

**Solution:**
1. Use more specific locator:
```typescript
// ❌ Wrong - too generic
await page.locator('button').click();

// ✅ Correct - specific with role and name
await page.getByRole('button', { name: 'Submit' }).click();
```

2. Wait for element to be visible before interaction:
```typescript
await expect(page.getByRole('button')).toBeVisible();
await page.getByRole('button').click();
```

3. Check if element exists in DOM:
```typescript
const button = page.getByRole('button');
await expect(button).toHaveCount(1);
```

### Timeout error
**Problem:** Error "Timeout 30000ms exceeded"

**Solution:**
1. Increase timeout for specific test:
```typescript
test('slow test', async ({ page }) => {
  test.setTimeout(60000); // 60 seconds
  // ... test code
});
```

2. Or increase global timeout in config:
```typescript
export default defineConfig({
  timeout: 60000, // 60 seconds per test
  expect: {
    timeout: 10000, // 10 seconds per assertion
  },
});
```

3. Use Playwright auto-waiting (don't use `waitForTimeout`):
```typescript
// ❌ Wrong
await page.waitForTimeout(3000);
await page.click('button');

// ✅ Correct - Playwright auto-wait
await page.click('button');
```

### Environment variables not readable
**Problem:** `process.env.VARIABLE` returns `undefined`

**Solution:**
1. Ensure `.env` file exists at project root
2. Install and load `dotenv` in `playwright.config.ts`:
```typescript
import dotenv from 'dotenv';
dotenv.config();
```

3. Restart test runner after updating `.env`
4. Check variable name (case-sensitive):
```bash
# .env
BASE_URL=http://localhost:3000  # ✅ UPPERCASE

# test file
process.env.BASE_URL  # ✅ Match
process.env.base_url  # ❌ Wrong case
```

### Test passes locally but fails in CI
**Problem:** Test runs locally but times out/fails in CI environment

**Solution:**
1. Use `webServer` config to auto-start server
2. Add retry for flaky tests:
```typescript
export default defineConfig({
  retries: process.env.CI ? 2 : 0,
});
```

3. Run browser in headless mode in CI:
```typescript
export default defineConfig({
  use: {
    headless: true,
  },
});
```

4. Check resource limits in CI (memory, CPU)

## Limitations

- This skill is an agent guide, not an automatic QA Platform worker
- This skill doesn't provide automatic repair guards, hosted browsers, or Platform reporting
- This skill doesn't authorize merges or deployments
- This skill doesn't provide credentials or access to test environments — users must provide them
- This skill doesn't guarantee test passes — test passes depend on application quality and test data

## Final Report Format

```text
Outcome: draft | verified locally | blocked | failed
Source: repo, branch, commit/revision, uncommitted changes
Scope: spec paths, test IDs, Examples, environment and actor reference (no secrets)
Change: requested behavior and minimal correction
Browser: command, counts passed/failed/skipped/expected-failed and duration
Quality: command/version, blocking findings and advisory findings separately
Evidence: same-run sanitized report/trace paths; CI/MR link only if actually created
Remaining: unavailable checks, expected/actual blocker, next owner action
```

Don't fabricate counts, timing, source hashes, evidence links, or CI status.

## How to Understand Context

**Context sources to read:**
1. Requirements or acceptance criteria to be verified
2. Existing Playwright configuration in project
3. Existing helpers/fixtures (login, OTP, etc.)
4. Existing tests in project (for pattern reference)
5. Available environment variables

**Reading order:**
1. Read requirements/acceptance criteria first
2. Read Playwright configuration (playwright.config.ts)
3. Read relevant helpers/fixtures
4. Read existing tests in same scope
5. Read available environment variables

**If context is insufficient:**
- Ask user for unclear requirements
- Ask user for unavailable test data
- Mark fields as `[Needs confirmation]` — don't fabricate

## Purpose of Each Field (in Tests)

| Field | Purpose | Correct Example | Incorrect Example |
|-------|---------|-----------------|-------------------|
| Test title | Describe tested scenario | `@positive @high @login TC-LOGIN-001 Login successful` | `test 1` |
| Locator | Identify UI elements stably | `page.getByRole('button', { name: 'Login' })` | `page.locator('div > button:nth-child(2)')` |
| Assertion | Verify expected results | `await expect(page).toHaveURL('/dashboard')` | `await page.waitForTimeout(3000)` |
| Test data | Provide data for tests | `process.env.ACCOUNT_STAGING_USERNAME` | `'admin123'` |

## Standards Enforced by This Skill

### Playwright Best Practices Standards

**What standards:**
- Locators must be stable and semantic: `getByTestId`, `getByRole`, `getByLabel` (priority), then stable CSS. XPath only as last resort.
- Assertions must be web-first: `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveValue()`, etc. Not `isVisible()` or `count()` which don't wait.
- FORBIDDEN to use `waitForTimeout` — use Playwright auto-waiting.
- FORBIDDEN to commit `test.only` — this will cause other tests not to run in CI.
- One test = one clear business scenario.
- Test data must go through environment variables — FORBIDDEN to hardcode credentials.
- Cleanup test data created by tests (if needed).

**Sources:**
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) (MIT, v5.0.0)
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) (MIT)
- [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) (MIT)
- [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) (MIT)
- Playwright official documentation

**Verification steps:**
1. Check all locators use `getByRole`, `getByLabel`, `getByTestId`, or stable CSS (not XPath unless forced)
2. Check all assertions use web-first assertions (`expect(locator).toBeVisible()`, etc.)
3. Check no `waitForTimeout` in code
4. Check no `test.only` in code
5. Check no hardcoded credentials (username, password, token) — all via environment variables
6. Check every test has at least one meaningful `expect(...)`
7. Run `npx playwright test <spec-path>` and ensure all tests pass

### Test Naming and Tagging Standards

**What standards:**
- Test title must be clear and descriptive: describe business scenario being tested
- Tags must be complete: `@positive` or `@negative`, severity (`@critical`, `@high`, `@medium`, `@low`), and TC ID
- Spec file names must be descriptive: `<feature>-<scenario>.spec.ts`

**Sources:**
- Playwright community conventions
- ISTQB CTFL — test case naming conventions

**Verification steps:**
1. Check test title describes business scenario (not "test 1" or "test login")
2. Check complete tags: polarity, severity, TC ID
3. Check descriptive file names following kebab-case convention

## Rules Reference

This skill follows rules from `qa-agent-skills/rules/`:

| Rule ID | Category | Description |
|---------|----------|-------------|
| [CODE-QUAL-001](../../rules/code-quality/centralized-config.md) | code-quality | Centralized configuration — use environment variables for URLs, credentials, timeouts |
| [CODE-QUAL-002](../../rules/code-quality/dry-principle.md) | code-quality | DRY principle — reuse step definitions, helper methods, test data |
| [CODE-QUAL-003](../../rules/code-quality/assertion-quality.md) | code-quality | Assertion quality — meaningful assertions, no self-comparison, use web-first assertions |
| [AUTO-CONT-001](../../rules/automation-contract/execution-tags.md) | automation-contract | Execution tags — format `@<module>-<submodule>-<suite>-<env>` in every scenario |
| [AUTO-CONT-002](../../rules/automation-contract/environment-config.md) | automation-contract | Environment configuration — environment switching, secret management |
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development — 1 Positive + 1 Negative + 1 Edge per AC, Given/When/Then format |

**How to use:** When creating or reviewing automation tests, ensure all above rules are met. Every violation will be flagged by AI review according to severity listed in the rule.

## Skill Details

### Who Are the Users

| User | How this skill helps them |
|------|---------------------------|
| QA Engineer (general) | Create Playwright tests for any project — no need to know internal framework |
| QA Engineer (non-Peruri) | This skill is the only option for projects outside INADigital |
| Developers | Write automation tests for their own applications |
| Other agents | Called when agent is asked to "create Playwright tests for project X" |

### Input — What's Needed

| Input | Required/Optional | Source |
|-------|-------------------|--------|
| Test scenarios / test cases | Required | User, QATM, or requirements document |
| Target application URL | Required | User |
| Environment (dev/staging/prod) | Required | User |
| Test data (credentials, etc.) | Required | User — skill does NOT provide |
| Existing Playwright configuration | Optional | `playwright.config.ts` in project |
| Existing helpers/fixtures | Optional | Project (login, OTP, etc.) |

### Workflow — Detailed Steps

1. **Understand scenario**: read requirements/acceptance criteria, identify main steps, determine test data, identify expected results
2. **Setup configuration**: ensure Playwright is installed, use existing config, reuse helpers/fixtures, use env vars
3. **Write tests**:
   - Locators: `getByTestId` > `getByRole` > `getByLabel` > stable CSS > XPath (last)
   - Assertions: web-first (`expect(locator).toBeVisible()`, etc.) — not `isVisible()` or `count()`
   - Structure: 1 test = 1 business scenario, `test.step()` for grouping
   - Tags: `@positive`/`@negative`, severity (`@critical`/`@high`/`@medium`/`@low`), TC ID
   - Data: env vars, generate unique once per test, reuse for assertions and cleanup
   - Cleanup: delete own test data, don't delete shared data
4. **Verify**: run `npx playwright test <spec-path>`, read results, fix defects, repeat
5. **Report**: outcome, source, scope, change, browser result, quality, evidence, remaining

### Output — What's Expected

| Output | Format |
|--------|--------|
| Playwright test file | `.spec.ts` or `.test.ts` |
| Result report | Outcome + source + scope + change + browser + quality + evidence + remaining |
| Tests pass in target environment | `npx playwright test` — all pass |

### Rules/Standards Enforced

| Standard | Rule ID | Description |
|----------|---------|-------------|
| Centralized config | CODE-QUAL-001 | Env vars for URLs, credentials, timeouts — NO hardcode |
| DRY principle | CODE-QUAL-002 | Reuse helpers, don't duplicate setup/login |
| Assertion quality | CODE-QUAL-003 | Web-first assertions, meaningful, no self-comparison |
| Execution tags | AUTO-CONT-001 | Format `@<module>-<submodule>-<suite>-<env>` |
| Environment config | AUTO-CONT-002 | Environment switching, secret management |
| Scenario standards | SCENARIO-GEN-001 | 1 Positive + 1 Negative + 1 Edge per AC, Given/When/Then |
| Playwright best practices | (community) | Stable locators, web-first assertions, no `waitForTimeout`, no `test.only` |
| Naming & tagging | (community) | Descriptive title, complete tags, kebab-case files |

### Example Results

**Compliant test — ready to commit:**
```typescript
import { test, expect } from '@playwright/test';

test.describe('Login Functionality', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
  });

  test('@positive @high @login TC-LOGIN-001 Login successful with valid credentials', async ({ page }) => {
    await test.step('Input credentials', async () => {
      await page.getByLabel('Username').fill(process.env.USERNAME_TEST || '');
      await page.getByLabel('Password').fill(process.env.PASSWORD_TEST || '');
    });

    await test.step('Submit login', async () => {
      await page.getByRole('button', { name: 'Login' }).click();
    });

    await test.step('Verify dashboard', async () => {
      await expect(page).toHaveURL('/dashboard');
      await expect(page.locator('h1')).toContainText('Welcome');
    });
  });
});
```

**Verification result report:**
```text
Outcome: verified locally
Source: repo qa-agent-skills, branch docs/skill-detail, commit abc123
Scope: tests/login.spec.ts, TC-LOGIN-001
Browser: npx playwright test tests/login.spec.ts, 1 passed, 0 failed, 5.2s
Quality: npx eslint tests/, 0 errors, 0 warnings
Evidence: test-results/ (sanitized)
Remaining: none
```

### Limitations

| Limitation | Description |
|------------|-------------|
| Agent guide, not worker | Doesn't provide automatic repair guards, hosted browsers, or Platform reporting |
| Doesn't provide credentials | Users must provide their own test data |
| Doesn't guarantee test passes | Passes depend on application quality and test data |
| Doesn't authorize merge/deploy | This skill is only for creating and verifying tests |
| Not Peruri-specific | For INADigital Speed lane, use `qa-web-automation-peruri` |

### Mapping to Templates & References

| Skill Component | Template/Reference | Location |
|-----------------|-------------------|----------|
| Demo app | `examples/qa-web-automation/demo-app/` | This repo |
| Demo test | `examples/qa-web-automation/demo-test.spec.ts` | This repo |
| Login test example | `examples/qa-web-automation/login-example.spec.ts` | This repo |
| Playwright config template | `playwright.config.ts` (template in SKILL.md) | SKILL.md § Quick Start |
| Rules | CODE-QUAL-001..003, AUTO-CONT-001..002, SCENARIO-GEN-001 | `rules/` |
| lackeyjb/playwright-skill | MIT, v5.0.0 | GitHub |
| Playwright docs | Official | playwright.dev |

## References

This skill is adapted from the following references (all MIT):
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) (3,337★, v5.0.0) — General Playwright automation
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) (429★) — Playwright best practices
- [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) (448★) — Playwright best practices
- [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) (399★, 46 skills) — Test automation skill registry
- [a-saven/agent-skills](https://github.com/a-saven/agent-skills) — Playwright MCP QA
