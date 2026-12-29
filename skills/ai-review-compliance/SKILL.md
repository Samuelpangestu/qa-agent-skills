---
name: ai-review-compliance
description: Ensure generated code complies with AI review rules (R1-R21) to minimize feedback from AI reviewers. Use when generating new test code, modifying existing test code, or reviewing your own code before commit.
version: 1.1.3
last_updated: 2026-12-29
status: PASS
validated_date: 2026-12-11
priority: P0
validated_by: Samuel
---

# AI Review Compliance

This skill ensures generated code complies with AI review rules (R1-R21) to minimize feedback from AI reviewers.

## When to Use / When to Use This Skill

- Generate new test code (API, Web, Performance)
- Modify existing test code
- Review your own code before commit
- Other agents ask to "create code that complies with AI review"

## When NOT to Use

- When you need to generate documents (Test Plan, SIT Report, UAT) — use `test-plan-doc`, `test-reporting`, or `uat-doc`
- When you need to generate QATM scenarios — use `qatm-content-generator`
- When you need to review application code (not test code) — use `qa-application-review`
- When you need to validate other skills — use `qa-skills-testing`

## AI Review Rules (R1-R21)

### Review publication contract

- A model category such as PLAYWRIGHT or MAINTAINABILITY is not a policy rule.
  Coalesce it with an exact source-proven policy finding only when rule meaning,
  file and line agree; summary and inline share the policy ID and table severity.
- A conditional failure warning needs concrete reproduction evidence. Do not
  count hypothetical startup/resource failures as reproduced defects. Preserve
  independently source-proven findings and reports with reproduction evidence.
- MR metadata must preserve required `DO NOT MERGE` markers on owned dummy MRs.
  Never recommend removing/replacing the marker with Draft or a label.
- R19 snapshot assertions on Playwright locator count/text are SUGGESTION unless
  a race is reproduced. Array/data counts are not locator snapshots. Intentional
  payment/processing snapshots require the documented marker, completed-process
  evidence and final web assertion; do not silently discard valid R19 advice as
  cosmetic advice. The bounded local emitter does not establish runtime races.

### Speed path scope (SPEED-PATH)

Apply the Speed scenario path and `.spec.ts` naming check to files that define
Speed test scenarios. Imported helpers, page objects, fixture definitions,
data factories and configuration files do not need a scenario filename or the
five-segment scenario directory structure. An exported helper alone is not a
scenario, even when its existing filename ends in `.spec.ts`. Comments and
example strings are not executable test declarations.

Keep these support files in review for applicable credential, error-handling
and code-quality rules. Do not skip their entire review to avoid a path finding.
For shared helper/fixture changes, inspect imports and require execution evidence
for affected scenarios and branches under R3/R14. The detector owns this scope
check; `qa-web-automation-peruri` owns the authoring layout guidance. Existing
SPEED-PATH severity is unchanged.

### R1: Shared Data Mutation
**SUGGESTION** for tests that modify shared data in QA.
- ✅ Explain data identity, isolation, and cleanup
- ❌ Don't escalate severity just because of shared mutation

### R2: TC ID and Scenario Variations
- ✅ Data variations for 1 business TC can use the same ID with different titles
- ✅ Different business TCs must use different IDs (follow QATM)
- 🟡 WARNING only if mapping conflict is proven
- ❌ Don't fabricate new IDs

### R3/R14: Evidence Required
Every MR must have an evidence section:
- Commands executed
- Scope/scenario tested
- Results (passed/failed/skipped)
- Commit tested
- Screenshot/report

**Severity:**
- 🔴 BLOCKER when an affected flow/shared-helper branch lacks execution evidence (R3/R14)
- 🟢 SUGGESTION when the required registry is unavailable; disclose the limit

### R4/R5: Execution Tag
- ✅ Term used: "execution tag" (not "daily tag")
- ✅ Source of truth: QA Platform Automation Contract
- 🔴 BLOCKER if:
  - `@e2e`/`@regression` tag is missing but test is main contract
  - Tag doesn't match tested scope (e.g., API test tagged `@web`)
  - Execution tag is required for pipeline selection but missing
- 🟢 SUGGESTION if:
  - Tag exists but naming is inconsistent (e.g., `@E2E` vs `@e2e`)
  - Tag is optional for tests that aren't main contracts
  - Registry is unavailable
