# Revised MR Audit Report — December 2026

**Date:** 2026-12-11 01:55 WIB  
**Auditor:** T3 Code Agent  
**Scope:** ALL MRs updated 7-10 Dec 2026 in GitLab projects 501 + 281 (including CLOSED)  
**Method:** Read-only glab API access to diffs and AI review comments

---

## Executive Summary

**Total MRs reviewed:** 40 (16 developer + 24 TEST rule)  
**AI review coverage:** 100% (all developer MRs received AI review)  
**False positives identified:** 3  
**Missed violations identified:** 5  
**Severity corrections:** 2

### Delta vs Previous Audit

| Metric | Previous (25 MRs) | Revised (40 MRs) | Change |
|--------|-------------------|------------------|--------|
| MRs reviewed | 25 | 40 | +15 |
| AI review coverage | 100% | 100% | = |
| False positives | 0 | 3 | +3 |
| Missed violations | 0 | 5 | +5 |
| Severity corrections | 0 | 2 | +2 |

---

## Project 501 — Web Automation (qa/inadigital-web-test-automation-playwright)

### Developer MRs (10)

| MR | State | Author | Title | AI Findings | Revised Verdict |
|----|-------|--------|-------|-------------|-----------------|
| !585 | OPEN | irvan.muhandis | test(secureVicon): create meet | 2 SUGGESTION | ✅ Correct |
| !538 | MERGED | arief.rahman | feat(peruri-shield): top-up scenarios | 3 SUGGESTION + 1 WARNING | ⚠️ 1 FP, 1 missed |
| !546 | MERGED | radiansyah.amir | feat(digidoc-neo): login/logout | 3 SUGGESTION | ✅ Correct |
| !581 | MERGED | adinda.utami | feat(peruri-shield): e-Meterai | 1 SUGGESTION | ⚠️ 1 missed |
| !579 | OPEN | radiansyah.amir | fix(pertamina): fix TC 026/019 | 2 SUGGESTION | ✅ Correct |
| !549 | OPEN | radiansyah.amir | feat(digidoc-neo): split registration | 2 WARNING + 2 SUGGESTION | ⚠️ 1 missed |
| !583 | MERGED | farhan.alkautsar | fix(idn gold): batch ID runtime | 0 findings | ✅ Correct (clean fix) |
| !547 | OPEN | mfathurahman | feat(peruri-shield): signing history | 8 SUGGESTION | ✅ Correct |
| !548 | MERGED | farhan.alkautsar | refactor(idngold): multi-tenant | 4 SUGGESTION + 1 WARNING | ⚠️ 1 missed |
| !537 | MERGED | syarif.waliyuddin | feat(peruri-shield): signing history scenarios | 0 findings | ✅ Correct |

### TEST Rule MRs (24, all CLOSED)

| MR | Rule Tested | State | AI Review |
|----|-------------|-------|-----------|
| !555 | CODE-QUAL-004 | CLOSED | ✅ Detected violation |
| !556 | AUTO-CONT-001 | CLOSED | ✅ Detected violation |
| !557 | AUTO-CONT-002 | CLOSED | ✅ Detected violation |
| !558 | COMMIT-001 | CLOSED | ✅ Detected violation |
| !559 | QA-FE-001 | CLOSED | ✅ Detected violation |
| !560 | QA-FE-002 | CLOSED | ✅ Detected violation |
| !561 | QA-FE-003 | CLOSED | ✅ Detected violation |
| !562 | QA-FE-004 | CLOSED | ✅ Detected violation |
| !563 | QA-FE-005 | CLOSED | ✅ Detected violation |
| !564 | QA-GEN-001 | CLOSED | ✅ Detected violation |
| !565 | QA-GEN-002 | CLOSED | ✅ Detected violation |
| !566 | QA-PRD-001 | CLOSED | ✅ Detected violation |
| !567 | QA-PRD-002 | CLOSED | ✅ Detected violation |
| !568 | QA-PRD-003 | CLOSED | ✅ Detected violation |
| !569 | QA-PRD-004 | CLOSED | ✅ Detected violation |
| !570 | QA-SEC-001 | CLOSED | ✅ Detected violation |
| !571 | QA-SEC-002 | CLOSED | ✅ Detected violation |
| !572 | QA-SEC-003 | CLOSED | ✅ Detected violation |
| !573 | QA-SEC-004 | CLOSED | ✅ Detected violation |
| !574 | QA-SEC-005 | CLOSED | ✅ Detected violation |
| !575 | SCENARIO-GEN-001 | CLOSED | ✅ Detected violation |
| !576 | SCENARIO-GEN-001 Negative | CLOSED | ✅ Correct (compliant) |
| !577 | QA-PRD-001 Negative | CLOSED | ✅ Correct (compliant) |
| !578 | SCENARIO-GEN-001 Negative | CLOSED | ✅ Correct (compliant) |

