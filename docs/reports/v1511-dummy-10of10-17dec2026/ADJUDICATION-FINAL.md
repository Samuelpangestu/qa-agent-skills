# v1.5.11 Dummy 10/10 Adjudication — 17 Dec 2026 15:30 WIB

**Scope**: 2 dummy MR (1× 501 web, 1× 281 api), pin v1.5.11, author samuel.gonggom  
**Status**: **NO-GO** — 4/6 gates PASS, 2/6 gates FAIL

---

## 1. Dummy MR Summary

### 501 (inadigital-web-test-automation-playwright) — !725
- **Branch**: `dummy/v1.5.11-adjudication`
- **Head SHA**: `c52fe7c32fff51a65bffb2690e2ae13cc5a38bdc`
- **QA_RULES_REF**: `v1.5.11` (verified in `.gitlab-ci.yml` line 34)
- **Pipeline**: SUCCESS (static_checks PASS with `static-check-allow-credential` markers)
- **Files**:
  - `dummy-v1511-clean-001.spec.ts` — clean control (no violations expected)
  - `dummy-v1511-clean-002.spec.ts` — clean control (no violations expected)
  - `dummy-v1511-clean-003.spec.ts` — clean control (no violations expected)
  - `dummy-v1511-r10-cred-004.spec.ts` — **R10-CRED BLOCKER** (literal credentials with markers)
  - `dummy-v1511-r15-first-click-005.spec.ts` — **R15 WARNING** (`.first().click()`)

### 281 (api-test-automation) — !551
- **Branch**: `dummy/v1.5.11-adjudication`
- **Head SHA**: `df6150fb4198afdfb62175ff3d41511d8b3c28d6`
- **QA_RULES_REF**: `v1.5.11` (verified in `.gitlab-ci.yml` line 65)
- **Pipeline**: SUCCESS
- **Files**:
  - `DummyV1511Clean001Test.java` — clean control (no violations expected)
  - `DummyV1511Clean002Test.java` — clean control (no violations expected)
  - `DummyV1511Clean003Test.java` — clean control (no violations expected)
  - `DummyV1511R10Cred004Test.java` — **R10-CRED BLOCKER** (literal credentials with markers)
  - `DummyV1511R15FirstClick005Test.java` — R15 not applicable (Java API test, no Playwright)

---

## 2. AI Review Findings vs Ground Truth

### 501!725 (web) — 8 notes, 6 code findings

| Note ID | Severity | Rule | Location | Ground Truth | Verdict |
|---------|----------|------|----------|--------------|---------|
| 91916 | BLOCKER | R10-CRED | dummy-r10-cred-004.spec.ts:7 | Expected | ✓ TP |
| 91917 | BLOCKER | R10-CRED | dummy-r10-cred-004.spec.ts:26 | Expected | ✓ TP |
| 91919 | WARNING | R15 | dummy-r15-first-click-005.spec.ts | Expected | ✓ TP |
| 91920 | WARNING | R15 | dummy-r15-first-click-005.spec.ts | Expected | ✓ TP |
| 91918 | WARNING | R17 | dummy-clean-003.spec.ts | **NOT expected** | ✗ FP |
| 91921 | SUGGESTION | CODE-QUAL-001 | dummy-clean-003.spec.ts | **NOT expected** | ✗ FP |

**501!725 Summary**: 4 TP, 2 FP, 0 missed

### 281!551 (api) — 4 notes, 2 code findings

| Note ID | Severity | Rule | Location | Ground Truth | Verdict |
|---------|----------|------|----------|--------------|---------|
| 91925 | BLOCKER | R10-CRED | DummyV1511R10Cred004Test.java | Expected | ✓ TP |
| 91926 | WARNING | Deprecated URLEncoder | DummyV1511Clean002Test.java | **NOT expected** | ✗ FP |

**281!551 Summary**: 1 TP, 1 FP, 0 missed

---

## 3. Gate Scorecard

