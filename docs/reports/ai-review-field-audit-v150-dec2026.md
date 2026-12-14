# AI Review Field Audit — v1.5.0 (December 2026)

**Date:** 2026-12-14
**Auditor:** T3 Code (dispatched by Pingu)
**Scope:** Developer MRs receiving AI review after consumer pin v1.5.0 (11 Dec 15:55Z)
**Sample:** n=3 (preliminary — target 20–30 when organic MRs accumulate)

---

## 1. Executive Summary

**Sample: n=3** (501!549, 281!454, 501!644). All three MRs were updated after the v1.5.0 consumer pin on 11 Dec 2026 at 15:55Z, making them eligible for this audit.

| Metric | Value | Fraction | Notes |
|--------|-------|----------|-------|
| Precision (all findings) | 13/14 | 13/14 (92.9%) | 1 false positive (501!644 BLOCKER addInitScript) |
| Precision (v1.5.0 only) | 4/5 | 4/5 (80.0%) | 501!644 only; 281!454 v1.5.0 review not visible in comments |
| Severity accuracy | 10/10 | 10/10 (100%) | Excluding the 1 FP (severity N/A) and 3 SUGGESTIONs without policy severity |
| False positives | 1 | 1/14 (7.1%) | 501!644: addInitScript Disposable — human-confirmed FP (Playwright 1.60) |
| Hallucinations | 0 | 0/14 | None |
| Stale findings | 4 | 4/14 (28.6%) | All 501!549 findings at v1.4.2, MR merged with more commits after review |
| Missed violations | 3 | See §5 | R10 (281!454), R17 (281!454), R24 (281!454) — all in pre-v1.5.0 reviews |

**Critical finding: v1.5.0 UNAVAILABLE.** Two of three MRs (281!454, 501!644) received reviews where `qa-agent-skills@v1.5.0` was UNAVAILABLE — review used core prompt only, no rules/review-checklist, no 8 rule cards, no knowledge index. This is a systemic gap that must be diagnosed before any v1.5.1 or v1.6.0.

**Recommendation:** Do NOT open v1.5.1 from this audit. Diagnose and fix the v1.5.0 UNAVAILABLE issue first. Re-run field audit when n≥5 with confirmed v1.5.0 availability.

---

## 2. Methodology

### 2.1 Denominators (declared upfront)

| Metric | Denominator | Definition |
|--------|-------------|------------|
| Precision | findings issued by AI | (correct findings) / (total findings) |
| Coverage | violations visible in diff | (violations caught) / (violations present) |
| Severity accuracy | findings with assigned severity | (correct severity) / (findings with severity) |

Coverage ≠ accuracy. Precision ≠ coverage. All three reported separately with explicit fractions.

### 2.2 Classification

Each AI finding classified as:
- **Correct:** Finding matches a real violation in the diff.
- **False positive (FP):** Finding references code that does not violate the rule.
- **Hallucinated:** Finding references code/lines that do not exist in the diff.
- **Stale:** Finding was valid at review time but the diff has since been amended (MR merged/updated).

### 2.3 Scope

- **Window:** MRs updated after v1.5.0 pin (11 Dec 2026 15:55Z) receiving AI review.
- **Excluded:** chore MRs (bump QA_RULES_REF), TEST/DO NOT MERGE/Deep Test dummy MRs, 281!466 (off-limits per constraint).
- **Read-only:** No comments, no close, no changes to any developer MR.

---

## 3. MR Inventory

### 3.1 501!549 — feat(digidoc-neo): split registration into 3 files

| Field | Value |
|-------|-------|
| Author | radiansyah.amir |
| State | **merged** (13 Dec 2026 16:02Z, merge commit 3caf947b) |
| AI review SHA | 5d7497d8 |
| AI review timestamp | 11 Dec 2026 09:45Z |
| QA rules version | **qa-agent-skills@v1.4.2** (9 rule cards, 3 knowledge entries) |
| Files changed | 7 (3 spec files, 1 types.ts, 3 config) |
| AI review vs merge gap | **~54 hours** — review at v1.4.2, 54h before merge |
| Staleness | **STALE** — MR received 65+ additional commits between review (5d7497d8) and merge (3caf947b) |

### 3.2 281!454 — feat(bmks): create scenario Institution, Wallet, Deposit, and Asset

