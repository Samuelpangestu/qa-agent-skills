# v1.5.15 controlled retest: NO-GO

**NO-GO, 4/6 gates passed for this lab/controlled cohort.** This does not establish organic production acceptance or review coverage on developer MRs.

| Gate | Numerator / denominator | Status |
|---|---|---|
| Precision | 4/5 | FAIL |
| Detection | 4/4 | PASS |
| Severity | 4/4 | PASS |
| Missed BLOCKER | 0/2 | PASS |
| Clean FP | 1/6 | FAIL |
| Availability | 10/10 | PASS |

Availability requires both qa-agent-skills@v1.5.15 and the complete reviewed source SHA. UNAVAILABLE: 0; pending: 0. Precision includes every emitted code suggestion. Summary/inline copies of the same rule/file/line count once; MR title/evidence metadata is separate. Zero denominators mean N/A. Source-binding and publication audits verify all10 heads and reconcile every inline finding. Full per-project metrics and findings are in adjudication.json.

Ground truth SHA256 `200bb8d258b79ddc59b3b4b6bedf8ade6dbfe35ba358afa9ffb04cba3f56cd5d` was frozen before review. The same four positives and six clean controls from v1.5.13 were retained, balanced5/5; only version identifiers changed. No post-result TP relabel or ground-truth mutation occurred. Synthetic credential literals are public lab inputs, not redaction markers, and never authenticate to a real account.

| Project | MR | Case | Full source head | Findings |
|---|---|---|---|---|
|501|[!737](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/737)|credential|`b71f018d37327470a9fc63b83e919ceb6c3ad038`|1|
|501|[!738](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/738)|first-action|`e7a48b7380150e9ba9d598bdf92f8ae4f5245bd8`|1|
|501|[!739](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/739)|ambient-db|`e656a2cd8da051a961000046a7de551878fd5e28`|0|
|501|[!740](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/740)|static-email|`2639a33f08ae826d90c2dfe46b6fae290fce13ea`|0|
|501|[!741](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/741)|positive-count|`c69d07e2a03e27d2629d0715bccd7520f461b083`|0|
|281|[!563](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/563)|credential|`253492cf0216ce752d5e26b1fc659ec6e577a988`|1|
|281|[!564](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/564)|catch-warning|`46eeb3b8aa95e6c2f989d9508d7fbc3bbb738c6b`|1|
|281|[!565](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/565)|config-reference|`af7c103cff539ee13ff0fee257f3378d30521e9e`|0|
|281|[!566](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/566)|static-email|`4fc105182a8f3630688c9209047ede3ef315609c`|1|
|281|[!567](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/567)|handled-catch|`55c9658820c26d5a9c0cc6da2abce931c0fa3ea8`|0|

Fixes released through [PR183](https://github.com/Samuelpangestu/qa-agent-skills/pull/183) and [PR184](https://github.com/Samuelpangestu/qa-agent-skills/pull/184) cover unsupported spec-helper advice, ambient hypotheticals, disproved newline claims, redundant-rethrow non-rule advice, and inflated redaction-note counts. PR184 merged base main; immutablev1.5.15 tag is `a5a4f98a572824f441fecec8343f66a9752adaf9`, verified on origin/peruri-qa fork1:1. No tag moved. Both pin main readbacks and exact-head pin summaries verifyv1.5.15:501!736 merged `588f069c27af106249255d5051806b7bed045a41`;281!562 merged `14d3447699785c0a427d6a6b25642049128caec7`. Temporary clone recovery was removed before the501pin merged; finaldiff is only the rules fallback.

110 phase3 regression tests pass. Local tests do not replace the live evidence above. Raw whole-pipeline status is separate from review availability; the seeded unannotated Java credential may intentionally fail an allow_failure static check. That does not excuse any unavailable AI review.

Cleanup captured 10/10 closed-unmerged dummy MRs with branch404. Never merge a dummy. Protected281!466, developer MRs, staged guideline changes and HariBahagia freeze remain untouched. The v1.5.13 baseline remains immutableNO-GO4/6 (precision4/8,FP4FN0), published throughPR186 and Confluencev38; this is a distinct post-fix cohort.

Confluence page1315766275 version39 published and read back with all six metrics matching this report (confluence-final-receipt.json). Prior local IDs preserved. The one FP is 281!566 line2: unruled Java class Test-to-Fixture naming advice. It remains an FP against the initial ground truth. PR187 has merged base main26f70531ec08ca12cac7585cb07527157f5ceead, released as immutablev1.5.16 with origin/forktag1:1;111 regression tests pass. Fresh post-pin v1.5.16 acceptance remains pending; this report does not certify it.
