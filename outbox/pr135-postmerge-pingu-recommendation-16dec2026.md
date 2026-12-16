# PR135 post-merge verification, 16 December 2026

Recommendation: provisional NO-GO before release. Live current consumer 8/8 is UNVERIFIED; no gate pass is asserted.

PR135 merge SHA read-back: `493869259d5c7208be8253283ebba95c33ef76cd`, exactly origin/main at verification. Main Branch Guardrail, Review detector regressions and Sync peruri-qa fork Actions all completed successfully at that SHA. Read-only GitHub origin/fork comparison matched all 142 advertised head/tag refs, including peeled tags. The configured peruri-qa remote is GitLab and returned permission/not-found; the Actions fork comparison used https://github.com/peruri-qa/qa-agent-skills.git instead.

Actual current detector and empty-model-response normalizer replay: 7/8 primary obligations each. Web R10-URL/R23/R27/R28: 4/4; Java R10-URL/R27/R28: 3/4, Java R23 empty catch missed. Java R27 anchors line8 @Test, with @DisplayName at9 and method at10 in the same test. Both clean controls emit zero detector and normalizer findings. Actual core guard imported read-only from local web-test-core; path/hash recorded, no live core revision claim. Historical consumer remains a separate 7/8 observation with Java R27 missed; these complementary observations must not be added into an invented 8/8 result.

The existing dualrun harness renders prompts only. Actual consumer pipeline requires GITHUB_TOKEN, GITLAB_TOKEN, AI_API_KEY, AI_BASE_URL and AI_MODEL, provider inference, MR context and publication. Credentials and MR mutations are outside this authorization. No model inference or consumer pipeline ran. Existing controlled MRs were not reopened/recreated. No developer MR, HB, core, tag, release or pin mutation.

Both existing R4 defects reproduced: test-clean-catch-handling.spec.ts:6 and test-clean-first-usage.spec.ts:6 emit WARNING for missing execution tags. Evidence is the exact untagged test title (machine report retains text). Missing tags are factual; contract/registry context is absent. Existing adjudication expects SUGGESTION without proven contract, BLOCKER with proven contract. Both unsupported WARNING/context defects remain OPEN; the fixtures are clean for their R11/R15 purpose, not globally clean.

Validation: 58 phase3 tests pass; bounded lab31/31, clean-message control0, R10 regression exit0. These results do not certify live consumer or organic quality gates.

Before release: obtain authorization for an exact-current real consumer model run covering all8 primary obligations and both clean controls, then measure without combining historical denominators; resolve or explicitly adjudicate both R4 context/severity defects. Parent dirty workspace preserved; no external Pingu message sent.

Full hashes, refs, Actions URLs, per-file output, severity and evidence: [machine evidence](../docs/reports/pr135-postmerge-verification-16dec2026.json).
