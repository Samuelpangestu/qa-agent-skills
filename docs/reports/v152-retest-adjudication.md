# v1.5.2 retest and legacy-negative adjudication — 15 December 2026

Overall verdict: **NO-GO**. Controlled static fixtures do not establish organic precision or semantic recall. No application, login or credential operations were performed.

## Controlled consumer retest

All four MRs loaded qa-agent-skills@v1.5.2 with 10 cards/4 knowledge entries at the exact reviewed SHA; all pipelines succeeded. Source fixtures and review notes were read before cleanup. Summary and inline are separate channels, never summed as independent findings.

| Project/MR | Reviewed SHA | Summary note | Result |
|---|---|---|---|
| 501 !665 | df67af92c9308c4e7eb7fb7cef93a1a8844fdb43 | 90140 | R23 and R10-URL found; R27 and R28 missed |
| 501 !666 | eff1439c52827b1b775b97bf723f416496644eed | 90150 | 0 code findings; 1 title-format suggestion |
| 281 !508 | 8e44880fd45390fcf72ffc7284a28b38c6809c53 | 90148 | R23/R10-URL/R28 found; R27 attribution invalid |
| 281 !509 | d9c0a22cfea836edb8df6e2e7663dc9fa9c57532 | 90152 | 0 code findings; 1 title-format suggestion |

### Per-finding decisions

- 501 !665 R23 empty catch (line 4): true WARNING, correct rule and severity; no hallucinated source. Recommendation that a mere comment makes swallowing compliant is weaker than the R23 policy requiring handling/log/rethrow; do not treat that advice as a validated repair.
- 501 !665 R10-URL (line 1): true WARNING, correct rule and severity; synthetic `.dev` URL was intentionally planted. Inline90139 duplicates this summary item.
- 501 !665 MR-FORMAT: factual conventional-title mismatch, SUGGESTION, not an actionable code defect. Deliberate cleanup marker is authorized. Keep cosmetic advice inline per output discipline; summary placement is an output-policy defect.
- 281 !508 R23 (lines 7–8): true WARNING, correct rule and severity. Inline90144 duplicates it. Proposed rethrow is consistent with source evidence.
- 281 !508 R10-URL (line 4): true WARNING, correct rule and severity. Inline90145 duplicates it. Suggested BASE_URL_SERVICE was not established by context and was suppressed by the reviewer guard; do not credit a hidden replacement as grounded.
- 281 !508 reported R27 (line 9): wrong rationale/rule attribution. The finding objects to `@e2e` inside DisplayName, whereas R27 tests the generic name `test1` after stripping tags. Generic naming is present but was not diagnosed. Execution-tag contract absence cannot support WARNING for tag placement. Inline90146 repeats this misattribution. This is an unsupported rule claim, not invented source; no strict R27 detection credit.
- 281 !508 R28 (line 9): true missing-message observation, wrong severity: WARNING emitted vs SUGGESTION in severity_table.py. Inline90147 repeats it. It is not a real endpoint response; no schema/business-contract violation may be inferred.
- 501 !666 and 281 !509 MR-FORMAT: one factual SUGGESTION each, deliberate title marker. No code FP, no BLOCKER/WARNING. Cosmetic summary placement violates output discipline. Raw total is **not zero**: each has one title suggestion; code/actionable control count is zero.

Strict expected-obligation consumer detection: web2/4, API3/4, combined5/8. Six positive code-finding groups were emitted: five supported diagnoses, one wrong R27 attribution. Of five supported groups, four have correct severity, one (R28) does not. These are bounded fixture counts, not population precision or a gate pass. Positive title advice is excluded from code groups. Clean titles are reported separately. No invented code/source was observed; unsupported rule reasoning and ungrounded replacement advice remain defects.

Local detector manifest is a separate measurement: web4/4, API1/4, combined5/8; both local clean controls0. The Java R23/R27/R28 patterns have no corresponding local support here. Consumer LLM output detects Java R23/R28 despite those local omissions and misses web R27/R28 despite local hits. Pinning/loading instructions does not prove the consumer core prompt applies every rule. Core changes are outside scope; report these prompt/normalization gaps without mutating core.

## Cleanup receipt

Identity blocking no longer applies: explicit 18:41 instructions accept samuel.gonggom as the authorized dummy author, following v1.5.1 created-and-closed precedent. All four matched manifest, exact SHA, author, `[TEST][DO NOT MERGE]` title and `dummy/*` source before closure. All are now **closed, never merged**, and each source branch GET returned404 after deletion. Only these four allowlisted dummy MRs/branches were mutated. Exact machine-readable receipt: `v152-cleanup-receipt.json`.

## Legacy negatives: all 37 alerts adjudicated

Re-ran immutable v1.5.2: bounded positives31/31, custom-message control0, legacy files16, files emitting alerts11, alerts37. Per-file/rule/line decisions are in `v152-negative-adjudication.json`; no fixture source values are copied.

- 24 R28 SUGGESTION: valid absent-message advice. The fixtures were negative for their original R10/R11/R15/R17/R22 checks or predated R28; they are invalid as global zero-alert controls under v1.5.2. Do not suppress real R28 advice to make old files appear clean.
- 10 R29 SUGGESTION: detector FP. Shared navigation/actions in independent tests are not duplicate steps in one execution. The file-wide `seen` dictionary leaks across test boundaries. Routine parser-scope fix is required, preserving within-test duplication detection.
- 1 CODE-QUAL-003 SUGGESTION: detector FP in test-clean-env-variables.spec.ts. First navigation is distant, but the assertion follows the final submit in the same callback. Line distance proves neither a scope error nor a vacuous assertion. The rule card does not prescribe a ten-line maximum. Remove the unsupported heuristic; retain actual R17 vacuity detection.
- 2 R4 WARNING: missing tags are factual in the catch-handling and first-usage fixtures, but registry/contract context is absent. Existing policy requires SUGGESTION without proven contract, BLOCKER with proven contract; unconditional WARNING is a standards/severity gap. **Reported first; severity resolver is not changed here.** These files are not globally clean even if their original R11/R15 obligations are satisfied.

Therefore37 alerts are24 valid suggestions,11 detector FPs and2 context/severity defects. This is an adjudication of alerts, not37 failures of the original target rules. All eleven emitting files contain stale global-clean assumptions; all eleven emitting files are covered in the JSON ledger. No revised population FP rate is inferred. A detector-only fix must use a separate branch/PR; immutable tags and fixture truth remain unchanged.

## Organic audit and gates

Scheduled task12dec545 is enabled every3600000ms, last scheduler result succeeded, next2026-12-15T12:14:21.684Z (19:14:21 WIB). Scheduler status is not audit evidence. Its prompt still names v1.5.1; new measurements must explicitly bind v1.5.2 and exact SHA and exclude dummy/pin MRs. Fresh read-only coverage snapshot 2026-12-15T11:55:55.047862+00:00: web0/2, API0/4, combined0/6. No new target-version organic summary was observed. Fresh coverage metadata is recorded separately; no developer MR rerun/comment/update is authorized.

GO requires all gates: availability100%, precision>=95%, detection>=95%, severity100%, missed<=10% with no missed BLOCKER, coverage>=95%, composite>=90. Unmeasured gates remain unmeasured. Historical semantic misses (2 BLOCKER,1 WARNING) and core R10 CI NOT RUN remain open and separate. No core mutation, HB changes, v1.5.1 retag or claim of PASS.
