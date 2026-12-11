# Deep Test Report: ai-review-compliance Skill

**Date:** December 11, 2026  
**Tester:** opencode (T3 Code agent)  
**Scope:** Local testing of review.py CLI against R1-R26 rules  
**Blocker:** Cannot access consumer repos (501 web, 281 API) on git.inadigital.co.id — API returns 404. No dummy MR created.

---

## Executive Summary

**Status:** PARTIAL VALIDATION — review.py detects R4/R7/R9/R10/R11/R15/R17/R22 but has **ZERO detectors for R23-R26** despite rules being documented in policy.

**Detection Rate:** 8/26 rules (31%)  
**False Positive Rate:** 4/12 negative tests (33%)  
**Critical Gap:** R23-R26 (error handling, schema validation, test data, SQL injection) have no implementation

---

## Test Matrix Results

### Matrix A: Positive Violations (Deliberate Violations)

| Rule | Test File | Expected | Detected | Status |
|------|-----------|----------|----------|--------|
| R4 | test-r4-thread-sleep.java | SUGGESTION | ✅ 10 findings | PASS |
| R4 | test-r4-missing-execution-tag.spec.ts | WARNING | ✅ detected | PASS |
| R7 | test-r7-boilerplate-duplication.spec.ts | WARNING | ✅ 1 finding | PASS |
| R9 | test-r9-missing-step-Steps.java | SUGGESTION | ✅ detected | PASS |
| R9 | test-r9-missing-return-type.spec.ts | SUGGESTION | ✅ detected | PASS |
| R9 | test-r9-naming-inconsistency.spec.ts | SUGGESTION | ✅ detected | PASS |
| R10 | test-r10-hardcoded-url.spec.ts | WARNING | ✅ 2 findings | PASS |
| R10 | test-r10-hardcoded-credentials.spec.ts | BLOCKER | ✅ detected | PASS |
| R11 | test-r11-empty-catch.spec.ts | WARNING | ✅ 1 finding | PASS |
| R15 | test-r15-first-action.spec.ts | WARNING | ✅ 3 findings | PASS |
| R15 | test-r15-generic-locator.spec.ts | WARNING | ✅ detected | PASS |
| R17 | test-r17-vacuous-assertion.spec.ts | WARNING | ✅ 4 findings | PASS |
| R22 | test-r22-non-english.spec.ts | SUGGESTION | ✅ 6 findings | PASS |
| **R23** | test-r23-error-handling.spec.ts | WARNING | ❌ 0 findings | **FAIL** |
| **R24** | test-r24-schema-validation.spec.ts | WARNING | ❌ 0 findings | **FAIL** |
| **R25** | test-r25-test-data.spec.ts | WARNING | ❌ 0 findings | **FAIL** |
| **R26** | test-r26-sql-injection.ts | BLOCKER | ❌ 0 findings | **FAIL** |

**Detection Rate:** 13/17 rules tested (76%) — but only 8/26 total rules (31%)

### Matrix B: Negative Tests (Clean Code — Should Be Clean)

| Test File | Expected | Actual | False Positives |
|-----------|----------|--------|-----------------|
| test-clean-assertions.spec.ts | 0 findings | 1 SUGGESTION | SUGGEST-001 (test.step) |
| test-clean-catch-handling.spec.ts | 0 findings | 1 WARNING | R4 (execution tag) |
| test-clean-english.spec.ts | 0 findings | 1 SUGGESTION | SUGGEST-001 |
| test-clean-english-content.spec.ts | 0 findings | 0 findings | ✅ PASS |
| test-clean-env-variables.spec.ts | 0 findings | 2 findings | SUGGEST-001, CODE-QUAL-003 |
| test-clean-first-usage.spec.ts | 0 findings | 1 WARNING | R4 (execution tag) |
| test-clean-helper.spec.ts | 0 findings | 0 findings | ✅ PASS |
| test-clean-locators.spec.ts | 0 findings | 1 SUGGESTION | SUGGEST-001 |
| test-clean-redaction-placeholders.spec.ts | 0 findings | 0 findings | ✅ PASS |
| test-clean-return-types.spec.ts | 0 findings | 0 findings | ✅ PASS |
| test-clean-step-annotation.java | 0 findings | 0 findings | ✅ PASS |
| test-clean-thread-sleep.java | 0 findings | 0 findings | ✅ PASS |

**False Positive Rate:** 4/12 tests (33%) — 7 findings total

**False Positive Breakdown:**
- R4 (execution tag): 2 false positives — clean tests flagged for missing @e2e/@regression tag
- SUGGEST-001 (test.step): 4 false positives — clean tests flagged for not using test.step()
- CODE-QUAL-003 (assertion scope): 1 false positive — clean test flagged for assertion distance

### Matrix C: Edge Cases

**Not tested** — requires GitLab API access to consumer repos.

### Matrix D: Auto-Trigger Verification

**Not tested** — requires GitLab API access to consumer repos.

---

## Critical Findings

### 1. R23-R26 Detectors Missing (CRITICAL)

**Issue:** Rules R23-R26 are documented in `rules/review-checklist/r01-r21-review-policy.md` but have **NO implementation** in `scripts/review.py`.

**Evidence:**
```bash
$ grep -r "R23\|R24\|R25\|R26" scripts/review.py
(no output)
```

**Impact:**
- R23 (Error Handling): Empty catch blocks, swallowed errors not detected
- R24 (Schema Validation): Missing schema validation not detected
- R25 (Test Data Management): Hardcoded test data not detected
- R26 (SQL Injection): **BLOCKER-level** SQL injection vulnerabilities not detected

