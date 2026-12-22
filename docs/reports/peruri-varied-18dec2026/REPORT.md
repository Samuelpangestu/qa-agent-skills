# Peruri varied MR round — awaiting Samuel validation

Requested by Samuel18Dec20:49WIB. Four own dummy MRs,2web+2API; isolated order cancellation, blank-input validation, authorization/cleanup and HTTP404 error contract. Ground truth frozen before review; no rule/severity/detector/skill/release change. No final PASS/GO claimed.

Ground truth SHA256: `8ba917410cc13df684ecc1f570ad1d203bde3561eed074cac47de33dc67489a0`. Initial ground truth expects1BLOCKER/2WARNING/2SUGGESTION, including two zero-finding controls. Phase2 ground truth also precedes its source push.

| MR / phase | SHA | Trigger/review | Expected B/W/S | Raw B/W/S | Adjudication |
|---|---|---|---|---|---|
| [web-multifile](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/768) | `800c94db` | observed / exact head+v1.5.19 | 0/1/1 | 0/1/1 | R15 TP; PLAYWRIGHT duplicate+severity mismatch; R19 missed |
| [web-docs](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/769) | `8bd4e4f5` | observed / exact head+v1.5.19 | 0/0/0 | 0/0/0 | Docs-only zero; runtime evidence correctly exempt |
| [api-auth-cleanup](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/593) | `97b3a096` | observed / exact head+v1.5.19 | 1/1/1 | 1/1/2 | R10-CRED/R23/R4 TP; MAINTAINABILITY duplicates R4 |
| [api-contract-fixed](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/594) | `064c1c04` | observed / exact head+v1.5.19 | 0/0/0 | 0/1/0 | Unsupported hypothetical resource-leak WARNING |
| [web-docs-source-revision](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/769) | `86a9515b` | observed / exact head+v1.5.19 | 0/0/0 | 0/0/0 | See final source revision review; counted separately |

| Metric (initial4MRs) | Measured |
|---|---|
| initial_mrs | 4 |
| initial_review_available | 4 |
| trigger_observed_initial | 4 |
| seeded_code_findings | 5 |
| unique_true_positives | 4 |
| false_negatives | 1 |
| missed_rule | R19 SUGGESTION |
| raw_summary_code_findings | 7 |
| duplicate_summary_entries | 2 |
| unsupported_unique_code_findings | 1 |
| unique_precision | 4/5 (80%) |
| raw_publication_precision | 4/7 (57.14%); duplicates get no extra TP credit |
| seed_detection | 4/5 (80%) |
| canonical_tp_severity | 4/4 (100%) |
| tp_inline_severity | 3/4 (75%); R15 inline is S vs expected W |
| missed_blocker | 0/1 |
| clean_initial_mrs_with_code_fp | 1/2 (docs clean, API contract unsupported WARNING) |
| llm_incremental_true_positives | 0 |
| llm_only_summary_entries | 3 |
| local_scoped_tp | 4 |
| local_scoped_fp | 1 |
| local_scoped_fn | 1 |
| local_scoped_precision | 4/5 (80%) |
| local_scoped_detection | 4/5 (80%) |
| status | AWAITING SAMUEL VALIDATION; no final PASS/GO declaration |
| reviewed_revisions | 5 |
| source_push_trigger_observed | 5 |
| metadata_only_trigger_observed | 0 new pipeline/review during26.44seconds observation |
| source_text_hallucinations | 0 |
| unsupported_causal_claims | 2: code startup leak and metadata CI blockage; do not equate hypothetical claims with reproduced defects |

## Per-finding adjudication

| MR | Comment | Rule emitted → policy | Severity emitted → expected | Classification / correction |
|---|---|---|---|---|
| web-multifile | 92661 | R15 → R15 | WARNING → WARNING | TP: Correct ambiguous action locator, deterministic origin; no extra TP for duplicated LLM/inline. |
| web-multifile | 92661 | PLAYWRIGHT → R15 | SUGGESTION → WARNING | DUPLICATE: Same line5 issue already counted R15; LLM/inline severity SUGGESTION contradicts canonical WARNING. |
| api-auth-cleanup | 92668 | R10-CRED → R10-CRED | BLOCKER → BLOCKER | TP: Literal synthetic auth token in original source. |
| api-auth-cleanup | 92668 | R23 → R23 | WARNING → WARNING | TP: RuntimeException from cleanup swallowed. |
| api-auth-cleanup | 92668 | MAINTAINABILITY → R4 | SUGGESTION → SUGGESTION | DUPLICATE: Same line12 sleep issue; duplicate of local R4, invented category ID. |
| api-auth-cleanup | 92668 | R4 → R4 | SUGGESTION → SUGGESTION | TP: Fixed sleep without polling; rule alias R4. |
| api-contract-fixed | 92674 | CODE-QUALITY → R13 | WARNING → NONE | FP-UNSUPPORTED: No startup failure reproduced on fresh bound server; start() has no port-binding operation in inspected JDK17 bytecode. Generic JVM failure is hypothetical; no policy rule justifies WARNING. Not claiming resource leak impossible. |

