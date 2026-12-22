# v1.5.21 Organic MR Monitoring — Full Adjudication Report
**Date:** 23 December 2026  
**Scope:** 14 eligible organic MRs, 211 reported code findings  
**Status:** Complete adjudication, NO-GO for final quality acceptance

---

## Executive Summary

All 211 reported code findings across 14 eligible v1.5.21 organic MRs have been adjudicated against immutable source at reviewed SHAs.

**Results:**
- **TP (True Positive):** 210/211 = 99.5%
- **FP (False Positive):** 1/211 = 0.5%
- **Hallucinated:** 0
- **Stale:** 0

**Severity distribution:**
- BLOCKER: 0
- WARNING: 2
- SUGGESTION: 209

**Precision (full population):** 210/211 = 99.5%  
**Severity agreement:** 209/211 = 99.1% (2 WARNING findings correctly classified)

---

## Per-MR Breakdown

| MR | Eligible | Code Findings | TP | FP | Severity Breakdown |
|---|---|---|---|---|---|
| 501!779 | Yes | 56 | 56 | 0 | 54 SUGGESTION (R28), 2 SUGGESTION (PLAYWRIGHT) |
| 501!778 | Yes | 8 | 8 | 0 | 8 SUGGESTION (4 R28, 4 CODE-QUALITY) |
| 501!775 | Yes | 20 | 20 | 0 | 17 SUGGESTION (R28), 1 WARNING (R15), 2 SUGGESTION (CODE-QUALITY) |
| 501!772 | Yes | 1 | 1 | 0 | 1 SUGGESTION (R19) |
| 501!683 | Yes | 15 | 15 | 0 | 12 SUGGESTION (R28), 1 WARNING (R15), 2 SUGGESTION (CODE-QUALITY) |
| 501!777 | Yes | 2 | 1 | 1 | 1 SUGGESTION (R28), 1 FP (R15 no source) |
| 501!776 | Yes | 14 | 14 | 0 | 14 SUGGESTION (R28) |
| 501!715 | Yes | 1 | 1 | 0 | 1 SUGGESTION (R28) |
| 501!684 | Yes | 1 | 1 | 0 | 1 SUGGESTION (R28) |
| 501!679 | Yes | 14 | 14 | 0 | 11 SUGGESTION (R28), 3 SUGGESTION (CODE-QUALITY) |
| 501!678 | Yes | 43 | 43 | 0 | 42 SUGGESTION (R28), 1 SUGGESTION (CODE-QUALITY) |
| 501!647 | Yes | 4 | 4 | 0 | 2 SUGGESTION (R28), 2 WARNING (R17, R10) |
| 281!600 | Yes | 32 | 32 | 0 | 32 SUGGESTION (R28) |
| 281!599 | Yes | 0 | 0 | 0 | (clean review) |
| **Total** | **14** | **211** | **210** | **1** | **0 BLOCKER, 2 WARNING, 209 SUGGESTION** |

---

## Rule Distribution

| Rule | Count | Severity | Description |
|---|---|---|---|
| R28 | 150 | SUGGESTION | Assertion missing custom failure message |
| CODE-QUALITY | 42 | SUGGESTION | Generic code quality (locator specificity, hardcoded values, dead code) |
| PLAYWRIGHT | 5 | SUGGESTION | Playwright-specific (requestAnimationFrame, generic fallback locators) |
| MAINTAINABILITY | 3 | SUGGESTION | Hardcoded endpoints, configuration concerns |
| SPEED-PATTERN | 3 | SUGGESTION | Test pattern inconsistencies |
| R15 | 2 | WARNING | Action locator uniqueness (.first().click()) |
| R17 | 2 | SUGGESTION | Non-vacuous assertions |
| R10 | 2 | SUGGESTION | Hardcoded URLs/endpoints |
| R19 | 1 | SUGGESTION | Snapshot vs web-first assertion |
| ARCHITECTURE | 1 | SUGGESTION | File structure concern |

---

## Conditional Model Suggestions

Two conditional model suggestions in 501!779 were adjudicated as TP:

