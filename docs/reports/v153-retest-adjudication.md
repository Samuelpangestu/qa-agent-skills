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
