# v1.5.3 release verification — 15 December 2026

Overall verdict **NO-GO**. Release/pin availability and controlled fixtures do not establish organic precision or semantic recall. HB remains frozen; developer MRs and core are read-only.

## Immutable release

Origin main at release: `1b424d0a5d5ca496171fd6b26f8c632b3498d01e` (PR108 merged). Open PR list was empty before tagging. Detector CI49535104043, guardrail49535103766 and sync49535103819 succeeded at that exact SHA. Annotated v1.5.3 object `8f15639c6d2f5f70808a84b53eb7f29d1f5ea09b` peels to that commit on origin and GitHub peruri-qa fork. Full branch/tag read-back:112 refs each, identical1:1. No immutable tag was moved. The local Git remote named peruri-qa points to GitLab; this fork verification concerns the GitHub fork used by consumers and the sync workflow.

Local verification on the release commit:30 Python regression methods passed; bounded lab31/31, supplied-message negative control0; R10 regression exit0. Legacy scan26 alerts:24 R28 valid suggestions,2 R4 unresolved context/severity defects; all11 previous detector FPs removed. The 16 legacy negative files are rule-specific fixtures, not global clean controls; existing R28 suggestions and R4 context/severity issues remain separately adjudicated. The detector correction changes R29 per-test history and removes unsupported scope-distance advice; it does not repair consumer LLM behavior.

## Consumer pins

| Project | Pin MR | Reviewed source SHA | Merge SHA | Pipeline | Summary |
|---|---|---|---|---|---|
|501|!667|c1ec0306865778e6bde9924523b90282497f5a5a|5e948d77b1a9f92d863ec2e50045b29b5dff17af|17530|90157|
|281|!510|f5aa90bd7bf08739ba3edff04569b652ae637f1a|bfd27281d66b65928b803178945d16fca5dc6f83|17531|90159|

Both one-line pin changes merged only after all reviewer/static/approval jobs succeeded and exact source-SHA summaries loaded v1.5.3,10 rule cards/4 knowledge entries. Main SHA read-back matched each merge. Pin attempt availability2/2; UNAVAILABLE0. Machine-readable merged_at/jobs: [pin receipt](v153-pin-receipt.json). CI success is not test execution or organic precision evidence.

## Retest and monitoring

Authorized dummy allowlist:501!668 positive/!669 clean;281!511 positive/!512 clean. Author samuel.gonggom, TEST/DO NOT MERGE, dummy/*, never merge. Exact source SHAs and synthetic fixtures: [manifest](v153-dummy-manifest.json). Local detection4/4 web and1/4 Java; both local clean controls0. Consumer strict primary detection4/8 (web2/4,Java2/4); both clean controls0 code+1title each. All four dummy MRs closed, never merged; each branch GET404. All12 dummy jobs passed. Observed pin/dummy availability6/6, UNAVAILABLE0. See [per-finding adjudication](v153-retest-adjudication.md) and [cleanup receipt](v153-cleanup-receipt.json).

Fresh post-pin organic audit:5010/2 (!647,!663),2810/4 (!452,!453,!458,!506),combined0/6. No target-ref/current-headSHA summary. Organic precision/severity/recall unmeasured; no organic availability-attempt denominator. Discovery paginated updated-after plus open-at-pin lifecycle checks, excluding dummy/pin. See [inventory](v153-organic-inventory.json).

Scheduled-task12dec545 title/prompt now target v1.5.3 with strict rules_ref/current-headSHA matching, dummy/pin exclusion and per-comment TP/FP/hallucination/severity/rule adjudication. Binding remains mcp:d829a7a3-1bce-408c-9555-aefac184bf7f, enabled, freshSessionfalse, interval3600000ms. Update response showed lastRunStatusfailed; next2026-12-15T13:14:23.695Z (20:14:23 WIB). Scheduler state is not successful audit evidence; no schedule/binding change was requested or made.

GO requires availability100%,precision>=95%,detection>=95%,severity100%,missed<=10% without missed BLOCKER,coverage>=95%,composite>=90 AND every gate. v1.5.1,v1.5.2,v1.5.3 denominators must remain separate. Existing core/prompt,R4 context-severity and R10coreCI issues remain OPEN; no core mutation. Developer MRs501!663/!647 and281!506/!458/!453/!452 were not triggered, commented, updated or closed.

## Publication read-back

Confluence1315766275 published version24 at2026-12-15T12:22:42.247Z. Independent full published HTML read-back verified canonical scorecard text equals repository scorecard after whitespace normalization; previous history retained. This is evaluator Codex/T3 work, not personal Samuel validation. Tag sync49537233100 also succeeded.

Monitoring binding recovered to `mcp:launch:4d73b50c85ed33fb77374df4e297319ad5491b17cde754acf39426de824eb3bb`,Samuelcodex_60a73c5f/gpt-6.1-sol/medium;server API read-back confirms binding and unchanged next13:14:23.695Z/3600000ms. New thread idle with0items/0runs;future execution not yet proven. See [rebind receipt](../outbox/V153-MONITOR-REBIND-15DEC2026.md). PR109 mergedaf6a206a81c13015095e0cd4b3c2f65251dd19ef after3/3checks.

Confluence1315766275 version25 published2026-12-15T12:26:16.620Z;independent published read-back canonical scorecard text matches repository,including recovered monitor binding status.
