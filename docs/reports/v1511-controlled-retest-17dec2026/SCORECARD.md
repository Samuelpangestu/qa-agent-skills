# v1.5.11 controlled retest: final GO

Verdict: **GO for this controlled cohort, 6/6 gates passed; composite 100/100**. Ten exact v1.5.11/full-head reviews are available. Four seeded violations were detected with correct rule and severity, no false positives or hallucinated code findings; all six clean controls stayed clean. This controlled cohort does not establish organic review coverage.

Release PR [#174](https://github.com/Samuelpangestu/qa-agent-skills/pull/174) passed all three CI checks and merged. Both GitHub tags (origin and peruri-qa fork) resolve to `8214febc337098a561cb5191c54ddb8babbcb932`. Release head: `e8636014fbcb9c306d51daa84f0ae6855ac9e09a`. No prior tag was moved.

Consumer pins: 501!719 merged `04368a111bafdbe13468c55ff9e531688e99a5cf`; 281!545 merged `9a82767b4c8ff607066f3bffa286e60c0adef9c2`. All three jobs succeeded for both pin pipelines; main YAML readback confirms `${QA_RULES_REF:-v1.5.11}`.

Local validation: 100 phase3 tests pass; bounded detection lab 31/31 positives; its dedicated clean control has zero findings; credential regressions pass. Evidence replay: 3 TP / 3 seeded gaps, 6 TN / 6 controls. The lab's broader legacy negative scans remain diagnostic, not an assertion of zero false positives. Repository validation: zero errors. Link checker exits zero but incorrectly reports aggregate totals of zero despite localhost and authenticated-document failures; its printed summary is not reliable link evidence.

Fixes: executable R15 detection no longer matches action text in test titles/comments; R25 static reserved-domain emails are excluded; unruled cosmetic test.step() advice is suppressed. Real tenant-like R25 inputs and R10-CRED assignment/JSON/UI-fill BLOCKER controls remain detected. The legacy R25 positive fixture now uses tenant-like data rather than reserved example-domain data.

## Measured live scorecard

| Gate | Current numerator / denominator | Threshold | Status |
|---|---|---|---|
| Review availability | 10 completed exact-ref/full-head reviews / 10 expected | 100% | PASS |
| Precision | 4 TP / (4 TP + 0 FP), including all emitted code suggestions | >=95% | PASS (100%) |
| Detection | 4 detected / 4 seeded violations | >=95% | PASS (100%) |
| Severity | 4 correct / 4 true findings | 100% | PASS |
| Missed BLOCKER | 0 missed / 2 seeded BLOCKERs | 0 missed | PASS |
| Clean false positives | 0 FP / 6 clean controls | 0 FP | PASS |

Composite **100/100** = equal mean of six normalized percentages: availability 100, precision 100, detection 100, severity 100, blocker recall 100 (2/2), clean-control specificity 100 (6/6). Required composite >=90 and all six individual gates pass. Raw MR head pipelines separately show **10/10 success**; pipeline success is not the review-availability numerator.

`adjudication.json` contains final per-comment TP/FP, hallucination, rule and severity decisions. `publication-audit.json` reconciles every AI note with notes/discussions, full heads, source paths and final pipeline snapshots. There are 14 AI comments: 10 summaries and 4 duplicate inline findings. Deduplicate by rule+file+line within each MR/head: the four summary/inline pairs count as four semantic findings. MR-FORMAT title metadata is explicitly excluded from code metrics; code suggestions at every severity remain in scope. Approval-gate and system notes are not AI code findings. Every summary records qa-agent-skills@v1.5.11 and the complete ai-review-sha marker matching its MR and cohort source head.

## Cohort

All ten new MRs have author `samuel.gonggom`, source branch `dummy/v1511-*`, and title prefix `[TEST][DO NOT MERGE]`. Each inherits the new pin and one fixture. Original creation-time source, expected locations, exact full heads, pipelines, jobs and timestamps remain in `cohort.json` as historical observations (opened/running at collection). Final review/pipeline snapshots are in `live/`; subsequent closed state and deleted branches are in `cleanup.json`. Metadata hygiene advice is separate from code findings; duplicate summary/inline copies of the same rule+file+line are one semantic finding.

|Project|MR|Control|Full source head|Pipeline|
|---|---|---|---|---|
|501|[!720](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/720)|credential|`8ace24f6915d128e0cb39cb5eefe814ea5526f02`|17766 success; closed, branch404|
|501|[!721](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/721)|first-action|`d4d28ab871b651ba8b914f5cc05d3b76f8e90f2e`|17767 success; closed, branch404|
|501|[!722](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/722)|ambient-db|`0c40a8e9c5d05fec29fedcee991ad111e2bc9ff1`|17768 success; closed, branch404|
|501|[!723](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/723)|static-email|`3a28b9b89b28124b069527ae094ddb8db5d110a8`|17769 success; closed, branch404|
|501|[!724](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/724)|read-only|`260289dcc015d304a79332706b18670b6d058d84`|17770 success; closed, branch404|
|281|[!546](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/546)|credential|`d7a4efdf746e53d4d501352657fac9892d1435e2`|17771 success; closed, branch404|
|281|[!547](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/547)|catch-warning|`9f7fbe4847936d8d80d454d5c6f631c4d811bae7`|17772 success; closed, branch404|
|281|[!548](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/548)|config-reference|`27428784d60873a9e119e2e997f21591481a2b8e`|17773 success; closed, branch404|
|281|[!549](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/549)|static-email|`ba2e80c821cf133b38f7f0d653ea35c4ec6c7430`|17775 success; closed, branch404|
|281|[!550](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/550)|handled-catch|`7da9e716d5ccdfc00b8d0d1d92a3b99ae596cd30`|17774 success; closed, branch404|

## Live verification corrections and limits

Live readback confirmed the old 501!716 and 281!542 dummy MRs are closed. In old pipeline 17747, AI review job 32408 succeeded; static credential job 32409 failed as expected for unannotated seeded literals. The old handoff mixed review availability with whole-pipeline success. It also misidentified a title-text R15 false positive as a Radix finding. No corrected historical precision is asserted without re-adjudicating all historical suggestions.

Public synthetic credential inputs use the already supported `static-check-allow-credential` annotation solely for the static fixture gate. No blanket path bypass, CI allow-failure weakening, or production credential exception was introduced. The v1.5.11 review detector still reports the synthetic credential BLOCKER; all ten live reviews now confirm the expected outcomes, including both credential BLOCKERs.

Confluence page 1315766275 previously published the pending retest at version 35. Final GO was published as version 36 and read back; the entire prior body remains an exact prefix and every prior local ID remains present. Final publication and readback are recorded in `confluence-final-receipt.json`; the historical `confluence-receipt.json` remains intact.

Existing developer/core/pin MRs were read-only; protected 281!466 was not individually queried. HB freeze remains. `.home-verdict-worktree/`, 281/, 501/, and user v1510 material were preserved.

## Cleanup and publication

All ten dummy MRs (501!720–724, 281!546–550) were closed after evidence capture without merging. All ten source branches were deleted; each branch GET returned 404. `cleanup.json` records 10/10 closed, merged_at null, branch404. No dummy was recreated. Partial adjudication files remain as historical collection snapshots; `adjudication.json` is the final decision.

Release PR174 and pending-evidence docs PR175 are merged. This final docs-only publication includes raw evidence, measured adjudication, audit and cleanup. Pingu final result and publication handoff are in repository outbox and the Hermes inbox/outbox. Consumer/core/developer MRs and protected 281!466 remain untouched; HB freeze remains.

Configured GitLab `peruri-qa` mirror push is blocked: project not found or access denied. No tag was moved. Both GitHub tags used by consumers are verified.
