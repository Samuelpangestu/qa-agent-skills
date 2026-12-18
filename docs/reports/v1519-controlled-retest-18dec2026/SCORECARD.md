# v1.5.19 controlled retest: GO

**GO; 6/6 gates. Publication count audit: PASS.** This lab/controlled cohort does not establish organic production acceptance.

|Gate|Numerator/denominator|Result|
|---|---|---|
|precision|4/4|PASS|
|detection|4/4|PASS|
|severity|4/4|PASS|
|missed_blocker|0/2|PASS|
|clean_fp|0/6|PASS|
|availability|10/10|PASS|

UNAVAILABLE 0; pending 0. All ten summaries bind the exact rules version and full source SHA; source bytes match the frozen fixtures. Every code suggestion counts toward precision, including non-rule advice. MR metadata is separate. Inline copies are reconciled to summary findings; catch opening/closing braces for the same empty catch are one semantic finding. Zero denominators mean N/A.

Ground truth SHA256 `03a2754760460eaffd69762cf56d5294a47744819e497a8a6b9c1fe7cbd161ae` was frozen before MR creation: four positive cases and six controls, five cases per project. No post-result expected-outcome changes or TP relabel occurred. Synthetic credential literals are public lab inputs, never real account credentials. Release SHA `6b78f2d4fdfb09fbf21e26e592d5d56839dcc819`; release PR https://github.com/Samuelpangestu/qa-agent-skills/pull/194; consumer pin receipts, source binding, all 30 severity counts and inline reconciliation are included as JSON.

|Project|MR|Case|Reviewed source SHA|Findings|
|---|---|---|---|---|
|501|[!761](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/761)|credential|`20426bf66ef89b81e4af0c26321c44bd23c525c3`|1|
|501|[!762](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/762)|first-action|`1f220b51c4c4d83619b26793a1ef637dc96824e9`|1|
|501|[!763](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/763)|ambient-db|`8bcb543140b5a663986b35786b7d74b76aa5c83b`|0|
|501|[!764](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/764)|static-email|`4b4a61f70822c9b5ce505a94bbabf17cd8ed7890`|0|
|501|[!765](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/765)|positive-count|`c4e72a704d88e6f96399a3d43aaac41c3378c46b`|0|
|281|[!587](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/587)|credential|`40563d0acc25144a9b622dc941716679d0998d4a`|1|
|281|[!588](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/588)|catch-warning|`d9f35ec9a95d76a3aa2fa9cbc98be6f923323a88`|1|
|281|[!589](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/589)|config-reference|`e0310028d445bc230c8bcfb1cdddb43e323603ec`|0|
|281|[!590](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/590)|static-email|`cfb835e543e71b866f38cbe137b83ae8d7878e7f`|0|
|281|[!591](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/591)|handled-catch|`3dd30827f67b22ef4aa35c34de0de325a6bc4ea5`|0|

No unexpected code findings.

Raw CI job outcomes and any allow_failure static check on a seeded positive are recorded in checks-audit.json. Pipeline success, individual job status and review availability are measured separately; a seed-related static failure never excuses an unavailable AI review.

Cleanup:10/10 recorded dummy MRs closed unmerged, branches verified404. Protected281!466, developer MRs, staged guideline files and HariBahagia remain untouched. Prior cohorts retain their historical outcomes; denominators are never pooled. Local regression results support implementation checks; live review evidence above determines this bounded verdict. Confluence read-back and repository merge receipts are recorded separately.
