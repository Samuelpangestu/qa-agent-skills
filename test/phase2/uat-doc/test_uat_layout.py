"""Synthetic layout regressions. Never commit a customer template or report."""
import sys
import tempfile
import unittest
from importlib.util import find_spec
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from check_uat_doc import (W_NS, check, inline_findings,
                           text_only_findings, _template_format_findings)
from check_uat_render import HEADINGS, compare, scan, page_checks, scenario_checks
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


class InlineScenarios(unittest.TestCase):
    def setUp(self):
        from xml.etree import ElementTree as ET
        import uat_inline as u
        self.u = u

        def para(label):
            props = "<w:pPr><w:numPr/></w:pPr>" if label == "step" else ""
            return f"<w:p>{props}<w:r><w:t>{label}</w:t></w:r></w:p>"

        table = "<w:tbl>" + "".join(para(key) + para("value") for key in
                ("Scenario ID", "Feature", "Prioritas", "Tested By",
                 "Tanggal Test", "Durasi", "Status")) + "</w:tbl>"
        labels = ["", "Business Flow:", "Given", "When", "Then", "", "Langkah Test:",
                  "step", "step", "step", "", "Expected Result:", "expected",
                  "", "Actual Result:", "actual", "", "Evidence:", "e", "v",
                  "", "Notes/Comments:", "notes", "", "Scenario #2:", "", u.STUB,
                  "", "Keputusan Penerimaan Bug"]
        body = (para("[Project]") + para("User Acceptance Testing bertujuan untuk:")
                + para("Detail Hasil Testing") + para("Scenario #1:") + table
                + "".join(map(para, labels)))
        self.root = ET.fromstring(
            f'<w:document xmlns:w="{W_NS["w"]}"><w:body>{body}</w:body></w:document>')
        self.row = dict.fromkeys(u.FIELDS, "text")
        self.row.update(status="FAIL", feature="Menu", priority="Critical",
                        evidence="EV1 https://example.test/1", steps=["Klik"])
        self.report = """Mode: B · Tujuan User Acceptance Testing
### 6.1 Ringkasan Keseluruhan
| Metric | Count |
| Dieksekusi | 1 |
Critical pass rate = 0/1 (0,0%)
### 6.2 Hasil per Feature
| Feature | Total | Passed | Failed | Blocked | Rate | Status |
| Menu | 1 | 0 | 1 | 0 | 0,0% | FAIL |
| TOTAL | 1 | 0 | 1 | 0 | 0,0% | FAIL |
### 6.3 Hasil per Prioritas
| Prioritas | Total | Passed | Failed | Blocked | Rate | Status |
| Critical | 1 | 0 | 1 | 0 | 0,0% | FAIL |
| TOTAL | 1 | 0 | 1 | 0 | 0,0% | FAIL |
### 10.3 Test Evidence
Log Sesi UAT · S1
"""

    def codes(self, report=None):
        return {code for code, _ in inline_findings(
            report or self.report, self.root, "B", [1, 0, 1, 0, 0])}

    def test_evidence_trace_steps_and_rate(self):
        self.u.populate(self.root, [self.row])
        self.assertEqual(self.codes(), set())
        self.assertIn("SESSION_LOG", self.codes(self.report.replace("Log Sesi UAT", "Omitted")))
        self.assertIn("CRITICAL_RATE", self.codes(self.report.replace("0/1", "1/1")))
        self.assertIn("GROUP_TOTAL", self.codes(self.report.replace("0,0%", "90,0%")))
        self.assertIn("EXTERNAL_SCENARIOS", self.codes(self.report + "REGISTER.md"))
        group = next(self.u.blocks(self.root))
        for j, code in [(-6, "MISSING_EVIDENCE"), (-2, "MISSING_SOURCE_QUOTE"),
                        (-9, "SCENARIO_DETAIL"), (9, "SCENARIO_ORDER")]:
            next(group[j].iter(self.u.W + "t")).text = "—"
            self.assertIn(code, self.codes())

    def test_missing_original_slot_and_excess_steps(self):
        from copy import deepcopy
        from fill_uat_slots import apply_values
        for value in ("", "   ", "[Needs confirmation]"):
            with self.assertRaisesRegex(ValueError, "missing values"):
                apply_values(deepcopy(self.root), dict(
                    mode="A", scenarios=[self.row], values={"0.0.0": value}))
        self.u.populate(self.root, [dict(self.row, steps=["one", "two", "three", "four"])])
        group = next(self.u.blocks(self.root))
        self.assertEqual([self.u.text(e) for e in group[9:-14]],
                         ["one", "two", "three", "four"])
        self.assertIn("SCENARIO_DETAIL", {k for k, _ in self.u.inspect(self.root, "A")[0]})

    def test_repeat_and_check_last_block(self):
        from copy import deepcopy
        from fill_uat_slots import apply_values
        example = deepcopy(self.root)
        rows = [dict(self.row, id=str(i), steps=["Klik"] * (1 + i % 5)) for i in range(50)]
        data = dict(mode="B", scenarios=rows, values={"0.0.0": "Demo"})
        for bad in [dict(values={}), dict(mode="D"), dict(scenarios=[]),
                    dict(scenarios=[dict(self.row, actual="")])]:
            with self.assertRaises(ValueError):
                apply_values(deepcopy(example), {**data, **bad})
        apply_values(self.root, data)
        self.u.align_template(example, self.root)
        groups = list(self.u.blocks(self.root))
        self.assertEqual(len(groups), 50)
        self.assertEqual(self.u.inspect(self.root, "B")[0], [])
        self.assertEqual([len(b) for b in self.u.blocks(example)], [len(b) for b in groups])
        self.assertIn("SCENARIO_TOTAL", self.codes())
        next(groups[-1][9].iter(self.u.W + "t")).text = "6."
        self.assertIn("SCENARIO_ORDER", self.codes())
        next(groups[-1][0].iter(self.u.W + "t")).text = "Scenario #2: repeated"
        self.assertIn("SCENARIO_ORDER", self.codes())

    def test_descope_must_stay_in_body(self):
        self.u.populate(self.root, [self.row, dict(self.row, id="other", status="Descoped")])
        self.assertIn("DESCOPE_PROOF", self.codes())
        group = list(self.u.blocks(self.root))[1]
        next(group[-9].iter(self.u.W + "t")).text = "DS2 · 10-12-2026 · Owner · Deferred"
        self.assertEqual(self.codes(), set())

    def test_no_mode_in_table_only_or_external_decision(self):
        codes = {k for k, _ in check("| Test | Mode: B |\n", docx=True)}
        self.assertIn("MISSING_MODE", codes)
        codes = {k for k, _ in check("Mode: B\n[x] APPROVED\nOTP: dummy")}
        self.assertTrue({"MODE_B_DECISION", "SECRET_PRESENT"} <= codes)

    def test_last_rendered_table_cannot_borrow_a_border(self):
        lines = [(150, 100, 200, "Scenario #1: demo"), (180, 100, 200, "Langkah Test:"),
                 (205, 110, 120, "4.")]
        pages = [(lines, []), ([(180, 104, 150, "Status")], [])]
        codes = {k[0] for k in scenario_checks(pages, [self.row])}
        self.assertTrue({"SPLIT_DETAIL_TABLE", "STEP_ORDER_RENDER", "STEP_LEFT",
                         "DETAIL_ORDER_RENDER"} <= codes)

    def test_template_warnings_require_matching_original_and_safe_references(self):
        from copy import deepcopy
        from xml.etree import ElementTree as ET
        from check_uat_doc import check_docx

        def table(labels, cells):
            def row(values):
                return "<w:tr>" + "".join(
                    f"<w:tc><w:p><w:r><w:t>{s}</w:t></w:r></w:p></w:tc>"
                    for s in values) + "</w:tr>"
            grid = '<w:gridCol w:w="900"/>' * 4
            return ET.fromstring(f'<w:tbl xmlns:w="{W_NS["w"]}"><w:tblGrid>{grid}</w:tblGrid>'
                                 f'{row(labels)}{row(cells)}</w:tbl>')

        def write(name, root, changed=False):
            path = Path(tmp)/name
            with ZipFile(path, "w") as doc:
                doc.writestr("word/document.xml", ET.tostring(root))
                doc.writestr("word/header1.xml", "<h/> " if changed else "<h/>")
            return path

        with tempfile.TemporaryDirectory() as tmp:
            body = self.root.find(self.u.W + "body")
            body.insert(0, table(["Role", "Username", "Password", "Tujuan"],
                                 ["QA", "username@example.test", "vault:test/review/path", "Test"]))
            body.insert(1, table(["Role", "Nama", "Email", "Phone"],
                                 ["PM", "QA", "contact@example.test", "—"]))
            body.insert(2, table(["A", "B", "C", "D"],
                                 ["external@example.test", "QA", "—", "—"]))
            source = write("source.docx", self.root)
            result = deepcopy(self.root)
            self.u.populate(result, [self.row])
            warnings = []
            actual = write("actual.docx", result)
            codes = [c for c, _ in check_docx(actual, source, template_defects=warnings)]
            self.assertCountEqual([c for c, _ in warnings], ["PASSWORD_PRESENT", "SESSION_LOG"]
                                  + ["NARROW_TOKEN_COLUMN"]*3)
            self.assertEqual(codes.count("NARROW_TOKEN_COLUMN"), 1)
            self.assertNotIn("PASSWORD_PRESENT", codes)
            warnings.clear()
            changed = write("changed.docx", result, True)
            codes = {c for c, _ in check_docx(changed, source, template_defects=warnings)}
            self.assertTrue({"PACKAGE_DRIFT", "SESSION_LOG", "PASSWORD_PRESENT"} <= codes)
            self.assertFalse(warnings)
            for node in result.iter(self.u.W + "t"):
                if node.text == "vault:test/review/path":
                    node.text = "not-a-reference"
                if node.text == "C":
                    node.text = "Password"
            codes = {c for c, _ in check_docx(write("unsafe.docx", result), source)}
            self.assertTrue({"SECRET_PRESENT", "PASSWORD_PRESENT"} <= codes)
