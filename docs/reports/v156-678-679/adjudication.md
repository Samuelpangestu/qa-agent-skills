# v1.5.6 adjudication !678 / !679, 16 December 2026

Evaluator Codex/T3; Samuel has not validated PASS. Verdict **provisional NO-GO**. Gate condition remains score >=90 AND every gate proven. This report supersedes inherited current-head totals, not historical v1.5.5 adjudications.

## Provenance and counting

Live read at 2026-12-16T14:46:22.540750+00:00. !678 head `722ac2a32b01e768ea2da81d04684b11694e3067`, summary **90894**, v1.5.6. !679 head `7bf3951e1e1f9fd75d505c60f8f1e20c5ed481e7`, summary **90798**, v1.5.6. Both exact full-SHA markers match live head. Notes pagination terminated at 28/40 rows; current-open lists 8/4 rows, below page size100. Coverage collection paginated each MR's notes. Each finding source was read from the Git object at its exact head, with content hashes and excerpts retained in [ledger.json](ledger.json).

Denominator = unique findings in the selected latest summary only. Sixty emitted rows: 53 TP, 5 FP, 2 explicit enhancement suggestions excluded as advice. Inline history is a separate channel and contributes zero additional observations. Cosmetic rule findings remain valid TPs. FP=unsupported defect inference; hallucination=fabricated source/artifact; stale=wrong-head evidence. All five FPs here are inference failures, not fabricated artifacts. The summary's unsupported claim that execution evidence was updated is recorded separately as evidence-gate misinformation and a missed BLOCKER, not a 61st code finding.

Historical !679 summary90379 at69ad9767 remains ELIGIBLE v1.5.5; it is not the current numerator. Prior delta audit incorrectly carried v1.5.5 metadata and totals22/23 into7bf3951e. Neither those totals nor !678's old58-row /37-R28 /R29-FP lifecycle ledger describes the current summaries: !678 now has40 R28 and no R29 emission; !679 has16 emitted rows. v1.5.5, controlled dummy, local replay and these organic summaries remain separate strata.

## Recomputed metrics

| Metric | !678 | !679 | Two-summary organic stratum |
|---|---|---|---|
| Emitted |44|16|60|
| Rule precision |42/(42+2)=95.45%|11/(11+3)=78.57%|53/58=91.38%|
| Known-gold detection |42/(42+1)=97.67%|11/(11+2)=84.62%|53/56=94.64%|
| Missed |1/43=2.33%|2/13=15.38%|3/56=5.36%; **2 BLOCKER**|
| Severity of supported emitted findings |42/42=100%|10/11=90.91%|52/53=98.11%|
| Excluded enhancement advice |0|2|2|
| Hallucinated / stale |0/0|0/0|0/0|
| Exact-head summary coverage in requested pair |1/1|1/1|2/2=100% selected subset|

Detection and missed rates use the bounded independently adjudicated known-gold set, not a claim of exhaustive semantic recall. Severity excludes FPs and missed findings; correct emitted severity cannot hide missed BLOCKERs. A screenshot Pass claim is not a proven current-head execution failure.

## Finding adjudication

### !678