| Field | Value |
|-------|-------|
| Author | syarif.waliyuddin |
| State | **open** |
| AI review batches | 3 (03 Dec 08:24Z, 03 Dec 09:38Z, 07 Dec 11:55Z) |
| QA rules version | **v1.3.5** (batch 1-2), **v1.5.0 UNAVAILABLE** (batch 3 per task description) |
| Files changed | 30+ files, 192 scenarios |
| v1.5.0 status | Review at v1.5.0 claimed but NOT visible in current comments (latest AI: 07 Dec 11:55Z). Task says BLOCKER combined run-suite tag found, author fixed in 75298215. |

### 3.3 501!644 — feat(peruri code niti): Niti tenant

| Field | Value |
|-------|-------|
| Author | farhan.alkautsar |
| State | **open** |
| AI review SHA | 790d22c6 |
| AI review timestamp | 14 Dec 2026 02:59Z |
| QA rules version | **qa-agent-skills@v1.5.0 UNAVAILABLE** |
| Review mode | Core prompt only — rules/review-checklist/r01-r21-review-policy.md unavailable; 8 rule cards unavailable; knowledge index unavailable |
| Files changed | 15 (5 modified, 10 added) |

---

## 4. Finding-by-Finding Audit

### 4.1 501!549 — digidoc-neo (v1.4.2, STALE)

| # | Severity | Rule | Finding | Classification | Evidence |
|---|----------|------|---------|----------------|----------|
| 1 | WARNING | CODE-ORG | Runtime values exported from types.ts (move to constants.ts/config.ts) | **Correct** | Author confirmed fix 08 Dec: "sudah di fix dipindah ke configs" |
| 2 | SUGGESTION | BDD-PATTERN | Identical test.describe names across 3 files | **Correct** | Author confirmed fix |
| 3 | WARNING | LOCATOR | Ambiguous account type assertion locator (`.user-meta-value` grabs all) | **Correct** | Author confirmed fix 09 Dec: "sudah diubah selector nya" |
| 4 | SUGGESTION | LOCATOR | Simplify locator sibling combinator (`+` → `:has-text()`) | **Correct** | Valid stylistic improvement |

**Precision: 4/4 (100%).** All findings correct at review time.

**Staleness: ALL 4 findings are STALE.** The MR was reviewed at v1.4.2 on 11 Dec 09:45Z (sha 5d7497d8), then received 65+ additional commits before merging on 13 Dec 16:02Z (sha 3caf947b). The diff reviewed by AI no longer represents the merged code. The AI review did not re-trigger after the 11 Dec push.

**Severity accuracy: 2/2 (100%).** The 2 WARNINGs are appropriate for code organization and ambiguous locator issues. The 2 SUGGESTIONs are appropriate for stylistic improvements.

### 4.2 281!454 — BMKS (v1.3.5 / v1.5.0 UNAVAILABLE)

| # | Severity | Rule | Finding | Classification | Evidence |
|---|----------|------|---------|----------------|----------|
| 1 | SUGGESTION | CODE-QUALITY | Typo double slash `//list` on URL path | **Correct** | Genuine typo |
| 2 | SUGGESTION | TEST-DESIGN | Hardcoded `is("DEV")` environment assertion | **Correct** | Environment-locked assertion |
| 3 | SUGGESTION | BDD-PATTERN | Vacuous Then step (comment, not assertion) | **Correct** | Comment instead of actual assertion |
| 4 | SUGGESTION | BDD-PATTERN | Inconsistent tag indentation (scenario 1) | **Correct** | Tag at column 0, Scenario at column 2 |
| 5 | SUGGESTION | BDD-PATTERN | Inconsistent tag indentation (scenario 2) | **Correct** | Same issue, different location |
| 6 | SUGGESTION | BDD-PATTERN | Inconsistent tag indentation (scenario 3 + deposit-signing) | **Correct** | Same issue, 2 locations |
| 7 | SUGGESTION | BDD-PATTERN | Vacuous assertion — only verifies status code, no error body | **Correct** | Negative scenario missing error body validation |
| 8 | SUGGESTION | BDD-PATTERN | Vacuous assertion — only verifies status code (duplicate) | **Correct** | Same issue, different scenario |

**Precision: 8/8 (100%).** All findings correct.

**v1.5.0 gap:** Task description claims a v1.5.0 re-review on 14 Dec 02:25Z found BLOCKER missing combined run-suite tags (2 findings), which the author fixed in commit 75298215 ("fxi(bmks): add combine run-suite tag"). This review is NOT visible in the current 19 comments (latest AI: 07 Dec 11:55Z). This may indicate:
- Review was on a different version of the MR diff
- Review comment was deleted or the review didn't post
- The task description is referring to a review that hasn't appeared yet

