# Pingu reportback: pending-evidence audit, 15 Dec 2026

Evaluator Codex/T3 agent, not Samuel. Actual batch executed (heartbeat separately under ~/.hermes/watchdog); scheduler lastRunStatus is not audit evidence. Fixed cohort still n10; live all-state query finds no additional developer MR. Reviewed heads unchanged:501!655–663,281!506. Availability/coverage remain prior verified snapshot10/10; no new review evidence asserted.

## Pending-group progress and decisions

- 501!659 note89971 config import group: **FP unsupported relocation/alias concern**. Exact4401f03d has tsconfig baseUrl dot and config/index.ts exporting ./timeouts. config/timeouts.ts exists. Config is a root module, not an absent tsconfig alias. Original claim proposes relocating TIMEOUTS without demonstrated break. Existing centralized module is positive evidence; differing peer imports do not establish defect. No changes made to developer code.
- 501!657 note89951 description: raw current description indeed contains _TIMEOUTS_.workflowTimeout outside code fences; underscores render as Markdown emphasis. Original-description snapshot at note time unavailable; keep **PENDING**, do not label actual identifier typo solely from Markdown source.
- 501!659 note89971 click-timeout group: conditionally accurate distinction between actionability timeout and subsequent assertion/network wait. Still **PENDING** for finding precision because observed failing step at original review time is not established. Do not relabel a hypothetical bug as proven.
- 281!506 note90071 catch group: source uses error(message,Throwable) and explicit false/re-login recovery. Logger is from api-test-core2.28.0 (pom), not consumer helper/logging source. Consumer path404 and GitHub source refs v2.28.0/2.28.0 unavailable. Still **PENDING** until exact dependency logger is inspected; no credentials requested or recorded.
- 281!506 assertion group: raw reviewedSHA2474f934 confirms status-only at decode214 (200),qr810(400),qr906(ExpectedStatus),seal1002(400),seal1108(ExpectedStatus). Suggested generic BAD_REQUEST/400 cannot be applied to positive200 case without contract. Keep **PENDING** for group-level correctness/severity until helper/contract review; do not invent required error fields.

Updated fixed-cohort latest-summary groups16: **TP9 + FP3 + PENDING4**. Precision upper bound13/16=81.25% (not final measured precision). Prior14/16 bound was valid earlier, now tightened by additional confirmedFP. Partial TP severity still8/9; full severity unmeasured. NO-GO remains. No final composite or zero-FN claim.

## API completeness finding affecting FN audit

GitLab changes endpoint reports overflow=false but new_file=true with empty diff for three large new feature files: decode/decode.feature, generate/qr.feature, generate/seal.feature. They are NOT pre-existing merely because parsed additions/scenario_count=0. Five binary assets likewise have empty textual diff. Three Java changes, four JSON schemas, three smaller auth feature files and pom have nonempty textual diffs. All three large features require raw reviewed-SHA reads for complete audit. Earlier finding-audit report did NOT label281 assertion group FP; it correctly remained pending. This receipt prevents future inference from missing API diff.

Historical90021 lifecycle remains: originaldcfd2796 seal scenario lacked combined tag, current2474f934 has tag, unresolved=false is NOT claimed (API showed resolved=false). Developer MR untouched. Remaining work: exact logger2.28.0 implementation, original description/timeout failure evidence, complete raw feature/schema/security audit and historical inline lifecycle; full lab still unverified. Existing FP suffices NO-GO but does not complete remaining audit.

HB frozen,281!466 untouched, no developer writes, no skill/code changes. No credentials/OTP/token values stored. Local heartbeat must not be committed. Docs receipt goes through branch/PR; Hermes mailbox gets actual result/blocker and final SHA after checks/merge. Schedule remains active until final audit complete.
