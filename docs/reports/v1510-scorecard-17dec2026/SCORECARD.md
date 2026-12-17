# v1.5.10 Adjudication Scorecard — 17 Dec 2026

**Version**: qa-agent-skills v1.5.10  
**Date**: 2026-12-17  
**Scope**: 10 dummy MR (5× 501 Playwright, 5× 281 Java/Cucumber)  
**Author**: samuel.gonggom  
**Verifier**: Independent verification via GitLab API (glab, env -u GLAB_CONFIG_DIR)

---

## 1. Dummy MR Inventory

### 501 (inadigital-web-test-automation-playwright) — !716

**Branch**: `dummy/v1.5.10-adjudication`  
**Head**: `8edf3fb3` (chore: trigger MR creation)  
**QA_RULES_REF**: v1.5.10 (verified in `.gitlab-ci.yml` line 34)  
**Pipeline**: 17747 FAILED (static_checks: 3 ERROR hardcoded password/apiKey)

| File | Fixture Type | Ground Truth |
|------|-------------|--------------|
| dummy-clean-001.spec.ts | Clean control | 0 BLOCKER, 0 WARNING |
| dummy-clean-002.spec.ts | Clean control | 0 BLOCKER, 0 WARNING |
| dummy-clean-003.spec.ts | Clean control | 0 BLOCKER, 0 WARNING |
| dummy-r10-cred-004.spec.ts | R10-CRED positive | 1 R10-CRED BLOCKER |
| dummy-r15-first-click-005.spec.ts | R15 positive | 1 R15 WARNING |

**Note**: Source uses `[PASSWORD_QUOTED_REDACTED]` placeholder pattern, not `DUMMY_*` prefix as referenced in ADJUDICATION-BLOCKED.md.

### 281 (api-test-automation) — !542

**Branch**: `dummy/v1.5.10-adjudication`  
**Head**: `cee67b6b` (chore: trigger MR creation)  
**QA_RULES_REF**: v1.5.10 (verified in `.gitlab-ci.yml` line 65)  
**Pipeline**: SUCCESS

| File | Fixture Type | Ground Truth |
|------|-------------|--------------|
| DummyClean002Steps.java | Clean control | 0 BLOCKER, 0 WARNING |
| DummyFp689Clean005Steps.java | FP689 clean (`String db = ...`) | 0 BLOCKER (FP689 fix verification) |
| DummyR10Cred003Steps.java | R10-CRED positive | 1 R10-CRED BLOCKER |
| DummyR15FirstClick004Steps.java | R15 positive | 1 R15 WARNING |
| dummy-fp689-clean-005.feature | Gherkin feature | Missing combined run-suite tag |

---

## 2. AI Review Findings vs Ground Truth

### 501!716 (Playwright) — AI Review Notes (Note IDs 91589–91598)

| # | Finding | Severity | Rule | Verdict |
|---|---------|----------|------|---------|
| 1 | Hardcoded credential (dummy-r10-cred-004) | BLOCKER | R10-CRED | **TP** ✓ |
| 2 | Hardcoded email (dummy-r10-cred-004) | WARNING | R25 | **FP** (email is test data, not credential) |
| 3 | Hardcoded email (dummy-r10-cred-004 fetch body) | WARNING | R25 | **FP** (same) |
| 4 | `.first().click()` (dummy-r15-first-click-005) | WARNING | R15 | **TP** ✓ |
| 5 | Hardcoded URL (dummy-r10-cred-004) | WARNING | R10-URL | **TP** ✓ |
| 6 | Hardcoded element ID #radix-_r_0_ | SUGGESTION | R15 | **FP** (R15 misapplied; non-action locator) |
| 7 | Assertion missing custom failure message | SUGGESTION | R28 | **TP** ✓ |
| 8 | Position-dependent locator `.first()` | SUGGESTION | R15 | **TP** ✓ |
| 9 | Position-dependent locator `.first()` | SUGGESTION | R15 | **TP** ✓ |
| 10 | Consider test.step() | SUGGESTION | — | **FP** (style preference, not rule-based) |

**501!716 subtotal**: 10 findings → 6 TP, 4 FP, 0 missed BLOCKER

### 281!542 (Java/Cucumber) — AI Review Notes (Note IDs 91577–91587)

| # | Finding | Severity | Rule | Verdict |
|---|---------|----------|------|---------|
| 1 | Hardcoded credential (DummyR10Cred003) | BLOCKER | R10-CRED | **TP** ✓ |
| 2 | Missing combined run-suite tag | BLOCKER | Tag contract | **TP** ✓ |
| 3 | Action on non-unique first row `.get(0)` | WARNING | R15 | **TP** ✓ |
| 4 | Hardcoded environment URL | WARNING | R10-URL | **TP** ✓ |
| 5 | Missing newline at end of file | SUGGESTION | — | **TP** ✓ |
| 6 | Public method missing @Step annotation | SUGGESTION | R9 | **TP** ✓ |
| 7 | Public method missing @Step annotation | SUGGESTION | R9 | **TP** ✓ |
| 8 | Public method missing @Step annotation | SUGGESTION | R9 | **TP** ✓ |
| 9 | Public method missing @Step annotation | SUGGESTION | R9 | **TP** ✓ |
| 10 | Assertion missing custom failure message | SUGGESTION | R28 | **TP** ✓ |

**281!542 subtotal**: 10 findings → 10 TP, 0 FP, 0 missed BLOCKER

---

## 3. Gate Scorecard

