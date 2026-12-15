"""Offline denominator, SHA provenance and finding-population regressions."""

from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from review_coverage import measure


PIN = "2026-12-14T16:27:42.320Z"
AFTER = "2026-12-15T08:00:00Z"
HEAD = "a" * 40
OLD = "b" * 40
ORIGINAL_90021 = "dcfd279673aa330b9c360689a53dff2212b855f0"
CURRENT_506 = "2474f9343c473d95fa9ae118704e2e0d373e79e0"


def finding(key="one", **changes):
    result = dict(issue_key=key, kind="rule_violation", rule_id="R17",
                  severity="BLOCKER", expected_severity="BLOCKER",
                  adjudication="TP", evidence="reviewed-SHA source and written rule")
    return dict(result, **changes)


def summary(note_id=1, **changes):
    result = dict(note_id=note_id, created_at=AFTER, reviewed_sha=HEAD,
                  rules_ref="v1.5.2", availability="AVAILABLE", findings=[])
    return dict(result, **changes)


def mr(iid=1, **changes):
    result = dict(iid=iid, updated_at=AFTER, open_at_pin=False, eligible=True,
                  head_sha=HEAD, summaries=[summary()], inline=[])
    return dict(result, **changes)


def inventory(web=None, api=None):
    projects = []
    for project_id, rows in ((501, web or []), (281, api or [])):
        pin = PIN if project_id == 501 else "2026-12-14T16:27:44.890Z"
        projects.append(dict(project_id=project_id, pin_at=pin, mrs=rows,
                             discovery=dict(updated_after=pin, updated_after_complete=True,
                                            all_open_at_pin_complete=True)))
    return dict(snapshot_at="2026-12-15T12:00:00Z", target_rules_ref="v1.5.2", projects=projects)


