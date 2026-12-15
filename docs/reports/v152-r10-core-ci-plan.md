# Core R10 CI execution gap

The dedicated read-only audit on 15 December 2026 found the four core Python
regressions were NOT RUN in API PR #119 or web PR #125, despite successful checks.
This differs from the three local R10 tests in qa-agent-skills, now explicitly run
by review-regression.yml. Do not relabel the historical core jobs as test passes.

- API merge: 2c9ab3b4e9cf1c0fb5087fab693c85b4cac1fca1.
- Web merge: f6bf8a32cfeeecbadff31c1234c5a187775e4b9f.
- API PR check executes mvn clean compile -q. The release executes Maven install/deploy;
  no Python execution binding was found.
- Web PR executes npm ci, build, and an explicit npm test list that omits
  tests/test_r10_credential_precheck.py. The release builds/publishes without that suite.
- Six GitHub jobs and six consumer jobs were inspected. Consumer pipelines 17508 and
  17518 run reviewer/static/approval jobs, without the four-test Python suite.

## Core-only fix plan (OPEN, not applied by this PR)

Add a blocking Python regression job to each core repository on pull_request to main
and push to main. Install requests and execute tests/test_r10_credential_precheck.py
with verbose unittest output. Assert countTestCases() == 4 before execution; propagate
failure exit status. Retain the exact checkout SHA, all four method names, Ran 4 tests,
and OK in CI evidence. A failing synthetic assertion must fail the check in an isolated
branch. If publishing must wait for this suite, make release depend on this job; a
separate push workflow alone does not gate publishing.

Expected methods in CredentialPrecheckTest:

1. test_quoted_json_is_detected_without_exposing_the_literal
2. test_config_redaction_invalid_auth_and_comments_are_clean
3. test_allow_comment_applies_to_context_but_not_another_hunk
4. test_consumer_domain_has_ten_cards_including_full_policy

API evidence: https://github.com/peruri-qa/api-test-core/actions/runs/49322078797/job/151767855813
Web evidence: https://github.com/peruri-qa/web-test-core/actions/runs/49322144398/job/151768092896

The full job/SHA ledger and exact proposed workflow are preserved in the coordinator's
R10 CI execution audit mailbox report. This plan fulfills the core fix-plan deliverable;
implementation and a new successful core run remain OPEN. No core or developer MR is
modified here. Unmet consumer approvals remain separate from R10 execution.