- ❌ Don't guess prefix from folder
- ❌ Don't force literal "daily" on all scenarios

### R6: Performance Sizing
**SUGGESTION** for:
- VU, target RPS, threshold, think time without measurement/contract
- Different workload targets and minimum thresholds

❌ Don't:
- Lower VU just for uniformity
- Replace arrival-rate with VU stages just to match peers
- Claim memory leak without inspecting generator lifecycle

### R7: DRY and Long Scenarios
- 🟢 SUGGESTION for repeated setup/payload/helper
- 🟡 WARNING if:
  - Naming convention violation causes ambiguity or bug (e.g., `baseUrl` vs `base_url` in same file)
  - Formatting error causes parse failure or lint error
  - Inconsistent naming in same test suite (3+ files)
  - Boilerplate repeated 3+ times
  - 50+ lines of duplication that could be eliminated with helper
- 🟢 SUGGESTION if:
  - Minor naming inconsistency without functional impact
  - Cosmetic formatting (spacing, indentation) that doesn't affect execution
  - Single file with naming that could be improved

### R8: JSON Schema without Required
**SUGGESTION** until required field contract is proven.
- ❌ Don't add required based on guesses
- ❌ Don't weaken valid constraints

### R9: Cosmetics
**Inline SUGGESTION** for:
- Format, grammar, comments
- Return type, title scope
- Path consistency

✅ Valid syntax cannot be called syntax error
❌ Lint claims need actual repo lint rules

### R10: ENV Naming
- ✅ Prefix follows data type + clear module name
- 🟢 SUGGESTION for naming concerns
- ❌ Don't force ACCOUNT_ for device ID or non-account data
- ✅ Check env/Sheets/core getter mechanism before requesting new key

**R10-CRED: Hardcoded Credentials (BLOCKER)**
- 🔴 BLOCKER for literal credential values in source code (password, secret, api_key, token)
- ✅ Use environment variables, config resolvers, or secret management
- ✅ Placeholder values like `{ACCOUNT_PORTAL_PASSWORD}` are NOT credentials
- ✅ Format placeholders filled from the environment (`%s`, `%d`), `${...}` interpolation, and textual env lookups (`process.env.*`, `System.getenv(...)`) are NOT credentials; a literal alongside a placeholder still is
- ✅ Gateway redaction markers like `[PASSWORD_QUOTED_REDACTED]`, `REDACTED`, `***`, `<redacted>` are NOT credentials — they are exempt
- ❌ Comment marker `static-check-allow-credential` is for static analysis tools ONLY, NOT for AI review exemption
- ❌ Do NOT treat files with `static-check-allow-credential` as safe if they contain real credential values
- ✅ AI review must detect real hardcoded credentials regardless of static-check markers

### R11: Exact Error Message
**SUGGESTION** — author chooses exact vs substring according to contract.

### R12: Comment Lifecycle
When rerunning:
- ✅ Revalidate against latest source
- ✅ Resolve findings that have been fixed
- ✅ Maintain valid findings
- ❌ Don't conclude all old findings are fixed from empty model output
- ✅ Severity summary and inline must match
- ✅ Preserve threads containing human discussion

### R13: Hypothetical Risks
❌ Ignore risks that only appear if code changes in the future.
✅ Safe null config on all currently used methods = ignore.

### R15: Locator Uniqueness
**WARNING** for locators not proven unique.
- ✅ Suggestion must prove uniqueness or narrow scope
- ❌ Don't automatically add `.first()` as solution
- ✅ Distinguish "not yet verified" from "strict-mode error already occurred"
- ✅ **Exception — first-row visibility/snapshot:** `.first()` **may** be used to check visibility or snapshot of first table row (not for action locators). Marker `// first-row-allow` can be used to indicate this is intentional.
  - ✅ `await expect(page.locator('.row').first()).toBeVisible()` — OK for visibility check
  - ✅ `const firstRowText = await page.locator('.row').first().innerText()` — OK for snapshot
  - ❌ `await page.locator('.row').first().click()` — WARNING, action locator must be unique

### R16: Invisible Helpers
**SUGGESTION** for author verification.
- ✅ AI must try to trace implementation and export
- ❌ Don't claim method is missing just because context doesn't include it

### R17: Vacuous Assertions
**WARNING** if business scenario objective hasn't been proven by other assertions.
**SUGGESTION** if other assertions already prove it.