| ID | Source | Actual → expected | Adjudication | Evidence / reason |
|---|---|---|---|---|
|678-S01|src/main/fixtures/peruri-code/niti/listProductOverride.ts:138|WARNING → WARNING|TP|Guard only logs, then dereferences/returns absent optional value; expected WARNING for ineffective guard (R17/R23), not generic CODE-QUALITY default.|
|678-S02|src/main/fixtures/peruri-code/multiTenant/multiTenantPetaSebaranFixtures.ts:196|WARNING → WARNING|TP|Guard only logs, then dereferences/returns absent optional value; expected WARNING for ineffective guard (R17/R23), not generic CODE-QUALITY default.|
|678-S03|src/main/fixtures/peruri-code/niti/listProductOverride.ts:207|WARNING → no proven violation|FP|Only expect(...first()).toBeEnabled(), no action call. R15 action-locator allegation unsupported; separate resolved filter.ts L02 is not reopened.|
|678-S04|src/main/fixtures/peruri-code/niti/listProductOverride.ts:242|WARNING → SUGGESTION|FP|No schema file exists in exact-head tree; R24 WARNING prerequisite absent. Schema enhancement advice alone cannot justify emitted WARNING.|
|678-S05|src/main/fixtures/peruri-code/helper/filter.ts:330|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S06|src/main/fixtures/peruri-code/helper/filter.ts:334|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S07|src/main/fixtures/peruri-code/helper/filter.ts:335|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S08|src/main/fixtures/peruri-code/helper/filter.ts:346|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S09|src/main/fixtures/peruri-code/helper/filter.ts:363|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S10|src/main/fixtures/peruri-code/helper/filter.ts:367|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S11|src/main/fixtures/peruri-code/helper/filter.ts:375|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S12|src/main/fixtures/peruri-code/helper/filter.ts:380|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S13|src/main/fixtures/peruri-code/multiTenant/multiTenantListProductFixtures.ts:124|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S14|src/main/fixtures/peruri-code/multiTenant/multiTenantPetaSebaranFixtures.ts:231|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S15|src/main/fixtures/peruri-code/multiTenant/multiTenantPetaSebaranFixtures.ts:262|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S16|src/main/fixtures/peruri-code/niti/listProductOverride.ts:116|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S17|src/main/fixtures/peruri-code/niti/listProductOverride.ts:117|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S18|src/main/fixtures/peruri-code/niti/listProductOverride.ts:122|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S19|src/main/fixtures/peruri-code/niti/listProductOverride.ts:162|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S20|src/main/fixtures/peruri-code/niti/listProductOverride.ts:180|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S21|src/main/fixtures/peruri-code/niti/listProductOverride.ts:186|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S22|src/main/fixtures/peruri-code/niti/listProductOverride.ts:193|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S23|src/main/fixtures/peruri-code/niti/listProductOverride.ts:205|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S24|src/main/fixtures/peruri-code/niti/listProductOverride.ts:206|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S25|src/main/fixtures/peruri-code/niti/listProductOverride.ts:211|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S26|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:27|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S27|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:28|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S28|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:29|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S29|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:36|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S30|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:37|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S31|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:41|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S32|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:55|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S33|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:60|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S34|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-date.spec.ts:61|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S35|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-product-specification.spec.ts:19|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S36|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-product-specification.spec.ts:20|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S37|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-product-specification.spec.ts:36|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S38|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-product-specification.spec.ts:49|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S39|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-product-specification.spec.ts:50|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S40|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-product-specification.spec.ts:51|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S41|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-status.spec.ts:20|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S42|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-filter-list-product-by-status.spec.ts:32|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S43|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-search-list-product.spec.ts:35|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|678-S44|tests/speed/inadigital/peruri-code/niti/list-product/user-successfully-search-list-product.spec.ts:44|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|

### !679

| ID | Source | Actual → expected | Adjudication | Evidence / reason |
|---|---|---|---|---|
|679-S01|src/main/fixtures/digidoc-neo/api/renewal/RenewalFlow.ts:53|WARNING → WARNING|TP|R18: page-wide default timeouts changed inside helper without restoration.|
|679-S02|src/main/fixtures/digidoc-neo/renewal/RenewalFlow.ts:26|WARNING → SUGGESTION|TP|Factual PascalCase inconsistency is cosmetic R7 naming, no concrete functional impact; WARNING overstated.|
|679-S03|tests/speed/inadigital/cots/automationportal/digidoc-neo/rejected-renewal.spec.ts:8|WARNING → no proven violation|FP|Helper expectRenewalHeaderAppear asserts header state; executeRejectedRenewalFlow asserts currentStep and email helper validates value. Absence of local expect does not prove vacuity.|
|679-S04|tests/speed/inadigital/cots/automationportal/digidoc-neo/rejected-renewal.spec.ts:37|WARNING → no proven violation|FP|Helper expectRenewalHeaderAppear asserts header state; executeRejectedRenewalFlow asserts currentStep and email helper validates value. Absence of local expect does not prove vacuity.|
|679-S05|src/main/fixtures/digidoc-neo/api/renewal/RenewalFlow.ts:59|SUGGESTION → SUGGESTION|TP|Factual Digidioc typo persists in default literal, cosmetic R7.|
|679-S06|tests/speed/inadigital/cots/automationportal/digidoc-neo/rejected-renewal.spec.ts:8|SUGGESTION → SUGGESTION|EXCLUDED_ADVICE|Parameterization / preferred role locator advice; no concrete DRY defect or verified DOM role contract.|
|679-S07|tests/speed/inadigital/cots/automationportal/digidoc-neo/signin-document.spec.ts:41|SUGGESTION → SUGGESTION|EXCLUDED_ADVICE|Parameterization / preferred role locator advice; no concrete DRY defect or verified DOM role contract.|
|679-S08|src/main/fixtures/digidoc-neo/api/renewal/RenewalFlow.ts:3|SUGGESTION → no proven violation|FP|CitizenshipCaCore imported as Citizenship and used at line19; alias is not unused.|
|679-S09|src/main/fixtures/digidoc-neo/registration/RegistrationStep.ts:98|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|679-S10|src/main/fixtures/digidoc-neo/registration/RegistrationStep.ts:99|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|679-S11|tests/speed/inadigital/cots/automationportal/digidoc-neo/signin-document.spec.ts:19|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|679-S12|tests/speed/inadigital/cots/automationportal/digidoc-neo/signin-document.spec.ts:34|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|679-S13|tests/speed/inadigital/cots/automationportal/digidoc-neo/signin-document.spec.ts:39|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|679-S14|tests/speed/inadigital/cots/automationportal/digidoc-neo/signin-document.spec.ts:46|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|679-S15|tests/speed/inadigital/cots/automationportal/digidoc-neo/signin-document.spec.ts:52|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|
|679-S16|tests/speed/inadigital/cots/automationportal/digidoc-neo/signin-document.spec.ts:53|SUGGESTION → SUGGESTION|TP|Exact-head assertion has no custom failure message.|