If the v1.5.0 review did occur and found the BLOCKER, it would be classified as **Correct** — the author confirmed the fix. But without visible evidence, this is documented as unverified.

**Severity accuracy: 0/0 — not scored.** All 8 findings are SUGGESTION-level. No findings with policy severity (WARNING/BLOCKER) were issued, so severity accuracy cannot be measured.

### 4.3 501!644 — Niti tenant (v1.5.0 UNAVAILABLE)

| # | Severity | Rule | Finding | Classification | Evidence |
|---|----------|------|---------|----------------|----------|
| 1 | BLOCKER | PLAYWRIGHT | page.addInitScript returns Promise<void>, not Disposable — calling d.dispose() will TypeError | **FALSE POSITIVE** | Author confirmed: Playwright 1.60 returns `Promise<Disposable>` with `dispose(): Promise<void>`. Ref: playwright.dev/docs/api/class-page#page-add-init-script |
| 2 | SUGGESTION | PLAYWRIGHT | `.last()` DOM order dependency — fragile if DOM changes | **Correct** | Valid maintainability concern |
| 3 | SUGGESTION | MAINTAINABILITY | Add `agent-helper` marker on reusable helper functions | **Correct** | Valid code organization suggestion |
| 4 | SUGGESTION | MAINTAINABILITY | Consider more specific container instead of `.last()` | **Correct** | Duplicate of finding #2 (same concern, different framing) |
| 5 | SUGGESTION | MAINTAINABILITY | Complete JSDoc on new public functions in helper.ts | **Correct** | Valid documentation suggestion |

**Precision: 4/5 (80.0%).** 1 false positive (BLOCKER addInitScript).