✅ Read entire scenario and helpers before judging
❌ Status code/schema alone doesn't necessarily prove filter/permission/status change behavior

**Anti-FP rules (v1.5.13):**
- A test with ANY `expect()`, `assert()`, or `.should()` call is NOT vacuous. Only flag tests with ZERO assertion calls.
- `expect(value).toBeGreaterThan(0)` is a meaningful assertion — do NOT flag as R17.
- `assertNotNull(x)`, `assertTrue(x > 0)`, `assertFalse(x.isEmpty())` are meaningful — do NOT flag.
- Only flag: test body has no `expect`/`assert`/`.should`/`assertNotNull`/`assertTrue`/`assertFalse` at all.

### R18: Default Timeout in Helpers
**WARNING** for every change to default page timeout mid-helper.
✅ Suggest per-action timeout if long need is only for specific actions.

### R19: Snapshot Assertions
**SUGGESTION** for count/text snapshot vs web-first assertion.
**WARNING** if race condition or flakiness is proven.
- ✅ **Exception — payment/processing context:** Quota snapshot via `innerText`/`textContent` after payment process or long-running operations **may** be used if:
  1. There's an explicit marker (e.g., `// speed-check-allow`) indicating this is intentional
  2. Snapshot is done after process completes (not during loading)
  3. There's a final web assertion after snapshot proving final result
  - ✅ `await page.waitForTimeout(3000); const quota = await page.locator('.quota').innerText();` with `speed-check-allow` marker and final assertion — OK
  - ❌ `await page.waitForTimeout(5000); expect(await page.locator('.status').innerText()).toBe('success');` without marker and without final web assertion — SUGGESTION

### R20: Optional Popups
**SUGGESTION** to verify popup nature.
**WARNING** if popup is proven optional and click immediately causes failure.

### R21: Schema Keyword Doesn't Match Type
**WARNING** if constraint is proven ineffective.
Example: string type uses `minimum` to limit length.
✅ Replacement value still follows contract
❌ Don't guess `minLength` just from visible numbers

### Thread.sleep / Polling with Deadline
- `Thread.sleep()` in Java/API tests **is allowed** when it's a polling loop with deadline and assertion (e.g., `while (elapsed < timeout) { check(); if (ok) break; sleep(pollInterval); }` with `AssertionError` if timeout). This is not hardcoded delay — this is polling.
- **Hardcoded `Thread.sleep()` without polling loop** = SUGGESTION to replace with wait condition or assertion.

### Large Truncated Diffs
- If diff is too large and reviewer truncates some files (low-signal or too large), reviewer **MUST**:
  1. List files **not reviewed** explicitly in review output
  2. Recommend MR split or separate re-review for truncated files
  3. **NOT** claim full coverage if files weren't reviewed
- Example format: `> ℹ️ Large MR: diff reviewed in 2 parts. Truncated diff: file-a.json, file-b.json. These files were not reviewed.`

### Stale Rules / Re-review After Pin Bump
- If QA rules version in review is **older** than version pinned in repo, that review is **STALE**.
- Reviewer or pipeline **MUST** trigger re-review with latest rules version if:
  1. Pin version bumped (e.g., from v0.3.0 to v0.6.0)
  2. MR is still open and not merged
- Stale review cannot be used as compliance reference — findings may not follow latest rules.

### Exception Markers for Allowed Patterns
- Some patterns usually flagged can be allowed with **explicit markers** in comments:
  - `// speed-check-allow` — for `waitForTimeout` in payment/processing context (R19)
  - `// first-row-allow` — for `.first()` on visibility/snapshot check (R15)
- Marker must be on same line or line before allowed pattern.
- Reviewer **does NOT** need to flag patterns with markers, but can still SUGGEST for verification.

### Error Scope That Stops Execution
🔴 BLOCKER for proven scope errors that stop execution path.
✅ Playwright transforms TypeScript without type check
✅ Test can start, then ReferenceError when undefined variable is executed
✅ Explain failure stage precisely

## MR Hygiene Checks (Deterministic)

This skill also checks MR-level hygiene per the shared guideline at [`references/mr-guideline.md`](../../references/mr-guideline.md).