class ReviewCoverageTest(unittest.TestCase):
    def test_union_includes_old_unchanged_open_and_updated_closed_mrs(self):
        data = inventory([
            mr(1, open_at_pin=True),
            mr(2, updated_at="2026-12-13T12:00:00Z", open_at_pin=True, summaries=[]),
            # Creation time/state are irrelevant to the updated_after union.
            mr(3, created_at="2026-01-01T00:00:00Z", state="merged"),
            mr(4, updated_at="2026-12-13T12:00:00Z", summaries=[]),
        ])
        result = measure(data)["projects"]["501"]
        self.assertEqual(result["counts"], dict(eligible=3, reviewed=2, available=2,
                                               updated_after=2, open_at_pin=2,
                                               overlap=1, excluded=0))
        self.assertEqual(result["coverage"]["denominator"], 3)
        self.assertEqual(result["ledger"][1]["coverage_gaps"], ["missing_summary"])

    def test_combined_uses_counts_not_average_project_percentages(self):
        result = measure(inventory([mr(1), mr(2), mr(3)], [mr(4, summaries=[])]))
        self.assertEqual(result["projects"]["501"]["coverage"]["percent"], 100)
        self.assertEqual(result["projects"]["281"]["coverage"]["percent"], 0)
        self.assertEqual(result["combined"]["coverage"],
                         dict(numerator=3, denominator=4, percent=75))

    def test_explicit_exclusion_does_not_discard_developer_test_title(self):
        result = measure(inventory([
            mr(654, eligible=False, exclusion_reason="controlled dummy"),
            mr(663, title="test(auth): add regression"),
        ]))["projects"]["501"]
        self.assertEqual(result["counts"]["eligible"], 1)
        self.assertEqual(result["counts"]["excluded"], 1)
        self.assertEqual(result["ledger"][0]["iid"], 663)
        with self.assertRaisesRegex(ValueError, "exclusion_reason"):
            measure(inventory([mr(1, eligible=False)]))

    def test_union_deduplicates_identical_inventory_rows_and_rejects_conflicts(self):
        record = mr(1, open_at_pin=True)
        self.assertEqual(measure(inventory([record, deepcopy(record)]))["combined"]["counts"]["eligible"], 1)
        with self.assertRaisesRegex(ValueError, "conflicting duplicate iid"):
            measure(inventory([record, mr(1, summaries=[])]))

    def test_exact_pin_boundary_and_project_specific_pins(self):
        result = measure(inventory([mr(1, updated_at=PIN)], [mr(2, updated_at="2026-12-14T16:27:43Z")]))
        self.assertEqual(result["combined"]["counts"]["eligible"], 0)
        result = measure(inventory([mr(1, updated_at=PIN, open_at_pin=True)]))
        self.assertEqual(result["combined"]["counts"]["eligible"], 1)

    def test_latest_summary_replaces_old_summary_including_tie_break(self):
        old = summary(90054, findings=[finding("old", adjudication="FP")])
        latest = summary(90098, findings=[finding("new")])
        record = mr(663, summaries=[latest, old, deepcopy(latest)])
        result = measure(inventory([record]))
        self.assertEqual(result["projects"]["501"]["ledger"][0]["latest_summary_note_id"], 90098)
        counts = result["combined"]["latest_summary_findings"]
        self.assertEqual((counts["tp"], counts["fp"]), (1, 0))

    def test_latest_stale_or_wrong_ref_does_not_backfill_success(self):
        for changes, reason in ((dict(reviewed_sha=OLD), "stale_sha"),
                                (dict(rules_ref="v1.5.1"), "wrong_rules_ref")):
            with self.subTest(reason=reason):
                result = measure(inventory([mr(summaries=[summary(1), summary(2, **changes)])]))
                self.assertEqual(result["combined"]["coverage"]["numerator"], 0)
                self.assertIn(reason, result["projects"]["501"]["ledger"][0]["coverage_gaps"])
                self.assertEqual(result["combined"]["latest_summary_findings"]["tp"], 0)

    def test_pre_pin_review_requires_rereview_even_if_head_matches(self):
        record = mr(updated_at="2026-12-13T12:00:00Z", open_at_pin=True,
                    summaries=[summary(created_at="2026-12-13T13:00:00Z")])
        result = measure(inventory([record]))
        self.assertEqual(result["combined"]["coverage"]["numerator"], 0)
        self.assertEqual(result["projects"]["501"]["ledger"][0]["coverage_gaps"], ["pre_pin_summary"])

    def test_future_note_is_not_latest_at_snapshot(self):
        result = measure(inventory([mr(summaries=[summary(1), summary(2, created_at="2026-12-16T00:00:00Z")])]))
        self.assertEqual(result["projects"]["501"]["ledger"][0]["latest_summary_note_id"], 1)

    def test_unavailable_review_is_covered_but_not_available_or_quality_evidence(self):
        result = measure(inventory([mr(summaries=[summary(availability="UNAVAILABLE", findings=[finding()])])]))
        self.assertEqual(result["combined"]["coverage"]["numerator"], 1)
        self.assertEqual(result["combined"]["availability"]["numerator"], 0)
        self.assertEqual(result["combined"]["latest_summary_findings"]["tp"], 0)

    def test_supported_rule_suggestions_count_but_non_rule_advice_cannot_inflate_tp(self):
        findings = [finding("violation"), finding("cosmetic", severity="SUGGESTION", expected_severity="SUGGESTION", rule_id="R7"),
                    finding("advice", kind="suggestion"), finding("nonrule", kind="non_rule"),
                    finding("false", adjudication="FP", expected_severity="SUGGESTION"),
                    finding("waiting", adjudication="PENDING", evidence="")]
        result = measure(inventory([mr(summaries=[summary(findings=findings)])]))
        counts = result["combined"]["latest_summary_findings"]
        self.assertEqual((counts["tp"], counts["fp"], counts["pending"]), (2, 1, 1))
        self.assertEqual(counts["excluded_suggestion_or_non_rule"], 2)
        self.assertAlmostEqual(counts["adjudicated_precision"]["percent"], 200/3)
        self.assertFalse(counts["precision_complete"])
        with self.assertRaisesRegex(ValueError, "TP requires"):
            measure(inventory([mr(summaries=[summary(findings=[finding(expected_severity="ADVICE")])])]))

    def test_inline_and_summary_are_separate_and_issue_copies_deduplicated(self):
        inline = summary(10, position_head_sha=HEAD, resolved=False, findings=[finding()])
        copy = dict(inline, note_id=11)
        result = measure(inventory([mr(summaries=[summary(findings=[finding(), finding()])], inline=[inline, copy])]))
        self.assertEqual(result["combined"]["latest_summary_findings"]["tp"], 1)
        self.assertEqual(result["combined"]["current_inline_findings"]["tp"], 1)
        self.assertEqual(len(result["projects"]["501"]["ledger"][0]["inline"]), 2)

    def test_historical_90021_retains_original_sha_and_tp_without_current_credit(self):
        historic = summary(90021, reviewed_sha=ORIGINAL_90021,
                           position_head_sha=ORIGINAL_90021, resolved=False,
                           findings=[finding("scenario-tag")])
        record = mr(506, head_sha=CURRENT_506,
                    summaries=[summary(90071, reviewed_sha=CURRENT_506)], inline=[historic])
        result = measure(inventory(api=[record]))
        note = result["projects"]["281"]["ledger"][0]["inline"][0]
        self.assertEqual(note["reviewed_sha"], ORIGINAL_90021)
        self.assertFalse(note["current_sha"])
        self.assertFalse(note["resolved"])
        self.assertEqual(note["findings"]["tp"], 1)
        self.assertEqual(result["combined"]["current_inline_findings"]["tp"], 0)
        self.assertEqual(result["combined"]["latest_summary_findings"]["tp"], 0)
        with self.assertRaisesRegex(ValueError, "position_head_sha"):
            historic["reviewed_sha"] = CURRENT_506
            measure(inventory(api=[record]))

    def test_empty_denominators_are_null_not_pass(self):
        result = measure(inventory())
        self.assertEqual(result["combined"]["coverage"], dict(numerator=0, denominator=0, percent=None))
        self.assertIsNone(result["combined"]["latest_summary_findings"]["adjudicated_precision"]["percent"])
        self.assertNotIn("missed", result["combined"])

    def test_violation_quality_requires_rule_and_adjudication_evidence(self):
        for changes, message in ((dict(rule_id=""), "explicit rule_id"),
                                 (dict(evidence=""), "evidence references"),
                                 (dict(adjudication="GUESS"), "adjudication")):
            with self.subTest(changes=changes):
                with self.assertRaisesRegex(ValueError, message):
                    measure(inventory([mr(summaries=[summary(findings=[finding(**changes)])])]))

    def test_inline_alone_cannot_establish_coverage_and_wrong_ref_has_no_credit(self):
        inline = summary(10, position_head_sha=HEAD, resolved=False, findings=[finding()])
        result = measure(inventory([mr(summaries=[], inline=[inline])]))
        self.assertEqual(result["combined"]["coverage"]["numerator"], 0)
        self.assertEqual(result["combined"]["current_inline_findings"]["tp"], 1)
        inline["rules_ref"] = "v1.5.1"
        result = measure(inventory([mr(summaries=[], inline=[inline])]))
        self.assertEqual(result["combined"]["current_inline_findings"]["tp"], 0)

    def test_complete_discovery_required_for_both_populations(self):
        for field, value in (("updated_after_complete", False), ("all_open_at_pin_complete", False),
                             ("updated_after", "2026-12-14T17:00:00Z")):
            with self.subTest(field=field):
                data = inventory()
                data["projects"][0]["discovery"][field] = value
                with self.assertRaisesRegex(ValueError, "inventories required"):
                    measure(data)
        data = inventory()
        data["projects"].pop()
        with self.assertRaisesRegex(ValueError, "281 and 501"):
            measure(data)

    def test_bad_sha_naive_time_and_future_inventory_rejected(self):
        for record in (mr(head_sha=HEAD[:8]), mr(updated_at="2026-12-15T08:00:00"),
                       mr(updated_at="2026-12-16T00:00:00Z")):
            with self.subTest(record=record):
                with self.assertRaises(ValueError):
                    measure(inventory([record]))

    def test_output_is_deterministic_when_input_order_changes(self):
        data = inventory([mr(2), mr(1)], [mr(4), mr(3)])
        expected = json.dumps(measure(data), sort_keys=True)
        data["projects"].reverse()
        for project in data["projects"]:
            project["mrs"].reverse()
        self.assertEqual(json.dumps(measure(data), sort_keys=True), expected)


if __name__ == "__main__":
    unittest.main()
