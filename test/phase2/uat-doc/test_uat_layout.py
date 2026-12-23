"""Synthetic layout regressions. Never commit a customer template or report."""
import sys
import tempfile
import unittest
from importlib.util import find_spec
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from check_uat_doc import (W_NS, check, detail_findings, register_findings,
                           text_only_findings, _template_format_findings)
from check_uat_render import HEADINGS, compare, scan, page_checks
from fill_uat_slots import fill, inventory


class WordLayout(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        self.body = ('<w:p><w:r><w:t>Title</w:t><w:tab/><w:t>1</w:t></w:r></w:p>'
                     '<w:p><w:r><w:rPr/></w:r></w:p><w:p><w:r><w:br/></w:r></w:p>')
        self.source = self.package("original", self.body)

    def package(self, name, body, rel="original"):
        path = self.path / (name + ".docx")
        with ZipFile(path, "w") as z:
            z.writestr("word/document.xml",
                       f'<w:document xmlns:w="{W_NS["w"]}"><w:body>{body}'
                       '</w:body></w:document>')
            z.writestr("word/_rels/document.xml.rels", rel)
        return path

    @unittest.skipUnless(find_spec("lxml"), "requires lxml for filling")
    def test_fill_toc_cache_and_empty_run_without_touching_tab(self):
        data = inventory(self.source)
        data["values"] = {"0.0.1": "7", "1.0.0": "Dummy & Co"}
        dest = self.path / "result.docx"
        fill(self.source, data, dest)
        self.assertEqual([s["text"] for s in inventory(dest)["slots"]],
                         ["Title", "7", "Dummy & Co"])
        self.assertEqual(text_only_findings(dest, self.source), [])
        with self.assertRaises(FileExistsError):
            fill(self.source, data, dest)
        for change in [{"sha256": "wrong"}, {"values": {"3.0.0": "x"}},
                       {"values": {"0.0.1": "a\nb"}}]:
            bad = self.path / "bad.docx"
            with self.assertRaises(ValueError):
                fill(self.source, {**data, **change}, bad)
            self.assertFalse(bad.exists())

    def test_controls_runs_drawings_and_relationships_are_protected(self):
        for replacement in ["", "<w:br/>" * 2, "<w:drawing/>", "<w:tab/>",
                            '<w:rPr><w:sz w:val="36"/></w:rPr>']:
            altered = self.package("altered", self.body.replace("<w:br/>", replacement))
            self.assertEqual(text_only_findings(altered, self.source)[0][0],
                             "STRUCTURE_DRIFT")
        altered = self.package("altered", self.body, "new target")
        self.assertEqual(text_only_findings(altered, self.source)[0][0], "PACKAGE_DRIFT")

    def test_manual_padding_is_not_a_formatting_workaround(self):
        bad = self.package("padded", self.body.replace("Title", "    Title"))
        self.assertEqual(text_only_findings(bad, self.source)[0][0], "TEXT_PADDING")

    def test_table_spacer_is_not_an_extra_slot(self):
        source = self.package("source", "<w:tbl/><w:p><w:r/></w:p>")
        filled = self.package("filled", "<w:tbl/><w:p><w:r><w:t>Note</w:t></w:r></w:p>")
        self.assertEqual(text_only_findings(filled, source)[0][0], "TABLE_SPACER_FILLED")

    def test_wrong_context_even_when_both_tables_align(self):
        def table(label, width):
            return (f'<w:tbl><w:tblGrid><w:gridCol w:w="{width}"/></w:tblGrid>'
                    f'<w:tr><w:tc><w:p><w:r><w:t>{label}</w:t></w:r></w:p>'
                    '</w:tc></w:tr></w:tbl>')
        body = table("Schedule", 1800) + table("Scenario ID", 4270)
        source = self.package("source", body)
        filled = self.package("filled", body + table("Scenario ID", 1800))
        issues = _template_format_findings(filled, source)
        self.assertIn("SCENARIO_GRID", {k for k, _ in issues})


class RenderLayout(unittest.TestCase):
    def sample(self):
        lines = [(140, 72, 220, "Pendahuluan")]
        rules = []
        for i, name in enumerate(HEADINGS):
            lines.append((155 + 60*i, 100, 345, name))
            if i < 3:
                rules.append((175 + 60*i, 100, 290))
                lines.append((176 + 60*i, 107, 154, "Total"))
        lines.extend([(370, 100, 220, "Scenario #1: demo"),
                      (390, 107, 180, "Scenario ID"),
                      (440, 100, 180, "Business Flow:"),
                      (475, 100, 180, "Langkah Test:"),
                      (500, 115, 195, "1. Test"),
                      (530, 100, 180, "Scenario #2: demo"),
                      (550, 100, 235, "REGISTER.md"),
                      (590, 72, 102, "7."),
                      (590, 100, 300, "Keputusan Penerimaan Bug"),
                      (621, 77, 155, "Bug ID")])
        rules.extend([(389, 100, 214), (620, 72, 450)])
        return [([(156, 72, 90, "title")], [])] * 6 + [(lines, rules)]

    def test_continuation_does_not_borrow_bug_grid(self):
        ref = scan(self.sample())
        self.assertFalse(compare(ref, ref)["findings"])
        self.assertEqual(sum(a[0] == "detail" for a in ref[0]), 1)

    def test_shift_width_orphan_blank_and_overflow(self):
        pages = self.sample()
        lines, rules = pages[-1]
        rules[3] = (389, 72, 190)
        lines.append((700, 100, 550, "8.2."))
        pages.append(([], []))
        found = compare(scan(self.sample()), scan(pages))["findings"]
        self.assertTrue({"LEFT_EDGE_RENDER", "TABLE_WIDTH_RENDER", "ORPHAN_HEADING",
                         "BLANK_PAGE", "BODY_OVERFLOW"} <= {a[0] for a in found})

    @unittest.skipUnless(find_spec("pymupdf"), "requires PyMuPDF")
    def test_pdf_typography_border_and_header_mutations(self):
        import pymupdf

        with pymupdf.open() as original, pymupdf.open() as changed:
            for doc, shift in ((original, 0), (changed, 8)):
                doc.new_page()
                page = doc.new_page()
                page.insert_text((72 + shift, 80), "Header")
                page.insert_text((100 + shift, 200), "Heading", fontsize=14 + shift)
                page.draw_line((100, 240 + shift), (300 + shift, 240 + shift))
            self.assertEqual(page_checks(original, original)[0], [])
            codes = {f[0] for f in page_checks(original, changed)[0]}
            self.assertTrue({"HEADER_RENDER", "MARKER_FONT", "MARKER_LEFT",
                             "MARKER_VERTICAL", "BORDER_DRIFT", "BORDER_VERTICAL"} <= codes)

    def test_no_reference_anchors_is_unverified(self):
        with self.assertRaises(ValueError):
            compare(scan([]), scan([]))


class Register(unittest.TestCase):
    def setUp(self):
        self.register = """Mode: B
| REQ | AC | sourceQuote | ID Skenario | Feature | Prioritas | Status | Evidence |
| R1 | AC1 | Menu tampil | UAT-01 | Menu | Critical | FAIL | EV1 |
## Log Sesi UAT\nS1\n### 1. UAT-01 · Menu
1. Klik
Hasil aktual atau alasan — Menu kosong
FAIL · [EV1](https://example.test/1)
"""
        self.report = """### 6.1 Ringkasan Keseluruhan
Critical pass rate = 0/1 (0,0%)
### 6.2 Hasil per Feature
| Feature | Total | Passed | Failed | Blocked | Rate | Status |
| Menu | 1 | 0 | 1 | 0 | 0,0% | FAIL |
| TOTAL | 1 | 0 | 1 | 0 | 0,0% | FAIL |
### 6.3 Hasil per Prioritas
| Prioritas | Total | Passed | Failed | Blocked | Rate | Status |
| Critical | 1 | 0 | 1 | 0 | 0,0% | FAIL |
| TOTAL | 1 | 0 | 1 | 0 | 0,0% | FAIL |
### 6.4 Detail Hasil Testing
Scenario #1: Menu
| Scenario ID | UAT-01 |
| Feature | Menu |
| Prioritas | Critical |
| Status | FAIL |
Business Flow:\nGiven session\nWhen open\nThen visible\nLangkah Test:\nKlik\nExpected Result:\nMenu\nActual Result:\nKosong\nEvidence: EV1
Notes/Comments: R1 AC1
Scenario #2: tidak digunakan
REGISTER.md
### 10.1 Referensi Test Scenarios
REGISTER.md
"""

    def codes(self, register=None, report=None):
        return {code for code, _ in register_findings(
            report or self.report, register or self.register, "B", [1, 0, 1, 0, 0])}

    def test_evidence_trace_steps_and_rate(self):
        self.assertEqual(self.codes(), set())
        for old, new, code in [("[EV1]", "[EV2]", "MISSING_EVIDENCE"),
                               ("Menu tampil", "—", "REGISTER_ROW"),
                               ("1. Klik", "3. Klik", "SCENARIO_ORDER"),
                               ("FAIL |", "PASS |", "SCENARIO_TOTAL")]:
            self.assertIn(code, self.codes(self.register.replace(old, new)))
        self.assertIn("CRITICAL_RATE", self.codes(report=self.report.replace("0/1", "1/1")))
        self.assertIn("GROUP_TOTAL", self.codes(report=self.report.replace("0,0%", "90,0%")))

    def test_reversed_block_and_forbidden_decision(self):
        report = self.report.replace("Scenario #1:", "Scenario #3:")
        self.assertIn("SCENARIO_ORDER", {k for k, _ in detail_findings(report, "B", [])})
        codes = {k for k, _ in check("Mode: B\n[x] APPROVED\nOTP: dummy")}
        self.assertTrue({"MODE_B_DECISION", "SECRET_PRESENT"} <= codes)
