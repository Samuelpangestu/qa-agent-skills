# v1.5.11 implementation handoff — pending controlled reviews

To: Pingu / parent agent

Completed: release PR174 all3 checks green and merged; tag `v1.5.11` verified on GitHub origin+peruri-qa fork at `8214febc337098a561cb5191c54ddb8babbcb932`. New pin MRs 501!719 and281!545 merged only after all3 jobs succeeded, main YAML readbacks match v1.5.11. No existing developer/core/pin MR was edited, 281!466 not individually queried, HB freeze preserved.

Implementation: R15 title/string/comment false positives fixed; R25 reserved-domain static input excluded; unruled SUGGEST-001 step advice removed from detector+consumer output. Recall:100 phase3 tests green,lab31/31 positives, credential assignment/JSON/UI-fill retained; dedicated new negative fixture zero findings. The old handoff confused pipeline success with AI availability and mislabelled the R15 title-text FP as Radix.

Ten dummy MRs created, author samuel.gonggom, [TEST][DO NOT MERGE], dummy/v1511-* branches; exact source, seeded expectations and head SHA recorded in cohort.json. They must not be merged. Live controlled outcome pending: NO-GO, six gates unproven, composite unmeasured. After CI completion collect exact v1.5.11/full-head summary and discussions; adjudicate every semantic finding (dedup summary/inline by rule+file+line), TP/FP/hallucination/severity/rule. Expected positives:2 R10-CRED BLOCKER,1 R15 WARNING,1 R23 WARNING; six clean controls. Availability10/10,precision>=95,detection>=95,severity100,missedBLOCKER0,cleanFP0 and composite>=90 required. If fail, new patch release/pin/retest, never retag.

Public synthetic web credential fixture uses existing static-check-allow-credential annotation, no gate weakening. Initial 501!720 static job already succeeded. AI detector expected R10 BLOCKER remains; live result must prove it.

Confluence1315766275 updated/read back publishedv35 using existing helper. Body grew98990->100546 chars; old local IDs all preserved, h2 count25->26. New section explicitly pending/NO-GO. Previous page-ID-format blocker disproven.

Genuine mirror blocker: configured GitLab peruri-qa/qa-agent-skills SSH remote returns project-not-found/access-denied; authenticated GitLab project search returns no visible qa-agent-skills project, tag lookup unavailable. No credential requested. Consumers use verified GitHub fork tag, so this does not stop their reviews.

Docs-only PR175 records pending evidence, not final success. Parent must watch pending reviews and docsCI; child never watches. Finish all ten review adjudications, close all dummies and delete branches after evidence capture, verify closed+branch404, then final scorecard docsPR and Confluence sync/readback. Cleanup is intentionally pending so reviews can complete. Do not close before collecting.

Evidence directory: docs/reports/v1511-controlled-retest-17dec2026. Working staging: /tmp/v1511. Current docs branch docs/v1511-controlled-retest-17dec2026. User untracked material preserved.

|Project|MR|Head|Pipeline|Last observed state|
|---|---|---|---|---|
|501|https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/720|8ace24f6915d128e0cb39cb5eefe814ea5526f02|17766|running|
|501|https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/721|d4d28ab871b651ba8b914f5cc05d3b76f8e90f2e|17767|running|
|501|https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/722|0c40a8e9c5d05fec29fedcee991ad111e2bc9ff1|17768|running|
|501|https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/723|3a28b9b89b28124b069527ae094ddb8db5d110a8|17769|running|
|501|https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/724|260289dcc015d304a79332706b18670b6d058d84|17770|running|
|281|https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/546|d7a4efdf746e53d4d501352657fac9892d1435e2|17771|running|
|281|https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/547|9f7fbe4847936d8d80d454d5c6f631c4d811bae7|17772|running|
|281|https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/548|27428784d60873a9e119e2e997f21591481a2b8e|17773|running|
|281|https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/549|ba2e80c821cf133b38f7f0d653ea35c4ec6c7430|17775|running|
|281|https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/550|7da9e716d5ccdfc00b8d0d1d92a3b99ae596cd30|17774|running|

Docs PR: https://github.com/Samuelpangestu/qa-agent-skills/pull/175, head2ecdf0d (resolve full from git), checks pending at creation.
