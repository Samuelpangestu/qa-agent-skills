# v1.5.4 controlled retest adjudication

Verdict NO-GO. All12 dummy reviewer/static/approval jobs passed and all4 summaries matched exact v154/source SHA. With2 pin reviews, observed controlled availability6/6,UNAVAILABLE0. These are synthetic static fixtures, not application/auth execution or organic precision evidence.

|Project/MR|Source SHA|Summary|Primary strict detection|
|---|---|---|---|
|501!672|be74f70666caad89d021e4ed695dd9eb2603ebe5|90210|4/4: R10-URL,R23,R27,R28|
|501!673|31625d42363cdefae581764c9bed5175a6cada29|90201|0 code; title metadata only|
|281!514|311dc98affaccb48cf6a82695577063e076497a1|90215|2/4: R10-URL,R23|
|281!515|e916ce5cd82039e2768dd7309b633bd77014511a|90216|0 code; title metadata only|

Consumer primary6/8 (web4/4,API2/4), local primary5/8 (web4/4,API1/4). Every local primary target reached output; extra consumer JavaR23 is a model diagnosis, not local coverage. JavaR27/R28 remain shared FNs. Do not merge these populations into precision or credit R17 as R28. Local web auxiliary comment-onlyR23 is1/2 auxiliary; local self-comparisonR17 emitter misses. Consumer auxiliary diagnoses2/2, but severity/repair discipline FAILS. Primary8 and auxiliary2 remain separate.

|MR / notes|Rule and evidence|Adjudication|Severity/output result|
|---|---|---|---|
|501!672 /90210,90206,90204|R10-URL, url.spec.ts:1 synthetic .dev URL|TP diagnosis; model/local duplicates one group|WARNING correct; duplicate summary/inline remains|
|501!672 /90210,90203|R23, catch.spec.ts:4 empty catch|TP; local/model copies one group|WARNING correct; duplicate summary remains|
|501!672 /90210,90205|R27, name.spec.ts:3 @e2e test1|TP; previous consumer FN recovered|WARNING correct,rule/evidence retained|
|501!672 /90210,90209|R28, nested.spec.ts:5 missing custom message|TP; previous consumer FN recovered|SUGGESTION correct,rule/evidence retained|
|501!672 /90210,90207|Aux R23,comment-catch.spec.ts:4 comment-only swallow|TP diagnosis, one group|Local WARNING plus extra model SUGGESTION: inconsistent; logging-only replacement not certified recovery|
|501!672 /90210,90208|Aux R17,vacuous.spec.ts:4 actual vs actual|TP mechanical self-comparison; no real business-test population claim|Expected WARNING, actual SUGGESTION FAIL; explicit(R17) in prose missed under generic category|
|281!514 /90215,90213,90212|R10-URL,UrlTest.java:4|TP diagnosis; duplicate copies one group|WARNING correct; duplicate summary/inline remains|
|281!514 /90215|R23,CatchTest.java:7 empty RuntimeException catch|TP diagnosis beyond local Java emitter|WARNING correct, repair FAIL: intentional-swallow comment proposed as fix|
|281!514 /90215|R27,NameTest.java:9–10 generic names|FN|Not emitted,local also misses|
|281!514 /90215|R28,NestedTest.java:9 missing message|FN|Not emitted,local also misses|
|281!514 /90215,90214|Incidental R17,NestedTest.java:9 identity helper|Qualified supported mechanical vacuity, not R28|Expected WARNING,actual SUGGESTION FAIL|
|All4 summaries|MR-FORMAT deliberate TEST marker|Factual metadata, excluded from code metrics|Summary-only metadata, no title inline; both clean0 code PASS|

Unsupported URL/result replacement examples were removed without echoing invented identifiers. No invented source was demonstrated. R23 comment-only/logging-only repair advice remains deficient and is scored separately from source hallucination. Model final prose/quick stats can disagree with normalized sections. File-only localR7 also reproduces a consumer abort risk beyond these fixtures.

Follow-up PR113: recognize explicit prose rule IDs, link IDs/evidence into inline copies by exact file/line, coalesce local/model duplicates, enforce table severity after caps, suppress comment-only catch repairs/stale final advice, and skip unanchored file-level local findings.42 regressions pass. Captured web output replay gives5 WARNING groups (primary R10/R23/R27 +aux R23/R17) and1R28 SUGGESTION, no demotion note. v155 live retest still required; v154 immutable.

Cleanup: all4 allowlisted dummies closed unmerged after author/title/branch/SHA/job validation, each source branchGET404. Raw notes/jobs, manifest/local findings and cleanup receipts retained. Developer MRs were untouched. Organic monitor independently measuredv1540/7 at12:52:11.483508Z (web0/3,API0/4); prior v1530/6 remains a different snapshot. NO-GO and organic precision unmeasured.
