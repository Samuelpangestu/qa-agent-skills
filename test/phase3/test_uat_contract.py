"""Word v2 acceptance regressions using synthetic XML and measured page data."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import check_uat_doc as checker
import check_uat_render as render
import uat_contract as contract
import uat_inline as inline
from uat_metrics import metric_values
from fill_uat_slots import data_blank

W = inline.W
ROLES = ("Business Owner", "Product Manager", "QA Lead")


def cases(count):
    return [dict(id=f"UAT-{i}", priority="High", feature=f"F{i%6}", status="PASS")
            for i in range(count)]


def sample_body():
    root = ET.Element(W+"document")
    body = ET.SubElement(root, W+"body")
    for _ in range(369):
        ET.SubElement(body, W+"p")

    def put(n, value):
        ET.SubElement(body[n], W+"t").text = value

    def table(n, *rows):
        body[n].tag = W+"tbl"
        ET.SubElement(body[n], W+"tr")
        for cells in rows:
            row = ET.SubElement(body[n], W+"tr")
            for value in cells:
                ET.SubElement(ET.SubElement(row, W+"tc"), W+"t").text = value

    table(63, ["1", "F0", "Filter", "Operator", "High", "UAT-0"])
    table(96, ["Jumlah Sesi UAT", "1 sesi"])
    table(28, *[[role, "QA", "", "", "Menunggu"] for role in ROLES])
    for n in (227, 230, 233, 236, 239, 295):
        table(n, ["1", "—", "—", "—", "—"])
    for n in contract.CHECKS:
        put(n, "[ ] Check")
    for n in contract.APPENDIX:
        put(n, "Link: Menunggu")
    for n, role in zip((254, 255, 256, 278, 280), ROLES + ROLES[:2]):
        put(n, role + ": Menunggu")
    for n in (267, 268, 269, 272, 273, 274):
        put(n, "Tidak berlaku")
    put(290, "Critical bugs: 0 open")
    put(219, "24-12-2026 · S1 · QA · UAT-0")
    return root, body


class WordContract(unittest.TestCase):
    def test_blank_fields_have_distinct_purposes(self):
        self.assertTrue(all(data_blank(63, n) for n in (17, 23, 29)))
        self.assertEqual(sum(data_blank(b, n) for b in (25, 28) for n in range(20)), 8)
        self.assertFalse(data_blank(32, 3))
        self.assertFalse(data_blank(63, 18))

    def test_dynamic_rows_and_source_order(self):
        ledger = cases(36)
        data = dict(scenarios=ledger, scope={x["feature"]: ["Filter", "QA"] for x in ledger},
                    bugs=[[f"BUG-{i}", "Low", "Open", "Tunda", "Ikon"] for i in range(5)])
        slots = {f"{i}.0.0": "[ ]" for i in contract.CHECKS + contract.APPENDIX}
        slots["32.3.1"] = "7"
        values = metric_values(ledger, "B", expand_features=True)
        contract.prepare_fields(data, values, slots)
        self.assertEqual(values["63.11.0"], "UAT-0, UAT-6, UAT-12, UAT-18, UAT-24, UAT-30")
        self.assertEqual(values["63.37.0"], "F5")
        self.assertEqual(values["184.49.0"], "TOTAL")
        self.assertEqual(values["184.50.0"], "36")
        self.assertEqual(values["221.25.0"], "BUG-4")
        self.assertEqual(values["32.3.1"], "7")
        self.assertEqual(values["122.0.0"], "[ ] ")
        del data["scope"]["F0"]
        with self.assertRaises(ValueError):
            contract.prepare_fields(data, values, slots)

    def test_contextual_rows_before_total(self):
        root, body = sample_body()
        for n in (184, 221):
            for label in ("detail", "TOTAL") if n == 184 else ("bug",):
                row = ET.SubElement(body[n], W+"tr")
                ET.SubElement(row, W+"t").text = label
        inline.extend_tables(root, 6, 5)
        self.assertEqual([inline.text(r) for r in body[184]], ["detail"]*4 + ["TOTAL"])
        self.assertEqual(len(body[221]), 2)
        self.assertEqual(len(body[63]), 5)

    def test_trace_includes_exclusions_and_rejects_blank_or_alias(self):
        ledger = cases(2)
        ledger[1]["status"] = "Descoped"
        rows = [[str(i), c["feature"], "Filter", "QA", "High", c["id"]] for i,c in enumerate(ledger)]
        self.assertTrue(contract.check_scope(rows, ledger))
        for value in ("", "SC1", "UAT-0"):
            rows[1][5] = value
            self.assertFalse(contract.check_scope(rows, ledger))

    def test_sessions(self):
        ledger = cases(3)
        ledger[1]["status"] = "BLOCKED"
        ledger[2]["status"] = "Not Executed"
        log = "24-12-2026 · S1 · QA · UAT-0 | 24-12-2026 · S2 · QA · UAT-1"
        self.assertTrue(checker.session_matches(log, "B", ledger))
        for bad in (log.replace("S2", "S1"), log.replace("24-", "32-"), log + ", UAT-2"):
            self.assertFalse(checker.session_matches(bad, "B", ledger))
        self.assertFalse(checker.session_matches(log, "A", ledger))

    def test_claims_outside_approval_table(self):
        claims = dict.fromkeys((254, 255, 256, 278, 280), "QA Lead: Approved 20-12-2026")
        for mode in "ABC":
            issues = contract.signoff_findings(mode, None, [], [], claims)
            self.assertEqual(sum(k == "SIGNOFF_CONFLICT" for k,_ in issues), 5)

    def test_signoff_reference_and_decision(self):
        claims = {n: role+": Lihat halaman 2" for n,role in
                  zip((254, 255, 256, 278, 280), ROLES + ROLES[:2])}
        rows = [[role, "QA", "24-12-2026", "Ref D1", "REJECTED"] for role in ROLES]
        self.assertFalse(contract.signoff_findings("C", "REJECTED", rows, [], claims))
        for i, invalid in ((2, "31-02-2026"), (3, ""), (4, "APPROVED")):
            changed = [row[:] for row in rows]
            changed[1][i] = invalid
            self.assertTrue(contract.signoff_findings("C", "REJECTED", changed, [], claims))

    def findings(self, root, mode="B", recommendation="APPROVED", status="PASS"):
        row = dict(cases(1)[0], status=status)
        group = [None, ET.Element(W+"tbl")] + [ET.Element(W+"p") for _ in range(22)]
        for key in inline.COLUMNS:
            ET.SubElement(group[1], W+"t").text = key
            ET.SubElement(group[1], W+"t").text = row.get(key, "dummy")
        with patch.object(inline, "bounds", return_value=(190, 218)), patch.object(
                inline, "blocks", return_value=[group]):
            return {k for k,_ in contract.inspect_report(root, mode, [row], {}, recommendation)}

    def test_exit_claims_critical_counts_and_retest(self):
        root, body = sample_body()
        self.assertEqual(self.findings(root), set())
        ET.SubElement(body[250], W+"t").text = "All business flows validated"
        body[290][0].text = "Critical bugs: 1 open"
        body[227][1][1][0].text = "Feedback detail"
        body[96][1][1][0].text = "5 sesi"
        body[122][0].text = "XCheck"
        codes = self.findings(root, recommendation="REJECTED", status="FAIL")
        self.assertTrue({"CRITICAL_BUG_COUNT", "RETEST_ACTION", "RESULT_CLAIM",
                         "SAMPLE_CONTENT", "SESSION_COUNT", "CHECKBOX_SPACING"} <= codes)
        ET.SubElement(body[358], W+"t").text = "[x] All acceptance criteria validated"
        self.assertIn("MODE_A_HAS_RESULTS", self.findings(root, "A", "DITUNDA", "Not Executed"))

    def test_conditional_requires_trace_and_threshold(self):
        root, body = sample_body()
        codes = self.findings(root, recommendation="CONDITIONAL", status="FAIL")
        self.assertTrue({"CONDITION_TRACE", "EXIT_CRITERIA"} <= codes)
        for n, value in enumerate(("UAT-0 test", "PIC: QA", "Target: 25-12-2026"), 267):
            body[n][0].text = value
        self.assertEqual(self.findings(root, recommendation="CONDITIONAL"), set())
        self.assertIn("INACTIVE_CONDITION", self.findings(root))


class RenderContract(unittest.TestCase):
    def test_split_rows_conditions_and_checkbox(self):
        pages = [([], [])]*6 + [
            ([(142, 144, 1, "XCheck"), (720, 110, 1, "Software")], [1]),
            ([(138, 120, 1, "PIC: QA")], [1]),
            ([(138, 120, 1, "Target: 25-12-2026")], [])]
        self.assertEqual(set(render.flow_checks(pages)), {
            ("ORPHAN_TABLE_HEADER", 7), ("TABLE_FRAGMENT", 8),
            ("CHECKBOX_SPACING", 7), ("SPLIT_CONDITION", 8, 9)})

    def test_toc_must_match_print_cache_and_heading(self):
        title = "6.5 Log Sesi UAT"
        pages = [([], [])]*7
        pages[2] = ([(140, 100, 1, title), (140, 490, 1, "7")], [])
        pages[6] = ([(160, 100, 1, "Log Sesi UAT")], [])
        values = {"32.3.0": title, "32.3.1": "7"}
        self.assertEqual(render.toc_mismatches(pages, values), ([], 1, 1))
        values["32.3.1"] = "8"
        self.assertEqual(len(render.toc_mismatches(pages, values)[0]), 1)
        values["32.3.1"] = "7"
        pages[2][0][1] = (140, 490, 1, "6")
        self.assertEqual(render.toc_mismatches(pages, values)[0][0]["printed"], "6")
        with self.assertRaises(ValueError):
            render.toc_updates(pages + [pages[6]], values)