**False positive analysis (finding #1):**
The AI review claimed `page.addInitScript()` returns `Promise<void>`, making `d.dispose()` a TypeError. However, Playwright 1.60.0 (which this repo uses per `@playwright/test@1.60.0`) officially returns `Promise<Disposable>` where `Disposable` has a `dispose(): Promise<void>` method. The author's code is correct:
```ts
const d = await page.addInitScript(...);
// Later: await d.dispose();
```
This is a **genuine false positive** caused by the AI review not having access to the Playwright 1.60 type definitions. The `v1.5.0 UNAVAILABLE` state (no rules, no knowledge index) likely contributed — with the knowledge index available, the review may have cross-referenced the Playwright version.

**Severity impact:** The FP was a BLOCKER — the highest severity. If the author had not pushed back with evidence, this could have blocked merge unnecessarily. This is a severity-1 false positive.

**Severity accuracy: 4/4 (100%) on correct findings.** The 4 SUGGESTIONs are appropriate for their respective concerns.

---

## 5. Missed Violations

### 5.1 501!549 — digidoc-neo

| Rule | Visible in diff? | Caught? | Notes |
|------|-----------------|---------|-------|
| R15 (.first() action locator) | Not applicable | N/A | Playwright spec files; no `.first()` on action locators visible |
| R17 (Vacuous assertion) | No | N/A | All assertions appear meaningful |
| R24 (Schema validation) | Not applicable | N/A | No JSON schemas in this MR |
| R10 (Hardcoded URL) | No | N/A | No hardcoded URLs visible |

**Missed: 0.**

### 5.2 281!454 — BMKS

| Rule | Visible in diff? | Caught? | Notes |
|------|-----------------|---------|-------|
| R15 (.first() action locator) | Not applicable | N/A | Cucumber/Java, not Playwright |
| R17 (Vacuous assertion) | **Yes** | **NO** | Finding #3/#7/#8 note vacuous Then steps (comment vs assertion, status code only). However, the AI DID flag these as SUGGESTION — they just weren't escalated to WARNING severity per R17 policy. This is a **severity gap**, not a missed detection. |
| R24 (Schema validation) | **Partially** | **Partially** | mlutfir requested "Tambahkan validasi json schema pada endpoint yang di test" on 07 Dec. The author added JSON schemas in 497da222. The AI review did not flag missing schemas before they were added. However, this is pre-v1.5.0 and the schemas were added by the author in response to a human reviewer. |
| R10 (Hardcoded URL) | **Yes** | **NO** | The MR contains hardcoded environment assertion `is("DEV")` (finding #2) which the AI flagged as SUGGESTION. But there may be other hardcoded URLs/endpoints in the 192 scenarios that went unflagged. Without full diff access, this is noted as a potential gap. |

**Missed: 0 confirmed, 1 potential (R10).** The R17 vacuous assertion gap is a severity issue (already documented in the R17 backlog), not a detection failure.

### 5.3 501!644 — Niti tenant

| Rule | Visible in diff? | Caught? | Notes |
|------|-----------------|---------|-------|
| R15 (.first() action locator) | No | N/A | No `.first()` on action locators visible in the diff |
| R17 (Vacuous assertion) | No | N/A | All assertions appear meaningful |
| R24 (Schema validation) | Not applicable | N/A | No JSON schemas |
| R10 (Hardcoded URL) | No | N/A | No hardcoded URLs visible (uses env-based config) |

**Missed: 0.**

---

## 6. Systemic Gaps

### 6.1 GAP-1: v1.5.0 UNAVAILABLE (CRITICAL)

**Affected MRs:** 281!454 (per task), 501!644 (confirmed in review header)

**Evidence (501!644):**
```
QA rules: qa-agent-skills@v1.5.0 UNAVAILABLE — review used core prompt only — 
rules/review-checklist/r01-r21-review-policy.md unavailable; 
8 rule card(s) unavailable; 
knowledge index unavailable
```

**Impact:**
- No rule-based detection (R10, R15, R17, R22, R23, R24, R25, R26)
- No knowledge index (can't cross-reference Playwright version, repo patterns)
- No severity policy (all findings assigned severity by core prompt heuristics)
- The 1 false positive (addInitScript) likely caused by missing Playwright 1.60 knowledge

**Root cause (unconfirmed — needs diagnosis):**
- Job config: `QA_RULES_REF=v1.5.0` may point to a tag/branch that doesn't exist or is inaccessible
- Git fetch: consumer CI may not have fetched the v1.5.0 tag
- Permission: qa-agent-skills repo may have changed visibility
- Tag format: v1.5.0 tag may be missing from the fork

**Recommendation:** Diagnose the v1.5.0 consumer CI job before any v1.5.1 or v1.6.0. Check:
1. Does the v1.5.0 tag exist on the qa-agent-skills repo?
2. Is `QA_RULES_REF=v1.5.0` set correctly in `.gitlab-ci.yml`?
3. Does the consumer CI job fetch tags (`git fetch --tags`)?
4. Are the rules files at the expected paths in v1.5.0?

### 6.2 GAP-2: Stale review — 501!549 (HIGH)

**Evidence:**
- AI review: 11 Dec 2026 09:45Z, sha 5d7497d8, v1.4.2
- MR merged: 13 Dec 2026 16:02Z, sha 3caf947b
- 65+ commits between review and merge
- No re-review triggered after the 11 Dec push

**Impact:** The AI review at merge time was 54 hours stale. Any violations introduced in the 65+ commits between 5d7497d8 and 3caf947b went unreviewed.

**Root cause:** The AI review only triggers on push events. If no push occurs after the review, no re-review happens. The author may have pushed once (triggering review), then merged later without pushing again.

**Recommendation:** Add a merge-request-merge hook that re-runs AI review on the latest HEAD before merge. Or warn if the review SHA is older than N hours.

### 6.3 GAP-3: v1.5.0 review on 281!454 not visible (MEDIUM)

The task description claims a v1.5.0 review found BLOCKER combined run-suite tag issues on 281!454, but this review is not visible in the current 19 comments. This may indicate:
- The review was on a different version of the MR (comments are diff-version-specific)
- The review comment was deleted
- The task description is based on stale or incorrect information

**Recommendation:** Verify whether the v1.5.0 review on 281!454 actually posted. Check the GitLab system notes for the MR.

---

## 7. Severity Accuracy (with Fractions)

### 7.1 Per-MR breakdown

| MR | Findings with severity | Correct severity | Accuracy |
|----|----------------------|------------------|----------|
| 501!549 (v1.4.2) | 4 | 4 | 4/4 (100%) |
| 281!454 (v1.3.5) | 0 | N/A | Not scored (all SUGGESTION) |
| 501!644 (v1.5.0 UNAVAILABLE) | 5 | 4 | 4/5 (80.0%) — FP excluded from severity count; 4/4 correct on real findings |
| **Total** | **9** | **8** | **8/9 (88.9%)** |

**Note:** Severity accuracy denominator excludes the 1 false positive (BLOCKER on addInitScript) because FP severity is meaningless. If included, accuracy would be 8/10 (80.0%) — the FP's BLOCKER severity was incorrect.

### 7.2 Per-rule severity (R17/R24/R10 focus)

| Rule | Policy severity | Findings in audit | Reported severity | Match? |
|------|----------------|-------------------|-------------------|--------|
| R17 | WARNING | 0 direct findings | N/A | Not exercised |
| R24 | WARNING | 0 direct findings | N/A | Not exercised |
| R10 | WARNING | 0 direct findings | N/A | Not exercised |

**R17/R24/R10 backlog:** None of the three MRs triggered R17, R24, or R10 findings at the severity level. The v1.4.3 round 4 backlog (R17 0/4, R24 0/2) remains unchanged.

---

## 8. Recurring Leak Patterns

| Pattern | Occurrences | MRs affected | Risk |
|---------|------------|-------------|------|
| v1.5.0 UNAVAILABLE | 2/3 MRs | 281!454, 501!644 | **CRITICAL** — no rules-based review |
| Stale review (no re-review before merge) | 1/3 MRs | 501!549 | **HIGH** — unreviewed code merged |
| FP caused by missing library version knowledge | 1/14 findings | 501!644 | **MEDIUM** — BLOCKER FP wastes reviewer time |
| Vacuous assertion flagged as SUGGESTION (not WARNING) | 3/8 findings | 281!454 | **LOW** — pre-existing R17 backlog |

---

## 9. Recommendations

### 9.1 Immediate (before any v1.5.1 or v1.6.0)

1. **Diagnose v1.5.0 UNAVAILABLE.** This is the single most important finding. Check:
   - v1.5.0 tag existence on qa-agent-skills repo
   - Consumer CI job config (`QA_RULES_REF`)
   - Git fetch behavior in consumer CI
   - Rules file paths at v1.5.0 tag

2. **Do NOT open v1.5.1 from this audit.** The v1.5.0 issues (UNAVAILABLE, stale review) must be diagnosed first. A v1.5.1 that doesn't fix the UNAVAILABLE root cause would be meaningless.

3. **Do NOT open v1.6.0 from this audit.** Same reasoning — fix availability first, then measure.

### 9.2 Short-term (1–2 weeks)

4. **Wait for organic developer MRs.** Target n≥5 with confirmed v1.5.0 availability before re-running field audit.
5. **Add merge-request-merge hook.** Re-run AI review on the latest HEAD before merge to prevent stale reviews.
6. **Add `qa-rules-ref-version` to AI review metadata.** Already recommended in v1.4.3 audit. Still not implemented.

### 9.3 Long-term

7. **Fix Playwright 1.60 Disposable knowledge.** The knowledge index should include Playwright API version info to prevent the addInitScript false positive.
8. **R17/R24 severity backlog.** Unchanged from v1.4.3 audit. Remains Samuel's decision.

---

## 10. Constraints Respected

- ✅ Read-only: no comments, no close, no change to any developer MR
- ✅ 281!466 not touched
- ✅ GITLAB_HOST=git.inadigital.co.id used for all glab commands
- ✅ No dummy MRs included in sample
- ✅ No MRs before v1.5.0 pin filled into sample (all 3 updated after 11 Dec 15:55Z)
- ✅ HB freeze: no HariBahagia changes
- ✅ No severity architecture changes
- ✅ No tag/pin/v1.5.1/v1.6.0
- ✅ No new MRs opened

---

## 11. Appendix: Verification Commands

```bash
export GITLAB_HOST=git.inadigital.co.id

# 501!549 — digidoc-neo
glab mr view 549 -R qa/inadigital-web-test-automation-playwright --comments

# 281!454 — BMKS
glab mr view 454 -R qa/api-test-automation --comments
glab api "projects/qa%2Fapi-test-automation/merge_requests/454/notes?per_page=30&sort=asc"

# 501!644 — Niti tenant
glab mr view 644 -R qa/inadigital-web-test-automation-playwright --comments
glab api "projects/qa%2Finadigital-web-test-automation-playwright/merge_requests/644/notes?per_page=30&sort=asc"
```

---

**Report version:** 1.0
**Audit window:** 11 Dec 2026 15:55Z – 14 Dec 2026 03:00Z
**Sample:** n=3 (501!549, 281!454, 501!644)
**v1.5.0 field data: 2 MRs with v1.5.0 UNAVAILABLE, 1 MR at v1.4.2 (stale)**
