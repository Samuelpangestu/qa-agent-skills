# Monitoring recovery and v1.5.6 organic adjudication, 16 December 2026

Evaluator: Codex/T3. Final release verdict remains **NO-GO; 0/7 final gates proven (0%)**. Recovery restores execution and supplies fresh evidence; it does not certify review quality.

## Recovery evidence

Original bound provider was OpenCode `inadigital/inadigital-pro`. Actual database runs28–30 failed; stored scheduler error is `getaddrinfo ENOTFOUND apig-ai.inadigital.co.id`. DNS resolved at recovery. No claim that the original provider itself has recovered.

The existing task was rebound through `schedule_task(bindToCurrentThread=true)` to `mcp:f6e5f97e-1e11-434e-9c62-421e31a2a05f`, running Codex `gpt-6.1-sol`. Prompt and hourly cadence were preserved; next due22:26:39.088WIB. No database writes. Installed T3 scheduler code establishes that bound `sendBound` queues to the existing thread without model overrides; stored task model is used only for an unbound thread launch. The earlier suspicion that the stored old model blocked recovery is withdrawn; no manual model edit is needed. See scheduler-binding.json.

PR133 merged with3/3checks at `2620674f0414a307348173530baa5a1a4631820e`; installed helper SHA256 `5faca38d46b93e224261d20eb14426552f0ea47bd0002168d755a648529b77e9` matched merged source. Fork-sync Actions49825037496 succeeded for that merge. Mandatory exact-path command ran21:52:24.130765–21:53:04.234612WIB, actual bound running ordinal2. Its persisted report/inventory are linked below. Terminal status was blocked for pending adjudication, batch_complete=true, audit_complete=false.

A21:58 retry exposed another identity bug: queued ordinal3 was newer than the currently running ordinal2. The helper selected the newest run and rejected the valid active run. The failure report is retained; the follow-up selects status=running and includes a queued-successor regression test. No failure is rewritten as success.

## Live discovery and provenance

Paginated open plus updated-after-adoption all-state discovery, notes, discussions and resource_state_events covered501/281; recovery window starts18:27WIB. At21:52 batch there were12open developer MRs and four exact-ref/full40/current-head v1.5.6 summaries. Earlier21:48batch had three:281!458summary91161 arrived21:50:29WIB. Do not reuse the earlier count as current. Re-fetch after notes/discussions and final head rechecks are recorded separately.

|MR|Full reviewed/current head|Summary|Eligibility|
|---|---|---|---|
|501!678|722ac2a32b01e768ea2da81d04684b11694e3067|90894|v1.5.6|
|501!679|7bf3951e1e1f9fd75d505c60f8f1e20c5ed481e7|90798|v1.5.6|
|501!685|93261146588b5503c92e5d3e43e9c5fc63f03cf2|91038|v1.5.6|
|281!458|d0fefb9315ccad3098897fa32cb1f218e3d792f6|91161|v1.5.6; supersedes old stale87967|
|501!684|a7fb189126022d6d2af8d0e37d527daf483473f2|90898|legacyv1.5.5; excluded v1.5.6|

Current-version delivery among open inventory is4/12; this availability observation is not a quality pass. !683,!677 also retain v1.5.5. !670 is merged and excluded from current-open inventory; merged state event19160 is retained. Protected281!466 receives no individual request. Controlled/pin branches are excluded; developer operations were GET-only. HB remains frozen.

## Bounded adjudication

The191-row ledger records noteID, full reviewedSHA, exactref, file/line/source hash and excerpt, rule, expected/actual severity, classification and reason. Summary/inline/history duplicates are not separate unique findings. All26web changed files were fetched at immutable heads, including collapsed!678source;36text files for!458include three collapsed Java files and six low-signal schemas omitted from the model's context. The binary PPTX was not executed or rendered. Fifteen schemas parsed,17feature files contain102distinct TC IDs.

- !678:44emitted rows. Forty supported R28 suggestions; first() at207is an assertion, not an action (FP); two null-config warnings lack reachable-failure proof underR13; R24WARNING lacks a demonstrated schema contract. Its named validator performs only manual shape guards, not a full schema check. Missing evidence matrixR3/R14BLOCKER and nullable-date filteringR17WARNING persist. The positional day-cell action requires uniqueness proofR15WARNING. No live product failure is asserted.
- !679:16rows. Twelve supported/advisory items; namingWARNING is overstated; two blanketR17no-assertion claims ignore helper assertions/email failure checks; alias Citizenship is used, so unused-import claim isFP. R18default timeoutWARNING is supported. Current-SHA/shared-branch execution evidence remains incomplete; December15passes are credited, never relabeled as failed.
- !685:two current suggestions supported with limits: host meeting cleanupR1 and parent-locator maintainability. All12oldR28anchors are historical and excluded after custom messages were added. No DOM/runtime uniqueness failure or exact-current-SHA execution success is fabricated.
- !458:129rows. Twelve unique dynamic SQL sinks violate explicitR26parameterization policy even with UUID guards; umbrella security row duplicates those anchors. No exploitability under the strict UUID guard is claimed. All110R9missing-@Step rows have Cucumber annotations and lack a policy requiring Serenity@Step, so are unsupported framework requirements. Two third-party fixture URLs are not environment service URLs (FP). Parser diagnosticWARNING is overstated. No-op wrapper/BDD abstraction are suggestions; upload advice is partly supported, but PPTX helper already verifies file_type and conversion_status. Current-head102scenario execution matrix is unbound; prior stated102passes are credited.

No pooled precision/recall/composite is manufactured from these bounded findings, optional advice or incomplete runtime contracts. Per-finding and missed-obligation ledgers carry the limits. Legacy!684audit remains separate historicalv1.5.5 and is not newv1.5.6sample credit.

## Gate scorecard and remaining work

Availability100% FAIL (4/12 current eligible). Precision>=95% unproven and unsupported findings observed. Detection>=95% unmeasured; missed obligations remain. Severity100% FAIL on specific overstatements. Missed<=10% with no missedBLOCKER FAIL due evidence obligations. Coverage>=95% unproven. Composite>=90 unmeasured. Thus0/7proven; audit_complete=false. No release/tag/pin/Confluence mutation or developer rerun is authorized by this result.

Artifacts: [21:52batch](SCORECARD-V156-MONITOR-16DEC2026-215224.md), [live inventory](../reports/v156-monitor-215224.json), [finding ledger](../reports/v156-recovery-16dec2026/finding-ledger.json), [missed obligations](../reports/v156-recovery-16dec2026/missed-obligations.json), [final head rechecks](../reports/v156-recovery-16dec2026/final-head-rechecks.json), [scheduler binding](../reports/v156-recovery-16dec2026/scheduler-binding.json). Publication/merge/deployment verification follows actual completion and is not preclaimed here.
