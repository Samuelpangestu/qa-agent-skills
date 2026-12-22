# v1.5.1 continuation and reconciliation — 22 December 2026

Verdict **NO-GO**. Evaluator: Codex; Samuel validation is absent. This batch resumes the stored ledger; it does not restart sampling. The supplied old T3 thread identifier returned thread_not_found; the current environment lists no linked environments. Local shard reports, inventories and receipts remain available. No usage-limit failure occurred in this batch.

## Adjudication and denominator repair

The 16 December closure exists, but its TP13/FP5 aggregate cannot be reconstructed from its source shards. Do not certify 13/18=72.22% as final precision. Latest summaries A9+B4+C3 total16: TP6+2+2=10, FP2+2+1=5, non-rule1. Rule-only diagnostic upper bound is10/15=66.67%; supported-core share10/16=62.50%. Qualified and partly incorrect recommendations remain caveats; neither is a clean final precision metric.

| Previous pending issue | Recovered adjudication | Limit |
|---|---|---|
| 501!657 note89951 Markdown underscores | FP as identifier-typo claim; rendered emphasis, not a code identifier | No original-description snapshot; do not assert historical description immutability |
| 501!659 note89971 root config | FP; exact4401f03d baseUrl plus config/index.ts export ./timeouts supports import | No relocation defect established |
| 501!659 timeout advice | Non-rule conditional education, excluded from TP | Actual failing step remains unknown; hypothetical timeout failure is not adjudicated TP |
| 281!506 note90071 exception logging | FP; exact dependency release7cbffea0 forwards Throwable to Log4j and caller returns false for recovery | Independently reread release LoggerManager source in this batch |
| 281!506 note90071 assertion group | TP supported concern; SUGGESTION→WARNING at least for successful decode | Status-only 200 does not prove decode success; error-body recommendation cannot be imposed on positive200; exact contract fields unverified |

!647 is outside created-after-pin cohort and remains supplementary. Its latest TP1 plus three distinct inline findings TP1/FP2 would add4 groups to the latest rule-only15, giving a **separate** diagnostic12/19=63.16%. This is not full historical lifecycle precision: historical imports, note90052 and historical tag finding are not silently folded into it. Inline copies of summary issues do not create new groups. The old16Dec TP13/FP5 tally omitted these distinctions. No revised certified lifecycle numerator/denominator is asserted.

## Lifecycle and live read

[Bounded refresh](../reports/v151-resume-22dec2026-live.json) fetched both MRs and all discussion pages once, retaining metadata only. 501!663 is merged at9671bcce; current summary90133 explicitly binds full SHA and v1.5.1. Historical90054→90098 at6ad98ecc remains supersession history, not the current note. 281!506 is open at a65b60fc, summary92059 v1.5.1 at matching full SHA. These newer reviews do not retroactively count as v1.5.2 reviews.

281!506 note90021 position remains dcfd2796 and is now resolved=true, with replies90057/90076. At original SHA it was a valid policy BLOCKER; it was fixed at2474f934. The earlier unresolved retention gap is historical and must not be described as still open. Notes90023/90024 are also resolved; resolution alone does not establish assertion fixes. Findings at2474f934 are historical, not automatically current at a65b60fc. No developer note, discussion, branch or MR was changed.

## FN, schema and security

Preserve six previously confirmed missed groups: !659 missing TC.040 evidence BLOCKER; !506 cold-login token propagation BLOCKER; !506 unused logout schema, wrong missing-auth stimulus and cache-only login validation WARNING; !647 OTP cutoff ordering WARNING. These are historical reviewed-SHA findings, not a claim about today's heads. Final exhaustive gold-set size and final FN rate remain unknown. Two missed BLOCKER groups suffice to fail the gate.

Recovered raw-feature inspection covers3 large new files,2866 lines,140 Scenario/Scenario Outline; six feature files total149 scenario declarations. Empty textual API diffs do not establish pre-existing content. Existing shard inspected14 text files plus identified5 binary assets; binary visual audit and expanded execution coverage are not certified. The old closure's “full audit done” wording overstates these limits.

