# R10 credential patch checkpoint — 14 December 2026

Root cause: quoted JSON key missed by both the self-check and existing original-source GitLab precheck; gateway redaction leaves the model without value evidence. `.feature` support already existed. Fixed through existing detector path, with safe evidence and credential BLOCKER / URL WARNING policy.

PRs: skills https://github.com/Samuelpangestu/qa-agent-skills/pull/98 ; API core https://github.com/peruri-qa/api-test-core/pull/119 ; web core https://github.com/peruri-qa/web-test-core/pull/125 . Routine merges require CI green.

Measured: actual 281!502 replay 0/1 before, 1/1 after. Skills 3/3 methods, 20/20 related fixtures unchanged; core existing suites API 171/171 and web 170/170, plus 4/4 new methods each. Live post-patch consumer retests 0 executed. Original official 281 positive MR matrix 3/4 fully detected; cross-check 4/5 designed violation instances; negative 1/1. Do not substitute these local numbers for live recall or organic precision.

Core identity: 281 uses peruri-qa/api-test-core@main review scripts (Maven com.inadigital.core:api-test-core:2.24.3); 501 uses peruri-qa/web-test-core@main scripts (@peruri-qa/web-test-core:2.46.0). Latest pre-change core main runs checked: API 47983070896 success, web 47279918271 success, no failed core jobs. Consumer latest checked 281/17390 and 501/17385 success. Earlier 501/17384 failed static_checks job31700 with `ERROR: Hardcoded password detected in tests/r10-dummy.spec.ts:5`, `Errors (blocking): 1`, `ERROR: Job failed: exit status 1`; ai_code_review succeeded. Expected planted-positive detection; subsequent clean 501/17385 passed. No flaky/infra/credential-auth failure claim and no unnecessary retry.

Skills CI initially hit pre-existing QATM wording in the edited policy; three public-term replacements fix the local guard without changing it. Details and run/job links: docs/reports/r10-credential-scorecard-supplement-dec2026.md; sanitized pipeline evidence: docs/reports/r10-core-pipeline-evidence-dec2026.json.

Release/audit owner remains scorecard mcp:4cc3d936-4cdc-437f-84c1-ce3994d11b05. Required next dependency: green merges, coordinated v1.5.1 tag+fork sync+consumer pin MRs, then actual-version targeted retest and overall audit. No tag/pin or duplicate release executed here. No dummy created; 281!466 and developer MRs untouched; HB frozen; skill 10/12 PASS / 2 HOLD (corrected from stale 8/12/4).

## Merged checkpoint — 14 December 2026, 22:33 WIB

All three routine PRs merged after green checks: skills PR98 at `471e2c29935419257cbbd5030e445eb1007f127a`, API core PR119 at `2c9ab3b4e9cf1c0fb5087fab693c85b4cac1fca1`, web core PR125 at `f6bf8a32cfeeecbadff31c1234c5a187775e4b9f`.

Latest post-merge peruri-qa/api-test-core pipeline [49322784456](https://github.com/peruri-qa/api-test-core/actions/runs/49322784456): completed / success; failed jobs: none observed.

Latest post-merge peruri-qa/web-test-core pipeline [49322811262](https://github.com/peruri-qa/web-test-core/actions/runs/49322811262): completed / success; failed jobs: none observed.

Core automated reviews incorrectly called `previous_added` unused; the allow-pattern check reads it on the next added line, and the context/hunk regression verifies that behavior. The false-positive cleanup recommendation was not applied. No change to that review flow is included.

At this checkpoint v1.5.1 is absent upstream and the fork main still resolves to `2104fb95bf4be732a195912d1b4950fab37fa576`; no completed release or consumer retest is claimed. The next step stays with the scorecard release owner. Consumer main pin MRs, ten-card/zero-UNAVAILABLE live availability and actual-version positive/negative retests remain required.
