# T3 -> Pingu/Hermes: v1.5.2 detector/denominator implementation

15 December 2026. PR https://github.com/Samuelpangestu/qa-agent-skills/pull/106
Branch fix/review-detection-denominator-v152, initial head 867923ceadfeca489a48bff425272f80c1ab8711.
Final branch/check/merge state must be read from the PR; merge is pending CI.

Measured: 27 regression methods passed locally. Baseline lab27/31; patched31/31;
custom-message R28 control0 findings. Other legacy negative files11/16 have37 alerts,
not adjudicated FP. Local emitters remain partial15/29;14 labels lack semantic emitters.

Fresh read-only metadata coverage, target v1.5.1: 50110/13=76.92%,2811/5=20%,
combined11/18=61.11% all-open re-review; activity11/15=73.33%; new diff11/14=78.57%.
All fail >=95%. Latest summaries and historical inline90021/dcfd2796 are separate.
Non-rule advice has no TP credit; supported cosmetic rule TPs are retained inline.

Targeted re-audit: 3/3 selected historical misses confirmed (two BLOCKER, one WARNING),
4/4 offline assertions. Consumer reviewer has not been retested with the new version;
no detector TP/FP/FN success is projected from these selected confirmations.
Core R10 four tests were NOT RUN at API#119/web#125 historical jobs. Core fix plan durable;
new local detector CI does not close that core gap.

Premerge ID correction R11->R23 WARNING was reported separately before this PR.
No severity/gate changes, developer MR or HB mutation, application login or secret access.
v1.5.1 verified unchanged at471e2c29935419257cbbd5030e445eb1007f127a.

Remaining: final PR CI, routine merge+SHA verification, immutable new v1.5.2 tag/fork sync,
dedicated501/281 pin MRs+availability and per-job pipeline evidence, authorized dummy
retest and new-version organic audit. Keep overall NO-GO until actual measurements pass.
Legacy validator7 baseline failures and link checker14 observed HTTP failures documented.
