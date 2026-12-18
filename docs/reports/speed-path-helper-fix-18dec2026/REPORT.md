# SPEED-PATH helper/fixture scope fix

Samuel21:03 approved this narrow fix. Separate branches from draftPR200; PR200 unchanged.

Detector applies scenario layout to files defining Speed tests, not imported helper/fixture exports, page objects or config. Helper-only exports retain valid support paths even if existing suffix is .spec.ts. Test scenario with wrong directory or .ts suffix remains WARNING; severity unchanged. Comments/example strings do not establish executable scenarios for SPEED-PATH. Other detectors continue scanning support files.

Measured five support controls: SPEED-PATH5before ->0after. Unsafehelper and fixture each retain R10-CRED BLOCKER and R23 WARNING. Six new regression methods pass; full phase3121/121 (115existing+6new), monitor13/13, batch5/5; boundedlab31/31positives and negativecontrol0. Historicalnegative12/16have findings, not claimed allFP. Evidence regex3TP0FN0FP6TN. WebcorePython197discovered, suiteexit0; npm/build receipt follows.

Skills ai-review-compliance1.1.2 and qa-web-automation-peruri1.0.2 state ownership, path scope and shared-helper execution evidence. Webcore prompt gets matching clarification. APIcore mainad7a43f inspected: normalizes through shared versioned detector, no separate Speedpath policy; no speculative APIcore change. Existing pinnedv1.5.19 will remain immutable; this is not a new pinned consumer rollout or LLM efficacy claim.

Flow/standard escalation: baseline and fixed replay both emit R17/R4 from comment/string examples in fixture. Those otherdetectors are explicitly outofscope and unchanged (full percase before/after in scope-measurement.json). Pingu notified; merge held for Samuel disposition under the requested exception. Continue preparing tested PRs; no broader detector/severity repair.

PR/check/Confluence links and publication status follow. No GitLab dummy required; regression fixtures only, no remote cleanup or developer/HB/protected changes.

Web core npmci/preparebuild exit0 (275packages); npmtest exit0,71.43seconds. Full output: web-core-npm-test-output.txt. No live model call or new consumer pin/tag; prompt efficacy remains unmeasured.

PRs: https://github.com/Samuelpangestu/qa-agent-skills/pull/201 and https://github.com/peruri-qa/web-test-core/pull/128. Both draft; merge held for independent baseline R17/R4 example-text gap, Pingu notified. CorePR128 atceea969: pr-checks/r10-regression success; AI review skipped on draft (not an LLM efficacy pass).

Confluence published proposed scope with full read-back: Peruri1315143769v16 and parent1315242094v44. Prior visible text/local IDs preserved; confluence-readback.json. No live pinned rollout or final skillvalidation claim.