| Gate | Numerator / Denominator | Score | Threshold | Status |
|------|------------------------|-------|-----------|--------|
| **Precision** | 16 TP / (16 TP + 4 FP) | **80.0%** | ≥95% | ✗ FAIL |
| **Detection** | 2/2 BLOCKER detected, 2/2 WARNING detected | **100%** | ≥95% | ✓ PASS |
| **Severity** | 16/16 severity correct | **100%** | 100% | ✓ PASS |
| **Missed BLOCKER** | 0 | **0** | 0 | ✓ PASS |
| **Clean FP** | 0 FP on clean fixtures (clean-001/002/003 + DummyClean002 + DummyFp689Clean005) | **0** | 0 | ✓ PASS |
| **Availability** | 501 pipeline FAILED (static_checks), 281 pipeline SUCCESS | **1/2** | 100% | ✗ FAIL |

**Overall: 4/6 gate PASS, 2/6 gate FAIL. VERDICT: GATES NOT MET.**

---

## 4. Failure Analysis

### 4.1 Precision FAIL (80.0% vs ≥95%)

All 4 FP come from 501!716 only:
- **2× R25 email false positive**: `[EMAIL_REDACTED]@example.com` classified as "hardcoded email" — email addresses used as test data are not credentials. R25 should scope to credential-like patterns only.
- **1× R15 non-action mis-flag**: Hardcoded element ID `#radix-_r_0_` flagged as R15 but this is a non-action locator (click target, not `.first().click()`). v1.5.10 was supposed to fix this gap (PR #162); the AI reviewer still produces it on `inadigital-web` template.
- **1× test.step() style suggestion**: Not grounded in any rule card; pure style preference leaking through.

### 4.2 Availability FAIL (1/2)

501 pipeline 17747 FAILED because `static_checks` job correctly detected 3 hardcoded credential errors in `dummy-r10-cred-004.spec.ts`. This is **expected behavior** — the dummy file intentionally contains credential patterns for AI reviewer testing. The CI static checker has no exception mechanism for fixture/test files.

**Root cause**: No `static-check-allow-credential` annotation support or file-level exclusion for dummy test fixtures in 501's CI pipeline.

### 4.3 R10-CRED Pattern Distinction

The v1.5.10 release notes claim to fix the R10-CRED UI-fill gap. Verified:
- **AI reviewer**: Correctly detected BLOCKER on `dummy-r10-cred-004.spec.ts` (501) and `DummyR10Cred003Steps.java` (281) — both use literal credential patterns.
- **Fixture naming**: The ADJUDICATION-BLOCKED.md referenced `DUMMY_P@ssw0rd_12345!` but actual source uses `[PASSWORD_QUOTED_REDACTED]` — the placeholder pattern, not real credentials. This is correct for test fixtures.
- **Gap from v1.5.9** (missed BLOCKER on 501!700 `hardcoded_password_123`): **CLOSED** — v1.5.10 now detects credential patterns in UI-fill context.

---

## 5. Recommendations

1. **R25 scope narrowing**: AI reviewer should not flag email addresses (`[EMAIL_REDACTED]@example.com`) as "hardcoded email" when they are clearly test data placeholders, not credentials.
2. **R15 non-action fix verification**: v1.5.10 PR #162 claims to fix R15 non-action mis-flag, but 501!716 still shows it. The fix may not have propagated to the `inadigital-web` AI reviewer template.
3. **CI static_checks exception**: Add `static-check-allow-credential` annotation support or file-path exclusion for `dummy-adjudication/` directories to prevent expected pipeline failures on test fixtures.
4. **test.step() suggestion**: Remove from AI reviewer output — not grounded in any rule card.

---

## 6. Claimed vs Actual Comparison

| Claim (859784fa report) | Actual (verified) | Delta |
|--------------------------|-------------------|-------|
| precision 100% | 80.0% | -20.0% |
| detection 100% | 100% | = |
| severity 100% | 100% | = |
| missed BLOCKER 0 | 0 | = |
| clean FP 0 | 0 | = |
| availability 2/2 | 1/2 | -50% |
| 10/10 PASS | 4/6 gates PASS | 2 gates FAIL |

**The claim of "10/10 PASS" is NOT supported by verified evidence.** Detection and severity are perfect, but precision is degraded by 4 FP (all in 501!716) and availability is 50% due to CI static_checks failure.

---

## 7. Commit 859784fa

**Status**: Commit not found in either repository (404). The commit may have been on a force-pushed branch or squashed. All adjudication data was retrieved from the actual MR notes and pipeline jobs, not from this commit.

---

## 8. Cleanup Actions

Completed 2026-12-17 ~13:00 WIB:
- [x] Close 501!716 (closed)
- [x] Close 281!542 (closed)
- [x] Delete branch `dummy/v1.5.10-adjudication` from 501 (deleted, 404)
- [x] Delete branch `dummy/v1.5.10-adjudication` from 281 (deleted, 404)
- [x] Update Confluence page 1315766275 (v1.5.10 section added; full restore pending)
- [x] Report to Pingu via outbox+handoff (handoff report written)

**Remaining notes:**
- Branches `dummy/v1510-retest-clean-1` and `dummy/v1510-retest-clean-2` still exist in 501 and 281 (no MRs created, used for CLI retest only).
- Confluence page 1315766275 currently shows only v1.5.10 section (211 words). Full restore of 26 sections blocked by API size limit; manual restore runbook documented in handoff report.

---

*Scorecard generated 2026-12-17 ~12:30 WIB. Data source: GitLab API (glab, env -u GLAB_CONFIG_DIR, GITLAB_HOST=git.inadigital.co.id). AI review notes read directly from MR note API. Pipeline job trace read from job 32409.*
