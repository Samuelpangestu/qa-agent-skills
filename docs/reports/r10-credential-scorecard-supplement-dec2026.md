# R10 credential fix and core pipeline evidence — 14 December 2026

Status: local patch verified; release and post-release consumer retest pending. This supplement supplies evidence to the scorecard owner; it does not replace the overall scorecard or its organic audit.

## Root cause and patch

281!502 used a quoted JSON password key in a Gherkin request body. Replaying that actual diff against the baseline self-check produced zero credential findings. The existing GitLab core precheck also matched assignment syntax rather than quoted JSON keys; `.feature` is already a supported extension. The review explicitly says the gateway concealed the value. Redaction alone must remain insufficient evidence.

The self-check now emits R10-CRED/BLOCKER and R10-URL/WARNING. Both core GitLab prechecks inspect the original added lines and provide only field name, file, line and literal classification to the model, with no credential value. Config references, redaction markers, invalid-auth values, comment lines and existing allow markers remain excluded. Allow-marker context resets at diff hunk boundaries. The fetched full policy distinguishes credential BLOCKER from URL WARNING and allows original-source static evidence after gateway redaction.

Relevant security indexes bring the API domain to nine indexed cards plus full policy and web to nine plus full policy. A local count is not proof of successful remote fetching.

- Skills patch: https://github.com/Samuelpangestu/qa-agent-skills/pull/98
- API core patch: https://github.com/peruri-qa/api-test-core/pull/119
- Web core patch: https://github.com/peruri-qa/web-test-core/pull/125

## Measured results and denominators

Do not combine a local replay with a live consumer review, or count a partially detected MR as fully passing.

| Measurement | Numerator / denominator | Interpretation |
|---|---|---|
| Original 281 official positive MR matrix | 3 / 4 fully detected positive MRs | R10 MR was partial; R27/R28/R29 were detected |
| Original 281 cross-check, designed violation instances | 4 / 5 | R27/R28/R29/R10-URL detected; R10-CRED missed |
| Original 281 negative control | 1 / 1 clean MR | From prior verified 281 handoff; this is not a fresh patch retest |
| Actual 281!502 local credential replay, before patch | 0 / 1 credential | Original diff read privately; no value printed in report |
| Actual 281!502 local credential replay, after patch | 1 / 1 credential | R10-CRED/BLOCKER; not a live AI review result |
| Skills regression methods | 3 / 3 | Quoted keys/assignments, exclusions, severity and safe evidence |
| Related skills fixture comparison | 20 / 20 unchanged finding sets | Compared against origin/main; R10 subtype IDs normalized for comparison |
| API existing AI review regression methods | 171 / 171 | Before the subsequent test-only domain clarification |
| Web existing AI review regression methods | 170 / 170 | Before the subsequent test-only domain clarification |
| New API precheck regression methods | 4 / 4 | Rerun after test clarification |
| New web precheck regression methods | 4 / 4 | Rerun after test clarification |
| New live consumer positive/negative retests | 0 executed | Pending coordinated release; no projected detection or precision |
| v1.5.1 availability | 0 reviewed consumer runs | No availability PASS claimed |

The 20-file fixture comparison preserves pre-existing findings; it does not mean every negative fixture was clean. No new organic audit was performed. The overall score, precision and final GO/NO-GO remain owned by the canonical scorecard thread.

## Core identity from consumer evidence

Consumer 281 `.gitlab-ci.yml` downloads the reviewer, prompt, config and rules loader from **peruri-qa/api-test-core@main**. Its Maven dependency is **com.inadigital.core:api-test-core:2.24.3**. Consumer 501 downloads the same review components from **peruri-qa/web-test-core@main** and declares **@peruri-qa/web-test-core:2.46.0**. Package versions and review-script main refs are separate dependencies.

Latest core main workflows checked before this patch:

| Repository / workflow | Run and head | Result | Failed job / error | Action |
|---|---|---|---|---|
| peruri-qa/api-test-core / Release & Deploy | https://github.com/peruri-qa/api-test-core/actions/runs/47983070896 ; 6cd99f25a40131f682d339c6d71829f908cbfe5d | success | None | No retry necessary; separate R10 detector patch in PR119 |
| peruri-qa/web-test-core / Release and Publish | https://github.com/peruri-qa/web-test-core/actions/runs/47279918271 ; 78f787964b22c8102e6f488d4073f813a33334d0 | success | None | No retry necessary; separate R10 detector patch in PR125 |

Consumer pipeline comparison:

- 281 last checked run https://git.inadigital.co.id/qa/api-test-automation/-/pipelines/17390: success.
- 501 last checked run https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/pipelines/17385 (clean !652): success; `ai_code_review`, `static_checks`, `approval_gate` all success.
- Earlier 501 positive R10 !651 run https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/pipelines/17384: failed `static_checks` job 31700; `ai_code_review` job 31699 succeeded. Exact safe diagnostic: `ERROR: Hardcoded password detected in tests/r10-dummy.spec.ts:5`; `Errors (blocking): 1`; final `ERROR: Job failed: exit status 1`. The log points at the deliberately planted literal in the positive fixture. The speed-check diagnostics state that other blocking findings are in unchanged files and are only a warning here. This is expected test-input rejection, not evidence of a core/pin/rules regression, flaky runner, or authentication failure. Comparison with the subsequent clean run supports the classification; no flaky/infra retry claim is made.

Skills PR98 initially failed `check-internal-content` run 49321587076, job 151766070606: `Found internal content: QATM` on pre-existing lines in the edited policy. The guard scans the whole changed file. Replaced those three references with generic test-management wording; local guard passes. The guard itself was not weakened. PR validation must pass again before merge.

Sanitized pipeline job identities/statuses are in `r10-core-pipeline-evidence-dec2026.json`. Raw logs and original credential values are not included.

## Release and live retest handoff

The scorecard thread owns the overall release/audit. Once all routine patches merge with green CI, it must cut v1.5.1 from skills main, resolve the tag, verify peruri-qa fork synchronization, merge proper consumer pin MRs with green CI, verify both consumer mains use v1.5.1, then run the positive/negative R10 dummies on that actual version and check ten available cards, knowledge index and zero UNAVAILABLE. Do not retag v1.5.0 or start v1.5.2 without a measured gap. Organic audit belongs to that owner after availability verification.

This task created no dummy MRs, so it has no dummy cleanup to perform at this checkpoint. Existing 281!499–503 were already closed by their owner. Any subsequent dummy must be recorded and checked for the test author, TEST/DO NOT MERGE title and dummy/* source before closing and deleting its branch; verify closed and deleted, never merge it. 281!466 and developer MRs were not modified. HB freeze and skill 10/12 PASS / 2 HOLD (corrected from stale 8/12/4) remain unchanged.

## Merged checkpoint — 14 December 2026, 22:33 WIB

All three routine PRs merged after green checks: skills PR98 at `471e2c29935419257cbbd5030e445eb1007f127a`, API core PR119 at `2c9ab3b4e9cf1c0fb5087fab693c85b4cac1fca1`, web core PR125 at `f6bf8a32cfeeecbadff31c1234c5a187775e4b9f`.

Latest post-merge peruri-qa/api-test-core pipeline [49322784456](https://github.com/peruri-qa/api-test-core/actions/runs/49322784456): completed / success; failed jobs: none observed.

Latest post-merge peruri-qa/web-test-core pipeline [49322811262](https://github.com/peruri-qa/web-test-core/actions/runs/49322811262): completed / success; failed jobs: none observed.

Core automated reviews incorrectly called `previous_added` unused; the allow-pattern check reads it on the next added line, and the context/hunk regression verifies that behavior. The false-positive cleanup recommendation was not applied. No change to that review flow is included.

At this checkpoint v1.5.1 is absent upstream and the fork main still resolves to `2104fb95bf4be732a195912d1b4950fab37fa576`; no completed release or consumer retest is claimed. The next step stays with the scorecard release owner. Consumer main pin MRs, ten-card/zero-UNAVAILABLE live availability and actual-version positive/negative retests remain required.