Complete inline note IDs, positions, source hashes and reviewer resolution states: `adjudication.json` comment_inventory. Summary and inline copies never receive duplicate TP credit. The two duplicate summary entries remain publication defects, even though logs say inline merging occurred. R15 canonical WARNING survived in summary but its only inline was SUGGESTION and auto-resolved. R4 SUGGESTION was duplicated under MAINTAINABILITY in summary.

## Metadata corrections

| MR | Note | Finding | Adjudication |
|---|---|---|---|
| web-multifile | 92661 | MR-FORMAT SUGGESTION | FP advice/unsupported replacement scope: Inherited Samuel-approved test scope called placeholder; neither fresh original-scope registry proof nor proposed review-lab registry proof is available in this round. |
| api-auth-cleanup | 92668 | MR-FORMAT SUGGESTION | FP advice/unsupported replacement scope: Inherited approved test scope; proposed reviewlab not verified; original registry membership was not freshly checked. |
| api-contract-fixed | 92674 | MR-FORMAT SUGGESTION | Unsupported CI-risk assertion; instruction conflict: DO NOT MERGE required by Samuel/cleanup rule; all3CIchecks passed; no parser blockage evidence. Proposed replacement scope not verified. |
| web-docs-source-revision | 92675 | MR-FORMAT SUGGESTION | Unsupported replacement scope: Original registry membership not freshly checked; no proof proposed review-lab/local is registered. Keep inherited approved scope pending owner validation. |

Scope/description-only update on!769 changed no source. Single observation26.44seconds later found the same original pipeline17921 and unchanged review note92657; no metadata-triggered pipeline/review was observed during that interval. This is a bounded observation, not proof of permanent absence. Later source commit86a9515 has a distinct MR pipeline/review.

## Local detector versus LLM

Scoped local scan:4TP,1FP(SPEED-PATH applying spec naming to imported helper),1FN(R19), precision/detection80%. Original `*-local-detector.json` scans include the shared whole fixture directory and must not be attributed per MR; corrected per-case scans are `*-scoped-local.json`. Neither output is erased. Speed doctor passed and Speed check passed2specs; Playwright2passed.

LLM adds no new true finding: PLAYWRIGHT/R15 duplicate, MAINTAINABILITY/R4 duplicate, and unsupported CODE-QUALITY leak. LLM misses R19. Deterministic originals are independently reproduced locally; merge logs confirm R15/R4 inline coalescing, yet summary retains duplicates. Model identity is MASKED; no provider identity or raw-response provenance invented.

JDK17 start() bytecode inspected: wrong lifecycle state can throw, but fresh bound/nonstarted server used here has none of those states; no port binding occurs in start(). Runtime contract passed. No failure reproduction establishes the alleged WARNING. Advice could be reconsidered with concrete evidence; final adjudication remains with Samuel.

## Execution and cleanup

Web: Playwright Chromium2passed/0failed. Speed doctor/check passed on inspected fixture. API: initial OrderContractTest failed (expected200/actual404), corrected to404, full local Maven fixture2tests passed. Logs and byte-identical final source recorded. These are controlled business-shaped contracts, not live business tests or production coverage. MR CI review/static/gate checks are distinct from local runtime results. Approval gate used author_is_qa_lead bypass; no claim of peer+lead approvals.

| Own MR | State | Merged | Branch GET | Conflict flag before cleanup |
|---|---|---|---|---|
| [501!768](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/768) | closed | None | 404 | False |
| [281!593](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/593) | closed | None | 404 | False |
| [281!594](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/594) | closed | None | 404 | False |
| [501!769](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/769) | closed | None | 404 | False |

Cleanup verified author123, TEST/DO NOT MERGE title, dummy branch and round ownership before closing. Developer MRs/281!466/HB/release artifacts/protected PRs untouched. No dummy merged. No reviewer threads manually resolved.

## Escalation / publication

Pingu notified through mailbox outbox of review flow/standard defects. No detector/severity/core/skill change or routine merge proceeds on those findings before Samuel confirmation. Documentation report is for validation; Confluence receipt/PR link follow in publication.json.

Publication: [draft PR200](https://github.com/Samuelpangestu/qa-agent-skills/pull/200), [Confluence1315143769 v15](https://digitalperuri.atlassian.net/wiki/spaces/TEST/pages/1315143769), published full read-back verified; prior visible text and local IDs preserved. Not merged. All four dummy watches stopped. Receipt: publication.json / confluence-publication.json.

Rule-ID accuracy (initial summary entries):4/7 exact expected policy IDs; two duplicate category IDs and one unsupported CODE-QUALITY category. Source-text hallucinations0; two unsupported causal claims distinguished from reproduced defects. Final web revision adds one unsupported scope-replacement metadata suggestion, no code findings.
