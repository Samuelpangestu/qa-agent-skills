# MR 501 !684 @a7fb1891 accuracy audit

**Verdict: NO-GO.** Verifier: Codex/T3. Verified at 2026-12-16T10:43:42.382862+00:00 UTC. Developer MR read-only.

| MR/head | Actual rules | Current rules | Code TP / FP / hallucinated | Missed by rule | Precision | Finding severity | Current coverage |
|---|---|---|---|---|---|---|---|
|501 !684 / a7fb189126022d6d2af8d0e37d527daf483473f2|v1.5.5, STALE|v1.5.6 / 88d67076cf1d167d5e3e045f6e97f9415c18d620|1 / 0 / 0|R3/R14: 1 BLOCKER|1/1 = 100%|1/1 = 100%|0/1 = 0%|

Precision is the sole unique emitted code finding; summary 90898 and inline 90896 are one finding. It is historical v1.5.5 precision, not v1.5.6 quality. Approval metadata and stale provenance receive no code TP credit. Detection/recall including the missed evidence obligation: 1/2 = 50%; missed 1/2 = 50%, including a BLOCKER. Accuracy across emitted-plus-missed adjudicated obligations is 1/2 = 50%; no true-negative population exists for a classifier-wide accuracy claim.

## Rules provenance — verified first

Job 32163, pipeline 17642, exact reviewed head: log at 09:28:14.689793Z says `QA rules version: v1.5.5`; at 09:28:22.374123Z and 09:28:24.246527Z says `qa-agent-skills@v1.5.5 (10 rule card(s), 4 knowledge entrie(s))`. Summary 90898 independently matches. Source-head `.gitlab-ci.yml:34` defaults `QA_RULES_REF` to v1.5.5. This confirms the effective runtime value, not merely an inferred default. No claim is made about hidden CI variable configuration.

Project 501 main adopted v1.5.6 via !680 / 2eb5ec64 at 06:20:18Z, before this MR was created at 09:28:09Z. Prior release receipt: `docs/reports/v156-release-verification.md`. The source branch retained the older CI default. **P01: STALE**, policy “Stale Rules / Re-review Setelah Pin Naik”; compliance hold, not a fabricated BLOCKER severity. It needs owner-side CI alignment and an exact-head v1.5.6 re-review. No rerun or modification was requested through developer MR APIs.

## Per-finding adjudication

| Finding | Classification | File/diff evidence | Rule | Correct severity / calibration |
|---|---|---|---|---|
|90896 + 90898: optional element `count()`|Correct on historical head; review provenance stale|`individual-signin.spec.ts:14–20`: newly added `locator.count()`, missing count returns 0, then `textContent({ timeout: 1000 })`. TC.017 subsequently uses `expect.poll` for the final count.|R19 snapshot vs web-first assertions|SUGGESTION, as emitted. Snapshot concern is real; mandatory badge or reproducible race is unproven. Do not escalate to WARNING or R20 popup failure. Outer poll mitigates the final read; initial baseline remains a snapshot. Intent comment advice is non-blocking.|
|90895: missing approval|Correct metadata; not code TP|No code diff applies. Gate payload says pending PIC daffa.haramaini / wafiq.afifah and lead mlutfir, approved empty. Live approvals endpoint returns `approved:false, approved_by:[]`; approval_gate job 32165 failed.|qa-platform:mr-approval-gate / missing_approval; outside R1–R29|Merge prerequisite, no code severity. Approval absence verified; ownership mapping is stated by gate, external registry not independently accessed.|

No hallucinated file or API claim found. False positives: 0/1 code findings. All 7 live notes read; note 90900 is a human review request. Three system notes plus summary, inline, gate and human note explain the inventory (the dispatch classified four as system). Existing resolved state of inline 90896 was read only, never changed.

## Missed violations

**M01 — R3/R14, BLOCKER, one consolidated evidence obligation.**

