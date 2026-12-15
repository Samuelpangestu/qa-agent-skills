# v1.5.1 lab audit, 15 December 2026

**Verdict: lab gates NOT PASSED.** Bounded local detection is **27/31 = 87.10%** against the exact release source. Existing consumer dummy evidence supports **8/9 = 88.89%** planted fixture/rule obligations, not the previously reported 10/10. The clean-MR gate remains unmeasured; an independently clean local assertion produces a false positive. Automatic triggering passes for the two observed dummy MR creations only, **2/2 = 100%**. Full semantic lab and all-rule consumer coverage remain incomplete. No overall scorecard or composite verdict is computed here.

Evaluator: Codex/T3 lab role. Coordinator owns integration. No commit/push, developer MR writes, HB action, new dummy, credential creation, or change to detector/policy code. 281!466 was not accessed. Existing CLI authentication was used only for read-only dummy API calls; no authentication material or source credential values are retained in the evidence.

## Source and reproducibility

- Release: `471e2c29935419257cbbd5030e445eb1007f127a` (resolved from `471e2c2`). Workspace initially `58ff80c42726df2a29a3ca52753f1d5bdf2ddcec`; the detector and severity files have no diff from target.
- Immutable source is loaded with `git show 471e2c2:<path>`, independently of working-tree edits. No checkout is changed.
- Run: `rtk proxy python3 docs/validation/lab-v151-15dec2026/run_lab.py`.
- Read-only consumer refresh: `rtk proxy python3 docs/validation/lab-v151-15dec2026/collect_consumer_evidence.py`.
- Original runner, manifest and consumer JSON remain in the lab owner workspace under docs/validation/lab-v151-15dec2026/; not included in this docs-only publication. The obligation tables and source links below preserve the reported results. No lab rerun is claimed by the integrator.

## Gate denominators

| Gate | Numerator / denominator | Result and limit |
|---|---|---|
| Local positive detection | 27 / 31 unique expected file/rule/line obligations | 87.10%, below 95%; bounded syntax lab, not full semantic review |
| Existing positive baseline subset | 24 / 24 from 18 existing positive files | Pass only for this subset; not the complete lab |
| Added basic inputs | 3 / 3 for R27, R28, R29 | Simple syntax only |
| Added syntax challenges | 0 / 4 | Four misses detailed below; must remain in denominator |
| Local rule-ID representation | 16 / 16 R-family IDs emitted by checker have a positive case | At least one hit each; this does not imply 95% instance detection |
| Total local emitted-ID coverage | 16 / 28 emitted IDs exercised as intended positive targets | 57.14%; 12 ancillary IDs untested in this lab |
| Existing consumer positives | 8 / 9 planted fixture/rule obligations in 2 MR | 88.89%; not all literal occurrences, not all rules |
| Zero-findings existing local fixtures | 5 / 16 declared-clean files | 11/16 produce 22 findings; these are raw outputs, not 22 adjudicated FP |
| Adjudicated clean local message control | 1 false finding / 1 clean input | R28 false positive; zero-FP requirement fails locally |
| Clean consumer MR false positives | 0 eligible clean-only MR; FP / 0 = N/A | Both existing MR mix positive and negative fixtures; cannot claim clean-MR FP=0 |
| Automatic dummy MR trigger | 2 / 2 MR creations | Both have immediate `merge_request_event` pipelines and successful review jobs at matching SHA |
| R10 regression | 3 / 3 unittest methods, exit 0 | Includes six quoted/assignment positive subcases, clean/redaction cases and URL severity; not three complete lab rules |

The 31 local obligations are 24 pre-existing cases plus 7 explicit small parser inputs. Findings on the same rule and source line are deduplicated: e.g. R15 can emit twice at one line and R22 can emit twice per comment. R7 is one file-level duplication obligation, not a count of every repeated line. Filename-only R9 naming inconsistency is excluded: its comments describe a different concern than the implemented return-type/annotation checks, and no concrete functional defect establishes an actionable naming violation. R4 and R24 baseline rows prove detector syntax only; they do not establish execution-contract or schema-existence preconditions, nor policy-correct severity. These limits prevent using the local result as the full consumer detection score.

