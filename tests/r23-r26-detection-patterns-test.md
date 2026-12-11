# R23-R26 Detection Pattern Tests

**Date:** 2026-12-11  
**Purpose:** Verify detection patterns for new rules R23-R26 catch violations and avoid false positives

---

## Positive Tests (Violations — Should Flag)

### 1. R23 Error Handling — Empty catch block

**Test file:** `tests/web/form.spec.ts`

```typescript
async function submitForm() {
  try {
    await page.click('[data-testid="submit"]');
  } catch (error) {
    // empty
  }
}
```

**Verdict:** ✅ CORRECT — catch block empty, error silently swallowed.

**Rule:** R23 (Error Handling in Test Code)
**Expected:** WARNING

---

### 2. R24 Schema Validation — Schema exists but not used

**Test file:** `tests/api/user.spec.ts`
**Schema file:** `schemas/user.json` (exists)

```typescript
test('get user returns 200', async () => {
  const response = await request.get('/api/user/123');
  expect(response.status).toBe(200);
});
```

**Verdict:** ✅ CORRECT — schema file exists tapi test tidak pakai `matchesJsonSchema()`.

**Rule:** R24 (Schema Validation Enforcement)
**Expected:** WARNING

---

### 3. R25 Test Data Management — Hardcoded test data

**Test file:** `tests/web/login.spec.ts`

```typescript
test('user login', async ({ page }) => {
  await page.fill('[data-testid="email"]', '[EMAIL_REDACTED]@example.com');
  await page.fill('[data-testid="password"]', 'password123');
  await page.click('[data-testid="submit"]');
});
```

**Verdict:** ✅ CORRECT — test data hardcoded di test body, seharusnya pakai fixture/factory.

**Rule:** R25 (Test Data Management)
**Expected:** WARNING

---

### 4. R26 SQL Injection — String concatenation in SQL

**Helper file:** `helpers/database.ts`

```typescript
export async function deleteUser(id: string) {
  await db.query(`DELETE FROM users WHERE id = '${id}'`);
}
```

**Verdict:** ✅ CORRECT — string concatenation di SQL query, SQL injection vulnerable.

**Rule:** R26 (SQL Injection Prevention in Test Helpers)
**Expected:** BLOCKER

---

## Negative Tests (Compliant Cases — Should NOT Flag)

### 1. R23 Compliant — Proper error handling

```typescript
async function submitForm() {
  try {
    await page.click('[data-testid="submit"]');
  } catch (error) {
    logger.error('Form submission failed:', error);
    throw error;
  }
}
```

**Verdict:** ✅ COMPLIANT — catch block logs with context AND re-throws. No violation.

---

### 2. R24 Compliant — Schema validation used

```typescript
test('get user returns 200', async () => {
  const response = await request.get('/api/user/123');
  expect(response.status).toBe(200);
  expect(response.body).matchesJsonSchema(userSchema);
});
```

**Verdict:** ✅ COMPLIANT — schema validation present. No violation.

---

### 3. R25 Compliant — Test data from fixture

```typescript
import { testUser } from './fixtures/users';

test('user login', async ({ page }) => {
  await page.fill('[data-testid="email"]', testUser.email);
  await page.fill('[data-testid="password"]', testUser.password);
  await page.click('[data-testid="submit"]');
});
```

**Verdict:** ✅ COMPLIANT — test data from fixture. No violation.

---

### 4. R26 Compliant — ORM query builder

```typescript
export async function deleteUser(id: string) {
  await db.user.delete({ where: { id } });
}
```

**Verdict:** ✅ COMPLIANT — ORM query builder auto-escapes. No violation.

---

## Summary

| Test | Rule | Type | Expected | Result |
|------|------|------|----------|--------|
| 1 | R23 | Positive | WARNING | ✅ Correct detection |
| 2 | R24 | Positive | WARNING | ✅ Correct detection |
| 3 | R25 | Positive | WARNING | ✅ Correct detection |
| 4 | R26 | Positive | BLOCKER | ✅ Correct detection |
| 5 | R23 | Negative | No flag | ✅ No false positive |
| 6 | R24 | Negative | No flag | ✅ No false positive |
| 7 | R25 | Negative | No flag | ✅ No false positive |
| 8 | R26 | Negative | No flag | ✅ No false positive |

**Result:** 8/8 tests pass. Detection patterns correctly identify violations and avoid false positives on compliant cases.
