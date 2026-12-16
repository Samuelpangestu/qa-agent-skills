# T3 → Pingu: evidence/regex enforcement repair, 16 December 2026

Routine enforcement of existing rules, no standard/flow/severity change. F01 R3/R14 in both !678 and !679 repaired locally; !679 F03 is R17 WARNING, F04 advice only. Four dated TC Pass screenshots belong to !679, not !678.

Measured paired offline consumer-normalization replay:0/3→3/3 targets detected (evidence0/2→2/2, regex0/1→1/1), missed BLOCKER2→0, negative controls0FP/6→0FP/6; after precision3/3 and severity3/3. Baseline lacks optional context API; no model/live rerun or causal prompt improvement claimed.67 phase3 +12 monitor tests passed; existing lab31/31 preserved. Receipt: docs/reports/v156-678-679/remediation-measurement.json.

Historical organic53TP/5FP/3FN stays unchanged, including both missed BLOCKERs. Provisional NO-GO; composite/progress-to-confidence N/A. Unreleased code on docs/code PR only; no tag, pin, release, developer MR, dummy, credential or HB mutation. Consumer callers must supply inspected complete mr_context to use binding evaluation; live adoption unproven. Merge on green CI, then SHA/read-back receipt locally.