### BLOCKER-Level MR Checks
- **Title format:** Must follow `<type>(<scope>): <description>` conventional commit format
- **Module-Submodule:** Scope must be a known Module-Submodule from QA Platform config (not ambiguous, not partial)
- **Type vs change:** `feat` for new features (MINOR), `fix` for bug fixes (PATCH), `BREAKING CHANGE`/`!:` for MAJOR. Wrong type = wrong version bump = BLOCKER

### WARNING-Level MR Checks
- **Label:** Exactly one label applied (New Test / Improvement / Fix)
- **Assignee:** MR must be self-assigned
- **Description template:** Must include Summary (with JIRA ID), Changes, Test Result, Screenshots sections
- **Test evidence:** Mandatory for code changes (command + status + scope + screenshot)
- **Screenshots:** Mandatory for UI changes
- **Comment hygiene:** Assignee must NOT resolve reviewer comments

### How to Check
1. Read MR title → validate conventional commit format
2. Read MR scope → cross-reference with QA Platform config for Module-Submodule validity
3. Read MR description → check template completeness and test evidence
4. Read MR labels → exactly one of New Test / Improvement / Fix
5. Read MR assignee → must be MR creator
6. If any check fails → report severity per above

**Source of truth:** [`references/mr-guideline.md`](../../references/mr-guideline.md) — do not duplicate rules here.

## Gap Disclosure

**What this skill CAN enforce:**
- Code-level rules (R1-R21, CODE-QUAL-*, AUTO-CONT-*) via MR AI review and `review.py` self-check
- MR hygiene rules (title, label, assignee, description, evidence) via deterministic checks
- Pattern-based checks: hardcoded URLs, vacuous assertions, generic locators, boilerplate

**What this skill CANNOT enforce:**
- Application-level rules (QA-PRD-002, QA-PRD-004, QA-SEC-001..005) — these require access to application code, not test code
- AI review focuses on test code quality, not application architecture

**For application-level rules:**  
Use the workaround methodology in [`test/WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md):
- QA-PRD-002: Static analysis + schema validation
- QA-PRD-004: Static analysis + pattern detection
- QA-SEC-001..005: Static analysis + SAST (not yet installed; requires approval)

**SAST enforcement (SonarQube, CodeQL):**  
NOT yet installed in the pipeline. The workaround is a manual/agent-based alternative. Full SAST integration requires approval and setup.

Every review MUST check if changes follow this principle:

### 1. Centralized Config
✅ Environment, credentials, URLs, timeouts, constants from single config source
❌ Not scattered literals

**Severity:**
- 🟡 WARNING if causes maintainability issues or environment-specific failures
- 🟢 SUGGESTION for minor cases without proven impact

### 2. Clean & Simple
✅ Prefer readable, direct flow
❌ Avoid unnecessary abstraction, nested branching, clever code, over-engineering

### 3. DRY
❌ Avoid repeated logic, steps, constants, validation, copy-pasted helper

**Severity:**
- 🟡 WARNING if boilerplate repeated 3+ times or 50+ lines of duplication
- 🟢 SUGGESTION for minor cases

### 4. Easy to Manage
✅ Maintainable by QA team, easy to update, scoped to appropriate module/layer

### 5. Easy to Debug
✅ Easy to trace and debug

### 6. Standard Patterns
✅ Follow existing standard patterns

## Workflow

1. **Read Review Policy** — Understand R1-R21 and 6 Core Principles
2. **Read Code to be Reviewed** — Identify test files, helpers, and shared data
3. **Check per Category** — Execution & Tags, Evidence, Assertion, Locator, Code Quality, Schema, Error Handling
4. **Self-Check** — Use checklist before submit
5. **Classify Findings** — BLOCKER/WARNING/SUGGESTION according to severity
6. **Provide Recommendations** — Include fix examples (before/after)

## Pre-Submit Code Checklist

Before commit, ensure:

### Execution & Tags
- [ ] Execution tag follows Automation Contract
- [ ] Tag is not missing or mismatched with contract
- [ ] If registry unavailable, manually verified

### Evidence
- [ ] Evidence section filled (command, scope, results, commit, screenshot)
- [ ] If changed shared helper, executed and documented
- [ ] Screenshot shows relevant scope and results

### Assertion & Validation
- [ ] Assertion proves business scenario objective (not vacuous)
- [ ] Read entire scenario and helpers before judging assertion sufficient
- [ ] Status code/schema alone not enough to prove filter/permission/status change

### Locator & Selectors
- [ ] Locator proven unique (or scope narrowed)
- [ ] Not automatically using `.first()` without proof
- [ ] Not using absolute coordinates if selector can be used

### Code Quality
- [ ] No boilerplate repeated 3+ times
- [ ] No 50+ lines of duplication that could become helper
- [ ] URLs, credentials, timeouts from centralized config (not hardcoded)
- [ ] Clean & simple — no over-engineering

### Schema & Validation
- [ ] JSON schema required fields match contract (not guesses)
- [ ] Schema keyword matches field type (string uses minLength, not minimum)
- [ ] Schema constraint effective and proven

### Error Handling
- [ ] No scope errors stopping execution
- [ ] ReferenceError anticipated (variables defined before use)
- [ ] Retry loop doesn't cause side-effect duplication

### Documentation
- [ ] Comments clear and no dead code
- [ ] Skip/fixme has clear reason
- [ ] Tests ready but with app bugs still run (not skipped)

## Good vs Bad Practice Examples

### ❌ BAD: Hardcoded URL
```typescript
const response = await page.request.get('https://api.staging.example.com/v1/users');
```

### ✅ GOOD: Centralized Config
```typescript
const baseUrl = process.env.BASE_URL_API;
const response = await page.request.get(`${baseUrl}/v1/users`);
```

---

### ❌ BAD: Vacuous Assertion
```typescript
test('User can login', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  // No assertion — test always passes!
});
```

### ✅ GOOD: Meaningful Assertion
```typescript
test('User can login', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
  await expect(page.locator('h1')).toHaveText('Welcome');
});
```

---

### ❌ BAD: Locator Not Proven Unique
```typescript
await page.locator('.submit-button').click(); // May have many .submit-button
```

### ✅ GOOD: Unique Locator
```typescript
await page.locator('form#login button[type="submit"]').click();
// or
await page.getByRole('button', { name: 'Login' }).click();
```

---

### ❌ BAD: Repeated Boilerplate
```typescript
test('Test 1', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
  // ... actual test logic
});

