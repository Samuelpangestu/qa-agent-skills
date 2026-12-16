# 281 !458 @d0fefb93 organic adjudication

Verdict: **NO-GO for review compliance**, despite correct SQL BLOCKER detection and a successful consumer pipeline. Review note91161 is eligible v1.5.6/current-head evidence; eligibility does not certify its correctness.

## Provenance and complete diff

Head `d0fefb9315ccad3098897fa32cb1f218e3d792f6`, base `dc053e84c34a46b41c384722c6d68ad3537859c7`. Read22 notes,22 discussions, state/label events, commits, diff versions and approvals. AI32192/static32193/approval32194 successful in pipeline17670. Job reports v1.5.6,10 cards/4 knowledge entries; resolved rules checkout SHA unavailable. Full rules excerpts retained.

Changes API reports overflow=false but silently collapses three large Java files to empty diffs. Recovered full `git diff --binary base head` from fetched exact commit: **37 files,4253 added text lines**, four Java,17 feature,15 schema,one binary PPTX fixture. AI quick stats claims18 features and15 config/schema, omitting fixture classification; actual feature count17. All36 text files and binary identity/size inspected; fixture content was not rendered or executed. Captured patch includes binary payload. All15 schemas parsed; no ineffective minimum/string keyword found. Six schema files explicitly omitted by AI are included in this audit. API context retains its original collapsed markers to show the limitation; diff.patch is authoritative complete evidence.

## Latest-summary ledger and counts

All129 detail blocks in91161 are independently mapped in finding-ledger.md and adjudication.json, with exact file/line/source for every public method. A001 grouped SQL duplicates A002–A013; do not count it as a thirteenth unique SQL defect.

| Rows | Verdict and rule | Severity assessment |
|---|---|---|
| A001 | Duplicate grouped R26 | Excluded from precision; same twelve sinks |
| A002–A013 |12 correct R26 SQL sinks | BLOCKER correct; UUID guard and quote replacement do not satisfy explicit parameter requirement |
| A014 | FP as defect: requireLastObject status inconsistency | WARNING unsupported; optional refactor lacks demonstrated false acceptance; feature status and semantic checks matter |
| A015–A016 |2 FP R10-URL | YouTube fallback and unsupported Vimeo are video payload fixtures, not environment endpoints; WARNING incorrect |
| A017 | Correct minor no-op encode advice | SUGGESTION, inline only; current implementation deliberately avoids double encoding |
| A018 | Correct minor raw-request BDD consistency advice | SUGGESTION inline only under R7/R9; no execution failure or generic-step prohibition established |
| A019 | FP as rule finding: stronger uploaded URL extension/storage assertion | Optional enhancement without supplied storage contract; schema/status and explicit PPTX completion checks already present |
| A020–A129 |110 factual R9 missing @Step suggestions | SUGGESTION supported by existing ai-review-compliance skill detector, including3 hooks; **all wrongly retained in summary** rather than cosmetic inline advice |

Unique latest-summary precision124/(124+4)=96.875%; duplicate1 excluded. This diagnostic ratio includes supported cosmetic rule advice and does **not** excuse the112 misplaced cosmetic summary rows. Reported source quotes are real; no hallucinated source code in latest summary and no stale current-head rows. Speculative future weakening of UUID validation is not needed to justify R26; do not claim a demonstrated injection exploit. Suggested parameterized overload is explicitly conditional and was not verified as available.

## Historical inline lifecycle (not extra latest-summary TP)

Eight retained inline notes predate current review. Positions were rebound by the consumer to current diff refs; creation date and body, not the position alone, establish lifecycle.

| Note | Adjudication at current source |
|---|---|
|86354|Correct no-op encode minor advice, duplicate A017; authoring538 returns value.|
|86356|Correct minor constant suggestion, review713 uses literal150; inline SUGGESTION.|
|86358|Correct minor constant suggestion, supporting761 uses literal150; inline SUGGESTION.|
|86360|Cleanup duplication exists in **three**, not four classes (upload has no DB cleanup). Core extraction supported; count claim wrong. R7/R9 DRY WARNING warranted by repeated concrete helper; historical inline SUGGESTION under-calibrated. Latest summary omits revalidation.|
|86362|Correct minor BDD advice, duplicate A018; generic GET is valid.|
|86364|Optional enum advice unverified, no TP. Invented example values success/failed/pending are not a confirmed API contract; current helper explicitly expects completed at67. Do not apply that replacement.|
|86366|Stale/fixed nullable claim: current review-submissions submitted_at is type string at76, not nullable. required presence and nullable values are also independently valid schema concepts; no generic inconsistency violation.|

