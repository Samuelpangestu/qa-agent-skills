# v1.5.2 patch release checklist

This is a patch to detector behavior and review instructions, not a GO certification.
The v1.5.1 tag must remain at 471e2c2. No direct-to-main push is permitted.

## Implementation and evidence

- [x] Four lab misses corrected and custom-message control fixed; 31/31 bounded obligations.
- [x] Baseline re-run at 471e2c2: 27/31, custom-message control 1 finding.
- [x] 27 local regression methods passed, including 3 local R10 methods and 19 coverage methods.
- [x] Targeted re-audit: 3/3 selected historical misses confirmed; 4/4 offline assertions.
- [x] Existing rule severity/gates preserved; local empty-catch R11 -> R23 correction reported
  to Pingu in pre-merge outbox before merge. No new semantic emitter is claimed.
- [x] Updated-activity/all-open denominator helper; summary and inline channels separate.
- [x] Core R10 gap verified NOT RUN; durable core-only CI fix plan recorded separately.
- [x] PR106: 3/3 checks passed on f6dffe4980410f28324f3d6dd37cbd1077352e64;
  detector-tests trace confirms the bounded lab. Post-merge detector CI also passed at a36086e.
- [x] PR106 merged at a36086ef0df152d447cc9ab0a71e5cb334855740; origin/main read back.
- [x] v1.5.2 annotated tag dea595e41931ed765f25e0d478e1b5de31f4daf2 peels to a36086e.
  v1.5.1 remains 0d30023a tag object / 471e2c29935419257cbbd5030e445eb1007f127a commit.
- [x] GitHub fork main and v1.5.2 tag/peeled commit match origin; both raw policy URLs HTTP200.
- [x] 501!664 merged c3fd36357e373ae54d23c09f6237c2f0236866d0;
  summary90126 v1.5.2 matches source3d752864cad8eca0ef0cb9ee8bad3396263afd55.
- [x] 281!507 merged38d5e5ed5701a7382f65d154ca97ce0a78c55574;
  summary90130 v1.5.2 matches source8ab92e578b082c9a4bbbbfce1ab79636e1ab2cd9.
- [x] Consumer MR pipelines17523/17524: reviewer, static and approval jobs all success,6/6.
  Existing core release pipelines succeeded but four R10 tests/core were NOT RUN; fix plan remains OPEN.
- [ ] BLOCKED: new-version consumer dummy positive/negative retest and cleanup. The only
  authenticated GitLab identity is samuel.gonggom (developer, not a dedicated test account).
  Cleanup policy requires test-account author; do not create a knowingly uncleanable dummy.
  Test Data/Pingu must supply an authorized test identity without credentials in reports.
- [ ] New-version organic detection/precision audit: pending target-version organic reviews.
  Post-pin metadata measured5010/2,2810/4,combined0/6 current target reviews;
  stale reviews are not upgraded by pinning.
  Re-running/commenting on developer MRs is outside this task's explicit read-only constraint.
- [x] Thread, outbox and release handoff contain measured state, SHAs and remaining blockers.

## Measured limitations

The 16 legacy negative fixture files still produce alerts in 11 files, 37 findings after
parser fixes, versus 22 in the baseline. These are mixed-rule controls and have not been
adjudicated as 37 FPs. The custom-message clean control is the only newly adjudicated
negative obligation: zero findings. Do not turn 31/31 into a full-lab or organic precision claim.
Fourteen base labels still lack local semantic emitters. Updated reviewer instructions
are not evidence that the consumer reviewer now detects the three semantic misses.

Historical organic strata remain NO-GO: A max 6/8, B 2/4 (including !647 4/8),
C 2/3 with correct severity on 0/2 TP. Historical !659 and !506 missed BLOCKERs
remain findings on their reviewed SHAs; !647 remains a timing-dependent WARNING.
Historical 16-group upper bounds 14/16 or corrected 13/16 are not new-version precision.
Population FN and severity rates remain incomplete, so no composite GO is asserted.

## Existing repository checks

The legacy repository validator returned 53 passed, 7 failed, 8 warnings. All seven
failures require a removed-language heading in the seven existing skills; a comparison
against base 0549e84 confirms all seven failures pre-exist this patch. They are not
new detector regressions and are not counted as successful checks.

The legacy external-link script exited 0 but its subshell counters report zero even
when links were checked. Actual log lines show 40 successful HTTP checks and 14
failures (12 connection/timeout code 000000, one 202, one 401). This is not a verified
all-links pass. No new external link is required for detector operation. Retain these
limitations in the release handoff rather than presenting the script's green message
as evidence. No broad validator/link-check refactor is included in this patch.
