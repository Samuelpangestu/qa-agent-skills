# v1.5.2 coverage measurement method

`scripts/review_coverage.py` measures an offline, pinned inventory for projects **501 and 281**, separately and combined. It reads JSON and prints JSON; it performs no network requests or writes. It does not adjudicate findings, collect credentials, modify developer MRs, or interact with HB.

## Correct denominator

For each project's own pin time, collect both populations completely:

1. All MR states using `updated_after=<project pin time>`, through the snapshot. Follow every pagination page. Do not use `created_after`: it omits older MRs updated after the pin.
2. Every MR open at the pin, including unchanged older MRs requiring re-review. Reconstruct state at the pin from a saved pin inventory or reliable lifecycle events; today's open list cannot establish this population.

Union these populations by **(project ID, MR IID)**, then apply explicit eligibility decisions. Include developer test-code MRs even if their titles start with `test(...)`. Exclude controlled dummy, pin and maintenance MRs using evidence and an explicit reason, rather than title heuristics. Include eligible MRs with no review, stale reviews, old rules refs or UNAVAILABLE results. Never query only reviewed or successful MRs.

The helper requires both completeness attestations and `discovery.updated_after` equal to that project's `pin_at`. The collector must supply the complete union. Identical duplicate MR rows are collapsed; conflicting rows are rejected so an overlapping fetch cannot silently overwrite evidence. A record belongs to the union when `updated_at > pin_at` or `open_at_pin == true`; an update exactly at the pin does not independently satisfy `updated_after`.

Per project, counts expose `updated_after`, `open_at_pin`, `overlap`, `eligible`, `excluded`, `reviewed` and `available`. The first three count eligible MRs only, so `eligible = updated_after + open_at_pin - overlap`. `excluded` counts explicitly excluded MRs in the union. Combined percentages use the sum of project numerators and denominators, never the average of project percentages. Both projects must be present even when one inventory is empty. Empty denominators produce JSON `null` percentages, never 100% or PASS.

## Numerators and exact SHA

Select the latest summary with `created_at <= snapshot_at`, breaking equal-time ties by largest numeric note ID. Do not fall back to an earlier successful summary when a newer summary is stale or unavailable. A covered MR requires that selected summary to:

- Be dated at or after the project's pin.
- Have the exact `target_rules_ref`.
- Have a full 40-character `reviewed_sha` equal to the MR's `head_sha` at the snapshot.

Coverage is **reviewed / eligible**. Availability is **AVAILABLE current target reviews / eligible**. An exact-SHA target summary reporting UNAVAILABLE counts as a review attempt for coverage but fails availability; its findings receive no quality credit. An inline note alone does not establish summary coverage. Pinning a consumer or having any historical review does not establish coverage. No short-SHA prefix matches are accepted.

## Summary findings and inline history

`latest_summary_findings` uses only the latest AVAILABLE covered summary per eligible MR. Earlier summaries and re-review duplicates cannot add findings. A zero-finding summary can establish coverage, but proves neither zero false negatives nor good precision.

`current_inline_findings` is a separate population of target-ref inline notes at or after the pin with an exact current position SHA. These findings are never added to summary findings. Within each channel and MR, identical `issue_key` copies are deduplicated. Conflicting copies require collector adjudication and fail validation. An issue key must identify the same audited issue consistently, for example rule/path/line identity at the reviewed SHA. Different MRs remain different instances.

All inline notes through the snapshot remain in the MR ledger with their original `position_head_sha`, date, rules ref, resolution state and per-note counts. `reviewed_sha` must equal `position_head_sha`; disagreement fails validation. Historical notes receive no current-SHA credit, even if unresolved. `resolved` records discussion state and does not decide correctness. Historical per-note counts are lifecycle evidence, not an aggregate precision denominator.

In particular, **281!506 note90021 is pinned to `dcfd279673aa330b9c360689a53dff2212b855f0`**, where the scenario-level combined tag was missing. The later head `2474f9343c473d95fa9ae118704e2e0d373e79e0` contains the fix. Preserve the original historical TP/BLOCKER and the separately observed unresolved state. Do not reassess note90021 against the newer head, relabel it FP because the latest summary omits the blocker, or add it to the latest-summary denominator. A regression test uses these exact SHAs.

Only supported `kind=rule_violation` findings with an explicit rule ID and evidence
enter rule-quality counts. Valid cosmetic rule suggestions (for example R7/R9) retain
TP credit when adjudicated against the written rule; the severity does not decide whether
a finding is a real rule violation. `suggestion` and `non_rule` kinds are advice and are
counted under `excluded_suggestion_or_non_rule`. Import-alias preferences, unsupported
folder-title subclaims and general framework advice receive no TP credit. A TP requires
an expected policy severity and an evidence reference. A reported WARNING adjudicated FP
because only advice was justified remains FP. Cosmetic rule findings belong inline,
not in summary templates. This prevents deleting legitimate rule TPs to improve the metric.

Report `tp`, `fp`, `pending`, excluded advice and `adjudicated_precision=TP/(TP+FP)` separately for each channel. With pending violations, `precision_complete=false`; the adjudicated subset is not a final population precision or a gate PASS. Zero-denominator precision remains null. No FN, missed-BLOCKER, severity, lab-detection, composite score or GO verdict is inferred by this helper.

## Input schema

