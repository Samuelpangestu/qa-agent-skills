# AI Review Field Audit — v1.4.3 (December 2026)

**Date:** 2026-12-12
**Auditor:** T3 Code (dispatched by Pingu)
**Scope:** Developer MRs receiving AI review after consumer pin v1.4.3

---

## 1. Executive Summary

**Sample size: n=1 (281!466, reviewed at v1.3.5).** Zero developer MRs received AI review under v1.4.3 consumer pin. The only post-v1.4.3 developer MR (281!466, author pavita.giantoro) was reviewed by AI at v1.3.5 — before v1.4.3 was pinned.

**Verdict: audit is blocked by sample scarcity, not by v1.4.3 quality.** There is no v1.4.3 field data to measure. The audit of 281!466 at v1.3.5 is included as reference evidence for the backlog.

**Recommendation:** Do NOT open v1.4.4 from this audit. Wait for organic developer MRs to accumulate under v1.4.3 before measuring field precision.

---

## 2. Methodology

### 2.1 Scope definition

- **Window:** MRs receiving AI review after consumer pin v1.4.3 merged (501!623 at 11 Dec 17:02 WIB, 281!487 at 11 Dec 17:06 WIB).
- **Target:** 20–30 developer MRs across 501 (web) and 281 (API).
- **Excluded:** All TEST/DO NOT MERGE/Deep Test MRs (dummy MRs from Round 3/4).
- **Excluded:** 281!466 — read-only per constraint (no comment, no close, no change).

### 2.2 Denominators (declared upfront)

| Metric | Denominator | Definition |
|--------|-------------|------------|
| Precision | findings issued by AI | (correct findings) / (total findings) |
| Coverage | violations visible in diff | (violations caught) / (violations present) |
| Severity accuracy | findings with severity | (correct severity) / (findings with severity) |

Coverage ≠ accuracy. Precision ≠ coverage. Both reported separately.

### 2.3 Classification

Each AI finding classified as:
- **Correct:** Finding matches a real violation in the diff.
- **False positive (FP):** Finding references code that does not violate the rule.
- **Hallucinated:** Finding references code/lines that do not exist in the diff.
- **Stale:** Finding was valid at review time but the diff has since been amended.

---

## 3. MR Inventory

### 3.1 501 (inadigital-web-test-automation-playwright)

| MR | Title | Author | State | After v1.4.3? | AI review? |
|----|-------|--------|-------|---------------|------------|
| !623 | chore: bump QA_RULES_REF to v1.4.3 | QA bot | merged | yes (11 Dec 17:02) | no (chore) |
| !624–!642 | TEST: ... (DO NOT MERGE) | QA bot | closed | N/A | dummy (excluded) |

**Developer MRs after v1.4.3 pin: 0.** No developer MRs were opened or received AI review in 501 after 11 Dec 17:02 WIB.

### 3.2 281 (api-test-automation)

| MR | Title | Author | State | After v1.4.3? | AI review? |
|----|-------|--------|-------|---------------|------------|
| !487 | chore: bump QA_RULES_REF to v1.4.3 | QA bot | merged | yes (11 Dec 17:06) | no (chore) |
| !488–!497 | TEST: ... (DO NOT MERGE) | QA bot | closed | N/A | dummy (excluded) |
| !466 | Draft: Add Scenario API GET, Init, Sign Withdrawal | pavita.giantoro | open | **no** (reviewed 11 Dec 03:55 UTC, before v1.4.3 pin) | **yes, at v1.3.5** |

**Developer MRs after v1.4.3 pin: 0.** 281!466 was reviewed at v1.3.5, not v1.4.3.

---

## 4. Reference Audit: 281!466 at v1.3.5

> **Note:** This MR was reviewed at v1.3.5, not v1.4.3. Included as reference evidence for the severity backlog. Read-only — no changes made.

### 4.1 AI findings inventory

| # | Severity | Rule | Finding | Classification |
|---|----------|------|---------|----------------|
| 1 | BLOCKER | TAG-PATTERN | Missing combined run-suite tag (withdrawal-get.feature) | **Correct** |
| 2 | BLOCKER | TAG-PATTERN | Missing combined run-suite tag (withdrawal-init.feature) | **Correct** |
| 3 | BLOCKER | TAG-PATTERN | Missing combined run-suite tag (withdrawal-sign.feature, multiple lines) | **Correct** |
| 4 | WARNING | CORE-PRINCIPLE | Hardcoded URL at withdrawal-sign.feature:606 | **Correct** |
| 5 | WARNING | BDD-PATTERN | Polarity mismatch + duplicate title + truncated Test ID at withdrawal-sign.feature:2130-2131 | **Correct** |
| 6 | WARNING | TEST-EVIDENCE | Missing test execution evidence in MR description | **Correct** |
| 7 | SUGGESTION | MR-FORMAT | Non-conventional commit title | **Correct** |
| 8 | SUGGESTION | BDD-PATTERN | Grammar typo "failed to triggered" → "failed to trigger" | **Correct** |
| 9 | SUGGESTION | CODE-QUALITY | Schema missing root required constraint (withdrawal_get.json) | **Correct** |
| 10 | SUGGESTION | CODE-QUALITY | Duplicate JSON key "institution_id" at withdrawal-sign.feature:535-536 | **Correct** |
| 11 | SUGGESTION | CODE-QUALITY | Massive DRY violation (501 hardcoded variables) | **Correct** |