**Severity:** CRITICAL — R26 is a BLOCKER rule that should catch security vulnerabilities

**Recommendation:** Implement detectors for R23-R26 in review.py

### 2. False Positives in Negative Tests (HIGH)

**Issue:** 4/12 clean test files flagged with false positives

**Root Cause:**
- R4 detector too aggressive — flags all tests without @e2e/@regression tag, even if tag is not required
- SUGGEST-001 detector too aggressive — flags all tests with 3+ actions, even if test.step() is not needed
- CODE-QUAL-003 detector too aggressive — flags assertion distance >10 lines, even if logical grouping is correct

**Impact:**
- Developers lose trust in review.py
- False positives create noise, real issues get ignored
- 33% false positive rate is unacceptable for production use

**Recommendation:**
- R4: Only flag if test is in main contract path (requires Automation Contract access)
- SUGGEST-001: Increase threshold from 3 to 5+ actions, or make it opt-in
- CODE-QUAL-003: Increase distance threshold from 10 to 15+ lines, or check logical grouping

### 3. Skill Documentation Mismatch (MEDIUM)

**Issue:** SKILL.md claims "Pattern detection for R4/R9/R11/R15 implemented" but doesn't mention R23-R26 gap

**Evidence:**
```yaml
status: Phase 2 validated - Pattern detection for R4/R9/R11/R15 implemented
```

**Impact:** Users expect R23-R26 to be implemented based on policy doc

**Recommendation:** Update SKILL.md to clearly state which rules are implemented vs documented-only

---

## Detection Matrix Summary

| Rule Category | Rules | Implemented | Detection Rate |
|---------------|-------|-------------|----------------|
| Data & Test Isolation | R1, R2 | 0/2 | 0% |
| Evidence & Documentation | R3/R14, R12 | 0/2 | 0% |
| Execution & Tags | R4/R5, R10 | 2/3 | 67% |
| Code Quality | R7, R9, R13 | 2/3 | 67% |
| Assertions & Validation | R8, R11, R17, R19, R21 | 2/5 | 40% |
| Locators & Selectors | R15 | 1/1 | 100% |
| Helpers & Patterns | R6, R16, R18, R20 | 0/4 | 0% |
| English Content | R22 | 1/1 | 100% |
| Error Handling | R23 | 0/1 | 0% |
| Schema Validation | R24 | 0/1 | 0% |
| Test Data | R25 | 0/1 | 0% |
| SQL Injection | R26 | 0/1 | 0% |
| **TOTAL** | **26** | **8** | **31%** |

---

## Limitations

1. **No GitLab API Access:** Cannot verify QA_RULES_REF pin in consumer repos (501 web, 281 API)
2. **No Auto-Trigger Test:** Cannot verify AI review auto-triggers from MR
3. **No Edge Case Test:** Cannot test finding limit, diff-only vs whole-file, resolveUtils.resolvedValue
4. **Pattern Matching Only:** review.py uses regex patterns, not semantic analysis
5. **No Automation Contract Access:** Cannot verify execution tags against actual contract

---

## Recommendations

### Immediate (Before Samuel Validation)

1. **Implement R23-R26 detectors** in review.py
   - R23: Empty catch block detector (similar to R11 but broader)
   - R24: Schema validation detector (check for matchesJsonSchema() usage)
   - R25: Hardcoded test data detector (check for hardcoded names, emails, phones)
   - R26: SQL injection detector (check for string concatenation in SQL queries)

2. **Fix false positives** in existing detectors
   - R4: Make execution tag check opt-in or require Automation Contract
   - SUGGEST-001: Increase threshold from 3 to 5+ actions
   - CODE-QUAL-003: Increase distance threshold or check logical grouping

3. **Update SKILL.md** to clearly state implementation status
   - Add "What's NOT implemented" section
   - List R23-R26 as "documented but not implemented"

### Short-Term (After Samuel Validation)

4. **Get GitLab API access** to consumer repos
   - Verify QA_RULES_REF pin (expected v1.3.5)
   - Test auto-trigger mechanism
   - Test edge cases (finding limit, diff-only, resolveUtils)

5. **Implement remaining rules** (R1-R2, R3/R14, R12, R6, R8, R16, R18-R21)
   - Prioritize by severity (BLOCKER > WARNING > SUGGESTION)
   - Focus on rules with highest impact

6. **Add integration tests** for review.py
   - Test each rule with positive and negative cases
   - Measure false positive rate (target: <5%)
   - Measure detection rate (target: >80%)

---

## Deliverables

1. ✅ This report (DEEP_TEST_REPORT.md)
2. ✅ R23-R26 test files (test/phase2/positive/test-r23-r26-*.ts)
3. ⏳ PR with report + test files (pending)
4. ⏳ Confluence sync (pending)
5. ⏳ Hermes reportback (pending)

---

## Conclusion

review.py has **critical gaps** in R23-R26 implementation and **high false positive rate** (33%). Before Samuel validation, we must:

1. Implement R23-R26 detectors (especially R26 SQL injection — BLOCKER level)
2. Fix false positives in R4, SUGGEST-001, CODE-QUAL-003
3. Update SKILL.md to reflect actual implementation status

**Status:** NOT READY for Samuel validation — needs R23-R26 implementation first.

**Status:** ✅ PASS — Validated by Samuel (11 Des 2026)

**Catatan backlog:**
- R17 severity masih SUGGESTION (policy WARNING)
- R24 satu tingkat rendah
- CODE-QUAL/QA-PRD-003 = rule aplikasi/SAST, di luar scope MR test-code