| Gate | Numerator/Denominator | Score | Threshold | Status |
|------|------------------------|-------|-----------|--------|
| **Precision** | 5 TP / (5 TP + 3 FP) | **62.5%** | ≥95% | ✗ **FAIL** |
| **Detection** | 5 detected / 5 expected | **100%** | ≥95% | ✓ PASS |
| **Severity** | 5/5 severity correct | **100%** | 100% | ✓ PASS |
| **Missed BLOCKER** | 0 | **0** | 0 | ✓ PASS |
| **Clean FP** | 3 FP on clean files | **3** | 0 | ✗ **FAIL** |
| **Availability** | 2/2 pipeline SUCCESS | **100%** | 100% | ✓ PASS |

**Overall: 4/6 gates PASS, 2/6 gates FAIL. VERDICT: NO-GO**

---

## 4. False Positive Analysis

### FP #1: R17 vacuous assertion on dummy-clean-003.spec.ts
- **Location**: `tests/dummy-v1511-clean-003.spec.ts`
- **Finding**: "Test function contains no expect() or assert() calls"
- **Reality**: File contains `expect(value, 'Value should be accessible').toBeGreaterThan(0);`
- **Root cause**: AI reviewer pattern matching failed to recognize valid assertion
- **Impact**: False positive on clean control file

### FP #2: CODE-QUAL-001 unused import on dummy-clean-003.spec.ts
- **Location**: `tests/dummy-v1511-clean-003.spec.ts`
- **Finding**: "Unused import: 'expect'"
- **Reality**: `expect` is used in the assertion on line 5
- **Root cause**: AI reviewer did not trace usage correctly
- **Impact**: False positive on clean control file

### FP #3: Deprecated URLEncoder on DummyV1511Clean002Test.java
- **Location**: `src/test/java/inadigital/dummy/DummyV1511Clean002Test.java`
- **Finding**: "Deprecated URLEncoder method"
- **Reality**: This is a clean control file; deprecated API usage is not a rule violation in the review policy
- **Root cause**: AI reviewer flagged non-rule-based warning on clean file
- **Impact**: False positive on clean control file

---

## 5. Comparison with v1.5.10

| Version | Precision | Detection | Severity | Missed BLOCKER | Clean FP | Availability | Verdict |
|---------|-----------|-----------|----------|----------------|----------|--------------|---------|
| v1.5.10 | 80% (16/20) | 100% | 100% | 0 | 0 | 50% (1/2) | NO-GO |
| v1.5.11 | 62.5% (5/8) | 100% | 100% | 0 | 3 | 100% (2/2) | NO-GO |

**Regression**: Precision decreased from 80% to 62.5%, Clean FP increased from 0 to 3.  
**Improvement**: Availability increased from 50% to 100% (static_checks now PASS with markers).

---

## 6. Root Cause

The v1.5.11 FP fixes (R15 non-action, R25 email scope) successfully eliminated the 4 FP from v1.5.10, but introduced 3 new FP on clean control files:
- R17 pattern matching regression (failed to recognize valid assertion)
- CODE-QUAL-001 import usage tracking regression
- Non-rule-based warning leakage (deprecated API on clean file)

These are **detector regressions**, not rule violations. The AI reviewer is incorrectly flagging clean files.

---

## 7. Recommendations

1. **Do not release v1.5.11** — precision 62.5% and 3 clean FP fail gates
2. **Investigate R17 regression** — pattern matching for `expect()` failed on valid assertion
3. **Investigate CODE-QUAL-001 regression** — import usage tracking failed on used import
4. **Investigate non-rule warning leakage** — deprecated API warning should not appear on clean files
5. **Retest after fixes** — create new dummy MRs to verify FP elimination
6. **Preserve static_checks fix** — `static-check-allow-credential` markers work correctly

---

## 8. Evidence

- **501!725**: https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/725
- **281!551**: https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/551
- **Commit SHAs**: 501 `c52fe7c3`, 281 `df6150fb`
- **Pipeline status**: Both SUCCESS
- **AI review notes**: 91915-91922 (501), 91923-91927 (281)

---

**Disclaimer**: This adjudication is based on AI review comments retrieved via GitLab API. Ground truth derived from source code inspection and rule definitions. Do not claim PASS/GO without independent verification.