test('Test 2', async ({ page }) => {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
  // ... actual test logic
});
```

### ✅ GOOD: Helper Function
```typescript
async function login(page: Page) {
  await page.fill('#username', 'user');
  await page.fill('#password', 'pass');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('/dashboard');
}

test('Test 1', async ({ page }) => {
  await login(page);
  // ... actual test logic
});

test('Test 2', async ({ page }) => {
  await login(page);
  // ... actual test logic
});
```

---

### ❌ BAD: Schema Constraint Doesn't Match Type
```json
{
  "type": "string",
  "minimum": 5  // ❌ minimum is for number, not string
}
```

### ✅ GOOD: Schema Constraint Matches Type
```json
{
  "type": "string",
  "minLength": 5  // ✅ minLength is for string
}
```

---

### ❌ BAD: Retry Loop with Side-Effect
```typescript
for (let i = 0; i < 3; i++) {
  try {
    await page.click('button.submit');
    await expect(page.locator('.success')).toBeVisible();
    break;
  } catch {
    // ❌ If click succeeds but expect fails, loop retries → clicks again → duplicate data!
  }
}
```

### ✅ GOOD: Retry Only on Check, Not Side-Effect
```typescript
// Retry only on check, not on side-effect
await expect(async () => {
  const isVisible = await page.locator('.success').isVisible();
  expect(isVisible).toBeTruthy();
}).toPass({ timeout: 5000 });
```

---

### ❌ BAD: Execution Tag Doesn't Match Contract
```typescript
// ❌ Path: tests/cots/telkom-group/
// ❌ Tag: @cots-automationPortal-daily-staging
// Mismatch between folder and tag!
```

### ❌ BAD: Dead Option (declared with default, ignored)
```typescript
async function login(options: Options = {}): Promise<void> {
  const { otpProvider = "mailqa", otpAccount = undefined, otpSubject = "Login Verification" } = options;
  // all three options are dead: callers cannot override them
  await getOtpFromEmail(detectMailProvider(email), email, undefined, "Login Verification");
}
```

### ✅ GOOD: Every Destructured Option Forwarded
```typescript
async function login(options: Options = {}): Promise<void> {
  const { otpProvider = "mailqa", otpAccount = undefined, otpSubject = "Login Verification" } = options;
  await getOtpFromEmail(otpProvider, email, otpAccount, otpSubject);
}
```

---

### ✅ GOOD: Execution Tag Matches Contract
```typescript
// ✅ Path: tests/cots/telkom-group/
// ✅ Tag: @cots-telkomGroup-daily-staging
// Matches Automation Contract
```

## Standards Enforced by This Skill

This skill enforces 21 AI review rules (R1-R21) that live in `rules/review-checklist/r01-r21-review-policy.md` as single source of truth. These rules cover:

- **Data & Test Isolation**: R1 (shared data mutation), R2 (TC ID)
- **Evidence & Documentation**: R3/R14 (evidence required), R12 (comment lifecycle)
- **Execution & Tags**: R4/R5 (execution tag), R10 (ENV naming)
- **Code Quality**: R7 (DRY), R9 (cosmetics), R13 (hypothetical risks)
- **Assertions & Validation**: R8 (JSON schema), R11 (error message), R17 (vacuous assertion), R19 (snapshot), R21 (keyword schema)
- **Locators & Selectors**: R15 (locator uniqueness)
- **Helpers & Patterns**: R6 (performance sizing), R16 (invisible helpers), R18 (default timeout), R20 (optional popups)

This skill also enforces 6 Core Principles:
1. Centralized Config
2. Clean & Simple
3. DRY
4. Easy to Manage
5. Easy to Debug
6. Standard Patterns

## Self-Check CLI: review.py

This skill provides CLI `scripts/review.py` to check test files locally before MR.

### How to Use

```bash
# Check file or directory
python3 scripts/review.py --self <path-to-file-or-directory>

