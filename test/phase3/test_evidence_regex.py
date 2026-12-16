"""Current-head evidence and literal-regex regressions; no external requests."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import review
import consumer_output
import severity_table

FIXTURES = Path(__file__).parent / "fixtures" / "evidence-regex"
GUARD = SimpleNamespace(strip_ungrounded_recommendations=lambda text, _: (text, []),
                        ungrounded_suggestion_reason=lambda *args: None)


def context(mr=679):
    return json.loads((FIXTURES / f"mr{mr}.json").read_text())


def bound_run(ctx, **overrides):
    return dict(kind="scenario_execution", result="PASS", command="npx playwright test scenario.spec.ts",
                tested_sha=ctx["head_sha"], branch=ctx["branch"], scope=ctx["impacted_scope"], **overrides)


class EvidenceRegexTests(unittest.TestCase):
    def test_both_audited_evidence_gaps_are_blockers(self):
        for mr in (678, 679):
            with self.subTest(mr=mr):
                findings = review.check_execution_evidence(context(mr))
                self.assertEqual([(x.rule_id, x.severity) for x in findings], [("R3", "BLOCKER")])
                self.assertIn("does not demonstrate a failed", findings[0].impact)

    def test_text_execution_with_full_binding_covers_multiple_runs(self):
        ctx = context()
        first = bound_run(ctx)
        second = copy.deepcopy(first)
        first["scope"] = ctx["impacted_scope"][:3]
        second["scope"] = ctx["impacted_scope"][3:]
        ctx["runs"] = [first, second]
        self.assertEqual(review.check_execution_evidence(ctx), [])

    def test_each_missing_or_wrong_binding_fails(self):
        for key, value in (("command", ""), ("tested_sha", "a" * 40), ("branch", "other"),
                           ("scope", []), ("result", "UNKNOWN"), ("kind", "static_review")):
            with self.subTest(key=key):
                ctx = context()
                run = bound_run(ctx)
                run[key] = value
                ctx["runs"] = [run]
                self.assertEqual(len(review.check_execution_evidence(ctx)), 1)

    def test_matching_sha_without_command_does_not_borrow_other_run_binding(self):
        ctx = context()
        a = bound_run(ctx)
        b = bound_run(ctx)
        a.pop("command")
        b["tested_sha"] = "a" * 40
        ctx["runs"] = [a, b]
        self.assertEqual(len(review.check_execution_evidence(ctx)), 1)

    def test_uninspected_context_is_not_silently_clean(self):
        for key, value in (("inventory_complete", False), ("head_sha", "7bf3951e"),
                           ("impacted_scope", []), ("branch", "")):
            ctx = context()
            ctx[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                review.check_execution_evidence(ctx)

    def test_regex_literal_oracle_gap_and_controls(self):
        source = (FIXTURES / "literal-regex.ts").read_text()
        self.assertEqual([(x.rule_id, x.severity) for x in review.check_unescaped_literal_regex(source, "flow.ts")],
                         [("R17", "WARNING")])
        controls = [
            source.replace("options.reasonValue ?? 'Rejected by Example automation'", "escapeRegExp(options.reasonValue ?? 'Rejected by Example automation')"),
            source.replace("options.reasonValue ?? 'Rejected by Example automation'", "'Rejected by Example automation'"),
            source.replace("reasonValue?: string", "reasonValue?: RegExp"),
            "// new RegExp(options.reasonValue)\n" + 'const example = "new RegExp(options.reasonValue)";',
            source.replace("minion.rejectRenewal", "patternApi.acceptPattern"),
        ]
        for control in controls:
            with self.subTest(control=control):
                self.assertEqual(review.check_unescaped_literal_regex(control, "flow.ts"), [])

    def test_context_blocker_survives_summary_normalization_without_fake_inline(self):
        text, inline = consumer_output.normalize("- Test Evidence: Present\n- Hasil test tampak diperbarui setelah update code: Ya\n### Final Recommendation\nAPPROVED", [], [],
                                                 review, severity_table, GUARD, mr_context=context())
        self.assertIn("NEEDS CHANGES", text)
        self.assertNotIn("Test Evidence: Present", text)
        self.assertNotIn("setelah update code: Ya", text)
        self.assertEqual(len(consumer_output.finding_blocks(text)["BLOCKER"]), 1)
        self.assertEqual(inline, [])

    def test_regex_warning_survives_model_omission(self):
        source = (FIXTURES / "literal-regex.ts").read_text()
        text, inline = consumer_output.normalize("", [], [("flow.ts", source, {7})],
                                                 review, severity_table, GUARD)
        found = [f for f in inline if f["rule_id"] == "R17"]
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["severity"], "warning")
        self.assertIn("unescaped", text)

    def test_context_cli_exit_codes_and_json(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/review.py"), "--mr-context",
                                 str(FIXTURES / "mr679.json"), "--json"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)[0]["rule"], "R3")
        ctx = context()
        ctx["inventory_complete"] = False
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "context.json"
            path.write_text(json.dumps(ctx))
            result = subprocess.run([sys.executable, str(ROOT / "scripts/review.py"), "--mr-context", str(path)],
                                    capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("incomplete", result.stderr)


if __name__ == "__main__":
    unittest.main()
