# v1.5.0 Availability Fix — Diagnostic Report

**Date:** 14 December 2026 ~10:55 WIB
**Executor:** T3 Code (Pingu dispatch, PR#91 e6e3a599)
**Status:** BLOCKED — awaiting Pingu release decision

---

## Root Cause: Tag `v1.5.0` Never Created

The git tag `v1.5.0` was never created on the `qa-agent-skills` repo. This is a missing step in the release checklist (`docs/VERSIONING.md` line 50: `git tag -a vX.Y.Z -m "vX.Y.Z" && git push origin vX.Y.Z`).

## Evidence

### 1. Tag absent on GitHub (origin)

```
$ git ls-remote --tags origin | grep v1.5
(no output)
```

All tags on origin: `v0.1.0` through `v1.4.3`. No `v1.5.0` or any v1.5.x tag exists.

### 2. Tag absent on GitLab fork (peruri-qa)

```
$ git ls-remote --tags peruri-qa
remote: The project you were looking for could not be found or you don't have permission to view it.
```

Fork inaccessible from this machine (permission denied). However, `.github/workflows/sync-peruri-qa-fork.yml` syncs tags from origin → fork. Since v1.5.0 doesn't exist on origin, it cannot exist on the fork.

### 3. Tag absent locally

```
$ git tag -l 'v1.5*'
(no output)
```

### 4. Consumer CI pins reference the missing tag

`outbox/ai-review-v150-complete-13dec2026.md` lines 20-21:
> Consumer pins: 501!643 (web, auto-merge), 281!498 (API, auto-merge)
> `QA_RULES_REF` → v1.5.0 on both consumers

### 5. Runtime fetch fails because tag doesn't exist

`scripts/ai_review_rules.py` line 37:
```python
url = f"https://api.github.com/repos/{QA_RULES_REPO}/contents/rules/{domain}?ref={QA_RULES_REF}"
```

When `QA_RULES_REF=v1.5.0` and the tag doesn't exist, GitHub API returns 404/error. The script falls back to "UNAVAILABLE" status.

### 6. Field audit confirms systemic gap (PR#91 e6e3a599)

`docs/reports/ai-review-field-audit-v150-dec2026.md` lines 208-214:

```
501!644: qa-agent-skills@v1.5.0 UNAVAILABLE — review used core prompt only —
rules/review-checklist/r01-r21-review-policy.md unavailable;
8 rule card(s) unavailable;
knowledge index unavailable
```

### 7. Version bumped everywhere, tag step skipped

| Artifact | File | Line | Value |
|----------|------|------|-------|
| Plugin version | `plugins/plugin.json` | 3 | `"version": "1.5.0"` |
| Changelog | `CHANGELOG.md` | 8 | `## [1.5.0] - 2026-12-13` |
| Outbox doc | `outbox/ai-review-v150-complete-13dec2026.md` | — | Documents full 5-step cycle |
| Release checklist | `docs/VERSIONING.md` | 50 | `git tag -a vX.Y.Z -m "vX.Y.Z" && git push origin vX.Y.Z` ← NOT DONE |

### 8. This is NOT a CI fetch-depth/shallow-clone issue

`.github/workflows/sync-peruri-qa-fork.yml` line 20 has `fetch-depth: 0` (full clone). Consumer CI configs on GitLab (501, 281) are on a different platform not inspectable from this repo. The primary cause is tag absence, not CI fetch configuration.

---

## Target Commit for v1.5.0 Tag

The v1.5.0 release comprises two feature PRs:

| PR | Commit | Content |
|----|--------|---------|
| #88 | `21efe32` | Severity deterministic (`scripts/severity_table.py`, prompt rewrites) |
| #89 | `5a8b9a7` | Semantic detectors R27-R29 |

Post-release commits (documentation only, after-the-fact):

| PR | Commit | Content |
|----|--------|---------|
| #90 | `3d785b5` | Outbox merge |
| — | `557bb6c` | Outbox doc commit |
| #91 | `da8447a` | Field audit doc (this gap report) |

**Recommended tag target:** `5a8b9a7` — the last feature PR merge (semantic detectors R27-R29). This matches the `CHANGELOG.md` v1.5.0 section and the outbox documentation.

Alternative: `3d785b5` (outbox merge) or `da8447a` (includes audit doc). Since the outbox and audit are documentation-only and don't affect runtime behavior, `5a8b9a7` is the semantically correct cut point.

---

## Exact Fix Command (requires Pingu decision)

```bash
git tag -a v1.5.0 5a8b9a7 -m "v1.5.0 — severity deterministic, R17/R24/R10 fix, semantic detectors R27-R29"
git push origin v1.5.0
```

After push:
- `.github/workflows/sync-peruri-qa-fork.yml` will sync the tag to `peruri-qa/qa-agent-skills` within ~10 minutes
- Consumer CI jobs on 501 and 281 will resolve `QA_RULES_REF=v1.5.0` on next run

---

## What Was NOT Done (per instructions)

- Did NOT create/retag v1.5.0 (requires Pingu release decision)
- Did NOT open v1.5.1/v1.5.2
- Did NOT open production MRs
- Did NOT touch 281!466, PR#16, #45-#91, dec9c39, tests/round2
- Did NOT modify severity architecture (R17/R24/R10 deterministic mapping intact)

## Next Step

**Pingu decision required:** Authorize creation of tag `v1.5.0` on commit `5a8b9a7` and push to origin.

Once authorized:
1. Execute tag command above
2. Wait for fork sync (10 min)
3. Re-run consumer CI on 501 and 281 to verify v1.5.0 resolves
4. Create dummy MRs for verification (fix/v150-verify-* branches)
5. Close dummy MRs + delete branches
6. Update this report with verification results
