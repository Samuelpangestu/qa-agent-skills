"""Reference calculations for the five three-scenario v2 cases."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from uat_metrics import metric_values


def ledger(*states):
    return [dict(id=f"UAT-{n}", status=status, priority=priority, feature=feature,
                 actual="DS-02 · 10-12-2026 · Owner · Later release")
            for n, (status, priority, feature) in enumerate(zip(
                states, ("Critical", "High", "Medium"), ("Login", "History", "Refund")), 1)]


class Metrics(unittest.TestCase):
    def test_all_groups_and_rates(self):
        for states, numerator, rate in [
                (("PASS", "PASS", "PASS"), 3, "100.0%"),
                (("PASS", "FAIL", "PASS"), 2, "66.7%"),
                (("FAIL", "PASS", "FAIL"), 1, "33.3%"),
                (("FAIL", "FAIL", "FAIL"), 0, "0.0%")]:
            values = metric_values(ledger(*states), "B")
            self.assertEqual(values["181.22.0"], f"{numerator}/3")
            self.assertEqual(values["181.23.0"], rate)
            self.assertEqual(values["153.0.0"], "Execution rate = 100.0%")
            self.assertEqual(values["263.0.0"], "[ ] CONDITIONAL")
            for table, length in [(184, 4), (187, 5)]:
                rows = [[values[f"{table}.{i*7+j}.0"] for j in range(7)]
                        for i in range(1, length+1)]
                self.assertEqual(rows[-1][:6], ["TOTAL", "3", str(numerator),
                                                 str(3-numerator), "0", rate])
                for row, status in zip(rows, states):
                    self.assertEqual(row[5:], ["100.0%" if status == "PASS" else "0.0%", status])
                if table == 187:
                    self.assertEqual(rows[-2], ["Low", "0", "0", "0", "0", "N/A", "—"])

    def test_plan_and_unexecuted(self):
        rows = ledger(*(["Not Executed"]*3))
        v = metric_values(rows, "A")
        self.assertEqual(v["158.0.0"], "Critical pass rate = 0/1 (—)")
        self.assertEqual(v["181.23.0"], "N/A")
        self.assertEqual(v["153.0.0"], "Execution rate = 0.0%")
        self.assertEqual(v["181.19.0"], "3")
        self.assertEqual(v["187.40.0"], "—")
        for status in ("PASS", "FAIL", "BLOCKED"):
            with self.assertRaisesRegex(ValueError, "MODE_A_HAS_RESULTS"):
                metric_values(ledger(status), "A")
        v = metric_values(ledger("BLOCKED", "Not Executed", "PASS"), "B")
        self.assertEqual(v["181.23.0"], "33.3%")
        self.assertEqual(v["153.0.0"], "Execution rate = 33.3%")
        self.assertEqual(v["181.16.0"], "1")

    def test_decision_requires_source(self):
        rows = ledger("PASS", "Descoped", "FAIL")
        for mode, decision in [("A", "APPROVED"), ("B", "REJECTED"), ("C", None)]:
            with self.assertRaises(ValueError):
                metric_values(rows, mode, decision)
        for decision, index in [("REJECTED", 286), ("APPROVED", 245), ("CONDITIONAL", 263)]:
            v = metric_values(rows, "C", decision)
            self.assertEqual(v[f"{index}.0.0"].strip(), "[x] " + decision)
            self.assertEqual(v["19.14.0"].count("[x]"), 1)
            self.assertEqual(v["181.22.0"], "1/2")
            self.assertEqual(v["181.23.0"], "50.0%")
            self.assertEqual(v["153.0.0"], "Execution rate = 100.0%")
            self.assertEqual(v["187.19.0"], "N/A")
            self.assertEqual(v["158.0.0"], "Critical pass rate = 1/1 (100.0%)")

    def test_unsupported_or_invalid_input_cannot_change_scope_silently(self):
        rows = ledger("Descoped")
        self.assertEqual(metric_values(rows, "B")["181.23.0"], "N/A")
        for proof in ("Approved", "DS · 31-02-2026 · Owner · Invalid",
                      "DS · 10-12-2026 · — · Invalid"):
            with self.assertRaisesRegex(ValueError, "DESCOPE_PROOF"):
                metric_values([dict(rows[0], actual=proof)], "B")
        with self.assertRaises(ValueError):
            metric_values(rows + rows, "B")
        with self.assertRaises(ValueError):
            metric_values([dict(rows[0], feature=str(n), id=str(n)) for n in range(4)], "B")
