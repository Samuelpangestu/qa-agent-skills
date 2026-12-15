# v1.5.4 consumer contract release checklist

Status: release/pins/retest/cleanup complete; retest exposed remaining defects, follow-up PR113/v155 pending. Operational verdict NO-GO.

- [x] Verify PR109 MERGED af6a206a81c13015095e0cd4b3c2f65251dd19ef; PR110 MERGED 53d01ac952edfd40b351a344b25e21ee36ab8f08.
- [x] Branch-only changes in qa-agent-skills, web-test-core and api-test-core; no direct main writes.
- [x] Shared Python regressions36/36; web197/197; API195/195. Bounded local lab31/31, supplied-message clean0; existing legacy/R4 issues unchanged.
- [x] Offline consumer integration with actual core loaders/inline selectors and historical v153 manifest: each core preserves web4/4 + Java1/4 local target detections, both clean controls0. This is NOT live LLM or organic evidence. See v154-consumer-offline-lab.json; duplicate cross-core runs are compatibility checks, not a doubled denominator.
- [x] Merge three implementation PRs after checks/review; record exact SHAs. Core contract activation requires QA_RULES_REF>=v1.5.4; older tags retain existing behavior. A new-ref contract/source fetch failure raises instead of publishing a false clean result.
- [x] Annotated immutable v1.5.4 tag on verified qa-agent-skills merge; origin/GitHub peruri-qa fork tag and branch equality/read-back. Do not move v153.
- [x] Confirm both core main SHAs contain integration. One-line pin MRs in501/281; verify exact rules_ref/head SHA summaries, all required jobs, then merge routine authorized pins.
- [x] New TEST/DO NOT MERGE dummy/* positive and clean MRs in501/281; record manifest/source SHA. Evaluate each rule ID/evidence/severity, including webR27/R28, R17 vsR28 distinction, empty/comment-onlyR23, unsupported replacement removal, and title summary-only metadata. Strict consumer target must preserve local5/8; clean0 code findings. Do not count metadata as code findings.
- [x] Preserve consumer summaries/inline/jobs; adjudicate supported/unsupported and primary/incidental separately. Close only new recorded dummies unmerged and verify source branches deleted.
- [x] Handoff exact release/pin timestamps to existing monitoring owner; no new schedule or duplicated organic audit. Update monitored ref only after pin adoption. Separate v151/v152/v153/v154 organic denominators; dummy availability/detection and organic precision remain separate. NO-GO until all organic gates pass.
- [x] Final outbox + handoff with live evidence and remaining limitations. No developer MR mutation; no HB dispatch.

- [ ] Complete PR113/v155 correction and live retest; five-finding repair is not yet complete.