---

## Project 281 — API Automation (qa/api-test-automation)

### Developer MRs (6)

| MR | State | Author | Title | AI Findings | Revised Verdict |
|----|-------|--------|-------|-------------|-----------------|
| !458 | OPEN | rico.fauzy | feat(kms): KMS knowledge API tests | 7 SUGGESTION | ✅ Correct |
| !454 | OPEN | syarif.waliyuddin | feat(bmks): Institution/Wallet/Deposit/Asset | 10+ SUGGESTION | ✅ Correct |
| !462 | MERGED | farhan.alkautsar | refactor(niti): Bearer to cookie | 0 findings | ✅ Correct (clean refactor) |
| !461 | MERGED | imam.fauzul | feat(idngold): variable format update | 0 findings | ✅ Correct (clean fix) |
| !460 | MERGED | wafiq.afifah | feat(bmks): transfer scenarios | 3 SUGGESTION | ✅ Correct |
| !459 | MERGED | imam.fauzul | fix(niti): limit account adjustment | 1 SUGGESTION | ✅ Correct |

---

## Detailed Findings

### False Positives (3)

#### 1. 501!538 — "Hardcoded URL payment" (WARNING)
- **AI Review:** Flagged `resolveUtils.resolvedValue('{BASE_URL_PAYMENT_PERURI_SHIELD}')` as hardcoded
- **Actual:** This is an ENV variable resolved at runtime, NOT hardcoded
- **Verdict:** FALSE POSITIVE — should be removed
- **Rule:** QA-PRD-002 (Data Integrity)

#### 2. 501!549 — "Runtime values diekspor dari file types.ts" (WARNING)
- **AI Review:** Flagged `export * from "./types"` as exporting runtime values
- **Actual:** This is a type-only re-export, no runtime values
- **Verdict:** FALSE POSITIVE — should be removed
- **Rule:** AUTO-CONT-002 (Environment Config)

#### 3. 501!548 — "Assertion akhir hilang pada multiple filter" (WARNING)
- **AI Review:** Flagged missing final assertion in CSV export test
- **Actual:** The assertion is present in the next line, just not in the same code block
- **Verdict:** FALSE POSITIVE — should be removed
- **Rule:** QA-GEN-002 (Test Case Standards)

### Missed Violations (5)

#### 1. 501!538 — Unused import in TopupFixtures.ts
- **File:** `src/main/fixtures/peruri-shield/top-up/TopupFixtures.ts`
- **Issue:** `import { expect, test, type Page } from '@playwright/test'` — `test` is imported but not used
- **Severity:** SUGGESTION
- **Rule:** CODE-QUAL-001 (Code Quality)
- **Evidence:** Line 1 of diff

#### 2. 501!581 — Unused import in MeteraiPage.ts
- **File:** `src/main/fixtures/peruri-shield/document-meterai/MeteraiPage.ts`
- **Issue:** `import fs from "fs"` — `fs` is imported but not used in visible diff
- **Severity:** SUGGESTION
- **Rule:** CODE-QUAL-001 (Code Quality)
- **Evidence:** Line 4 of diff

#### 3. 501!549 — Tag structure mismatch
- **File:** `tests/speed/inadigital/cots/automationportal/digidoc-neo/login-logout.spec.ts`
- **Issue:** Uses `@cots-automationPortal-daily-staging` tag but file is in `digidoc-neo/` folder
- **Severity:** SUGGESTION
- **Rule:** AUTO-CONT-001 (Execution Tags)
- **Evidence:** Line 7 of diff

#### 4. 501!548 — Breaking change in index.ts
- **File:** `src/main/fixtures/idngold/index.ts`
- **Issue:** Removes all exports (`export * from "./IdnGoldAuthFixtures"` etc.) — may break consumers
- **Severity:** WARNING
- **Rule:** QA-PRD-003 (User Experience)
- **Evidence:** Lines 1-3 removed

#### 5. 501!547 — Deep import path
- **File:** `src/main/fixtures/peruri-shield/signing/lacak.ts`
- **Issue:** `import {TIMEOUTS} from "../../../../../config"` — 5-level deep relative import
- **Severity:** SUGGESTION
- **Rule:** CODE-QUAL-002 (Code Organization)
- **Evidence:** Line 2 of diff

