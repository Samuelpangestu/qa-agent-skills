# Consumer normalization follow-up — 15 December 2026

Implementation review is open; release and live retest are pending. Verdict remains NO-GO.

PR109 was independently verified MERGED at af6a206a81c13015095e0cd4b3c2f65251dd19ef; PR110 at53d01ac952edfd40b351a344b25e21ee36ab8f08. No redundant merge performed.

Implementation PRs:
- https://github.com/Samuelpangestu/qa-agent-skills/pull/112 — shared pinned consumer contract, review_content entrypoint, v1.5.4 version/checklist.
- https://github.com/peruri-qa/web-test-core/pull/127 — exact-head source fetch, contract loader, prompt, rule/evidence preservation and final inline severity protection.
- https://github.com/peruri-qa/api-test-core/pull/122 — same integration for API.

Five findings addressed: R17 table WARNING survives later advisory filters; R27/R28 local findings carry rule ID/evidence into summary and inline output; empty/comment-only catch remainsR23 WARNING; unsupported replacement fences/suggestions removed without echoing invented identifiers; MR title advice stays in summary metadata outside code finding counts. All supported local detector findings at added lines are carried through, not only R27/R28.

Validation: shared36 Python tests pass, web197, API195. Local bounded lab31/31, clean supplied-message0. Offline integration uses actual core loader/selectors and historical v153 source manifest, with model output empty: web4/4 andJava1/4 primary local targets preserved; both clean controls0. Both cores were checked against both fixture sets as compatibility runs, never counted as a doubled sample. Live consumer LLM behavior is not yet measured. JavaR23/R27/R28 local emitter gaps remain; do not claim8/8 local detection or organic precision from this lab.

Release order: check/review and merge implementation PRs; immutable v154 tag + GitHub fork read-back; verify core main; one-line501/281 pin MRs with exact-ref/head summaries and required jobs; new positive/clean dummy allowlist manifest; per-rule adjudication, close unmerged and delete only those branches; final evidence/outbox/monitor handoff. Full checklist: docs/reports/v154-release-checklist.md. Until then current pins remainv153 and old refs retain their old contract. New-ref contract/source failure raises explicitly rather than publishing a false clean review.

Coordination sent to existing monitor thread mcp:launch:4d73b50c85ed33fb77374df4e297319ad5491b17cde754acf39426de824eb3bb: it retains scheduler/catch-up organic audit/scorecard ownership; this thread owns fixes/release/new dummy retest. No duplicate monitor or schedule was created. Keep v151/v152/v153/v154 organic denominators separate from controlled availability/detection, and keep primary/incidental groups distinct. No developer MR was changed or triggered; no HB dispatch.