Security source-policy check: at2474f934 ProjectClient.java:417 logs up to20 characters from cachedJwt; CoreSteps.java:67 logs the first50 characters of formatted Authorization JSON. Exact dependency LoggerManager2.28.0 forwards info strings unchanged and DEBUG configuration enables INFO; disabling Apache wire logging does not sanitize application logging. No credential values, JWTs or live logs were read or retained. At immutable471e2c2, security-privacy/data-protection.md:318–320 requires masking; severity:556–557 distinguishes sensitive-data logging BLOCKER from incomplete masking WARNING. R10-CRED addresses source credential literals, so it cannot automatically label these runtime prefixes. Prefix sensitivity and security-rule applicability to this automation audit remain an explicit adjudication item for Pingu/Samuel; no new standard, severity mapping or additional missed BLOCKER is invented. This is a source-level concern, not proof of live disclosure.

## Measured gates

| Gate | Evidence numerator/denominator | Status |
|---|---|---|
| Availability100% | Historical initial10/10; expanded attempts11/11 | Historical observed attempts only; no current universal claim |
| Precision≥95% | Latest rule diagnostic upper bound10/15=66.67% | FAIL; full lifecycle not certified |
| Lab≥95% full round | Fresh immutable bounded replay27/31=87.10% | FAIL; full semantic consumer round incomplete |
| Severity100% | A6/6, B2/2 latest, C0/2 | FAIL; no FP counted severity-correct |
| Missed≤10%, no missed BLOCKER | Historical6 confirmed missed, including2 BLOCKER; exhaustive denominator unknown | FAIL on missed BLOCKER; rate unmeasured |
| Coverage≥95% | Historical supplementary broad11/18, activity11/15, diff11/14 | FAIL; explicitly separate cohorts |
| v1.5.2 mandatory coverage | Frozen snapshot0/6=0%:5010/2,2810/4 | FAIL; offline replay, not22Dec discovery |
| Composite≥90 AND all gates | Not computable from complete certified inputs | UNVERIFIED; cannot grant GO |

v1.5.2 inventory explicitly lists501!647,!663 and281!452,!453,!458,!506, including eligible MRs without reviews. Dummies/pins are excluded in the saved discovery. Replaying review_coverage.measure reproduces0/6 with exact fullSHA plus rules_ref matching; the historical501!663 inventory binds later90124/c6196039 against head9671bcce, not90054 or90098. This inventory is dated15Dec11:42UTC and cannot certify current candidate discovery or current complete inline coverage. Its empty findings arrays mean metadata-only, not zero defects. Current six-MR eligibility cannot be inferred from two live MR reads.

Fresh [immutable lab result](../reports/v151-resume-22dec2026-lab.json) reruns every31 obligation in the existing manifest:27 detected,4 missed; R28 supplied-message control1/1 FP;11/16 declared-clean fixtures emit findings, not all adjudicated FP. Historical consumer8/9 and auto-trigger2/2 remain historical; no new trigger or consumer round was run. Full semantic review needs an authorized provider-configured execution surface that does not write developer MRs or mutate HB. None was established by this batch; no dummy MR was created to bypass that constraint.

## Reproducibility repair and validation

The lab runner compared the literal target string to471e2c2, incorrectly expecting R23 instead of R11 when passed the same commit's full SHA. Before repair fullSHA26/31; abbreviatedSHA27/31. It now resolves commit identity before selecting the immutable baseline expectation. Regression compares manifest, source hash, findings and results between both refs; both now27/31 with the original R28 FP preserved. Detector and historical policy remain unchanged. This is a routine measurement bug fix, not a standard/flow change.

Local phase3 regression149/149 passes. Current-code bounded lab31/31 and supplied-message control0 findings pass, but are **not** substituted for v1.5.1. Internal-content check passes. CI/PR final status is recorded in the publication receipt.

Confluence page1315766275 read-back via local samuelpgt-tools helper returns version44, timestamp2026-12-18T14:43:10.893Z, snapshot v:44. [Receipt](../reports/v151-resume-22dec2026-confluence.json) verifies metadata, not full body parity or publication of this batch. SSH and HTTPS raw fork-ref reads failed; Paginated branches/tags API fallback also failed. Both failure receipts are retained; no fork parity is claimed.

HB fully frozen;281!466 untouched; PR200 not changed; R17/R4 order-fixture backlog untouched; v1.5.19/20/21 not retagged; parent dirty files preserved in their original checkout. Remaining work is explicit: exhaustive FN/security/schema adjudication, current complete v1.5.2 discovery, full semantic consumer lab, full Confluence content parity, full raw-ref fork parity where access permits, and Samuel validation. This batch closes neither audit_complete nor GO.