## Per-rule inventory

Universe: R1 through R29, from the policy, skill, severity table and checker. R10 has two implemented sub-IDs. Exactly **15/29 base rule labels** have some local emitting code; **14/29 do not**. This is implementation inventory, not recall. The legacy empty-catch R11 implementation does not implement the policy's R11 exact-error-message concern; likewise R9 covers only selected cosmetics. R5 is mentioned alongside R4 in prose but has no separate emitter. A severity-table entry alone is not a detector.

| Rule | Local detector scope | Local correct-ID hits / expected | Existing consumer lab | Gap / required action |
|---|---|---:|---|---|
| R1 | No emitter | N/A | Not exercised | Semantic shared-data/isolation case and cleanup context |
| R2 | No emitter | N/A | Not exercised | Proven QATM mapping conflict and non-conflict controls |
| R3 | No emitter | N/A | Evidence comment on API dummy, not controlled R3 case | MR evidence/shared-helper execution manifest |
| R4 | Tag regex; Java sleep regex | 2/2 | Not controlled | Contract-aware validation; local missing-tag WARNING is not proof of policy-correct severity |
| R5 | No separate emitter | N/A | Not exercised | Registry unavailable/optional-tag controls |
| R6 | No emitter | N/A | Not exercised | Performance sizing/measurement context |
| R7 | Repeated 3-line blocks | 1/1 | R29/DRY API finding, no dedicated R7 case | Concrete duplication impact and clean repeated setup controls |
| R8 | No emitter | N/A | Not exercised | Schema required-field contract cases |
| R9 | TS return types; Java @Step | 4/4 | Not exercised | Naming/formatting impact not implemented; avoid counting unrelated tag findings |
| R10-CRED | Quoted keys/assignments | 1/1, plus regression | 2/2 primary fixtures detected | Keep secret-safe evidence and placeholder exemptions |
| R10-URL | Limited URL regex | 1/2 | 2/2 primary fixtures detected | `.dev` missed; replace fixed TLD enumeration with URL-aware recognition and retain intentional-example controls |
| R11 | Legacy empty-catch ID | 1/1 syntax | Not exercised | Policy R11 is error matching; assign empty catches to R23 / supported empty-catch ID, test exact-vs-substring author choice separately |
| R12 | No emitter | N/A | Not exercised | Re-review lifecycle/current-SHA fixture |
| R13 | No emitter | N/A | Not exercised | Semantic current-code vs hypothetical-risk controls |
| R14 | No emitter | N/A | Not exercised | MR evidence/shared-helper execution fixture |
| R15 | Class locator and .first action | 3/3 | Not exercised | Existing first-row-allow regression is scoped, not a globally clean file; consumer evidence still missing |
| R16 | No emitter | N/A | Not exercised | Resolve helper implementation/import context |
| R17 | Assertion-presence regex | 1/1 | Not exercised | Helper assertion and business-objective consumer controls; WARNING baseline verified only for local syntax |
| R18 | No emitter | N/A | Not exercised | Default-timeout helper mutation context |
| R19 | No emitter | N/A | Different web non-waiting assertion finding exists | Proven flakiness and speed-check-allow exceptions; do not relabel that finding R28 |
| R20 | No emitter | N/A | Not exercised | Proven optional-popup behavior |
| R21 | No emitter | N/A | Not exercised | Schema type/keyword effectiveness cases |
| R22 | Comment/content character regex | 3/3 deduplicated | Not exercised | Language exceptions and consumer case missing |
| R23 | Limited catch/try regex | 2/3 | Not exercised | Multiline empty catch lacks R23; another detector emits legacy R11 instead |
| R24 | request.get/post/put/delete + 10-line lookahead | 1/1 syntax | Not exercised | Schema existence, endpoint association, Java DSL and dynamic-response exceptions not proven |
| R25 | Email/phone/ID literals | 2/2 | Not exercised | Static data exception and factory/config consumer controls |
| R26 | SQL interpolation/concatenation | 2/2 | Not exercised | Consumer parameterized-query negatives and Java variants missing |
| R27 | Full-title generic-name regex | 1/2 | 2/2 fixtures detected, both SUGGESTION | Strip execution tags before generic-name comparison; JUnit parsing absent locally; compare severity against table WARNING |
| R28 | expect regex + comma count | 1/2 | 1/2 fixture obligations detected | Parse nested expressions/custom message position; web note discusses another assertion concern; local supplied-message FP confirmed |
| R29 | Duplicate awaited line strings | 1/1 | 1/1 API fixture detected; web not exercised | Context/scope-aware duplication and Java support absent locally; test intended repeated setup |