# Check files in diff/patch
python3 scripts/review.py --diff <diff-file>

# JSON output
python3 scripts/review.py --self <path> --json

# Brief summary
python3 scripts/review.py --self <path> --quiet
```

### Exit Codes

- **0** — no BLOCKERs
- **1** — has BLOCKER or input error (path not found, etc.)
- **2** — argument parsing error

### What's Checked

Script performs pattern-based checks:
- Hardcoded URLs and credentials (R10)
- Tests without recognized assertion calls (R17)
- Generic class locators that may not be unique (R15)
- Specific `@daily` patterns (R4)
- Repeated code blocks (R7)
- Cosmetic `test.step()` grouping alone is not a rule finding.
- Ignored destructured options / dead options — option with a default that is never read in
  the function body (`code.unusedDeclaration`, WARNING; one finding per dead option)

**Note:** This is pattern checking, not comprehensive validation against all R1-R21 rules or Automation Contract.

### Example Output (--quiet)

```text
BLOCKER: 0, WARNING: 1, SUGGESTION: 0
```

## Skill Details

### Who Are the Users

| User | How this skill helps them |
|------|---------------------------|
| QA Engineer (automation) | Write test code that passes AI review first time — minimal BLOCKER/WARNING |
| QA Lead | Ensure standard code quality applied consistently across team |
| Developers writing tests | Quick reference for rules to follow before commit |
| Other agents | This skill is called by other agents when asked to "create code that complies with AI review" |

### Input — What's Needed

| Input | Required/Optional | Source |
|-------|-------------------|--------|
| Test code files (`.spec.ts`, `.test.ts`, `.js`) | Required | User or other agents |
| Automation Contract (for R4/R5 execution tags) | Required for tag verification | QA Dashboard Config tab |
| Repo rules (lint config, tsconfig) | Optional | Repo root |
| Available environment variables | Optional — for R10 verification | `.env`, Google Sheet |

### Workflow — Detailed Steps

1. **Read rule policy**: `rules/review-checklist/r01-r21-review-policy.md` as single source of truth
2. **Read target code**: test files to be reviewed
3. **Check per rule category**:
   - Data & Test Isolation (R1, R2)
   - Evidence & Documentation (R3/R14, R12)
   - Execution & Tags (R4/R5, R10)
   - Code Quality (R7, R9, R13)
   - Assertions & Validation (R8, R11, R17, R19, R21)
   - Locators & Selectors (R15)
   - Helpers & Patterns (R6, R16, R18, R20)
4. **Run self-check** (optional): `python3 scripts/review.py --self <path>`
5. **Classify findings**: BLOCKER → WARNING → SUGGESTION
6. **Provide fix recommendations**: what's wrong, why, how to fix

### Output — What's Produced

| Output | Format |
|--------|--------|
| Findings list per rule | BLOCKER/WARNING/SUGGESTION + description + fix suggestions |
| Severity summary | `BLOCKER: X, WARNING: Y, SUGGESTION: Z` |
| Fix recommendations | Code before vs after (if relevant) |

### Example Results

**Positive review (compliant code):**
```text
BLOCKER: 0, WARNING: 0, SUGGESTION: 2
SUGGESTION: R7 — login helper repeated 2x, could be extracted to function (minor)
SUGGESTION: R9 — only report concrete readability impact backed by source, not cosmetic step grouping.
```

**Negative review (code needs fixes):**
```text
BLOCKER: 1, WARNING: 2, SUGGESTION: 0
BLOCKER: R4 — execution tag @cots-automationPortal-daily-staging doesn't match Automation Contract (should be @cots-telkomGroup-daily-staging)
WARNING: R17 — assertion only checks status code, doesn't prove filter works
WARNING: R15 — locator '.submit-button' may not be unique, use getByRole('button', { name: 'Submit' })
```

### Pattern Detection Capabilities (Phase 2 - December 2026)

The `review.py` script includes automated pattern detection for the following rules:

#### R4: Thread.sleep() Detection (Java)
- **Pattern**: Detects hardcoded `Thread.sleep()` without polling loop
- **Severity**: SUGGESTION
- **Exclusions**: Allows `Thread.sleep()` inside polling loops with timeout/deadline/AssertionError
- **Implementation**: `check_thread_sleep_java()`

#### R9: Missing @Step Annotation (Java)
- **Pattern**: Detects public methods in `*Steps.java` files without `@Step` annotation
- **Severity**: SUGGESTION
- **Scope**: Only checks files ending with `Steps.java`
- **Exclusions**: Cucumber glue is exempt — `@Step` is a Serenity step-library annotation and does not apply to step definitions bound with `@Given`/`@When`/`@Then`/`@And`/`@But`, nor to files importing `io.cucumber.*`. Genuine Serenity methods without Cucumber annotations/imports are still flagged.
- **Implementation**: `check_missing_step_annotation()`

#### R9: Missing Return Type (TypeScript)
- **Pattern**: Detects exported functions without return type annotation
- **Severity**: SUGGESTION
- **Scope**: Only checks exported functions in `.ts` and `.tsx` files
- **Implementation**: `check_missing_return_type()`

#### R23: Empty Catch Block (TypeScript)
- **Pattern**: Detects empty `catch {}` blocks, including multiline and comment-only bodies; R11 remains error matching
- **Severity**: WARNING
- **Scope**: Only checks `.ts` and `.tsx` files
- **Implementation**: `check_empty_catch_typescript()`

#### R15: .first() on Action Locator (TypeScript)
- **Pattern**: Detects `.first()` on action methods (click, fill, check, etc.)
- **Severity**: WARNING
- **Exclusions**: Allows `.first()` with `// first-row-allow` marker
- **Scope**: Only flags action methods, not visibility checks
- **Implementation**: `check_first_action_locator()`

