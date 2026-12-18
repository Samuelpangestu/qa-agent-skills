# v1.5.18 controlled retest: NO-GO

**NO-GO; 4/6 gates. Publication count audit: PASS.** This lab/controlled cohort does not establish organic production acceptance.

|Gate|Numerator/denominator|Result|
|---|---|---|
|precision|4/5|FAIL|
|detection|4/4|PASS|
|severity|4/4|PASS|
|missed_blocker|0/2|PASS|
|clean_fp|1/6|FAIL|
|availability|10/10|PASS|

UNAVAILABLE 0; pending 0. All ten summaries bind the exact rules version and full source SHA; source bytes match the frozen fixtures. Every code suggestion counts toward precision, including non-rule advice. MR metadata is separate. Inline copies are reconciled to summary findings; catch opening/closing braces for the same empty catch are one semantic finding. Zero denominators mean N/A.

Ground truth SHA256 `8587340e31007a7ec4bb927a3ce547157d2d0ad1dc81f7d967aba6ea11af8bf5` was frozen before MR creation: four positive cases and six controls, five cases per project. No post-result expected-outcome changes or TP relabel occurred. Synthetic credential literals are public lab inputs, never real account credentials. Release SHA `46a96fc42b9b027922b274bcdd4a9237b05b2750`; release PR https://github.com/Samuelpangestu/qa-agent-skills/pull/191; consumer pin receipts, source binding, all 30 severity counts and inline reconciliation are included as JSON.

|Project|MR|Case|Reviewed source SHA|Findings|
|---|---|---|---|---|
|501|[!755](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/755)|credential|`3ba19bda1c98bde933ec8848910067c130dd14f7`|1|
|501|[!756](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/756)|first-action|`1d916fb05a82e1e2c3ff9c3a4a9e7ae495704098`|1|
|501|[!757](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/757)|ambient-db|`6f606dd24a994d6b510e72cafc909952756bdc70`|0|
|501|[!758](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/758)|static-email|`fd622624f12aff280d7dd2781e4ba125c0cf08f8`|0|
|501|[!759](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/759)|positive-count|`05c88b25c76edc1d262967d529ce51295ce39eb7`|0|
|281|[!581](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/581)|credential|`df49979ac0e32271ec0dfdbe123b93ca19b122ab`|1|
|281|[!582](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/582)|catch-warning|`d723926a19d17d3de3e1b46bf16f10f5553dc3f3`|1|
|281|[!583](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/583)|config-reference|`bbc43c6c8316d1292957c324d750a515058c4545`|0|
|281|[!584](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/584)|static-email|`6fa82ab3553f5c13c657726b4a84385888faecaf`|0|
|281|[!585](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/585)|handled-catch|`801fab8d406aeb9bd03426b1106c9b1949f92ebf`|1|

- 281!585: [R23] [CODE-QUALITY] Redundant Try-Catch Block - `src/test/java/inadigital/dummy/DummyV1518RecoveryTest.java:4-8` (FP)

Raw CI audit:10/10 pipelines successful.29/30 jobs successful; the seeded Java credential281!581 fails static_checks with allow_failure=true, as expected for this positive input. All10 AI review jobs succeed. Review availability is measured separately.

Cleanup:10/10 recorded dummy MRs closed unmerged, branches verified404. Protected281!466, developer MRs, staged guideline files and HariBahagia remain untouched. Prior cohorts retain their historical outcomes; denominators are never pooled. Local regression results support implementation checks; live review evidence above determines this bounded verdict. Confluence read-back and repository merge receipts are recorded separately.
