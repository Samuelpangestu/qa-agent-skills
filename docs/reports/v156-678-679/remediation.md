# Evidence binding and literal-regex remediation (unreleased)

Evaluator Codex/T3. Routine enforcement of existing R3/R14 BLOCKER and R17 WARNING, not a new gate, standard, severity or review workflow. Provisional **NO-GO** is unchanged. No developer MR, tag, release, pin, dummy, credentials or HB action.

## What changed

The two missed BLOCKERs in PR134 are F01 evidence completeness in **both** !678 and !679. !679 F03 is a separate WARNING for literal-to-regex input correctness; it is not R3/R14. F04 is fallback consistency advice only. Four named TC Pass claims/15December screenshot filenames belong to !679, not !678's single description image.

- Existing evidence rule and web/API prompts now explicitly require command/full tested SHA/branch/result/scope binding after inspecting description and discussions. Unknown inspection state cannot become a missing-run claim or a PASS. Matching full SHA establishes current code; image presence and review/static CI alone cannot.
- `review.check_execution_evidence(context)` evaluates an inspected complete MR evidence inventory. It emits one R3 BLOCKER covering the R3/R14 issue, not one per absent field/TC. Separate complete runs can cover the affected scope together; one run cannot borrow another run's command/SHA binding. Incomplete inventory is an input error, not a clean result.
- `consumer_output.normalize(..., mr_context=context)` preserves the blocker as summary-only, with no invented code-line anchor, and final status NEEDS CHANGES. The optional parameter preserves existing callers. Existing consumer callers still need to supply inspected context; absence of this parameter does not establish evidence coverage.
- Source detection catches string options also used as literal values in `fill`/`rejectRenewal` before direct `new RegExp` conversion; normalizer includes the R17 WARNING even when the model omits it. Escaped input, explicit RegExp type, static fallback, comment/string examples and explicitly pattern-valued APIs are negative controls. Aliases, imported types and other sinks remain contextual; this bounded scan is not a full data-flow analysis. No String.raw escaping claim or security-exploit claim.

## Measured before / after (separate replay stratum)

Same nine normalized inputs through baseline and patched consumer normalization. Baseline Git SHA: `a21e287852572adef1813fe25b4de681e63218bd`. No model or live consumer execution was performed. The baseline lacks the optional evidence-context API: those two inputs produce no evidence finding, not a verified clean evidence result. This limitation is explicit in the JSON receipt.

| Target | Before | After |
|---|---|---|
| F01 !678 + F01 !679 |0/2 detected|2/2 detected, both BLOCKER|
| F03 !679 literal-to-regex |0/1 detected|1/1 detected, WARNING|
| Total targeted detection |0/3=0%|3/3=100%|
| Missed targeted findings |3/3=100%;2 BLOCKER|0/3=0%;0 BLOCKER|
| Negative controls |0 FP/6|0 FP/6|
| Targeted precision |N/A (no findings)|3/(3+0)=100%|
| Severity of supported emitted targets |N/A|3/3=100%|

[Machine replay receipt](remediation-measurement.json). Six controls: fully bound text evidence, escaped literal, static fallback/F04-style substring, explicit regex contract, comments/string example and pattern API. Malformed/partial evidence bindings have additional unit regressions; they do not inflate the nine-case denominator.

Historical organic stratum from PR134 is unchanged: precision53/58=91.38%, known-gold detection53/56=94.64%, severity52/53=98.11%, missed3/56=5.36% including two missed BLOCKERs; current-open coverage3/12=25% at its snapshot, full historical union uncertified. Do not retroactively remove those misses or infer a new live score from offline replay. Composite/progress-to-confidence remains N/A, controlled detection7/8 is separate. A consumer loading immutable v1.5.6 has not received this unreleased main change.

## Reproduce and integration contract

```
rtk proxy python3 test/phase3/measure_evidence_regex.py --baseline a21e287852572adef1813fe25b4de681e63218bd --output /tmp/evidence-regex-replay.json
rtk proxy python3 -m unittest discover -s test/phase3 -p 'test_*.py' -v
rtk proxy python3 scripts/review.py --mr-context test/phase3/fixtures/evidence-regex/mr679.json --json
```

The last command intentionally exits1 for a BLOCKER; invalid/uninspected context exits2. Source-only CLI remains available. Context keys: `inventory_complete: true`, `head_sha` (40hex), `branch`, `impacted_scope` (scenario IDs and helper branches), and `runs` (list). Each supported run binds `kind: scenario_execution`, `command`, `tested_sha`, `branch`, `result: PASS` and `scope`. Runs come from an inspected inventory, not guessed OCR or a bare image count. This evaluator validates supplied structure/bindings, not the truth of collector attestations or scenario runtime behavior.

Validation:67 phase3 tests and12 monitor tests PASS; existing bounded lab31/31 detected, dedicated clean control0 findings, R10 regression exit0. Existing broad negative fixtures still have11/16 with advisory findings; that historical lab property is not a new clean-PASS claim. New targeted negative controls0/6. No public release or consumer re-review is authorized by this change.
