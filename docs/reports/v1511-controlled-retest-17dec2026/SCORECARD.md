# v1.5.11 controlled retest — pending live results

Verdict: **NO-GO**. The release and consumer pins are verified; final quality gates require live per-comment adjudication. This is a controlled cohort, not evidence of organic review coverage.

Release PR [#174](https://github.com/Samuelpangestu/qa-agent-skills/pull/174) passed all three CI checks and merged. Both GitHub tags (origin and peruri-qa fork) resolve to `8214febc337098a561cb5191c54ddb8babbcb932`. Release head: `e8636014fbcb9c306d51daa84f0ae6855ac9e09a`. No prior tag was moved.

Consumer pins: 501!719 merged `04368a111bafdbe13468c55ff9e531688e99a5cf`; 281!545 merged `9a82767b4c8ff607066f3bffa286e60c0adef9c2`. All three jobs succeeded for both pin pipelines; main YAML readback confirms `${QA_RULES_REF:-v1.5.11}`.

Local validation: 100 phase3 tests pass; bounded detection lab 31/31 positives; its dedicated clean control has zero findings; credential regressions pass. Evidence replay: 3 TP / 3 seeded gaps, 6 TN / 6 controls. The lab's broader legacy negative scans remain diagnostic, not an assertion of zero false positives. Repository validation: zero errors. Link checker exits zero but incorrectly reports aggregate totals of zero despite localhost and authenticated-document failures; its printed summary is not reliable link evidence.

Fixes: executable R15 detection no longer matches action text in test titles/comments; R25 static reserved-domain emails are excluded; unruled cosmetic test.step() advice is suppressed. Real tenant-like R25 inputs and R10-CRED assignment/JSON/UI-fill BLOCKER controls remain detected. The legacy R25 positive fixture now uses tenant-like data rather than reserved example-domain data.

## Required live scorecard

| Gate | Current numerator / denominator | Threshold | Status |
|---|---|---|---|
| Review availability | 0 completed exact-ref/full-head reviews / 10 expected at collection | 100% | PENDING |
| Precision | TP / (TP + FP), all emitted code findings incl. suggestions | >=95% | UNMEASURED |
| Detection | Detected seeded violations / 4 expected (2 R10-CRED BLOCKER, R15 WARNING, R23 WARNING) | >=95% | UNMEASURED |
| Severity | Correct severity / all adjudicated true findings | 100% | UNMEASURED |
| Missed BLOCKER | Missed / 2 seeded BLOCKERs | 0 missed | UNMEASURED |
| Clean false positives | FP / 6 clean controls | 0 FP | UNMEASURED |

Composite must be >=90 and all six gates must pass. Composite is currently unmeasured. Do not turn pending denominators into a pass. Pipeline success and AI review availability are separate measurements; record both.

## Cohort

All ten new MRs have author `samuel.gonggom`, source branch `dummy/v1511-*`, and title prefix `[TEST][DO NOT MERGE]`. Each inherits the new pin and one fixture. Raw original source, expected locations, exact full heads, pipelines, jobs and observed timestamps are in `cohort.json`. Metadata hygiene advice is separate from code findings; duplicate summary/inline copies of the same rule+file+line are one semantic finding.

|Project|MR|Control|Full source head|Pipeline|
|---|---|---|---|---|
|501|[!720](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/720)|credential|`8ace24f6915d128e0cb39cb5eefe814ea5526f02`|17766 running|
|501|[!721](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/721)|first-action|`d4d28ab871b651ba8b914f5cc05d3b76f8e90f2e`|17767 running|
|501|[!722](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/722)|ambient-db|`0c40a8e9c5d05fec29fedcee991ad111e2bc9ff1`|17768 running|
|501|[!723](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/723)|static-email|`3a28b9b89b28124b069527ae094ddb8db5d110a8`|17769 running|
|501|[!724](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/724)|read-only|`260289dcc015d304a79332706b18670b6d058d84`|17770 running|
|281|[!546](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/546)|credential|`d7a4efdf746e53d4d501352657fac9892d1435e2`|17771 running|
|281|[!547](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/547)|catch-warning|`9f7fbe4847936d8d80d454d5c6f631c4d811bae7`|17772 running|
|281|[!548](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/548)|config-reference|`27428784d60873a9e119e2e997f21591481a2b8e`|17773 running|
|281|[!549](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/549)|static-email|`ba2e80c821cf133b38f7f0d653ea35c4ec6c7430`|17775 running|
|281|[!550](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/550)|handled-catch|`7da9e716d5ccdfc00b8d0d1d92a3b99ae596cd30`|17774 running|

## Live verification corrections and limits

Live readback confirmed the old 501!716 and 281!542 dummy MRs are closed. In old pipeline 17747, AI review job 32408 succeeded; static credential job 32409 failed as expected for unannotated seeded literals. The old handoff mixed review availability with whole-pipeline success. It also misidentified a title-text R15 false positive as a Radix finding. No corrected historical precision is asserted without re-adjudicating all historical suggestions.

Public synthetic credential inputs use the already supported `static-check-allow-credential` annotation solely for the static fixture gate. No blanket path bypass, CI allow-failure weakening, or production credential exception was introduced. The v1.5.11 review detector still reports the synthetic credential BLOCKER; live review must prove it.

Confluence page 1315766275 was updated through the existing samuelpgt-tools MCP helper, published version 35, then read back. All prior local node IDs remain; h2 section count increased 25 to 26. The new section explicitly states NO-GO pending retest. See `confluence-receipt.json`.

Existing developer/core/pin MRs were read-only; protected 281!466 was not individually queried. HB freeze remains. `.home-verdict-worktree/`, 281/, 501/, and user v1510 material were preserved.

## Remaining authorized work

Read exact v1.5.11/full-current-head reviews from notes and discussions, adjudicate every emitted finding TP/FP/hallucination/severity/rule, publish measured numerator/denominator gates and composite. Any gate failure requires a new patch release and pin/retest loop. Never merge these dummies. Close all ten and delete branches after evidence capture, verify closed+branch404, then publish final docs scorecard and Confluence readback. Child agents do not watch PRs; parent owns pending pipeline monitoring.

Configured GitLab `peruri-qa` mirror push is blocked: project not found or access denied. No tag was moved. Both GitHub tags used by consumers are verified.
