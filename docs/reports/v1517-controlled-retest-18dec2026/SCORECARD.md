# v1.5.17 controlled retest: NO-GO

**NO-GO, 4/6 gates passed for this lab/controlled cohort.** This does not establish organic production acceptance or review coverage on developer MRs.

| Gate | Numerator / denominator | Status |
|---|---|---|
| Precision | 4/5 | FAIL |
| Detection | 4/4 | PASS |
| Severity | 4/4 | PASS |
| Missed BLOCKER | 0/2 | PASS |
| Clean FP | 1/6 | FAIL |
| Availability | 10/10 | PASS |

Availability requires both qa-agent-skills@v1.5.17 and the complete reviewed source SHA. UNAVAILABLE: 0; pending: 0. Precision includes every emitted code suggestion. Summary/inline copies of the same rule/file/line count once; MR title/evidence metadata is separate. Zero denominators mean N/A. R23 inline anchors the catch closing brace at7 while summary anchors opening catch at6; same rule/file/catch body is counted once. Source-binding and inline audits verify all10 heads and reconcile every inline finding. Publication count audit FAILS on501!749: displayed BLOCKER2 versus1 semantic finding. API281!577 emits one unexpected environment naming suggestion (FP); immutable ground truth is unchanged. Full per-project metrics and findings are in adjudication.json.

Ground truth SHA256 `01345452dba3c69b134a9c90fd7af3c68ce5939e1d9a275e62768f9753b8c781` was frozen before review. The same four positives and six clean controls from v1.5.13 were retained, balanced5/5; only version identifiers changed. No post-result TP relabel or ground-truth mutation occurred. Synthetic credential literals are public lab inputs, not redaction markers, and never authenticate to a real account.

| Project | MR | Case | Full source head | Findings |
|---|---|---|---|---|
|501|[!749](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/749)|credential|`b45be7af99a7253c27e53a7a729b91fe44075403`|1|
|501|[!750](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/750)|first-action|`db88b151292882896e22635f2774e99e6e110ffa`|1|
|501|[!751](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/751)|ambient-db|`67de729f9bb5fa9304d2eb0906aa368141c8767b`|0|
|501|[!752](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/752)|static-email|`8d4622045122a68b27c9ef6a54a5a1000357cab4`|0|
|501|[!753](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/753)|positive-count|`05f25a49a7ee34b93c7e32a3b19a7353e54af78c`|0|
|281|[!575](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/575)|credential|`924142d4cdd4004107e1256a411bfafa6ef48264`|1|
|281|[!576](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/576)|catch-warning|`6b5d5b208171ceb4ae0dd4cd7098f6beadc0b39c`|1|
|281|[!577](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/577)|config-reference|`510124a66cc287a0cfdfba08f07043d7416d921c`|1|
|281|[!578](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/578)|static-email|`03a2fe073409c03fd836918afbd23965eab21556`|0|
|281|[!579](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/579)|handled-catch|`eff1331a308fc35f6df97fd6926c9bce02641fe8`|0|

Fixes released through [PR183](https://github.com/Samuelpangestu/qa-agent-skills/pull/183) and [PR184](https://github.com/Samuelpangestu/qa-agent-skills/pull/184) cover unsupported spec-helper advice, ambient hypotheticals, disproved newline claims, redundant-rethrow non-rule advice, and inflated redaction-note counts. PR189 merged base main; immutablev1.5.17 tag is `9d1929b5cb074532c5b5475321693b4f58603094`, verified on origin/peruri-qa fork1:1. No tag moved. Both pin main readbacks and exact-head pin summaries verifyv1.5.17:501!748 merged `fc48718454b6d0a6d1341b654a3c880b657759cb`;281!574 merged `8acfdcb96ef51aba6d29a8b041ae3da3cda3e2a3`. Temporary clone recovery was removed before the501pin merged; finaldiff is only the rules fallback.

113 phase3 regression tests pass. Local tests do not replace the live evidence above. Raw whole-pipeline status is separate from review availability; the seeded unannotated Java credential may intentionally fail an allow_failure static check. That does not excuse any unavailable AI review.

Cleanup captured 10/10 closed-unmerged dummy MRs with branch404. Never merge a dummy. Protected281!466, developer MRs, staged guideline changes and HariBahagia freeze remain untouched. The v1.5.13 baseline remains immutableNO-GO4/6 (precision4/8,FP4FN0), published throughPR186 and Confluencev38; this is a distinct post-fix cohort.

Confluence final synchronization and repository merge receipts are supplied with this report after publication; no publication claim is inferred from local files.