### 4.2 Precision

**11/11 correct (100%).** Zero false positives, zero hallucinations, zero stale findings.

### 4.3 Severity accuracy

| Severity | Count | Correct | Accuracy |
|----------|-------|---------|----------|
| BLOCKER | 3 | 3 | 3/3 (100%) |
| WARNING | 3 | 3 | 3/3 (100%) |
| SUGGESTION | 5 | 5 | 5/5 (100%) |
| **Total** | **11** | **11** | **11/11 (100%)** |

**Note:** At v1.3.5, severity was already accurate for this MR. The v1.4.3 severity consistency fixes (R17/R23/R25 ALWAYS WARNING, multi-violation isolation) were not exercised because this MR did not contain R17/R23/R25 violations.

### 4.4 Coverage (missed violations)

| Rule | Violation visible in diff? | Caught by AI? | Notes |
|------|---------------------------|---------------|-------|
| R15 (.first() action locator) | N/A (API test, not Playwright) | N/A | Not applicable to Cucumber/Java |
| R17 (Vacuous assertion) | Not visible | N/A | No assertions visible in diff |
| R24 (Schema validation) | Partially | 1/1 | Missing root required constraint caught as SUGGESTION |
| R10 (Hardcoded URL) | Yes | 1/1 | Caught as WARNING |

**No missed violations detected** in the visible diff for rules applicable to this MR type.

### 4.5 Limitations of this reference audit

1. **Not a v1.4.3 audit.** The AI review ran at v1.3.5. v1.4.3 changes (R17 severity fix, multi-violation isolation) were not in effect.
2. **n=1.** Single MR, single author, single module (BMKS withdrawal). Not representative.
3. **Draft MR.** The MR is still in Draft state; the diff may change before merge.
4. **API/Cucumber only.** Does not exercise Playwright-specific rules (R15, R9, R7, etc.).

---

## 5. Patterns and Observations

### 5.1 Sample scarcity

The primary finding of this audit is that **there is no v1.4.3 field data to measure.** After the v1.4.3 consumer pin was merged (11 Dec 17:02/17:06 WIB), no developer MRs were opened or received AI review in either 501 or 281 as of 12 Dec 22:14 WIB (~29 hours post-pin).

This is not a failure of v1.4.3. It reflects the natural cadence of developer MRs in these repositories. The previous field audit (94.1% precision, 64/68, missed 12 primarily R15) was conducted over a longer window and included dummy MRs.

### 5.2 v1.3.5 reference: AI review quality is high

The single reference MR (281!466 at v1.3.5) shows 100% precision (11/11) and 100% severity accuracy (11/11). This is consistent with the previous audit's finding that AI review precision is high when findings are issued.

### 5.3 Severity backlog status

The R17/R24 severity backlog (R17 SUGGESTION vs policy WARNING, R24 one level low) was not exercised in this sample. No recommendation on v1.4.4 can be made from this audit alone.

---

## 6. Recommendations

1. **Do NOT open v1.4.4 from this audit.** There is no v1.4.3 field evidence gap. The audit is blocked by sample scarcity, not by quality issues.

2. **Wait for organic developer MRs.** Re-run this audit in 1–2 weeks when 5–10 developer MRs have received AI review under v1.4.3. Target n≥5 for minimum viability.

3. **Track AI review version in findings.** Add `qa-rules-ref-version` to the AI review metadata so future audits can filter by version without manual inspection.

4. **Severity backlog remains with Samuel.** R17/R24 severity decisions are unchanged. This audit provides no new evidence.

---

## 7. Constraints Respected

- ✅ Read-only: no comments, no close, no change to any developer MR
- ✅ 281!466 not touched (audit only)
- ✅ GITLAB_HOST=git.inadigital.co.id used for all glab commands
- ✅ No dummy MRs included in sample
- ✅ No MRs before v1.4.3 filled into sample
- ✅ HB freeze: no HariBahagia changes
- ✅ No severity architecture changes

---

## 8. Appendix: Verification Commands

```bash
# List developer MRs in 501 (excluding TEST/dummy)
export GITLAB_HOST=git.inadigital.co.id
glab mr list -R qa/inadigital-web-test-automation-playwright --all --per-page 50 | grep -v "TEST:" | grep -v "DO NOT MERGE" | grep -v "Deep Test"

# List developer MRs in 281 (excluding TEST/dummy)
glab mr list -R qa/api-test-automation --all --per-page 50 | grep -v "TEST:" | grep -v "DO NOT MERGE" | grep -v "Deep Test"

# View 281!466 AI review comments
glab mr view 466 -R qa/api-test-automation --comments
```

---

**Report version:** 1.0
**Audit window:** 11 Dec 2026 17:06 WIB – 12 Dec 2026 22:14 WIB
**Sample:** n=1 (281!466, at v1.3.5 — not v1.4.3)
**v1.4.3 field data: 0 MRs**
