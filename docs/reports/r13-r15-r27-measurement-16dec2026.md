# R13/R15/R27 calibration — 16 December 2026

PR: https://github.com/Samuelpangestu/qa-agent-skills/pull/135
Implementation: `5cb382a53f55dde8b380b5cb0171258b97128329`.
Baseline: fetched `origin/main` at `7be5a219013ecaa1753c141b1c30e473e7013874`.
Integrated updated `origin/main` at `2620674` after concurrent monitor/adjudication PRs; retained both root handoff entries when resolving append conflict. Detector modules and paired baseline remain unchanged.
Recommendation: **provisional NO-GO for release**; implementation can be reviewed independently.

R13 exclusion now removes explicitly labelled R13 and narrowly recognized future-only icon-migration advice from summary and inline code findings. Supported rule findings are retained. R15 emits WARNING for page-wide icon-structure actions without uniqueness evidence; it requests verified scope/count/DOM evidence, never an invented accessible name, `first()`, or an asserted runtime failure. Immediate same-block count=1 proof, scoped selectors and visibility reads are negative controls. R27 recognizes generic Java tests with intervening annotations and respects descriptive DisplayName in either annotation order. Prompt wording implements existing policy; no standards changed.

## Measured paired local replay

The executable `test/phase3/measure_policy_calibration.py` loads baseline and changed detector/normalizer modules separately, scans identical files, and emits module/input hashes. External audit snapshots were read-only. The JSON companion contains counts and anchors, without copying source snapshots.

| Unit | Baseline | Changed | Interpretation |
|---|---:|---:|---|
| !685 completed-summary replay R13/non-rule FP | 1 | 0 | Hypothetical advice excluded |
| !685 R15 WARNING | 0 | 1 | Current unverified uniqueness recovered |
| !685 R28 SUGGESTION | 12 | 12 | Retained |
| !685 supported/code findings | 12/13 (92.31%) | 13/13 (100%) | Bounded captured-output replay only |
| Controlled primary **local** targets | 6/8 (75%) | 7/8 (87.5%) | Java R27 recovered; local Java R23 remains missed |
| Controlled local clean fixtures | 0 findings, 2 files | 0 findings, 2 files | Retained |
| !678 audited R29 FP anchors | 0 | 0 | Earlier measured 5→0 fix retained |
| !678 audited R28 TP anchors | 37 | 37 | Exact ledger anchors retained |
| Historical negative-labelled files with alerts | 11/16 | 11/16 | These are not globally clean fixtures |
| Historical valid/stale-expectation R28 alerts | 24 | 24 | Valid SUGGESTION, never counted as FP |
| Historical cross-test R29 FP anchors | 0/10 | 0/10 | Earlier fix retained |
| Historical CODE-QUAL-003 scope-distance FP | 0/1 | 0/1 | Earlier fix retained |
| Historical R4 context/severity defects | 2 | 2 | Known unresolved defects; not TP credit |

Historical consumer result is **7/8**, distinct from the local 6/8 baseline. The model caught Java R23 in that run. Post-fix consumer **8/8 is a target, UNVERIFIED**: no consumer rerun, new dummy MR, pin or release was authorized. Combining historical model output with new local detection is not a measured 8/8 result.

Historical organic !685@629e308a remains 12/13=92.31%, FAIL ≥95%, FP1 R13/non-rule advice, missed R15 WARNING1, missed BLOCKER0. Local replay does not rewrite that observation. No organic post-fix sample, release precision/recall, composite, or GO gate is established. Prompt efficacy has not been model-tested.

## Verification and limits

58 phase3 regression methods PASS; 12 monitor methods PASS. Bounded lab 31/31; explicit clean control 0; existing credential detector regression exit0 (no credential handling performed). `git diff --check` and no-internal-content check PASS. Positive/negative controls cover future advice exclusion, supported findings retention, scoped/count-proven/read-only selectors, comments/string lookalikes, stale count proof after reload, and decorated/descriptive Java names. The complete 16-file historical cohort was replayed, not replaced with clean synthetic examples.

Required link checker ran and exited0, but printed failures for existing placeholder/localhost/private links while its subshell counters incorrectly reported zero totals. Thus it is **not a clean link validation**; affected skill/link files are unchanged. No unrelated checker or link edits were made.

R15 extension is intentionally bounded to direct page-wide `button:has(svg.class)` actions; aliases, external DOM evidence and arbitrary selector semantics still need contextual review. R13 non-rule matching is a narrow text heuristic, not general semantic adjudication. Java annotation parsing covers the tested shapes, not a full Java parser. R4 defects remain open under existing scope.

Parent working files, nested repositories, core/HB/consumer/developer MRs, credentials, tags, pins and releases were untouched. Merge/fork verification is pending final PR checks. Parent should use a regular merge only after applicable checks/reviews clear, then verify the merge SHA and existing fork-sync Actions result plus branch/tag 1:1 read-back; never push directly to the fork.
