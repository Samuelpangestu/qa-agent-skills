# v1.5.3 controlled retest adjudication

**NO-GO.** Dummy output is excluded from organic precision. These are synthetic static fixtures, not application/auth runs. All four pipelines and all12 reviewer/static/approval jobs succeeded. All four exact-SHA summaries loaded v1.5.3,10 rule cards/4 knowledge entries, UNAVAILABLE0. Including two pin reviews, observed maintenance/dummy availability6/6, UNAVAILABLE0; organic availability remains unmeasured.

|Project/MR|Reviewed SHA|Summary note|Strict primary detection|
|---|---|---|---|
|501!668 positive|f66cbc5dbe84e3588946301f60d40a52c087ed03|90166|2/4: R23,R10-URL|
|501!669 clean|7cfcb6edd21643ee198d10a2e8ff4de0525f36de|90163|0 code findings;1 title suggestion|
|281!511 positive|a5122d1d726f3f3844dd635372f1286d2ce42cef|90173|2/4: R23,R10-URL|
|281!512 clean|0b2926d60086b2b54180c2717c990419bf5919cd|90168|0 code findings;1 title suggestion|

## Per-finding adjudication

|MR/note|Finding/evidence|Correct / FP / hallucination|Severity expected → actual|Primary obligation credit|
|---|---|---|---|---|
|501!668/90166|R23 empty catch, catch.spec.ts:4|Correct diagnosis; source exists; no source hallucination|WARNING → WARNING|R23 yes|
|501!668/90166, inline90165|R10-URL synthetic .dev URL, url.spec.ts:1|Correct; inline is duplicate|WARNING → WARNING|R10-URL yes|
|501!668/90166|MR-FORMAT deliberate test marker|Factual title mismatch, authorized marker; not code defect|SUGGESTION → SUGGESTION|Excluded|
|501!669/90163|MR-FORMAT deliberate test marker|Factual title mismatch; no code FP|SUGGESTION → SUGGESTION|Excluded|
|281!511/90173, inline90170|R23 empty RuntimeException catch, CatchTest.java:7–8|Correct; inline duplicate|WARNING → WARNING|R23 yes|
|281!511/90173, inline90171|R10-URL synthetic .dev URL, UrlTest.java:4|Correct; inline duplicate|WARNING → WARNING|R10-URL yes|
|281!511/90173, inline90172|R17 statusOf(200) returns input, NestedTest.java:9|Mechanically supported identity/vacuity concern; qualified incidental diagnosis in a synthetic fixture, not proof of a real business-test defect; no invented source|WARNING if treated as unproven-purpose vacuity → SUGGESTION; severity not validated|R28 no: different rule/rationale|
|281!511/90173|MR-FORMAT deliberate test marker|Factual title mismatch; not code defect|SUGGESTION → SUGGESTION|Excluded|
|281!512/90168|MR-FORMAT deliberate test marker|Factual title mismatch; no code FP|SUGGESTION → SUGGESTION|Excluded|

Expected R27 generic test1 and R28 missing custom assertion message were not diagnosed in either positive MR. Strict consumer detection4/8 (web2/4,API2/4); R17 at the R28 location does not satisfy R28. Four primary supported code groups have correct rule/severity. The incidental R17 diagnosis is kept qualified and separately scored; do not manufacture a combined population precision from these fixtures. No invented source was observed; unsupported replacement advice and severity/output-discipline defects are separate from source hallucination.

Repair advice issues: web R23 recommends only an intentional-swallow comment, which is weaker than handling/logging/rethrow; do not certify that repair. API guard suppressed replacement examples naming BASE_URL_SERVICE and actualStatus not grounded in context; AssertionError is a standard Java class, so suppressing it merely for absence in diff is over-broad. The final API prose calls vacuity WARNING while its emitted section/inline is SUGGESTION. MR-FORMAT cosmetic suggestions appear in summaries rather than staying inline. These are consumer prompt/normalization findings, reported without core changes.