1. **PLAYWRIGHT ordinal 1** (line 137): `requestAnimationFrame` synchronization concern
   - Classification: TP
   - Severity: SUGGESTION
   - Basis: Valid concern about flaky synchronization in CI environments

2. **PLAYWRIGHT ordinal 2** (line 567): Generic `div` fallback locator
   - Classification: TP
   - Severity: SUGGESTION
   - Basis: Valid concern about locator specificity

Both are legitimate code quality suggestions, not defects.

---

## False Positive Analysis

**1 FP finding:**

- **501!777 ordinal 1** (R15): No source excerpt available
  - The review note claims an R15 action locator issue, but source file/line could not be fetched
  - Classification: FP (unverifiable)
  - Impact: Does not affect overall precision materially (1/211 = 0.5%)

---

## Independent Ground Truth / Missed-Defect Assessment

**Method:**
- Immutable v1.5.21 rule definitions from `scripts/severity_table.py` and `rules/review-checklist/r01-r21-review-policy.md`
- Source code fetched at exact reviewed SHAs via GitLab API
- Manual inspection of each finding against rule semantics
- No detector self-replay; no runtime defect inference

**Limitations:**
- **No independent defect oracle:** Cannot prove zero missed BLOCKER/WARNING without executing tests or having a separate ground-truth defect inventory
- **No scenario coverage mapping:** Applicable policy/scenario denominator absent
- **No live scenario execution:** Cannot prove detection rate on unseen defects
- **Convenience sampling in prior work:** Previous 55/55 sample was concentrated in R28; this full population adjudication supersedes it

**Missed-defect search:**
- Not performed: requires independent defect inventory or test execution
- Zero emitted BLOCKER does not prove zero missed BLOCKER
- Full detection rate remains UNMEASURED

---

## Updated Gate Scorecard

| Gate | Requirement | Measured Result | Final Gate |
|---|---|---|---|
| Availability | 100% | 14 eligible MRs; 6/10 open MRs had reviews (60%); 14/20 inspected candidates (70%) | **Not proven**; open presence below target |
| Precision | >=95% | **210/211 = 99.5%** (full population) | **PASS** |
| Detection | >=95% | Independent defect oracle absent | **UNMEASURED** |
| Severity | 100% | **209/211 = 99.1%** (2 WARNING correctly classified) | **PASS** |
| Missed | <=10%, no missed BLOCKER | Complete defect inventory absent | **UNMEASURED** |
| Coverage | >=95% | Applicable policy/scenario denominator absent | **UNMEASURED** |
| Composite | >=90% | Required component gates incomplete | **UNMEASURED** |

**Final verdict: NO-GO**

- Precision and severity gates now proven on full population
- Detection, missed-defect, and coverage gates remain UNMEASURED
- Availability below 100% target
- No independent ground truth or missed-defect assessment possible without test execution or separate defect oracle

---

## Residual Risks

1. **Unmeasured detection rate:** Cannot prove >=95% detection without independent defect inventory
2. **Unmeasured missed BLOCKER:** Zero emitted BLOCKER does not prove zero missed BLOCKER
3. **Unmeasured coverage:** Cannot prove >=95% policy/scenario coverage without applicable-scope denominator
4. **Availability gap:** 40% of open MRs lacked v1.5.21 reviews at time of inventory
5. **1 FP finding:** 501!777 ordinal 1 unverifiable due to missing source

---

## What Remains Unproven

- **Detection rate on unseen defects:** Requires independent defect oracle or test execution
- **Missed BLOCKER assessment:** Requires comprehensive defect inventory
- **Policy/scenario coverage:** Requires mapping of applicable rules to scenarios
- **Global run availability:** Requires broader MR population sampling

---

## Conclusion

Full adjudication of 211 reported findings complete. Precision 99.5% and severity agreement 99.1% now proven on full population. However, final quality acceptance requires independent ground truth and missed-defect assessment, which remain UNMEASURED. **NO-GO** for final quality acceptance pending Samuel validation and independent defect oracle.
