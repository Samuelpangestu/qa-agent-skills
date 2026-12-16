# v1.5.8 Scorecard — Pre-Adjudikasi Status

**Date**: 17 Dec 2026 02:15 WIB  
**Owner**: INAdigital (mcp:d1159c21-b2ea-4ea6-8339-a58d278456c0)  
**Status**: BLOCKED — awaiting adjudikasi 10/10 retest results

---

## Infrastructure Verified ✓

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

### PR #153 (Frozen)
- **State**: OPEN
- **Head**: `c06dde9d73bfbaf972d1eb530d09f5444cc080ae`
- **Checks**: 3/3 SUCCESS (check-internal-content, detector-tests, sync)
- **Mergeable**: true
- **Status**: FROZEN per Samuel 16 Dec 23:51 WIB — no merge until adjudikasi 10/10 retest closes
- **Review**: Completed by Claude Samuel lane (17 Dec 01:33 WIB), decision prepared: MERGE post-adjudikasi

### Organic Monitor
- **v1.5.8 monitor run 013203** (PR #155): n=0, NO-GO insufficient evidence (expected — pin is ~5 min old)
- **v1.5.7 superseded**: stayed n=0 across both cycles, no eligibility/verdict carried forward

---

## Awaiting: Adjudikasi 10/10 Retest

**T3 thread**: `mcp:3e83b0e2-0827-4c9d-95aa-8736a57d1d47`  
**Title**: "Retest 10/10 default v1.5.8 + adjudikasi + cleanup (pengganti 8d678d57/3e4cdbbc)"  
**Status**: RUNNING (claude-sonnet-5, 24 items as of 01:44 WIB)  
**Note**: `3e83b0e2` is a T3 thread ID, NOT a git commit. Do not search for it in git.

**Impact**: Cannot finalize scorecard until this thread produces final adjudikasi numbers. Per Samuel's gate:
- precision >=95%
- detection >=95%
- severity 100%
- missed BLOCKER = 0
- clean FP = 0
- availability 100% with UNAVAILABLE = 0

All gates require explicit numerator/denominator from the 10/10 retest adjudikasi.

---

## Dummy Acceptance (Separate from Organic)

Per Samuel 16 Dec 23:51 WIB: "dummy acceptance menentukan OK/belum, gate tidak diturunkan"

- **v1.5.6 dummy retest**: 12/12 jobs success, primary detection 7/8 (87.5%) — below >=95% gate
- **v1.5.8 dummy retest**: Not yet executed (pending adjudikasi framework)
- **Organic field confirmation**: n=0 (baseline, separate from dummy)

Dummy and organic are tracked separately. Dummy determines OK/belum for gate compliance. Organic is field confirmation with baseline n=0.

---

## Next Actions (Pending Adjudikasi)

Once adjudikasi 10/10 retest results are available:

1. **Extract adjudikasi numbers** from commit/PR (wherever they land)
2. **Calculate per-row metrics**:
   - precision = TP / (TP + FP)
   - detection = TP / (TP + FN)
   - severity = correct_severity / total_emissions
   - missed_BLOCKER = count of missed BLOCKERs
   - clean_FP = count of clean MRs with false positives
   - availability = successful_reviews / total_attempts
3. **Apply gates**: All must pass simultaneously
4. **If PASS**: 
   - Update Confluence 1315766275 with final scorecard
   - Perform read-back verification
   - Merge PR #153 (routine merge, not direct to main)
   - Publish final scorecard PR
5. **If FAIL**:
   - Document which gates failed
   - Report to Hermes with root cause
   - Do NOT merge PR #153

---

## Constraints Observed

- ✓ No merge of PR #153 (frozen)
- ✓ No direct push to main
- ✓ No developer MR mutations
- ✓ No HB work
- ✓ No retagging
- ✓ No access to protected MR 281!466
- ✓ No credentials/tokens/OTP recorded
- ✓ Incorporated Codex Dept QA independent verification receipt

---

## Report to Hermes

**Status**: WAITING — T3 retest thread `3e83b0e2` still running  
**Thread**: `mcp:3e83b0e2-0827-4c9d-95aa-8736a57d1d47` (claude-sonnet-5, full-access)  
**Action**: Monitor thread; once it settles with 10/10 adjudikasi numbers, resume scorecard finalization, PR #153 merge, Confluence sync  
**Correction**: `3e83b0e2` is a T3 thread ID, not a git commit. Previous 404 search was incorrect.

---

**Receipt**: `/Users/qainadigital/qa-agent-skills/docs/reports/v158-scorecard-pre-adjudikasi-status.md`  
**Incorporated**: Codex Dept QA verification receipt at `/Users/qainadigital/.hermes/orchestrator/mailbox/outbox/2026-12-17-codex-deptqa-v158-independent-verification.md`