All listed fields are required unless stated otherwise. Extra fields are ignored, so a collector can retain creation dates, URLs, source-event references and eligibility evidence. Never put review bodies, code, secrets, credentials or token values in the export. Evidence fields should contain safe source references and policy identifiers only.

```json
{
  "snapshot_at": "2026-12-15T12:00:00Z",
  "target_rules_ref": "v1.5.2",
  "projects": [
    {
      "project_id": 501,
      "pin_at": "2026-12-14T16:27:42.320Z",
      "discovery": {
        "updated_after": "2026-12-14T16:27:42.320Z",
        "updated_after_complete": true,
        "all_open_at_pin_complete": true
      },
      "mrs": [
        {
          "iid": 700,
          "updated_at": "2026-12-15T09:00:00Z",
          "open_at_pin": true,
          "eligible": true,
          "head_sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
          "summaries": [
            {
              "note_id": 91001,
              "created_at": "2026-12-15T09:00:00Z",
              "reviewed_sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
              "rules_ref": "v1.5.2",
              "availability": "AVAILABLE",
              "findings": [
                {
                  "issue_key": "R17:example.feature:8",
                  "kind": "rule_violation",
                  "rule_id": "R17",
                  "severity": "BLOCKER",
                  "expected_severity": "BLOCKER",
                  "adjudication": "TP",
                  "evidence": "safe source path/line at reviewed SHA; execution-tags policy"
                }
              ]
            }
          ],
          "inline": []
        }
      ]
    },
    {
      "project_id": 281,
      "pin_at": "2026-12-14T16:27:44.890Z",
      "discovery": {
        "updated_after": "2026-12-14T16:27:44.890Z",
        "updated_after_complete": true,
        "all_open_at_pin_complete": true
      },
      "mrs": []
    }
  ]
}
```

The example is synthetic: its dates illustrate the schema, not an assertion that v1.5.2 was pinned at the historical v1.5.1 pin dates. Use actual pin and snapshot evidence for a measurement.

- `project_id`: 501 or 281, as integer or string; each exactly once.
- Timestamps: ISO 8601 with timezone. Pin and MR update times must not exceed the snapshot. Review notes after the snapshot are ignored for selection and metrics.
- `iid`, `note_id`: positive integers. MR and review arrays may be empty.
- `eligible`, `open_at_pin`: explicit booleans. `exclusion_reason` is required when `eligible=false`.
- `head_sha`, `reviewed_sha`, `position_head_sha`: full lowercase 40-character SHAs. `head_sha` must be captured as of the snapshot, rather than taken from a later API read.
- Summary notes: fields shown above; availability is `AVAILABLE` or `UNAVAILABLE`.
- Inline notes: `note_id`, `created_at`, `reviewed_sha`, `rules_ref`, `findings`, plus required `position_head_sha` and boolean `resolved`. Inline notes do not need `availability`.
- Findings: `issue_key`, `kind` (`rule_violation`, `suggestion`, `non_rule`), `severity` (`BLOCKER`, `WARNING`, `SUGGESTION`), and `adjudication` (`TP`, `FP`, `PENDING`). Counted violations require `rule_id` such as `R17` or `R10-CRED`; counted TP/FP require `evidence`; TP requires `expected_severity=WARNING|BLOCKER|SUGGESTION`. Empty finding arrays are valid. Suggestion/non-rule entries need no rule ID.

The output includes per-project counts, ratios and an MR ledger with the selected summary ID, reviewed SHA, date, rules ref, coverage gaps and inline history. `combined` contains sums and separately computed ratios and finding counts. The output uses deterministic MR/note ordering and sorted JSON object keys.

## Running and verification

```sh
rtk proxy python3 -B scripts/review_coverage.py /path/to/pinned-inventory.json
rtk proxy python3 -B -m unittest discover -s test/phase3 -p test_review_coverage.py -v
```

Invalid/missing schema fields or conflicting duplicates stop the CLI with exit code 2. Tests cover the population union, missing reviews, project-specific pins, exact boundaries, exclusions, weighted combined ratios, re-review replacement, stale SHA/ref, pre-pin summaries, future notes, unavailable reviews, empty denominators, suggestion exclusion, pending precision, deduplication, historical note90021 provenance, complete discovery requirements and deterministic output.

## Evidence limits

This helper validates supplied measurement structure. It cannot independently prove API pagination completeness, eligibility, the pin's open population, exact historical head, reviewer identity, rules availability or source-level TP/FP correctness. Collectors must retain those evidence references. Failed collection is incomplete evidence, not an empty population. A completeness flag must never be filled merely to make validation pass.

The historical 10-MR metadata ledger used `created_after` and therefore does not establish coverage for the corrected union. Its 10/10 observation applies only to that selected cohort. Recollect the complete union before publishing corrected project or combined coverage. The old 16-group ledger must be adjudicated consistently: retain supported cosmetic rule TPs, exclude non-rule advice, and do not copy unverified subtotals into a new population.

Local references: [metadata ledger](../outbox/SCORECARD-V151-ORGANIC-15DEC2026.md), [finding audit and original note90021 evidence](../outbox/SCORECARD-V151-FINDING-AUDIT-15DEC2026.md), [later audit receipt](../outbox/SCORECARD-V151-AUDIT-RECEIPT-15DEC2026.md). Abbreviated audit thread IDs `88f72c72`, `c839e7f8`, `624220d8` could not be resolved by the thread reader during implementation; no claims from their unavailable contents are inferred.
