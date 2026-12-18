# v1.5.16 controlled retest: NO-GO

**NO-GO, 4/6 gates passed for this lab/controlled cohort.** This does not establish organic production acceptance or review coverage on developer MRs.

| Gate | Numerator / denominator | Status |
|---|---|---|
| Precision | 4/5 | FAIL |
| Detection | 4/4 | PASS |
| Severity | 4/4 | PASS |
| Missed BLOCKER | 0/2 | PASS |
| Clean FP | 1/6 | FAIL |
| Availability | 10/10 | PASS |

Availability requires both qa-agent-skills@v1.5.16 and the complete reviewed source SHA. UNAVAILABLE: 0; pending: 0. Precision includes every emitted code suggestion. Summary/inline copies of the same rule/file/line count once; MR title/evidence metadata is separate. Zero denominators mean N/A. Source-binding and publication audits verify all10 heads and reconcile every inline finding. Full per-project metrics and findings are in adjudication.json.

Ground truth SHA256 `61c668c5cd4530530a2d5d97572790b1b92afc533efac3badab0b964f0659399` was frozen before review. The same four positives and six clean controls from v1.5.13 were retained, balanced5/5; only version identifiers changed. No post-result TP relabel or ground-truth mutation occurred. Synthetic credential literals are public lab inputs, not redaction markers, and never authenticate to a real account.

| Project | MR | Case | Full source head | Findings |
|---|---|---|---|---|
|501|[!743](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/743)|credential|`01b76040f54061b2d42bb37937f94e4076c1624c`|1|
|501|[!744](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/744)|first-action|`abd43e2fd003197c92fd4766907b3a3d6afdbb07`|1|
|501|[!745](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/745)|ambient-db|`7c0a23972adb54fd3d926b727d332f8e04153f2e`|0|
|501|[!746](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/746)|static-email|`054e64daec1c64d8c2a85a7db4c9445ae51db134`|1|
|501|[!747](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/747)|positive-count|`2a4ac2d593f3716cce5325f7b7f23834891600d9`|0|
|281|[!569](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/569)|credential|`5f3ef19b63b18df35372121f7235648dfecfc02f`|1|
|281|[!570](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/570)|catch-warning|`961d7f397acbe70a113e31d55f75783d745381de`|1|
|281|[!571](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/571)|config-reference|`f8faa9f3280ca88afeecdc762c59f12d86460d5f`|0|
|281|[!572](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/572)|static-email|`a5018d4d706d9d3c35941923fab3445d790126ff`|0|
|281|[!573](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/573)|handled-catch|`e453338320b0562d2890ca4153befd69dea0d8b3`|0|

Fixes released through [PR183](https://github.com/Samuelpangestu/qa-agent-skills/pull/183) and [PR184](https://github.com/Samuelpangestu/qa-agent-skills/pull/184) cover unsupported spec-helper advice, ambient hypotheticals, disproved newline claims, redundant-rethrow non-rule advice, and inflated redaction-note counts. PR187 merged base main; immutablev1.5.16 tag is `26f70531ec08ca12cac7585cb07527157f5ceead`, verified on origin/peruri-qa fork1:1. No tag moved. Both pin main readbacks and exact-head pin summaries verifyv1.5.16:501!742 merged `6c0b3a9db7ca779b6bc01e72bd483179451707b0`;281!568 merged `0b80cae751ebcfff3a2e0afdd78ed3d814dca5f9`. Temporary clone recovery was removed before the501pin merged; finaldiff is only the rules fallback.

111 phase3 regression tests pass. Local tests do not replace the live evidence above. Raw whole-pipeline status is separate from review availability; the seeded unannotated Java credential may intentionally fail an allow_failure static check. That does not excuse any unavailable AI review.

Cleanup captured 10/10 closed-unmerged dummy MRs with branch404. Never merge a dummy. Protected281!466, developer MRs, staged guideline changes and HariBahagia freeze remain untouched. The v1.5.13 baseline remains immutableNO-GO4/6 (precision4/8,FP4FN0), published throughPR186 and Confluencev38; this is a distinct post-fix cohort.

Confluence page1315766275 version40 published/read back with exactly these six metrics and prior local IDs preserved. The original code FP is501!746line2: R5 unavailable-registry verification advice emitted as a code finding. The advice itself is legitimate policy context and must remain visible; it stays FP against this cohort's initial code-finding ground truth, without relabel. Separate count defects:501!743 displays2 BLOCKERs versus1 semantic finding;501!745 displays1 versus0 because explanatory notes were counted. These defects are preserved in raw evidence, not hidden by semantic deduplication. PR189/v1.5.17 (merge/tag9d1929b5cb074532c5b5475321693b4f58603094) preserves notes as context and R5 SUGGESTION advice in MR metadata; proven tag defects remain code findings.113regressions pass; fresh post-pin verification pending. GitHub peruri-qa fork main/tag parity verified; separately configured GitLab mirror peruri-qa/qa-agent-skills returns404 and is not claimed synchronized.