#### CODE-QUAL-001 / code.unusedDeclaration: Ignored Destructured Option (TypeScript)
- **Pattern**: A destructured option with a default (`const { a = d } = options` or a
  destructured parameter) whose binding is never referenced in the enclosing function body.
- **Severity**: WARNING — one finding per dead option.
- **Why literal-only checks miss it**: the replacement may be a derived call
  (`detectMailProvider(...)` instead of `otpProvider`), a literal equal to the default
  (`"Login Verification"` instead of `otpSubject`), or a literal `undefined` replacing an
  option whose default is `undefined` (`otpAccount`). All three are the same dead-option class.
- **Exclusions (no false positive)**: binding used anywhere in the function body including
  `${name}` in template literals; name prefixed with `_` (intentionally unused); a name that
  only appears in an interface declaration outside the function body.
- **Implementation**: `check_ignored_destructured_option()`.
- **Fixtures / measurement**: `test/phase3/ignored-option/`,
  `test/phase3/measure_ignored_option.py` (reconstructed 501!677 fixture: 3/3, 0 FP).

#### R22: English Content Policy (All files)
- **Pattern**: Detects non-English comments (Spanish, French, German, etc.)
- **Severity**: SUGGESTION
- **Scope**: Checks `.ts`, `.tsx`, `.js`, `.jsx`, `.java`, `.md`, `.py` files
- **Exclusions**: Domain-specific terms (QATM, Peruri), user quotes, templates
- **Implementation**: `check_english_content()`
- **Detection**: Spanish accents (áéíóúñ), French (ç, âêîôû), German (äöüß), Cyrillic, CJK, Arabic, etc.

