# v1.5.2 release verification — 15 December 2026

**Patch published and both consumer pins adopted. Overall operational verdict remains NO-GO.**
Consumer dummy retest is complete and cleaned up; see the retest adjudication report. New-version organic reviewer
precision, severity and missed-finding rates are not established by pin adoption.

## Immutable release and CI

- [PR106](https://github.com/Samuelpangestu/qa-agent-skills/pull/106) merged at
  `a36086ef0df152d447cc9ab0a71e5cb334855740`, after 3/3 checks on
  `f6dffe4980410f28324f3d6dd37cbd1077352e64`; no unresolved review threads.
- v1.5.2 annotated tag object `dea595e41931ed765f25e0d478e1b5de31f4daf2` peels to
  that merge commit on both origin and GitHub fork. Both main refs matched the merge
  when verified. v1.5.1 remains at `471e2c29935419257cbbd5030e445eb1007f127a`.
- [PR detector job](https://github.com/Samuelpangestu/qa-agent-skills/actions/runs/49530980010/job/152494894121)
  executed the Python regression suite and bounded lab; trace reports31/31 and control0.
- [Post-merge detector run](https://github.com/Samuelpangestu/qa-agent-skills/actions/runs/49531183903)
  succeeded at exact merge SHA. [Tag/fork sync](https://github.com/Samuelpangestu/qa-agent-skills/actions/runs/49531241114)
  succeeded. Raw v1.5.2 policy reads from origin and fork returned HTTP200 with matching25994 bytes.

## Consumer adoption

| Project | Pin MR | Source SHA | Merge SHA | Pipeline | Job outcomes |
|---|---|---|---|---|---|
| 501 | !664 | 3d752864cad8eca0ef0cb9ee8bad3396263afd55 | c3fd36357e373ae54d23c09f6237c2f0236866d0 | 17523 | reviewer31927 success; static31928 success; approval31929 success |
| 281 | !507 | 8ab92e578b082c9a4bbbbfce1ab79636e1ab2cd9 | 38d5e5ed5701a7382f65d154ca97ce0a78c55574 | 17524 | reviewer31930 success; static31931 success; approval31932 success |

Both pin MRs changed only QA_RULES_REF fallback from v1.5.1 to v1.5.2. Remote main SHAs
were read back after merge. Summary90126 and summary90130 each report available v1.5.2,
10 rule cards/4 knowledge entries, with their exact source SHA. Observed rules-load
availability is2/2 maintenance review attempts. This does not test each rule's detection.
All6/6 consumer MR jobs succeeded; no application tests or live login were run.

Pin times: 501 `2026-12-15T11:40:43.228Z`; 281 `2026-12-15T11:41:27.026Z`.
Current API main pins api-test-core2.24.3; web main pins web-test-core2.46.0. The historical
!506 targeted reproduction used its own reviewed dependency2.28.0, not current main.
The four R10 tests/core were NOT RUN in the historical API#119/web#125 jobs; the
separate core CI fix plan remains OPEN, regardless of this repo's27 passed methods.

## New-version organic coverage audit

Fresh post-pin metadata snapshot: 2026-12-15T11:42:01.516127+00:00. Updated-after activity plus every open-at-pin
MR was collected with pagination/lifecycle checks, excluding pin and controlled dummy MRs.

| Project | Eligible organic MRs | Current v1.5.2 summaries | Coverage |
|---|---:|---:|---:|
| 501 | 2 (!647,!663) | 0 | 0/2 |
| 281 | 4 (!452,!453,!458,!506) | 0 | 0/4 |
| Combined | 6 | 0 | 0/6 |

These six require re-review after pin. Their old v1.5.1/earlier reviews remain stale.
No v1.5.2 organic review attempt was observed: rules-load availability among organic
attempts has no denominator, not0% or UNAVAILABLE. Organic TP/FP, severity accuracy,
FN rate and missed-BLOCKER rate for v1.5.2 are unmeasured, not zero. No composite GO.
Developer MR read-only prohibits triggering/rerunning/commenting on those six here;
no mutation was attempted. Pin review success cannot supply their missing numerator.

The corrected historical v1.5.1 operational denominator remains separately measured:
50110/13 and2811/5, combined11/18 for broad re-review; all activity11/15; new diff11/14.
Those historical opportunities are not replaced by the six-MR new-pin cohort.

## Detection and known misses

The bounded local lab is31/31 corrected file/rule/line obligations, with custom-message
negative control0 findings. The baseline was27/31 and control1. The empty-catch legacy
fixture is explicitly remapped R11->R23; policy severity and >=95% thresholds are unchanged.
The16 legacy negative files produce37 alerts in11 files:24 valid R28 suggestions,
11 detector FPs (10 R29,1 scope heuristic), and2 R4 context/severity defects.
See v152-negative-adjudication.json for every alert. This lab cannot establish consumer precision or semantic detection coverage.

| Targeted historical re-audit | Selected candidates confirmed | Known missed BLOCKER | Known missed WARNING |
|---|---:|---:|---:|
| 501 (!659,!647) | 2/2 | 1 | 1 |
| 281 (!506) | 1/1 | 1 | 0 |
| Combined | 3/3 | 2 | 1 |

Two offline reproductions passed4/4 assertions; the remaining evidence case was visually
inspected. These confirm prior misses, not3 new detector TPs. Population FN remains unknown.
Fourteen base labels still lack local semantic emitters; new instructions are not proof of
consumer model behavior. Historical adjudicated precision strata remain A max6TP/8 groups,
B2TP/4 (with !6474TP/8), C2TP/3, and C severity correct0/2 TP. Non-rule alias/folder/framework
advice receives no TP credit or summary finding slot; valid cosmetic rule suggestions
retain inline rule TP credit. No unsupported combined precision is projected from strata.

## Remaining constraints and handoff

1. Controlled retest completed: 501!665/!666 and 281!508/!509 are closed and their
   dummy source branches return404. Explicit 18:41 authorization accepts samuel.gonggom
   under the v1.5.1 precedent; the earlier identity blocker is withdrawn. Clean controls
   have0 code findings but1 title suggestion each. Strict consumer target detection5/8;
   see [per-finding adjudication](../reports/v152-retest-adjudication.md).
2. New-version organic detection audit requires actual target-version review output. Keep
   developer MRs read-only under this task. An authorized reviewer/pipeline owner must
   arrange re-review; until then the6-MR coverage audit above stays NO-GO.
3. Apply the core-only R10 CI fix plan and obtain a new blocking four-test run in each
   core. Existing green jobs cannot be retroactively described as R10 passes.
4. Legacy validator7 baseline failures and link-check14 observed HTTP failures are
   documented in the checklist. Two previous untracked audit files were preserved in
   /tmp/v152-premerge-untracked before bringing in their tracked successors.

No developer MR/HB changes, credential values, app authentication, direct-to-main push
or v1.5.1 retag. Pin MRs are this task's dedicated maintenance changes only.
