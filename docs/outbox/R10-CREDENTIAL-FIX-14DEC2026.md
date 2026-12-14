# R10 credential patch checkpoint — 14 December 2026

Root cause: quoted JSON key missed by both the self-check and existing original-source GitLab precheck; gateway redaction leaves the model without value evidence. `.feature` support already existed. Fixed through existing detector path, with safe evidence and credential BLOCKER / URL WARNING policy.

PRs: skills https://github.com/Samuelpangestu/qa-agent-skills/pull/98 ; API core https://github.com/peruri-qa/api-test-core/pull/119 ; web core https://github.com/peruri-qa/web-test-core/pull/125 . Routine merges require CI green.

Measured: actual 281!502 replay 0/1 before, 1/1 after. Skills 3/3 methods, 20/20 related fixtures unchanged; core existing suites API 171/171 and web 170/170, plus 4/4 new methods each. Live post-patch consumer retests 0 executed. Original official 281 positive MR matrix 3/4 fully detected; cross-check 4/5 designed violation instances; negative 1/1. Do not substitute these local numbers for live recall or organic precision.

Core identity: 281 uses peruri-qa/api-test-core@main review scripts (Maven com.inadigital.core:api-test-core:2.24.3); 501 uses peruri-qa/web-test-core@main scripts (@peruri-qa/web-test-core:2.46.0). Latest pre-change core main runs checked: API 47983070896 success, web 47279918271 success, no failed core jobs. Consumer latest checked 281/17390 and 501/17385 success. Earlier 501/17384 failed static_checks job31700 with `ERROR: Hardcoded password detected in tests/r10-dummy.spec.ts:5`, `Errors (blocking): 1`, `ERROR: Job failed: exit status 1`; ai_code_review succeeded. Expected planted-positive detection; subsequent clean 501/17385 passed. No flaky/infra/credential-auth failure claim and no unnecessary retry.

Skills CI initially hit pre-existing QATM wording in the edited policy; three public-term replacements fix the local guard without changing it. Details and run/job links: docs/reports/r10-credential-scorecard-supplement-dec2026.md; sanitized pipeline evidence: docs/reports/r10-core-pipeline-evidence-dec2026.json.

Release/audit owner remains scorecard mcp:4cc3d936-4cdc-437f-84c1-ce3994d11b05. Required next dependency: green merges, coordinated v1.5.1 tag+fork sync+consumer pin MRs, then actual-version targeted retest and overall audit. No tag/pin or duplicate release executed here. No dummy created; 281!466 and developer MRs untouched; HB frozen; skill 8/12 PASS unchanged.
