# T3 -> Pingu: proposed v1.5.2 detector correction (before merge)

15 December 2026. Branch: fix/review-detection-denominator-v152; base 0549e84.

Rule ID mapping correction: empty catch emits R23 WARNING, including optional binding and multiline/comment-only blocks. Previously local legacy checker emitted R11 WARNING; policy reserves R11 for error matching (SUGGESTION). Remove duplicate empty-catch emitter. Severity policy and >=95% gates stay unchanged. Historical lab R11 fixture is explicitly remapped to R23 in the new run; original v1.5.1 output remains immutable.

R10 arbitrary TLD; R27 tag stripping; R28 balanced argument parsing and supplied-message negative control. Current 8/8 regression methods pass locally, including 3 R10 methods; no CI claim yet. Coverage helper and targeted semantic audit pending. Proposed semantic checklist uses existing R3/R14 BLOCKER, SCOPE-ERROR BLOCKER, R19-FLAKY WARNING: no new severity IDs.

NO-GO remains for organic/consumer gates until measured again. No developer MR/HB mutation, no secrets, no v1.5.1 retag. Patch release v1.5.2 is planned; checklist will record measured and unavailable items explicitly.
