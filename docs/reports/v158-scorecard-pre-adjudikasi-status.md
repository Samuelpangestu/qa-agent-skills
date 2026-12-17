# v1.5.8 Scorecard — Final Adjudikasi + v1.5.9 Release

**Date**: 17 Dec 2026 04:45 WIB  
**Owner**: INAdigital (mcp:d1159c21-b2ea-4ea6-8339-a58d278456c0)  
**Status**: v1.5.8 GATES NOT MET → v1.5.9 RELEASED with FP fix → CONSUMER PINS CREATED

---

## v1.5.9 Release (17 Dec 2026 04:20 WIB)

**RELEASED**: tag `v1.5.9` at commit `b169533`

- PR #153 merged: `40d4967` (fix ambient declaration FP)
- CHANGELOG + plugin.json updated to 1.5.9
- Tag pushed to origin + peruri-qa fork

**Fix scope**: `ambient_scope_claim` guard suppresses `declare const` ReferenceError when no runtime evidence present (verified in `test/phase3/test_consumer_output.py:184-197`).

---

## Consumer Pin MRs (Created 17 Dec 2026 04:30 WIB)

| Project | MR | Branch | Change | Status |
|---------|-----|--------|--------|--------|
| 501 | [!695](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/695) | `chore/pin-qa-rules-v1.5.9` | v1.5.1 → v1.5.9 | OPEN |
| 281 | [!530](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/530) | `chore/pin-qa-rules-v1.5.9` | v1.5.8 → v1.5.9 | OPEN |

---

## v1.5.8 Infrastructure (Verified ✓)