### Test Coverage

The historical Phase 2 counts are not a release-wide accuracy claim. Run
`python3 test/phase3/run_detection_lab.py --output /tmp/detection-lab.json` for the
bounded 31-obligation lab and `python3 -m unittest discover -s test/phase3 -v` for
regressions. The legacy empty-catch fixture is mapped to R23 explicitly. Report negative
fixture findings separately until adjudicated; do not call all of them false positives.

Only 15 of the 29 base rule labels had partial local emitters in v1.5.1. R1, R2, R3,
R5, R6, R8, R12, R13, R14, R16, R18, R19, R20, and R21 had no local emitter.
The parser fixes do not add semantic emitters for those 14 labels. Evidence per scenario,
authentication propagation, dependency behavior, and capture timing require contextual
review and offline reproduction under the policy. Passing a local lab does not prove these.

Coverage must union updated activity with all MRs open at pin, require re-review, match
rules version and head SHA, and report per-project and combined totals. Latest-summary
coverage and inline coverage are distinct. Use `scripts/review_coverage.py` for normalized
metadata; it does not acquire source or execute tests. Historical findings stay on their
reviewed SHA, including note 90021 at dcfd2796.

Non-rule advice receives no TP credit and must be omitted from summary findings. Keep
supported cosmetic suggestions inline. Resolve aliases and index exports before declaring
an import broken. Follow the scenario/branch evidence and auth tracing checklist in
`rules/review-checklist/r01-r21-review-policy.md`.

### Limitations

| Limitation | Description |
|------------|-------------|
| Pattern matching, not semantic | `review.py` only checks patterns — cannot verify all R1-R21 semantically |
| Doesn't access Automation Contract | R4/R5 verification depends on contract provided by user/agent |
| Doesn't run tests | This skill is static review — doesn't execute tests for verification |
| Not a replacement for AI reviewer | This skill is for pre-check before MR, not replacement for AI reviewer in pipeline |

### Mapping to Templates & References

| Skill Component | Template/Reference | Location |
|-----------------|-------------------|----------|
| 21 Rules (R1-R21) | `r01-r21-review-policy.md` | `rules/review-checklist/` |
| Review scope | `review-scope.md` | `rules/review-checklist/` |
| Self-check CLI | `review.py` | `scripts/` |
| API automation prompt | `ai_mr_api_automation_prompt.md` | `api-test-core/ai-prompt/mr/` |
| Web automation prompt | `ai_mr_web_automation_prompt.md` | `web-test-core/ai-prompt/mr/` |
| K6 performance prompt | `ai_mr_k6_performance_prompt.md` | `api-test-core/ai-prompt/mr/` |
| Automation Contract (tags) | QATM Config tab | QA Dashboard |

## Test MR Cleanup Safety

**CRITICAL:** Before closing or deleting any test MR, verify ALL 4 conditions:

1. **Author verification:** MR author is test account (not developer account)
2. **Title verification:** MR title contains "TEST" or "DO NOT MERGE" or "Deep Test"
3. **Branch verification:** Branch name contains "deep-test" or "dummy" or "test-"
4. **Thread verification:** MR is recorded as created by this thread

**If ANY condition fails:**
- ❌ DO NOT close/delete the MR
- 📝 Report to Pingu immediately
- 🔍 Investigate before proceeding

**Incident reference:** 281!466 was accidentally closed during Round 4 testing (2026-12-11). This rule prevents recurrence.

---

## References

- `rules/review-checklist/r01-r21-review-policy.md` — Single source of truth for R1-R21
- `rules/review-checklist/review-scope.md` — Rule REVIEW SCOPE (only review current diff)
- `scripts/review.py` — CLI self-check for local checks
- Prompt files:
  - `api-test-core/ai-prompt/mr/ai_mr_api_automation_prompt.md`
  - `web-test-core/ai-prompt/mr/ai_mr_web_automation_prompt.md`
  - `api-test-core/ai-prompt/mr/ai_mr_k6_performance_prompt.md`
