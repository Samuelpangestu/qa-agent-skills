# Main Branch Guardrail False Alarm Fix — 14 Dec 2026

**Date:** 14 December 2026 ~20:28 WIB
**Executor:** T3 Code (dispatch Pingu 20:28)
**Status:** FIXED, AWAITING PROOF VIA NEXT PR MERGE

---

## Problem

Guardrail workflow (`.github/workflows/main-guardrail.yml`) triggered on every push to `main`, including PR merge commits. Exit 1 on merge commits = false alarm.

**Affected commits:**
- `e6e3a59` — PR#91 merge → guardrail ❌ (false)
- `a3e4299` — PR#92 merge → guardrail ❌ (false)
- `e1acb99` — PR#93 merge → guardrail ❌ (false, predicted)

## Root Cause

Original workflow had no merge-vs-direct-push detection — unconditionally `exit 1` on every push.

## Fix

**Option (a):** Detect merge commits by parent count and let them pass.

```yaml
HEAD_COMMIT="${{ github.event.after }}"
PARENT_COUNT=$(git cat-file -p "$HEAD_COMMIT" | grep -c '^parent ')

if [ "$PARENT_COUNT" -ge 2 ]; then
  echo "PR merge detected — guardrail passed."
  exit 0
fi
# ... else exit 1
```

## Verification (5/5)

| Commit | Type | Parents | Expected | Result |
|--------|------|---------|----------|--------|
| e6e3a59 | PR#91 merge | 2 | PASS | ✅ PASS |
| a3e4299 | PR#92 merge | 2 | PASS | ✅ PASS |
| e1acb99 | PR#93 merge | 2 | PASS | ✅ PASS |
| 410c690 | Squash merge | 1 | FAIL | ✅ FAIL |
| da8447a | Direct commit | 1 | FAIL | ✅ FAIL |

## Scope Compliance

- ✅ No PR#16, MR developer/281!466, dec9c39, tests/round2 touched
- ✅ No HB freeze changes
- ✅ No severity architecture changes
- ✅ No tag/pin/v1.5.1 created
- ✅ No new MR opened
- ✅ No flow/standard changes (CI-only)
- ✅ Tag v1.5.0 NOT created (waiting Samuel release decision at 5a8b9a7)

## PR

**PR#94:** https://github.com/Samuelpangestu/qa-agent-skills/pull/94
**Branch:** `fix/guardrail-false-alarm-14dec2026`
**Commit:** `5c2e29c`

## Next Action

1. Merge PR#94
2. Workflow will pass on merge commit (proof: next merge to main)
3. Direct push without PR remains blocked
