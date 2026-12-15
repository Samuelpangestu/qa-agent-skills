# Measured v1.5.1 coverage after denominator repair

Fresh read-only paginated API collection on 15 December 2026. Rules target v1.5.1,
with per-project effective pin timestamps preserved. MR lifecycle events reconstruct
state at pin; updated-after and current-open-before-pin queries form the candidate
union. Explicit controlled dummies/pin MRs are excluded. No developer MR was changed.

| Cohort | 501 | 281 | Combined |
|---|---:|---:|---:|
| all-open-at-pin plus updated/new | 10/13 (76.92%) | 1/5 (20.00%) | 11/18 (61.11%) |
| all developer activity since pin | 10/13 (76.92%) | 1/2 (50.00%) | 11/15 (73.33%) |
| new diff since pin | 10/12 (83.33%) | 1/2 (50.00%) | 11/14 (78.57%) |

Every denominator fails >=95%. Latest summaries are exact full-SHA matched; stale
versions/SHAs cannot count. Note90021 is preserved separately at original dcfd2796,
not current 2474f934. This collection carries no TP/FP adjudications: empty findings
arrays mean coverage-only metadata, not zero actual findings or zero false negatives.
Only historical inline90021 was retained here; current inline completeness is unknown.
The unchanged v1.5.1 reviews are not a new-version organic review measurement.

Inputs and output: coverage-inventory.json and coverage-measured.json in this directory.
Re-run collect_v151_coverage.py from this repo; it reads existing authenticated glab
context without inspecting or printing credential values and writes safe metadata to /tmp.
No application authentication is performed. Existing older notes without full markers
remain unknown rather than assigning invented reviewed SHAs.