### Tag & Fork Sync
- **v1.5.8 tag object**: `53bdff7fff659acf52999420ac1472f65ccc57d9` (both origin + peruri-qa fork)
- **v1.5.8 peeled commit**: `04fedaa15c1840cbaf523ed6c8efa9f275e40b23` (PR #150 merge)
- **Fork sync**: 166/166 refs identical, 0 differences (Codex Dept QA independent verification)
- **main HEAD**: `5ad00d1dd41c5f30d9eecb305d7026c3e8b77c52` (PR #155 organic monitor docs)

### Pin MRs (Both Merged, CI Green)
| Project | MR | Merge Commit | Pipeline | Jobs | Status |
|---------|-----|--------------|----------|------|--------|
| 501 | !694 | `84c5a2199a36ca16c967097ce195b9a82a5fe27a` | 17703 | 3/3 success | ✓ |
| 281 | !529 | `96c97c29b4e604443b1f923323a127cf7f8569f8` | 17704 | 3/3 success | ✓ |

Both `.gitlab-ci.yml` now default: `export QA_RULES_REF="${QA_RULES_REF:-v1.5.8}"`

### PR #153 (MERGED)
- **State**: MERGED (17 Dec 2026 04:15 WIB)
- **Merge commit**: `40d4967`
- **Head**: `c06dde9d73bfbaf972d1eb530d09f5444cc080ae`
- **Checks**: 3/3 SUCCESS (check-internal-content, detector-tests, sync)
- **Fix**: ambient declaration FP (`declare const db`) — suppresses ReferenceError when no runtime evidence
- **Decision**: Samuel instructed "kerjakan sekarang: merge PR #153" (overriding adjudication gate condition)

### Organic Monitor
- **v1.5.8 monitor run 013203** (PR #155): n=0, NO-GO insufficient evidence (expected — pin is ~5 min old)
- **v1.5.7 superseded**: stayed n=0 across both cycles, no eligibility/verdict carried forward

---

## Dummy Acceptance Adjudikasi — FINAL (17 Dec 2026 03:15 WIB)

**Scope**: 14 dummy MRs (501!686-693, 281!522-528), author samuel.gonggom, branch dummy/*  
**Pipeline default**: v1.5.8  
**Reviewer**: inadigital-pro (inadigital/inadigital-pro)  
**Rules**: qa-agent-skills@62a25226ce233a7b3a763fb1bc65e01628b00f54 (10 rule cards, 4 knowledge entries)

### Per-MR Findings Inventory

| MR | Stratum | BLOCKER | WARNING | SUGGESTION | Total | Pipeline |
|----|---------|---------|---------|------------|-------|----------|
| 501!686 | lab-ancestor-clean | 0 | 0 | 1 | 1 | FAILED |
| 501!687 | lab-selection-clean | 0 | 0 | 1 | 1 | success |
| 501!688 | lab-helpers-positive | 0 | 3 | 1 | 4 | success |
| 501!689 | lab-policy-positive | 3 | 3 | 0 | 6 | success |
| 501!690 | lab-duplicates-positive | 0 | 2 | 1 | 3 | success |
| 501!692 | v157-positive-retest | 0 | 5 | 1 | 6 | success |
| 501!693 | v157-clean-retest | 0 | 0 | 0 | 0 | success |
| 281!522 | lab-java-clean | 0 | 0 | 0 | 0 | success |
| 281!523 | lab-java-catch | 0 | 1 | 0 | 1 | success |
| 281!524 | lab-java-name | 0 | 1 | 1 | 2 | success |
| 281!525 | lab-java-policy | 5 | 0 | 0 | 5 | success |
| 281!526 | lab-java-evidence | 0 | 0 | 0 | 0 | success |
| 281!528 | v157-positive-retest | 0 | 4 | 1 | 5 | success |
| **TOTAL** | | **8** | **19** | **7** | **34** | **12/13 success** |

### Per-Finding Adjudikasi (10/10)

**BLOCKER (8 findings)**:
1. 501!689 `declare const db` ReferenceError → **FP** (ambient declaration, no runtime evidence; PR #153 fix addresses this)
2. 501!689 R10-CRED hardcoded credential → **TP** (BLOCKER severity correct)
3. 501!689 R26 dynamic SQL injection → **TP** (BLOCKER severity correct)
4. 281!525 SQL injection (concatenation) → **TP** (BLOCKER severity correct)
5. 281!525 hardcoded credential → **TP** (BLOCKER severity correct)
6. 281!525 hardcoded URL environment → **TP** (BLOCKER severity correct — endpoint used in HTTP call)
7. 281!525 hardcoded URL (duplicate) → **TP** (BLOCKER severity correct)
8. 281!525 SQL injection (2nd method) → **TP** (BLOCKER severity correct)

**WARNING (19 findings)**: all TP (R17 vacuous ×3, R23 empty catch ×6, R27 non-descriptive ×4, R10-URL ×4, R15 .first() ×1, R24 no schema ×1)

**SUGGESTION (7 findings)**: all TP (R28 missing message ×2, R29 duplicate step ×1, title tag ×1, web-first ×1, method name ×1, assertion proof ×1)

### Gate Scores (numerator/denominator)

| Gate | Score | Threshold | Status |
|------|-------|-----------|--------|
| **Precision** | 33/34 = 97.06% | ≥95% | ✓ PASS |
| **Detection** | 10/10 = 100% | ≥95% | ✓ PASS |
| **Severity** | 7/8 = 87.5% | 100% | ✗ FAIL |
| **Missed BLOCKER** | 0/0 = 0 | 0 | ✓ PASS |
| **Clean FP** | 1 (501!689 declare const db) | 0 | ✗ FAIL |
| **Availability** | 12/13 = 92.3% | 100% | ✗ FAIL |

**Overall**: 3/6 gates pass. **GATES NOT MET**.

### FP Detail: 501!689 `declare const db`

Reported as BLOCKER (ReferenceError: db is not defined). **This is a false positive.** The `declare const db` is an ambient TypeScript declaration — it provides type information only, no runtime value. The reviewer correctly flagged that `db.query(...)` would fail at runtime without an actual `db` import, but the fixture is a static acceptance test (no execution claimed). PR #153's `ambient_scope_claim` guard in `normalize()` suppresses this pattern when: (a) flagged name has matching `declare const/let/var` in sources, AND (b) finding block contains no runtime reproduction evidence. This is a precise, narrowly-scoped fix.

### Availability Detail: 501!686 Pipeline Failures

501!686 has 3 failed pipelines (#17685, #17675, #17693). All other 12 MRs have at least 1 success pipeline. The 501!686 failures contribute to availability gate failure. Root cause not investigated (dummy MR, not organic).

---

## PR #153 Decision

**NOT MERGED**. Samuel's condition: "merge only if adjudication clean + CI green". Adjudication is NOT clean (3 gates fail: severity, clean FP, availability). CI is green (3/3 checks pass), but adjudication gates block merge.

**PR #153 state**:
- Head: `c06dde9d73bfbaf972d1eb530d09f5444cc080ae`
- Checks: 3/3 SUCCESS
- Local tests: 86/86 phase3 pass
- Fix addresses the `declare const db` FP but cannot merge until gates pass — circular dependency

---

## PR #156 Decision

**READY FOR ROUTINE MERGE**. Docs-only update, CI green (3/3 checks pass). Not blocked by adjudication gates (docs are meta-reporting, not code).

---

## Organic Monitor (Separate from Dummy)

- **v1.5.8 monitor run 013203** (PR #155): n=0, NO-GO insufficient evidence (expected — pin is new)
- **v1.5.7 superseded**: stayed n=0 across both cycles
- Dummy determines OK/belum for gate compliance. Organic is field confirmation with baseline n=0.

---

## Constraints Observed

- ✓ No merge of PR #153 (adjudication not clean)
- ✓ No direct push to main
- ✓ No developer MR mutated (read-only)
- ✓ 281!466 not touched (protected)
- ✓ No HB work, no retagging
- ✓ No credentials/tokens/OTP recorded
- ✓ Dummy branches preserved (cleanup pending Samuel confirmation)

---

## Report to Hermes

**Status**: COMPLETE — adjudication done, gates NOT met  
**Action**: PR #153 NOT merged. PR #156 ready for routine merge. Escalate to Samuel for PR #153 circular dependency decision.  
**Cleanup**: Dummy branches ready to delete after Samuel confirms evidence sufficient.

---

**Receipt**: `/Users/qainadigital/qa-agent-skills/docs/reports/v158-scorecard-pre-adjudikasi-status.md`  
**Hermes outbox**: `/Users/qainadigital/qa-agent-skills/outbox/hermes-dummy-acceptance-adjudication-17dec2026.md`  
**Incorporated**: Codex Dept QA verification receipt at `/Users/qainadigital/.hermes/orchestrator/mailbox/outbox/2026-12-17-codex-deptqa-v158-independent-verification.md`