Ancillary local emitter IDs not exercised as intended positives: `SUGGEST-001`, `SPEED-PATH`, `CODE-QUAL-001`, `CODE-QUAL-002`, `CODE-QUAL-003`, `AUTO-CONT-001`, `QA-PRD-003`, `TM-001`–`TM-005` (12). Some occur incidentally in scans; incidental occurrence is not coverage. `check_type_only_reexport` emits nothing and is not a positive detector. No application security/architecture lab is implied.

The severity table contains 59 static IDs, 32 of which have no local emitter: AUTO-CONT-002, BDD-PATTERN, CODE-QUALITY, CORE-PRINCIPLE, MR-FORMAT, R1, R10, R11-EMPTY-CATCH, R14, R16, R17-SUGGEST, R17-VACUOUS, R18, R19, R19-FLAKY, R2, R2-CONFLICT, R20, R20-PROVEN, R21, R3, R4-CONTRACT, R4-MISSING, R4-SUGGEST, R5, R6, R7-DRY-CONCRETE, R8, R9-DRY-CONCRETE, SCOPE-ERROR, TAG-PATTERN, TEST-EVIDENCE. These include aliases, semantic rules and output categories; they are not 32 independently expected lab detections. R4 is emitted and resolved separately by the conditional table.

## Four positive misses and one definite false positive

| Input | Expected | Actual | Fix needed |
|---|---|---|---|
| URL `https://service.invalid.dev/login` | R10-URL | None | Recognize arbitrary valid host TLDs; preserve explicit exemptions |
| `test('@e2e test1', async () => {});` | R27 | None | Compare scenario title after removing tags |
| `expect(response.status()).toBe(200);` | R28 | None | Handle nested call expressions |
| Multiline `catch (error) {` then closing brace | R23 | R11 WARNING only | Unify empty-catch parsing and rule mapping |
| `expect(value, 'Value should equal one').toBe(1);` | No finding | R28 SUGGESTION | Detect custom message in second expect argument; current comma-count heuristic is incorrect |

All five inputs are reproduced verbatim by the runner and contain no credentials. A same-line basic R28 hit does not cancel the nested-call miss or the supplied-message false positive.

## Existing consumer evidence: correction of dummy 5/5 claims

| Rule obligation | 501!654 note 89632 | 281!505 note 89638 | Detected / exercised |
|---|---|---|---:|
| R10-CRED primary credential fixture | Hardcoded Credential, BLOCKER | Hardcoded Credential, BLOCKER | 2/2 |
| R10-URL primary URL fixture | Hardcoded URL, WARNING | Hardcoded URL, WARNING | 2/2 |
| R27 generic test name | Non-descriptive Test Name, SUGGESTION | Non-descriptive Test Name, SUGGESTION | 2/2 |
| R28 assertion missing custom message | No matching finding; Non-waiting Assertion targets isVisible/auto-wait instead | Assertion Without Message, SUGGESTION | 1/2 |
| R29 duplicate steps | No planted R29 fixture in the five changed files | DRY Violation, SUGGESTION | 1/1 |
| Total primary fixture/rule obligations | 3/4 | 5/5 | **8/9** |

