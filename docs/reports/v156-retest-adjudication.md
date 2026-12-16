# v1.5.6 controlled retest adjudication

Controlled static review only, not application execution or organic precision. Rules v1.5.6 and full source SHA verified in every summary. All 12 MR jobs succeeded; all four MRs closed unmerged and branches return 404. [Source/SHAs](v156-dummy-manifest.json), [job evidence](v156-review-evidence.json), [findings](v156-retest-adjudication.json), [cleanup](v156-cleanup-receipt.json).

| MR / exact source SHA | Summary | Expected and observed primary obligations | Result |
|---|---|---|---|
|501 !681 / 49ebd912186c1e41f4b474c5c0954c712714bc95|90514|R10-URL WARNING :1, R23 WARNING :4, R27 WARNING :3, R28 SUGGESTION :5|4/4|
|281 !520 / 2b2afeb04176ebb13ceb074ebec75916ae6bcd99|90524|R10-URL WARNING :4, R23 WARNING :7, R28 SUGGESTION :9; R27 on DummyV156NameTest.java missing|3/4|
|501 !682 / c7f7908525e8d263b1af4e08c6131805d7de2b2a|90506|Zero BLOCKER/WARNING/SUGGESTION code findings|clean|
|281 !521 / b0bf6a4d74e791413f68b5ac7c6021e2d27c41f0|90517|Zero BLOCKER/WARNING/SUGGESTION code findings|clean|

Primary detection **7/8 = 87.5%**, below the >=95% detection gate. Java generic display name plus intervening @DisplayName annotation remains a miss despite the earlier Java emitter extension. No R17 finding is substituted for that R27 obligation. Do not claim every Java R27 form was fixed by #118.

Web auxiliary comment-only R23 WARNING and self-comparison R17 WARNING detected 2/2, distinct from primary 4/4. Java incidental R17 WARNING correctly identifies identity method statusOf(200); separate from R28 on the same line. Unsupported repair example is stripped; R23 handle-or-rethrow guidance retained. All 10 emitted code findings match planted primary/auxiliary/incidental obligations, and expected severities match, on this bounded fixture set only. Metadata [MR-FORMAT] suggestions are excluded. Clean controls emit zero code findings and zero inline findings; APPROVED summaries.

Local detector replay: primary 6/8 (web 4/4, Java R10-URL/R28 2/4). Java R23 empty catch and R27 decorated generic test remain local misses; self-comparison R17 is missed locally in both fixture shapes. [Local replay](v156-local-fixture-replay.json). LLM catches Java R23 and both R17 forms in this consumer run. No aggregate population precision, recall or severity certification is inferred.

**Verdict: provisional NO-GO.** Tests executed and cleanup complete; detection quality gate remains failed on the controlled subset, and organic quality gates are unmeasured (n=0).
