# Incident Report: 281!466 Accidental Closure

**Date:** 2026-12-11 13:38 WIB
**Reporter:** opencode (T3 Code agent)
**Severity:** Medium (developer MR accidentally closed, reopened by Samuel at 13:43)

## What Happened

During cleanup of dummy MRs after deep test, MR 281!466 ("Draft: Add Scenario API GET, Init, Sign Withdrawal") was accidentally closed. This was a developer MR authored by pavita.giantoro on branch `bmks-withdrawal`, NOT a dummy test MR.

Samuel.gonggom reopened the MR at 13:43 WIB. State verified as `opened`.

## Root Cause

Cleanup script used MR number range guessing instead of tracking exactly which MRs were created by the test thread. The thread had created MRs !468-!470 in project 281, but the cleanup incorrectly included !466.

## Rules Established (Hard Rules)

1. **Before close/delete MR:** Verify ALL of:
   - author = test account (samuel.gonggom or designated test account)
   - title contains marker: "TEST", "DO NOT MERGE", or "Deep Test"
   - branch name contains "deep-test" or "dummy"
   - MR was created by this thread (tracked at creation time)

2. **If any check fails:** DO NOT TOUCH. Report to Pingu immediately.

3. **Cleanup only from tracked list:** Only close MRs that were explicitly created and logged by this thread during the test session. Never guess by number range.

## Impact

- Developer MR closed for ~5 minutes
- No data loss (reopened successfully)
- Developer workflow briefly disrupted

## Prevention

- All future cleanup will use a pre-recorded list of MR IIDs created during the session
- Triple-check author + title + branch before any close/delete operation