This is a fixture/rule denominator, not every URL occurrence in all files. The five web files are four positives plus one declared-clean fixture; the six API files are five positives plus one declared-clean fixture. Hence the old web 5/5 and combined 10/10 claims are not reproducible from these notes and diffs. Web R28 cannot be credited because a different defect on the same line was detected. R27 is detected but classified SUGGESTION in both consumer notes, contrary to local severity table WARNING; this is a lab observation for the severity owner, not a full severity audit.

The web declared-clean fixture is explicitly flagged for `BASE_URL || "https://example.com"` fallback at line 6. This is **one observed clean-fixture finding**, not automatically one adjudicated FP: the fallback makes the fixture unsuitable as an uncontested zero-finding control. The API clean fixture has zero findings in the review note. Neither MR is clean-only. Claimed clean-MR FP=0 is therefore unsupported even before the independent local R28 false positive.

- Web MR: https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/654#note_89632, SHA `71dba2005fd25777128e4e20e67c4cdf57eaa945`.
- API MR: https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/505#note_89638, SHA `054eca2c971ab2a69b095d182aa1f64a2de6af96`.
- Both notes explicitly report `qa-agent-skills@v1.5.1` with 10 cards/4 knowledge and matching reviewed SHA prefix. Rule asset count is not rule detection coverage.

## Automatic triggering and cleanup

| Consumer | MR created UTC | Automatic pipeline created UTC | Review job | Evidence |
|---|---|---|---|---|
| 501!654 | 14 Dec 16:37:29.923 | 16:37:30.525 | 31727 success, started 16:37:31.617 | [Pipeline 17394](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/pipelines/17394), [job](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/jobs/31727) |
| 281!505 | 14 Dec 16:38:24.321 | 16:38:24.744 | 31730 success, started 16:38:26.145 | [Pipeline 17395](https://git.inadigital.co.id/qa/api-test-automation/-/pipelines/17395), [job](https://git.inadigital.co.id/qa/api-test-automation/-/jobs/31730) |

Exactly one pipeline is returned for each dummy. Both pipeline sources are `merge_request_event`, both head SHAs match their MR, and both review notes follow the successful review jobs. This establishes **2/2 observed MR creation triggers**, not automatic pin-bump re-review, every push/retry path, or every consumer. API static_checks job31731 failed with allow_failure=true while ai_code_review succeeded; overall pipeline success must not be described as all jobs passing. No job trace was retrieved.

Three cleanup conditions rechecked read-only for **2/2 existing dummy MR**: (1) state closed, (2) never merged (`merged_at` and `merge_commit_sha` null), (3) source branch API returns 404. Web closed 14 Dec 16:42:17.752 UTC; API closed 16:42:19.872 UTC. Both carry `[TEST][DO NOT MERGE]` and dummy/* branches. Recorded author is `samuel.gonggom`, so the historical dedicated-test-account requirement cannot be certified. No new dummy was necessary: existing evidence and local reproductions already establish failing gates. No cleanup mutation was performed.

## Required next actions / blockers for coordinator

1. Keep lab NO-GO. Preserve the four misses and supplied-message negative control in the next lab; fix URL/title/assertion parsing and R11/R23 mapping before rerunning. Retain R10 credential redaction regression.
2. Complete an agreed semantic consumer manifest for the 14 base labels without emitters and contextual variants of partially implemented rules. Local detector inventory cannot be advertised as semantic detection availability.
3. Correct dummy evidence claims: web 3/4, API 5/5 primary obligations, combined 8/9; no planted web R29. Keep literal-occurrence and fixture/rule denominators separate.
4. Repair the clean fixture and run genuinely clean-only consumer controls after fixes, using authorized test identities and the three cleanup conditions. The 11/16 noisy local declared-clean fixtures need per-finding adjudication or refreshed expectations; do not relabel all 22 findings FP.
5. Extend automatic-trigger evidence beyond MR creation if the agreed gate includes push, pin-bump and re-review lifecycle. Existing 2/2 creation trigger evidence is valid within its stated denominator.

Artifacts are uncommitted for Hermes integration. No overall organic TP/FP/FN or severity adjudication was duplicated in this role.