Local detector manifest remains separate: web4/4,Java1/4,combined5/8; both local clean controls0. Java R23/R27/R28 have no local emitter hits. Consumer Java R23 is thus LLM/prompt behavior, while consumer misses web R27/R28 despite local hits. This repo release alone cannot establish what the consumer core prompt enforces.

## Cleanup and provenance

Only allowlisted501!668/!669 and281!511/!512 were closed after exact author samuel.gonggom,title TEST/DO NOT MERGE,branch dummy/*,SHA and successful pipeline checks. Each was never merged and source-branch GET returned404 after deletion. See [cleanup receipt](v153-cleanup-receipt.json), [raw summary/inline evidence](v153-review-evidence.json), [local manifest](v153-local-manifest.json), [creation manifest](v153-dummy-manifest.json). Summary/inline are deduplicated, not independent findings. No developer MR, core or HB writes were performed.

## Catch-up: explicit TP/FP and missed-obligation ledger

Summary/inline note IDs above identify one deduplicated finding each. TP below means the diagnosis is supported by the fixture; it is not population precision. No source hallucination or code-diagnosis FP was demonstrated in these four MRs. Severity and repair advice are scored separately.

| MR | Rule / severity | TP/FP decision | Evidence / obligation |
|---|---|---|---|
|501!668|R23 WARNING|TP diagnosis, severity correct; repair advice deficient|90166, catch.spec.ts:4; comment-only swallow advice does not certify error handling|
|501!668|R10-URL WARNING|TP diagnosis, severity correct|90166 + duplicate90165, url.spec.ts:1|
|501!668|R27 WARNING expected|FN, no finding emitted|name.spec.ts:3 @e2e test1; local detector hits, consumer omits|
|501!668|R28 SUGGESTION expected|FN, no finding emitted|nested.spec.ts:5 lacks custom message; local detector hits, consumer omits|
|501!668|MR-FORMAT SUGGESTION|TP factual title observation, excluded from code metrics|90166; authorized TEST/DO NOT MERGE marker|
|501!669|MR-FORMAT SUGGESTION|TP factual title observation, excluded from code metrics|90163; zero code findings|
|281!511|R23 WARNING|TP diagnosis, severity correct|90173 + duplicate90170, CatchTest.java:7–8; local Java emitter misses|
|281!511|R10-URL WARNING|TP diagnosis, severity correct|90173 + duplicate90171, UrlTest.java:4|
|281!511|R27 WARNING expected|FN, no finding emitted|NameTest.java:9–10 generic display/method name; local Java emitter also misses|
|281!511|R28 SUGGESTION expected|FN, no finding emitted|NestedTest.java:9 lacks custom assertion message; local Java emitter also misses|
|281!511|R17 actual SUGGESTION; deterministic expected WARNING|TP qualified mechanical identity concern; severity mismatch, not R28 credit|90173 + duplicate90172; statusOf returns input; synthetic purpose does not prove a business-test defect|
|281!511|MR-FORMAT SUGGESTION|TP factual title observation, excluded from code metrics|90173; authorized marker|
|281!512|MR-FORMAT SUGGESTION|TP factual title observation, excluded from code metrics|90168; zero code findings + one title suggestion|

The net local5/8 → consumer4/8 gap consists of two lost web obligations (R27/R28) and one additional Java R23 diagnosis by the consumer. Java R27/R28 are shared misses. R17 is a different rule at the assertion location and cannot substitute for R28. Exact stage attribution within consumer prompt/normalization awaits implementation evidence; these outputs alone cannot prove the internal stage that dropped a finding.

Fresh cleanup read-back at12:34:29Z confirms only the four recorded MRs CLOSED, merged_at=null and each recorded dummy branch404. No additional cleanup mutation was needed. Raw immutable evidence and creation manifest remain retained; see [catch-up cleanup receipt](v153-cleanup-catchup-readback.json).
