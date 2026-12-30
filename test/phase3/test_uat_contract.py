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
    table(19, ["Periode", "20-12-2026 s/d 24-12-2026"])
    table(22, ["1", "24-12-2026", "UAT", "Tim"])
    table(58, *[[role, "QA"] for role in ROLES])
    table(99, ["VPN Required", "[ ] Ya [x] Tidak"])
    table(96, ["Mulai", "20-12-2026"], ["Selesai", "24-12-2026"], ["Jumlah Sesi UAT", "1 sesi"])
    table(28, *[[role, "QA", "", "", "Menunggu"] for role in ROLES])
    for n in (227, 230, 233, 236, 239, 295):
        table(n, ["1", "—", "—", "—", "—"])
    for n in contract.CHECKS:
        put(n, "[x] Check" if n == 160 else "[ ] Check")
    for n in contract.APPENDIX:
        put(n, "Link: Menunggu")
    for n, role in zip((254, 255, 256, 278, 280), ROLES + ROLES[:2]):
        put(n, role + ": Menunggu")
    for n in (267, 268, 269, 270, 272, 273, 274, 275):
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

    def test_original_session_reuses_toc_and_heading_context(self):
        root, body = sample_body()
        ET.SubElement(body, W+"sectPr")
        for n, label in [(189, "Detail Hasil Testing"), (216, "Scenario #2: ..."), (218, inline.STUB)]:
            ET.SubElement(body[n], W+"t").text = label
        ET.SubElement(body[189], W+"bookmarkStart", {W+"name": "detail", W+"id": "27"})
        ET.SubElement(body[189], W+"bookmarkEnd", {W+"id": "27"})
        ET.SubElement(body[189], W+"pPr", {W+"test": "immutable"})
        row = ET.SubElement(body[32], W+"p")
        link = ET.SubElement(row, W+"hyperlink", {W+"anchor": "detail"})
        ET.SubElement(link, W+"t").text = "6.4. Detail Hasil Testing"
        ET.SubElement(link, W+"t").text = "13"
        for n in (219, 244):
            body[n].clear()
            ET.SubElement(body[n], W+"r")
        for name in ("Role", "Username", "Password", "Tujuan"):
            ET.SubElement(body[109], W+"t").text = name
        inline.original_slots(root)
        self.assertEqual(len(body), 370)
        self.assertEqual(inline.text(body[218]), "Log Sesi UAT")
        self.assertEqual(body[218].find(W+"pPr").attrib, body[189].find(W+"pPr").attrib)
        self.assertEqual(body[32][1][0].get(W+"anchor"), body[218].find(W+"bookmarkStart").get(W+"name"))
        self.assertEqual(link.get(W+"anchor"), "detail")
        self.assertEqual(body[109][2].text, "Referensi Kredensial")
        with self.assertRaises(ValueError):
            inline.original_slots(root)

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

    def test_history_and_session_must_match_dates_and_tester(self):
        root, body = sample_body()
        body[22][1][1][0].text = "QA Team"
        body[219][0].text = "18-12-2026 · S1 · QB · UAT-0"
        body[99][1][1][0].text = "[ ] Ya [ ] Tidak"
        body[28][1][1][0].text = "QB"
        self.assertTrue({"HISTORY_DATE", "SESSION_PERIOD", "SESSION_DETAIL",
                         "VPN_CHOICE", "PARTICIPANT_CONFLICT"} <= self.findings(root))

    def test_rejected_and_low_claims_in_other_branches(self):
        root, body = sample_body()
        for n, text in [(251, "Stakeholder approval obtained"), (177, "1 bug Low tertutup"),
                        (291, "Alasan: Pass rate 30/34 di bawah target")]:
            ET.SubElement(body[n], W+"t").text = text
        body[270][0].text = "Must be resolved before release"
        self.assertTrue({"APPROVAL_CLAIM", "LOW_BUG_COUNT", "CONDITION_TAIL", "PASS_FRACTION"}
                        <= self.findings(root, recommendation="REJECTED"))

    def test_pending_cases_remain_in_denominator(self):
        rows = cases(35)
        for row, status in zip(rows[-5:], ["FAIL"]*3 + ["BLOCKED", "Not Executed"]):
            row["status"] = status
        fields = dict.fromkeys(range(370), "Tidak berlaku")
        fields[291] = "Alasan: Pass rate 30/34"
        def codes():
            return {k for k, _ in contract.narrative_findings(fields, "REJECTED", "REJECTED", rows, {}, "C")}
        self.assertIn("PASS_FRACTION", codes())
        fields[291] = "Alasan: Pass rate 30/35"
        self.assertEqual(codes(), set())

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
        row = dict(cases(1)[0], status=status, date="24-12-2026", tester="QA", duration="10 menit")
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
        body[96][-1][1][0].text = "5 sesi"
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
    def test_inline_breaks_preserve_source_and_avoid_stretched_evidence(self):
        url = "EV5 https://qa.example.test/proofs/payment/transactions/staging/case.png"
        wrapped = inline.evidence_text(url)
        self.assertIn("/\u200bpayment", wrapped)
        self.assertIn("https://qa.", wrapped)
        self.assertEqual(wrapped.replace("\u200b", ""), url)
        log = "08-12-2026 · S1 · T · UAT-001 | 10-12-2026 · S2 · T · UAT-002"
        protected = inline.session_text(log)
        self.assertIn("10-\u206012-\u20602026", protected)
        self.assertEqual(protected.replace("\u2060", ""), log)
        self.assertTrue(checker.session_matches(protected, "C", [
            {"id": "UAT-001", "status": "PASS"}, {"id": "UAT-002", "status": "FAIL"}]))
        lines = [(140, 144, 201, "Screenshot:"), (140, 492, 526, "EV5"),
                 (160, 110, 500, "UAT-002 | 10-12-"), (179, 110, 250, "2026 · S2")]
        self.assertEqual(render.flow_checks([([], [])]*6 + [(lines, [])]),
                         [("EVIDENCE_GAP", 7, 291), ("SPLIT_DATE", 7)])

    def test_section_numbers_printed_separately_and_inline(self):
        values = {"32.1.0": "2.1. Yang Termasuk", "32.2.0": "2.2. Yang Tidak Termasuk"}
        lines = [(150, 100, 120, "2.1."), (150, 130, 208, "Yang Termasuk"),
                 (280, 100, 305, "2.2. Yang Tidak Termasuk")]
        pages = [([], [])]*6 + [(lines, [])]
        self.assertFalse(render.heading_numbers(pages, values))
        lines[0] = (150, 100, 120, "21.1.")
        lines[2] = (280, 100, 305, "21.2. Yang Tidak Termasuk")
        self.assertEqual(render.heading_numbers(pages, values),
                         [("HEADING_NUMBER", "2.1.", [7]), ("HEADING_NUMBER", "2.2.", [7])])
        lines.pop(0)
        self.assertEqual(render.heading_numbers(pages, values)[0], ("HEADING_NUMBER", "2.1.", []))

    def test_split_corrected_header_in_column(self):
        lines = [(144, 110, 130, "Traceab"), (163, 110, 130, "ility")]
        pages = [([], [])]*6 + [(lines, [(140, 100, 300)])]
        self.assertEqual(render.split_labels(pages), [("SPLIT_CELL_WORD", 7, 7, "Traceability", 110)])
        lines[1] = (163, 160, 180, "ility")
        self.assertEqual(render.split_labels(pages), [])

    def test_legacy_and_rehashed_master_rejected_before_generation(self):
        from fill_uat_slots import prepare
        for digest in (inline.ORIGINAL, inline.FIXED, "0"*64):
            with patch("fill_uat_slots.inventory", return_value={"sha256": digest, "slots": [None]*965}):
                with self.assertRaisesRegex(ValueError, "official"):
                    prepare(None, {"sha256": digest})

    def test_split_rows_conditions_and_checkbox(self):
        pages = [([], [])]*6 + [
            ([(142, 144, 1, "XCheck"), (720, 110, 1, "Software")], [1]),
            ([(138, 120, 1, "PIC: QA")], [1]),
            ([(138, 120, 1, "Target: 25-12-2026")], [])]
        self.assertEqual(set(render.flow_checks(pages)), {
            ("ORPHAN_TABLE_HEADER", 7), ("TABLE_FRAGMENT", 8),
            ("CHECKBOX_SPACING", 7), ("SPLIT_CONDITION", 8, 9)})

    def test_hardware_header_and_fixed_grid_split(self):
        pages = [([], [])]*6 + [
            ([(700, 100, 110, "N"), (719, 101, 109, "o"), (730, 110, 190, "Jenis Device")], [1]),
            ([(140, 112, 170, "Desktop")], [1])]
        self.assertIn(("ORPHAN_TABLE_HEADER", 7), render.flow_checks(pages))
        self.assertEqual(render.split_labels(pages), [("SPLIT_CELL_WORD", 7, 7, "No", 100)])
        pages[6][0][1] = (719, 240, 250, "o")
        self.assertFalse(render.split_labels(pages))

    def test_condition_tail_on_following_page(self):
        pages = [([], [])]*6 + [
            ([(690, 144, 200, "PIC: QA"), (710, 144, 300, "Target: 25-12-2026")], []),
            ([(140, 144, 280, "Uji ulang sebelum rilis")], [])]
        self.assertEqual(render.flow_checks(pages, {"270.0.0": "Uji ulang sebelum rilis"}),
                         [("SPLIT_CONDITION", 7, 8)])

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
