# Legacy-negative detector fixes — 15 December 2026

The immutable v1.5.2 adjudication is in v152-retest-adjudication.md. This follow-up changes the local detector on a new branch; no release/tag/pin change is made or implied.

R29 previously shared one duplicate history across every test in a file, falsely treating independent scenarios as repeated execution steps. Scope history by parsed test-call ranges (including it/only/skip/fixme), retaining within-callback and standalone repeated-action detection. Ignore comment-only action lookalikes. Existing balanced-call and literal masking helpers are reused.

Remove the CODE-QUAL-003 line-distance heuristic and its sole caller. More than ten lines from the first navigation is not evidence of wrong scope or a violation in the rule card. It produced a false suggestion even when the assertion immediately followed submit. Existing R17 no-assertion detection remains and is regression-checked. This removes unsupported inference; it does not introduce a new scope-analysis claim or change the rule card.

Measured working-tree results: all30 Python regression methods passed; bounded lab31/31 and custom-message control0; all11 adjudicated detector FPs removed (10 cross-test R29,1 scope-distance). Original legacy cohort remains11/16 files emitting26 alerts:24 valid R28 suggestions and2 unresolved R4 severity/context defects. Do not claim the legacy files became globally clean or use them as a zero-FP denominator. The immutable v1.5.2 lab still has37 alerts; do not rewrite that historical result.

Three new regressions exercise cross-test versus within-test repetition, comment-only lookalikes, and distant navigation with a valid same-callback assertion. No credentials or source fixtures were copied into reports. R4 context/contract severity is a standards issue, reported in the outbox before this fix and deliberately unchanged. Consumer LLM Java R28 severity/R27 attribution, web R27/R28 misses and cosmetic summary-placement defects remain open; no core repository was mutated.

Parser limits remain: R29 recognizes literal await lines and balanced test/it call ranges, not full JavaScript semantics, loops or data flow. Standalone code keeps existing file-scope behavior. This fix makes no broad semantic coverage claim. Operational status remains NO-GO; no new tag or consumer rollout is authorized by this fix.
