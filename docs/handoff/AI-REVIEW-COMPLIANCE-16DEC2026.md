# Handoff: ai-review-compliance backlog — 16 Dec 2026 08:45 WIB

## Status
R27/R28 Java gap FIXED and merged. Scorecard still provisional NO-GO pending organic v1.5.5 sampling.

## Done (16 Dec)
- PR #118 merged to main: `3e2c9854466e4e8f2039f7e174863f8e83469db6`
- R27 Java detector: detects `@Test public void test()` and other non-descriptive names
- R28 Java detector: detects JUnit assertions without message parameter (assertEquals, assertTrue, etc.)
- All 42 existing tests pass
- CI green: check-internal-content, detector-tests
- Detection on dummy MRs:
  - Java 281: R27 1/1, R28 1/1, FP control 0/1
  - Web 501: R27 1/1, R28 1/1, FP control 0/1 (pre-existing R28 flag on dummy-clean.spec.ts:16 not caused by this change)

## Todo
- Organic v1.5.5 sampling: replay detector against real developer MRs (not dummy) to measure real-world TP/FP
- Once organic cohort is sufficient (per Samuel/Pingu decision), consider next release tag
- R29 Java detector still not implemented (out of scope for this task; dummy R29 file in 281 returns 0 findings)
- Scorecard update: komposit score should improve once organic evidence is collected

## Blocker
None

## Notes
- Consumer pin 501/281 remains at v1.5.5 (no change per instruction)
- No new release tag created
- HariBaharga freeze still in effect (no dispatch)