Diff `src/main/fixtures/pertamina/registration/RegistrationStep.ts:376`: exact success text becomes `/Dokumen telah dihapus dari daftar dokumen perlu diproses\./`. This is inside `clearDocumentNeedProcess` at line 364; the changed assertion executes only when `currentNumber > 0`. Both screenshots are inspectable and were inspected: TC.017 1 pass, TC.019 3 stamp variants pass. Credit those passes; do not call all evidence absent.

Missing: execution evidence for other affected cleanup-helper callers, including `individual-signin.spec.ts:47,74` (TC.015/.016), `document-need-process.spec.ts:38,72` (TC.026/.027), other parallel, signin-document, sirkulir and track-document calls listed in context.json. Neither description, all discussions, nor screenshots supply a tested SHA or execution command, or prove both cleanup branches. The review asserts affected scenarios are “Covered” and reports 0 BLOCKER despite that gap. This is an evidence failure, not proof that those tests fail. Remediation: owner supplies the affected-scenario/branch command/result/SHA matrix with evidence, or a supported scope exclusion.

## Full diff scan and exclusions

All 6 diff files reviewed: RegistrationStep.ts, individual-signin.spec.ts, three deleted invite-user specs, deleted login/login-success.spec.ts. Full patch has no truncated/collapsed files. Context inspected at immutable head, not local working files.

The four replacement files all exist (description typo `inite-user` is not a missing import/file defect). Invitation replacements include internal/mitra/pelanggan WNI/WNA, `specimenAction: with`, full registration and subsequent login; login replacement contains an admin case TC.044.9. Seven legacy tests deleted; 21 test declarations in the four replacement files pre-exist this diff (4+4+4+9). This establishes replacement presence and broad intent, not registry-certified equivalence or successful execution. No invented R2 mapping conflict; no QATM registry access. No speculative missing-tag BLOCKER. Do not report removed-code credentials or old missing assertions as new issues.

The regex change is an intentional less-strict message match allowed by R11; no missed defect inferred. Local 1000ms action timeout is not a default-page-timeout mutation under R18. `.first()` is a pre-existing read locator, not a newly introduced action-locator violation. Duplicate final polling was pre-existing, excluded from current diff. No runtime flakiness, locator multiplicity, or business regression reproduced; no WARNING asserted from speculation.

## Gates — measured only

| Gate | Measurement | Result |
|---|---|---|
|Availability 100%|Historical rules fetch 1/1; required current-version delivery 0/1|Current version fails|
|Precision >=95%|Historical 1/1 = 100%; v1.5.6 n=0|Historical pass only|
|Lab detection >=95%|Not run for this audit|Unverified|
|Severity 100%|Emitted code severity 1/1; missed BLOCKER separately recorded|Emitted pass, overall gate not established|
|Missed <=10%, no missed BLOCKER|1/2 = 50%, one missed BLOCKER|FAIL|
|Coverage >=95%|Exact-head v1.5.6 summary 0/1 = 0%; auditor diff coverage 6/6 separately|FAIL|
|Composite >=90|Not computable from this bounded audit|Unverified|

No population release verdict or projected score supplied. NO-GO remains until all gates pass. Developer pipeline: 17642 failed; static_checks 32164 success, ai_code_review 32163 success, approval_gate 32165 failed.

## Fix ownership and publication

Existing rule policy already explicitly requires current-version re-review, per-scenario/branch evidence, and R19 severity calibration; this is consumer adoption/review application failure, not a demonstrated skill/rule defect. No rule/skill/core changes justified. No flow/standard change proposed. Consumer fixes belong to its owner and were not applied under the read-only constraint. No Confluence sync required or claimed. No retag, no HariBahagia access, no developer MR write.

Routine documentation PR may merge under standing authorization. Receipt, handoff, root handoff and outbox accompany this report; post-merge SHA/CI verification is recorded separately after merge, without claiming a future result here.