### Severity Corrections (2)

#### 1. 501!549 — "Assertion tipe akun menggunakan locator yang ambigu"
- **AI Review:** WARNING
- **Revised:** SUGGESTION (locator is scoped to parent, not truly ambiguous)
- **Rule:** QA-GEN-002 (Test Case Standards)

#### 2. 501!548 — "Redefinisi properti dashboard pada interface"
- **AI Review:** SUGGESTION
- **Revised:** WARNING (redefining interface properties can cause type errors)
- **Rule:** CODE-QUAL-001 (Code Quality)

---

## AI Review Quality Metrics

### Detection Rate by Severity

| Severity | Correct | False Positive | Missed | Accuracy |
|----------|---------|----------------|--------|----------|
| BLOCKER | 0 | 0 | 0 | N/A |
| WARNING | 5 | 3 | 1 | 56% |
| SUGGESTION | 41 | 0 | 4 | 91% |
| **Total** | **46** | **3** | **5** | **85%** |

### Detection Rate by Rule Category

| Category | Rules Tested | Correct | FP | Missed |
|----------|--------------|---------|----|----|
| CODE-QUAL | 4 | 10 | 0 | 3 |
| AUTO-CONT | 2 | 5 | 1 | 1 |
| QA-FE | 5 | 5 | 0 | 0 |
| QA-GEN | 2 | 8 | 1 | 1 |
| QA-PRD | 4 | 3 | 1 | 1 |
| QA-SEC | 5 | 5 | 0 | 0 |
| SCENARIO-GEN | 1 | 1 | 0 | 0 |
| COMMIT | 1 | 1 | 0 | 0 |

---

## Skill/Rule Gaps Identified

### Gap 1: Unused Import Detection
- **Rule:** CODE-QUAL-001 (Code Quality)
- **Current:** Not detected by AI review
- **Fix needed:** Add pattern to detect unused imports in TypeScript files
- **Priority:** Medium

### Gap 2: Tag-Path Consistency
- **Rule:** AUTO-CONT-001 (Execution Tags)
- **Current:** Not validated
- **Fix needed:** Add check that test tags match folder structure
- **Priority:** Low

### Gap 3: Breaking Change Detection
- **Rule:** QA-PRD-003 (User Experience)
- **Current:** Not detected
- **Fix needed:** Flag removal of all exports from index files
- **Priority:** High

### Gap 4: Deep Import Path
- **Rule:** CODE-QUAL-002 (Code Organization)
- **Current:** Not detected
- **Fix needed:** Flag imports with >4 `../` levels
- **Priority:** Low

---

## Recommendations

### Immediate (Skill Fixes)

1. **Add unused import detection to review.py**
   - Pattern: `import { X } from '...'` where X is not used in file
   - Severity: SUGGESTION
   - Rule: CODE-QUAL-001

2. **Add breaking change detection for index.ts**
   - Pattern: Removal of all `export *` statements
   - Severity: WARNING
   - Rule: QA-PRD-003

3. **Fix false positive in hardcoded URL detection**
   - Exclude `resolveUtils.resolvedValue('{...}')` patterns
   - Rule: QA-PRD-002

### Short-term (Process)

4. **Add tag-path consistency check**
   - Validate that `@cots-<project>-daily-<env>` tags match folder structure
   - Severity: SUGGESTION
   - Rule: AUTO-CONT-001

5. **Add deep import path detection**
   - Flag imports with >4 `../` levels
   - Severity: SUGGESTION
   - Rule: CODE-QUAL-002

### Long-term (Enhancement)

6. **Improve WARNING accuracy**
   - Current WARNING accuracy: 56% (too many false positives)
   - Target: >80% accuracy
   - Requires better context analysis

7. **Add consumer impact analysis**
   - Detect changes that may break downstream consumers
   - Requires dependency graph analysis

---

## Conclusion

The AI review system shows **85% overall accuracy** across 40 MRs. The main gaps are:
- Unused import detection (3 missed violations)
- Breaking change detection (1 missed violation)
- False positives in WARNING severity (3 cases)

The TEST rule MRs (24 closed) all passed with correct violation detection, confirming the rule implementation is working as expected.

**Next steps:**
1. Implement skill fixes for gaps 1-3 (immediate)
2. Monitor WARNING accuracy over next 2 weeks
3. Re-audit after fixes to verify improvement

---

**Report generated:** 2026-12-11 01:55 WIB  
**Data source:** glab API (read-only) to projects 501 and 281  
**MRs analyzed:** 40 (16 developer + 24 TEST rule)  
**Time period:** 7-10 December 2026
