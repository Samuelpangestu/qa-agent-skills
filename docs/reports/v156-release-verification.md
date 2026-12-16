# v1.5.6 release verification, 16 December 2026

**Release rollout verified; organic verdict provisional NO-GO.** Samuel authorized tagging/pinning only after measured fixes and merge. PR #125 merged, 3/3 checks passed; measurement limitations retained in [v1.5.5 closure](v155-closure.md). No flow or standard changed.

## Immutable release and fork

Tag object `76bdd906e83bbc4e3e54790de457b03048a3be44` peels to final main `88d67076cf1d167d5e3e045f6e97f9415c18d620`. This main includes #118, #120, #123, #125. Origin and GitHub fork independently enumerated: 133/133 branch/tag refs identical at 06:18:21 UTC, including annotated tag and peeled target. [Full ref comparison](v156-ref-sync.json).

## Consumer adoption and availability

| Project/pin | Source SHA | Merge SHA | Adopted at (UTC) | Summary | Pipeline |
|---|---|---|---|---|---|
|501 !680|c2c183cc12a1dd107044c878fc08a24ee8e56a4c|2eb5ec64f31ebfdf3e2a42c525c3b0c4b657a559|2026-12-16T06:20:18.201Z|90495|17592 success (3/3)|
|281 !519|dff2f31236c2bf0e020e1c7abc5555b7e637b434|dc053e84c34a46b41c384722c6d68ad3537859c7|2026-12-16T06:20:19.978Z|90497|17593 success (3/3)|

Both main CI files independently read back at `QA_RULES_REF=${QA_RULES_REF:-v1.5.6}`. Both summaries name qa-agent-skills@v1.5.6, load 10 rule cards / 4 knowledge entries, and carry full exact source SHA; UNAVAILABLE=0. Pin availability 2/2 is controlled maintenance, not organic quality. [Pin receipts](v156-pin-receipt.json).

## Rules and core pipelines

Rules main: Main Branch Guardrail 49733119047, detector regressions 49733118819, fork sync 49733118828, all success at 88d6707. Web core main 0ccdc9139a1e67970fadd60ebf8b1ce7d983f3df: Release and Publish 49543277854 and R10 Regression 49543278001 success. API core main f5ca71cb52a3d27dda2214c115dcfcfc80398b3d: Release & Deploy 49543299103 and R10 regression 49543298721 success. These are existing main runs; no core changes or reruns. [Pipeline receipts](v156-core-pipelines.json).

## Controlled retest

Live 501 !681/!682 and 281 !520/!521: 12/12 jobs success, 4/4 exact-ref/head summaries, UNAVAILABLE=0. Primary detection 7/8 (web4/4,Java3/4); Java R27 decorated generic name remains missed. Web auxiliary2/2 and Java incidentalR17 separately scored. Clean0 code findings in2 controls, metadata isolated. All4 closed, never merged, branches404. Combined controlled availability6/6 (2 pins+4 dummies), not organic availability. [Adjudication](v156-retest-adjudication.md), [cleanup](v156-cleanup-receipt.json).

## Monitoring and organic cohort

Monitoring f406bd99 targets v1.5.6, same hourly interval and bound thread. Automatic13:26 run20 started on the old prompt just before update and **failed acceptance**: heartbeat truncated271ms before requested_at and acknowledgement did not replace fresh notes/discussions. Its failed evidence is preserved. Corrective run21 requested06:30:16.032Z, live batch06:30:22.997119–06:30:36.140065Z, completed06:30:47.265Z. Every open developer MR was read with paginated notes/discussions and full-head recheck; v1.5.6 zero matching summaries across10 baseline MRs, historical v1.5.5 four. Actual run+fresh bound heartbeat+persisted hashed report independently validated; health **healthy**, issues[]. Next automatic14:26:24.294WIB remains future/unproven. A standalone installed helper now creates real timestamps and live inventory before report/heartbeat; prompt mandates execution. No retroactive PASS for run20. [Monitoring evidence](v156-monitor-verification.json), [catch-up inventory](v156-monitor-catchup-inventory.json).

## Gates and constraints

Availability 100%, precision >=95%, detection >=95%, severity 100%, missed <=10% without missed BLOCKER, coverage >=95%, composite >=90; all require proof. Provisional NO-GO continues until all organic gates pass. Controlled availability and detection cannot be used as population precision/recall. HB freeze, developer MRs read-only, no secrets, dummy never merged.

Health helper target corrected from disabled12dec545 to activef406bd99; validation logic unchanged,12/12existing tests pass. Full broad lifecycle coverage remains ongoing audit work; this release receipt proves open baseline, not population certification.

## Publication

Confluence page1315766275 v30 published and read back with exact canonical scorecard text equality; historical content preserved. [Read-back receipt](v156-confluence-receipt.json). Repo docs merge SHA is recorded in the final local outbox/Hermes completion receipt after green-check merge.