## Independent gold findings and lifecycle

- !678 F01 R3/R14 BLOCKER is **missed by90894**. Description has one screenshot image but no command/testedSHA/branch binding or proven post-head rerun. The four named TC Pass /15Dec screenshot context belongs to !679; do not copy it to !678.
- !678 F05 regression is **detected** by90894-S01: exact-head logger.error at138 continues to filterDef.accessibleName at141. Earlier audit anchors136 shifted. S02 separately detects the optional variant return guard failure at192–196. Both expected WARNING. Empty catches now log context (positive change). L02 action-locator .first() removal in filter.ts remains resolved. S03 atlistProductOverride.ts:207 is a different assertion-only locator and is FP; do not reopen L02.
- !679 F01 R3/R14 BLOCKER is **missed by90798**. Four TC Pass claims and15Dec screenshot filenames exist, but command/testedSHA/branch binding and current-head rerun evidence do not. No new screenshot decoding or runtime execution is claimed.
- !679 F03 WARNING is **missed by90798**: reasonValue:string is fed unescaped into new RegExp at62–65. Literal `[` throws SyntaxError; `test.value` matches `testXvalue`. This is input correctness, not a proven security exploit.
- !679 F02 hardcoded-pattern concern is resolved as stated; dynamic input now creates F03. F04 differing default strings remains **non-rule SUGGESTION/advice**, not a proven defect: unanchored fallback matches the `other: ` prefix correctly. It receives no TP/FN credit. No invented fourth missed finding.
- Prior claims “missed none” describe the delta author's search, not model recall: both model summaries omit F01, and90798 also omits F03. Two missing-approval workflow statuses are excluded from code precision.

## Gates and progress toward confidence

| Gate | Current proof | Result |
|---|---|---|
| Availability100% |2/2 selected summaries AVAILABLE; current-open exact-head3/12|Subset PASS; population not certified|
| Precision >=95% |53/58=91.38%|FAIL; short3.62 percentage points|
| Detection >=95% |Known gold53/56=94.64%; controlled primary7/8=87.5%, separate|FAIL; organic short0.36pp, controlled short7.5pp|
| Severity100% |52/53=98.11%; cosmetic naming over-WARNING|FAIL; short1.89pp; missed severity also open|
| Missed <=10%, no missed BLOCKER |3/56=5.36%, two missed BLOCKER|FAIL despite numeric rate|
| Coverage >=95% |Current-open3/12=25%;5013/8,2810/4|FAIL; short70pp; historical population union not certified|
| Composite >=90 AND all gates |Numeric composite **N/A**, exhaustive population/gold/component certification absent|NOT PROVEN; NO-GO|

**Progress-to-confidence percentage: N/A, not0% or an invented composite.** Measured quality percentages above are component observations, not a percentage of completion toward Samuel's confidence. No certified release composite is derivable from this two-MR stratum. Earlier `<90` wording is a decision placeholder, not a computed score. Current organic audited n=2 here (58 counted rule findings), not fresh n=0; !685 has a newer head93261146/summary91038 and is coverage-only, not imported from its old629e308a audit. The [current-open inventory](current-open-coverage.json) is not the required all-state updated-after + open-at-pin union, so it cannot certify release coverage. Controlled7/8 detection remains unchanged; dummy/replay not rerun.

Developer pipelines17640/17624 both failed at snapshot; failure causes are not inferred here. Approvals/readiness and current-head execution evidence remain unproven. No developer MR, job, comment, tag, pin, release, dummy or HB was changed; no credential values collected. This docs-only PR may merge on green checks without changing NO-GO.
