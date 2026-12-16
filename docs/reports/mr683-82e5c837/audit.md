# MR !683 Re-Audit — 82e5c837

| Field | Value |
|---|---|
| MR | !683 |
| Head | 82e5c837 |
| Previous head | 88ab02da (stale audit 78ffd55b) |
| Delta commits | 1 (88ab02da..82e5c837) |
| Date | 2026-12-16 |
| Verdict | **GO** |
| Gate: BLOCKER | 0 |
| Gate: WARNING | 13 instances / 3 patterns |
| Gate: SUGGESTION | 3 instances / 1 pattern |

---

## Delta 88ab02da..82e5c837

Single commit: `fix(digidoc2): click profile menu before opening Pengaturan in create-paraph-upload`

Changed file: `create-paraph-upload-success.spec.ts`

```diff
-    await page.locator('#radix-_r_0_').click();
-    await page.getByRole('menuitem', {name: 'Pengaturan'}).click();
+    const profileMenu = page
+        .getByRole("complementary", { name: "Sidebar" })
+        .locator('button[aria-haspopup="menu"]')
+        .filter({ hasNotText: /\S/ });
+    await expect(profileMenu).toBeVisible({ timeout: 15_000 });
+    await profileMenu.click();
+    await page.getByRole('menuitem', { name: 'Pengaturan', exact: true }).click();
```

Also: removed unused `import path`, fixed double-space `@speed  @critical`.

---

## Finding Re-Evaluation

### M01 — BLOCKER (88ab02da) → FIXED (82e5c837)

**88ab02da**: `page.locator('#radix-_r_0_').click()` — direct CSS click, no visibility assertion, no profileMenu variable.

**82e5c837**: `await expect(profileMenu).toBeVisible({ timeout: 15_000 })` before `await profileMenu.click()`. Visibility assertion present, sidebar-scoped locator, `exact: true` on menuitem.

**Verdict**: TP → FIXED. M01 resolved.

---

### R15 — WARNING (13 instances, 3 patterns)

#### R15a — getByPlaceholder (5 instances)

| File | Line | Locator |
|---|---|---|
| DigidocRegistrationFixtures.ts | 178 | `getByPlaceholder('Input your email')` |
| DigidocRegistrationFixtures.ts | 179 | `getByPlaceholder('Input your name')` |
| DigidocRegistrationFixtures.ts | 180 | `getByPlaceholder('Input your phone number')` |
| DigidocRegistrationFixtures.ts | 201 | `getByPlaceholder('Masukkan nama Anda')` |
| DigidocRegistrationFixtures.ts | 202 | `getByPlaceholder('Masukkan nomor ponsel Anda')` |

**Evidence**: Placeholder text is user-facing copy, fragile across i18n/UI changes. The base branch used role-based locators (`getByRole('textbox', { name: 'Name' })`) which are more resilient.

**Status**: PERSIST — introduced by this MR (regression from role-based).

#### R15b — .last() (3 instances)

| File | Line | Code |
|---|---|---|
| logout-success.spec.ts | 16 | `.locator('button[aria-haspopup="menu"][id^="radix-"]').last()` |
| create-paraph-draw-success.spec.ts | 13 | `.locator('button[aria-haspopup="menu"][id^="radix-"]').last()` |
| invite-user-by-admin-submit-form-success.spec.ts | 30 | `.locator('button[aria-haspopup="menu"][id^="radix-"]').last()` |

**Evidence**: `.last()` is position-dependent; breaks if DOM order changes.

**Status**: PERSIST — unchanged from 88ab02da.

#### R15c — hasNotText regex (5 instances)

| File | Line | Code |
|---|---|---|
| create-paraph-upload-success.spec.ts | 14 | `.filter({ hasNotText: /\S/ })` |
| regis-internal-non-certificate-wna-success.spec.ts | 34 | `.filter({ hasNotText: /\S/ })` |
| regis-internal-non-certificate-wna-success.spec.ts | 66 | `.filter({ hasNotText: /\S/ })` |
| regis-internal-non-certificate-wni-success.spec.ts | 33 | `.filter({ hasNotText: /\S/ })` |
| regis-internal-non-certificate-wni-success.spec.ts | 63 | `.filter({ hasNotText: /\S/ })` |

**Evidence**: Regex filter `/\S/` is opaque; relies on button being empty-text rather than a semantic attribute.

**Status**: PERSIST — unchanged from 88ab02da (4 files had this pattern; now 3 files, 5 instances).

---

### R28 — SUGGESTION (3 instances)

| File | Line | Selector |
|---|---|---|
| logout-success.spec.ts | 16 | `[id^="radix-"]` |
| create-paraph-draw-success.spec.ts | 12 | `[id^="radix-"]` |
| invite-user-by-admin-submit-form-success.spec.ts | 29 | `[id^="radix-"]` |

**Evidence**: CSS attribute selector on auto-generated radix IDs; breaks on framework upgrade.

**Status**: PERSIST — unchanged from 88ab02da.

---

### Missed Findings (new in this re-audit)

None at WARNING or above.

**Observation** (informational, not filed): `create-paraph-draw-success.spec.ts:15` uses `getByText('Pengaturan')` while sibling `create-paraph-upload-success.spec.ts:17` uses `getByRole('menuitem', { name: 'Pengaturan' })`. Minor inconsistency; `getByText` is valid but less specific.

---

## Delta vs 88ab02da Audit

| Finding | 88ab02da | 82e5c837 | Change |
|---|---|---|---|
| M01 BLOCKER | 1 | 0 | FIXED |
| R15 WARNING | 4 (per prev audit) | 13 instances / 3 patterns | Recounted; same patterns persist |
| R28 SUGGESTION | 1 (per prev audit) | 3 instances / 1 pattern | Recounted; same pattern persists |

---

## Verdict

**GO** — 0 BLOCKER. WARNINGs and SUGGESTIONs are non-blocking code quality issues (locator fragility). Tests should execute reliably.

**Recommended follow-up**: Standardize profile menu locator across all 7 files to the sidebar-scoped pattern (`getByRole("complementary", { name: "Sidebar" })`), replace `.last()` and `hasNotText` regex with semantic attributes, and replace `getByPlaceholder` with role-based locators in DigidocRegistrationFixtures.

---

## Koreksi Verdict (16 Dec 2026)

**PENTING**: Verdict GO ini BUKAN "0 WARNING". Gate yang benar:
- BLOCKER: 0
- WARNING: 13 instances (3 patterns: R15a getByPlaceholder ×5, R15b .last() ×3, R15c hasNotText ×5)
- SUGGESTION: 3 instances (R28 [id^="radix-"] ×3)

WARNING R15 adalah code quality issues (locator fragility) yang non-blocking untuk merge, tetapi harus ditindaklanjuti dalam ticket terpisah.