All8 resolvable inline threads are resolved; no auditor mutation. Gate87963 reports team-lead override consistent with approvals/job success, excluded from code precision. Older summary bodies are not reconstructible from current notes API; no fabricated historical denominator.

## Missed violations in latest review

| ID | Rule / expected severity | Exact added-source evidence | Why missed / bounded conclusion |
|---|---|---|---|
|M01|R3/R14 BLOCKER|`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:86`: `public void clientCreatesAndSubmitsReviewableKnowledge() {`; same class683 loginAs and notes variants628 onward; description and screenshot evidence1|Four new shared helper classes and102 scenarios require executable evidence. Description gives102/102 and0 leftovers, but no execution command or tested revision/branch binding; screenshot is7December10:45:48–10:47:05,102 tests/17 suites, overview only. No discussion supplies command/branch coverage. Missing command/current affected-flow mapping is readiness evidence gap, not proof the102 tests failed or were never run. AI unsupportedly says results updated after code.|
|M02|R17 WARNING|`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:113`: `+ encode(requireTitleCheckTitle().toLowerCase(Locale.ROOT)), true);`|API.KMS.003 promises different casing, but discovered existing title can already be lowercase. Then input is identical and a case-sensitive endpoint can pass. Need a guaranteed different-case fixture/guard. This is static oracle gap, not live API behavior claim.|
|M03|R17 WARNING|`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:262`: `for (JsonElement element : items) {`; nested loop733; `.../knowledge-supporting/master-substansi-teknis.feature:42`: schema validation, then43 combined-filter verifier|API.KMS.043 has no nonempty result assertion. Empty items satisfies schema and both zero-iteration loops although matching input was discovered. API.KMS.042 guards only outer items, so empty nested substansi arrays also vacuously pass name verification. One shared oracle obligation, not one finding per loop. Other search scenarios038/046/066 have explicit nonempty checks; do not falsely flag those.|
|M04|R24 WARNING|`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:92`: `JsonObject draftResponse = post(DRAFT_PATH, body);`;95 `post(SUBMIT_PATH, body);`; helper post654 onward parses status/id but never validates schema|Existing draft/submit/detail schemas are bypassed for intermediate setup responses overwritten by next API calls (review setup, authoring draft-to-submit244, supporting create-submit412). Feature schema checks apply only to last response. One response-validation gap group; error dynamic responses are not automatically forced into happy schemas.|

Historical DRY revalidation/severity gap H86360 is tracked separately because AI previously detected its core issue: not counted as a new never-detected FN. hardDeleteKnowledge repeats the same complete logic at authoring350,review525,supporting567, with connect/UUID/sinks/disconnect; three copies warrant existing DRY WARNING, not a new standard.

## Full-diff scan and evidence limits

Read all102 scenarios and helper variants. IDs001–102 occur once each; no conflict mapping or invented registry key. Feature execution tags are present; no available registry proves a tag BLOCKER. Negative values/nonexistent UUID/unsupported URL are deliberate test input. No credential literal established; credential identifiers and base URL placeholders are not secrets. Cleanup API catch paths proceed to explicit DB fallback, so no R23 swallow warning for those catches. JSON parsing catches rethrow AssertionError. No sleep/retry loops. Business action status/notes, author masking, history, deletion and pagination have meaningful checks; no blanket vacuous finding on those. URL rendering/extension and schema enum changes remain unverified contract advice. No live login, API run or database operation performed.

Evidence1 visually proves historical102 tests/100%/17 suites, not all current helper branches. Main's later explicit binding clarification is identified separately from immutable v1.5.6. No automatic R3 BLOCKER solely from a newer rebase timestamp: command and affected-flow binding are absent after inspecting all sources. Matrix in scenario-evidence.json enumerates every scenario/helper step and the exact shared historical evidence limit.

Availability1/1 successful AI attempt; current-summary coverage1/1, auditor text coverage36/36. AI disclosed six omitted files, so full-file consumer coverage is at most31/37=83.78% and it did not recommend split/re-review as required by truncation policy. Detected124 unique supported obligations plus4 new missed groups gives bounded recall96.875%, missed3.125%; **missed BLOCKER1 fails the zero-BLOCKER gate**. Supported SQL severity12/12 correct; overall severity/output compliance FAIL (spurious URL WARNING, unsupported WARNING, omitted readiness BLOCKER, historical DRY underseverity). Lab/composite/global cohort denominators unmeasured; no population inference.

Existing rules cover observed gaps. No standards/flow/rule/skill/detector change proposed. Docs-only publication and scorecard update are routine authorized scope. Developer MR read-only, HB frozen, no dummy/tag/pin/release action.
