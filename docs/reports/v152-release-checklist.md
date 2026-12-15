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
- [ ] PR CI passed on final head (record actual check results after CI).
- [ ] PR merge and exact origin/main SHA verified.
- [ ] New immutable v1.5.2 tag created and SHA verified; never retag v1.5.1.
- [ ] GitHub fork tag/branch sync verified.
- [ ] Dedicated 501 pin MR merged; exact merge SHA and rules availability verified.
- [ ] Dedicated 281 pin MR merged; exact merge SHA and rules availability verified.
- [ ] Core and consumer pipeline status recorded per job, with approval gates separate.
- [ ] New-version dummy positive/negative retest and authorized cleanup verified.
- [ ] New-version organic audit measured per-project and combined.
- [ ] Thread, outbox and handoff contain final outcome and exact SHAs.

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
