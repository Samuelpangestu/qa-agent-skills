# v1.5.0 Availability Fix — Diagnostic Report

**Date:** 14 December 2026 ~11:00 WIB
**Executor:** T3 Code (Pingu dispatch, PR#91 e6e3a599)
**Branch:** `docs/v150-availability-fix-report`
**PR:** #92

## Status: BLOCKED — awaiting Pingu release decision

## Root Cause
Tag `v1.5.0` never created. Release checklist step (`git tag -a vX.Y.Z && git push`) skipped during 5-step cycle (PRs #88 + #89). Code exists, changelog written, plugin.json bumped, consumer pins set — but tag absent.

## Evidence
- `git ls-remote --tags origin | grep v1.5` → no output
- All tags: v0.1.0 through v1.4.3
- Consumer CI: `QA_RULES_REF=v1.5.0` → GitHub API 404 → UNAVAILABLE fallback
- Field audit PR#91 confirms 501!644 + 281!454 both affected

## Fix (requires Pingu)
```bash
git tag -a v1.5.0 5a8b9a7 -m "v1.5.0 — severity deterministic, R17/R24/R10 fix, semantic detectors R27-R29"
git push origin v1.5.0
```

## Constraints Respected
- No self-retagging
- No v1.5.1/v1.5.2
- No production MRs
- 281!466, PR#16, #45-#91, dec9c39, tests/round2 untouched
- Severity architecture intact

## Full Report
`docs/reports/v150-availability-fix.md` in PR #92
