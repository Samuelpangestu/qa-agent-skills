"""uat-doc v1.2.9 checker regressions: one-defect fixtures vs manifest."""
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from check_uat_doc import (CANONICAL_HEADINGS, DOCX_HEADING_ALIASES,  # noqa: E402
                           check, check_docx, docx_package_findings,
                           docx_to_markdown, headings)

HERE = Path(__file__).parent
MANIFEST = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))

# Headings of merged qa-document-templates 03_UAT_REPORT (PR1), pinned here
# independently of the checker so checker/example/FIELDS drift fails tests.
TEMPLATE_HEADINGS = [
    (2, "INFORMASI DOKUMEN"), (2, "HISTORY PERUBAHAN"), (2, "DIBUAT OLEH"),
    (2, "PERSETUJUAN UAT"), (2, "DAFTAR ISI"), (2, "DAFTAR GAMBAR"),
    (2, "DAFTAR TABEL"), (2, "1. Pendahuluan"),
    (3, "1.1 Tujuan Dokumen"), (3, "1.2 Tujuan UAT"),
    (3, "1.3 Partisipan UAT"), (2, "2. SCOPE UAT"),
    (3, "2.1 Yang Termasuk (In Scope)"),
    (3, "2.2 Yang Tidak Termasuk (Out of Scope)"),
    (2, "3. DETAIL PELAKSANAAN"), (3, "3.1 Periode Pelaksanaan"),
    (3, "3.2 Environment"), (3, "3.3 Device & Browser"),
    (3, "3.4 Test Accounts"), (2, "4. RISIKO UAT"),
    (3, "4.1 Risk Assessment"), (2, "5. UAT Criteria"),
    (3, "5.1 Entry Criteria"), (3, "5.2 Exit Criteria"),
    (2, "6. HASIL TESTING"), (3, "6.1 Ringkasan Keseluruhan"),
    (3, "6.2 Hasil per Feature"), (3, "6.3 Hasil per Prioritas"),
    (3, "6.4 Detail Hasil Testing"), (3, "6.5 Log Sesi UAT"),
    (2, "7. Keputusan Penerimaan Bug"), (2, "8. FEEDBACK & ISSUES"),
    (3, "8.1 Feedback Stakeholder"), (3, "8.2 Usability Issues"),
    (3, "8.3 Feature Enhancement Requests"),
    (2, "9. KESIMPULAN & KEPUTUSAN"), (3, "9.1 Keputusan Akhir"),
    (3, "9.2 Rekomendasi Pasca UAT"), (2, "10. Lampiran"),
    (3, "10.1 Referensi Test Scenarios"), (3, "10.2 Bug Reports"),
    (3, "10.3 Test Evidence"), (3, "10.4 Approval Document"),
    (3, "10.5 Referensi PRD"), (3, "10.6 Informasi Kontak"),
]


class TestUatDocFixtures(unittest.TestCase):
    def codes(self, rel):
        text = (HERE / rel).read_text(encoding="utf-8")
        return sorted({code for code, _ in check(text)})

    def test_negative_fixtures_are_clean(self):
        for rel, expected in MANIFEST["negative"].items():
            with self.subTest(fixture=rel):
                self.assertEqual(self.codes(rel), expected)

    def test_positive_fixtures_have_exactly_expected_findings(self):
        for rel, expected in MANIFEST["positive"].items():
            with self.subTest(fixture=rel):
                self.assertEqual(self.codes(rel), sorted(expected))

    def test_example_is_clean_and_dummy_labelled(self):
        text = (ROOT / "examples" / "uat-contoh.md").read_text(encoding="utf-8")
        self.assertEqual(check(text), [])
        self.assertIn("DUMMY EXAMPLE v2", text)
        self.assertNotIn("| Password |", text)

    def test_canonical_headings_match_template_exactly(self):
        self.assertEqual(CANONICAL_HEADINGS, TEMPLATE_HEADINGS)
        for rel in ("examples/uat-contoh.md",
                    "docs/templates/03_UAT_REPORT-FIELDS.md"):
            with self.subTest(file=rel):
                text = (ROOT / rel).read_text(encoding="utf-8")
                found = [h for h in headings(text) if h[0] in (2, 3)]
                self.assertEqual(found, TEMPLATE_HEADINGS)

    def test_extra_heading_is_flagged_blocks_are_not(self):
        text = (HERE / "negative/mode-c-clean.md").read_text(encoding="utf-8")
        drifted = text.replace("**Traceability Acceptance Criteria**",
                               "### 2.3 Traceability Acceptance Criteria")
        self.assertEqual(sorted({c for c, _ in check(drifted)}),
                         ["NON_CANONICAL_HEADING"])
        renamed = text.replace("### 6.3 Hasil per Prioritas",
                               "### 6.3 Hasil per Priority")
        self.assertEqual(sorted({c for c, _ in check(renamed)}),
                         ["MISSING_HEADING", "NON_CANONICAL_HEADING"])

    def test_docx_template_copy_headings_normalise(self):
        # Filled copy of Samuel's source .docx keeps unnumbered headings;
        # checker extraction must map them back to canonical order.
        reverse = {v: k for k, v in DOCX_HEADING_ALIASES.items()}
        paras = []
        for level, title in TEMPLATE_HEADINGS:
            if title not in reverse:
                continue
            paras.append(
                f'<w:p><w:pPr><w:pStyle w:val="Heading{level - 1}"/></w:pPr>'
                f'<w:r><w:t>{escape(reverse[title])}</w:t></w:r></w:p>')
        document = ('<?xml version="1.0" encoding="UTF-8"?>'
                    '<w:document xmlns:w="http://schemas.openxmlformats.org/'
                    'wordprocessingml/2006/main"><w:body>' +
                    "".join(paras) + '</w:body></w:document>')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "filled.docx"
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("word/document.xml", document)
            extracted = docx_to_markdown(path)
            found = headings(extracted)
        expected = [h for h in TEMPLATE_HEADINGS if h[1] in reverse]
        self.assertEqual(found, expected)
        self.assertNotIn("MISSING_HEADING",
                         {c for c, _ in check(extracted, docx=True)})

    def test_sdt_cover_placeholder_is_flagged(self):
        # Cover metadata can hide inside an SDT; extraction must surface it
        # and the placeholder scan must flag surviving template tokens.
        document = ('<?xml version="1.0" encoding="UTF-8"?>'
                    '<w:document xmlns:w="http://schemas.openxmlformats.org/'
                    'wordprocessingml/2006/main"><w:body><w:sdt><w:sdtContent>'
                    '<w:p><w:r><w:t>Nomor Dokumen: UAT/[KodeProyek]/[Tahun]'
                    '</w:t></w:r></w:p></w:sdtContent></w:sdt>'
                    '</w:body></w:document>')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "filled.docx"
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("word/document.xml", document)
            extracted = docx_to_markdown(path)
        self.assertIn("[KodeProyek]", extracted)
        self.assertIn("TEMPLATE_PLACEHOLDER",
                      {c for c, _ in check(extracted, docx=True)})
        clean = "Mode: B\n- [ ] APPROVED\n- [x] Entry siap\n" \
                "[Needs confirmation]\n[evidence](https://example.test/1)"
        self.assertNotIn("TEMPLATE_PLACEHOLDER",
                         {c for c, _ in check(clean)})

    def test_narrative_correct_forms_are_clean(self):
        # 12 total, 10 passed, 1 failed, 1 blocked -> executed 11/12.
        text = (HERE / "negative/mode-c-clean.md").read_text(encoding="utf-8")
        for old, new in (("| Total Scenario | 4 |", "| Total Scenario | 12 |"),
                         ("| Passed | 3 |", "| Passed | 10 |"),
                         ("| Blocked | 0 |", "| Blocked | 1 |"),
                         ("| Pass Rate | 75.0% |", "| Pass Rate | 83,3% |")):
            text = text.replace(old, new, 1)
        ok = text.replace(
            "Berdasarkan hasil eksekusi dummy,",
            "Sebanyak 11 dari 12 skenario dieksekusi; 10 skenario lulus, "
            "1 skenario gagal, dan 1 skenario blocked, dengan execution "
            "rate 91,7%. Berdasarkan hasil eksekusi dummy,")
        self.assertNotIn("NARRATIVE_METRIC_MISMATCH",
                         {c for c, _ in check(ok)})
        bad = ok.replace("execution rate 91,7%", "execution rate 100%")
        self.assertIn("NARRATIVE_METRIC_MISMATCH",
                      {c for c, _ in check(bad)})
        bad_en = ok.replace("11 dari 12 skenario dieksekusi",
                            "12 scenarios were executed")
        self.assertIn("NARRATIVE_METRIC_MISMATCH",
                      {c for c, _ in check(bad_en)})

    def _docx(self, tmp, body, extra=None):
        document = ('<?xml version="1.0" encoding="UTF-8"?>'
                    '<w:document xmlns:w="http://schemas.openxmlformats.org/'
                    'wordprocessingml/2006/main" xmlns:r="http://schemas.'
                    'openxmlformats.org/officeDocument/2006/relationships">'
                    '<w:body>' + body + '</w:body></w:document>')
        path = Path(tmp) / "filled.docx"
        with zipfile.ZipFile(path, "w") as zf:
            zf.writestr("word/document.xml", document)
            for name, content in (extra or {}).items():
                zf.writestr(name, content)
        return path

    def test_docx_orphan_media_flagged_referenced_clean(self):
        rels = ('<?xml version="1.0"?><Relationships xmlns="http://schemas.'
                'openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats'
                '.org/officeDocument/2006/relationships/image" '
                'Target="media/logo.png"/></Relationships>')
        with tempfile.TemporaryDirectory() as tmp:
            orphan = self._docx(tmp, "<w:p><w:r><w:t>Isi dummy</w:t></w:r></w:p>",
                                {"word/media/logo.png": b"png"})
            self.assertIn("ORPHAN_MEDIA",
                          {c for c, _ in docx_package_findings(orphan)})
            referenced = self._docx(
                tmp, "<w:p><w:r><w:t>Isi dummy</w:t></w:r></w:p>",
                {"word/media/logo.png": b"png",
                 "word/_rels/document.xml.rels": rels})
            self.assertNotIn("ORPHAN_MEDIA",
                             {c for c, _ in docx_package_findings(referenced)})

    def test_template_logo_media_preservation(self):
        # Samuel 23 Dec 2026: copy the ORIGINAL template and fill it;
        # logo/media/header/footer must survive exactly.
        rels = ('<?xml version="1.0"?><Relationships xmlns="http://schemas.'
                'openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats'
                '.org/officeDocument/2006/relationships/image" '
                'Target="media/logo.png"/></Relationships>')
        blip = ('<w:p><w:r><w:drawing><a:blip xmlns:a="http://schemas.'
                'openxmlformats.org/drawingml/2006/main" r:embed="rId1"/>'
                '</w:drawing></w:r></w:p>')
        header = ('<?xml version="1.0"?><w:hdr xmlns:w="http://schemas.'
                  'openxmlformats.org/wordprocessingml/2006/main"/>')
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.docx"
            with zipfile.ZipFile(template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/2006/'
                            'main" xmlns:r="http://schemas.openxmlformats.org/'
                            'officeDocument/2006/relationships"><w:body>'
                            + blip + '</w:body></w:document>')
                zf.writestr("word/media/logo.png", b"logo-bytes")
                zf.writestr("word/_rels/document.xml.rels", rels)
                zf.writestr("word/header1.xml", header)
            def codes(extra, body=blip):
                filled = self._docx(tmp, body, extra)
                return {c for c, _ in docx_package_findings(
                    filled, template=template)}
            base = {"word/media/logo.png": b"logo-bytes",
                    "word/_rels/document.xml.rels": rels,
                    "word/header1.xml": header}
            self.assertFalse(codes(base) & {
                "TEMPLATE_MEDIA_MISSING", "TEMPLATE_MEDIA_CHANGED",
                "TEMPLATE_LOGO_REFERENCE_MISSING",
                "TEMPLATE_HEADER_FOOTER_MISSING"})
            no_media = dict(base); del no_media["word/media/logo.png"]
            self.assertIn("TEMPLATE_MEDIA_MISSING", codes(no_media))
            changed = dict(base); changed["word/media/logo.png"] = b"other"
            self.assertIn("TEMPLATE_MEDIA_CHANGED", codes(changed))
            self.assertIn("TEMPLATE_LOGO_REFERENCE_MISSING",
                          codes(base, body="<w:p><w:r><w:t>x</w:t></w:r></w:p>"))
            no_header = dict(base); del no_header["word/header1.xml"]
            self.assertIn("TEMPLATE_HEADER_FOOTER_MISSING", codes(no_header))

    def test_docx_narrow_token_column(self):
        token = "Ab3dEf6hIjKlMnOpQrStUvWxYz0123456789abcdEF"  # 42 chars

        def table(grid, cell_text):
            return (f'<w:tbl><w:tblPr><w:tblW w:w="{grid}" w:type="dxa"/>'
                    f'</w:tblPr><w:tblGrid><w:gridCol w:w="{grid}"/>'
                    '</w:tblGrid><w:tr><w:tc><w:p><w:r><w:rPr>'
                    '<w:sz w:val="24"/></w:rPr>'
                    f'<w:t>{escape(cell_text)}</w:t></w:r></w:p>'
                    '</w:tc></w:tr></w:tbl>')
        with tempfile.TemporaryDirectory() as tmp:
            narrow = self._docx(tmp, table(1000, token))  # 50pt column
            self.assertIn("NARROW_TOKEN_COLUMN",
                          {c for c, _ in docx_package_findings(narrow)})
            wide = self._docx(tmp, table(6000, token))  # 300pt column
            self.assertNotIn("NARROW_TOKEN_COLUMN",
                             {c for c, _ in docx_package_findings(wide)})
            # A separator alone is NOT a render break opportunity
            # (validator r2): the plain URL in an 80pt column breaks
            # mid-token; ZWSP after each separator makes it clean.
            plain_url = self._docx(
                tmp, table(1600, "https://example.invalid/uat/register-01"))
            self.assertIn("NARROW_TOKEN_COLUMN",
                          {c for c, _ in docx_package_findings(plain_url)})
            zwsp_url = self._docx(
                tmp, table(1600, "https:/\u200b/\u200bexample.\u200b"
                                 "invalid/\u200buat/\u200bregister-\u200b01"))
            self.assertNotIn("NARROW_TOKEN_COLUMN",
                             {c for c, _ in docx_package_findings(zwsp_url)})

    def test_docx_narrow_email_and_vault_cells(self):
        # Validator r2: email Username (Test Accounts) + email Informasi
        # Kontak + vault reference broke mid-token; the old checker only
        # looked at >=20-char register tokens and treated separators as
        # breaks, so all three passed.
        def table(grid, cell_text):
            return (f'<w:tbl><w:tblPr><w:tblW w:w="{grid}" w:type="dxa"/>'
                    f'</w:tblPr><w:tblGrid><w:gridCol w:w="{grid}"/>'
                    '</w:tblGrid><w:tr><w:tc><w:p><w:r><w:rPr>'
                    '<w:sz w:val="24"/></w:rPr>'
                    f'<w:t>{escape(cell_text)}</w:t></w:r></w:p>'
                    '</w:tc></w:tr></w:tbl>')
        email = "akun.uji@example.invalid"
        vault = "vault:uat/akun-uji/admin"
        with tempfile.TemporaryDirectory() as tmp:
            for token in (email, vault):
                with self.subTest(token=token):
                    narrow = self._docx(tmp, table(1400, token))  # 70pt
                    self.assertIn("NARROW_TOKEN_COLUMN", {c for c, _ in
                                  docx_package_findings(narrow)})
                    wide = self._docx(tmp, table(6000, token))  # 300pt
                    self.assertNotIn("NARROW_TOKEN_COLUMN", {c for c, _ in
                                     docx_package_findings(wide)})
            zwsp_email = self._docx(
                tmp, table(1400, "akun.\u200buji@\u200bexample.\u200binvalid"))
            self.assertNotIn("NARROW_TOKEN_COLUMN",
                             {c for c, _ in docx_package_findings(zwsp_email)})
            zwsp_vault = self._docx(
                tmp, table(1400, "vault:\u200buat/\u200bakun-\u200buji/"
                                 "\u200badmin"))
            self.assertNotIn("NARROW_TOKEN_COLUMN",
                             {c for c, _ in docx_package_findings(zwsp_vault)})
            # ZWSP chunk break inside a segment that cannot fit the
            # existing column is a chosen break point (input-only:
            # widening is forbidden), so it is clean.
            mid = self._docx(
                tmp, table(2000, "akunuji@exam\u200bple.invalid"))
            self.assertNotIn("NARROW_TOKEN_COLUMN",
                             {c for c, _ in docx_package_findings(mid)})
            # Ordinary slash/hyphen prose is not a token.
            prose = self._docx(tmp, table(1400, "Business/Owner"))
            self.assertNotIn("NARROW_TOKEN_COLUMN",
                             {c for c, _ in docx_package_findings(prose)})
            # Token split across runs is still one token.
            split = self._docx(tmp, table(1400, "x").replace(
                "<w:t>x</w:t>",
                "<w:t>akun.uji@</w:t></w:r><w:r><w:rPr>"
                '<w:sz w:val="24"/></w:rPr><w:t>example.invalid</w:t>'))
            self.assertIn("NARROW_TOKEN_COLUMN",
                          {c for c, _ in docx_package_findings(split)})

    def test_docx_long_hash_narrative(self):
        # Validator r2: vendor hash in narrative split mid-token (last
        # character orphaned) in 3 places; checker never looked at
        # narrative paragraphs.
        digest = "0123456789abcdef" * 4  # 64 hex chars
        sect = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
                '<w:pgMar w:left="1440" w:right="1440"/></w:sectPr>')

        def para(text, extra=""):
            return (f'<w:p>{extra}<w:r><w:rPr><w:sz w:val="22"/></w:rPr>'
                    f'<w:t>{escape(text)}</w:t></w:r></w:p>')
        with tempfile.TemporaryDirectory() as tmp:
            embedded = self._docx(
                tmp, para(f"Hash vendor dummy adalah {digest} untuk "
                          "verifikasi.") + sect)
            self.assertIn("LONG_HASH_NARRATIVE",
                          {c for c, _ in docx_package_findings(embedded)})
            alone = self._docx(tmp, para(digest) + sect)
            self.assertNotIn("LONG_HASH_NARRATIVE",
                             {c for c, _ in docx_package_findings(alone)})
            labelled = self._docx(tmp, para(f"Hash: {digest}") + sect)
            self.assertIn("LONG_HASH_NARRATIVE",
                          {c for c, _ in docx_package_findings(labelled)})
            indented = self._docx(
                tmp, para(digest, '<w:pPr><w:ind w:left="6000"/></w:pPr>')
                + sect)
            self.assertIn("LONG_HASH_NARRATIVE",
                          {c for c, _ in docx_package_findings(indented)})
            chunked = self._docx(
                tmp, para("Hash dummy " + "\u200b".join(
                    digest[i:i + 16] for i in range(0, 64, 16)) + " selesai.")
                + sect)
            self.assertNotIn("LONG_HASH_NARRATIVE",
                             {c for c, _ in docx_package_findings(chunked)})
            in_url = self._docx(
                tmp, para(f"Bukti dummy https://example.invalid/{digest} "
                          "terlampir.") + sect)
            self.assertNotIn("LONG_HASH_NARRATIVE",
                             {c for c, _ in docx_package_findings(in_url)})
            short = self._docx(
                tmp, para(f"Kode dummy {digest[:31]} selesai.") + sect)
            self.assertNotIn("LONG_HASH_NARRATIVE",
                             {c for c, _ in docx_package_findings(short)})

    def test_docx_table_width_drift_vs_template(self):
        def table(grid, extra=""):
            cols = "".join(f'<w:gridCol w:w="{g}"/>' for g in grid)
            cells = "".join(f'<w:tc><w:p><w:r><w:t>{h}</w:t></w:r></w:p></w:tc>'
                            for h in ("Metric", "Count"))
            return (extra + f'<w:tbl><w:tblPr><w:tblW w:w="{sum(grid)}" '
                    f'w:type="dxa"/></w:tblPr><w:tblGrid>{cols}</w:tblGrid>'
                    f'<w:tr>{cells}</w:tr></w:tbl>')
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.docx"
            with zipfile.ZipFile(template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body>' + table([3000, 2000]) +
                            '</w:body></w:document>')
            same = self._docx(tmp, table([3000, 2000]))
            self.assertNotIn("TABLE_WIDTH_DRIFT", {c for c, _ in
                             docx_package_findings(same, template=template)})
            drifted = self._docx(tmp, table([4200, 2000]))
            self.assertIn("TABLE_WIDTH_DRIFT", {c for c, _ in
                          docx_package_findings(drifted, template=template)})
            marker = ('<w:p><w:r><w:t>Pengecualian lebar tabel: kolom '
                      'Metric diperlebar karena token ID dummy harus utuh.'
                      '</w:t></w:r></w:p>')
            # Input-only (Samuel 23 Dec 2026): a documented width
            # exception no longer excuses widening, and the meta note
            # inside the report is itself a defect.
            excused = self._docx(tmp, table([4200, 2000], extra=marker))
            codes = {c for c, _ in docx_package_findings(
                excused, template=template)}
            self.assertIn("TABLE_WIDTH_DRIFT", codes)
            self.assertIn("FORMAT_META_NOTE_IN_DOCUMENT", codes)
            # Exception without a named column + reason suppresses nothing.
            vague = ('<w:p><w:r><w:t>Pengecualian lebar tabel: kolom '
                     'Metric.</w:t></w:r></w:p>')
            vague_doc = self._docx(tmp, table([4200, 2000], extra=vague))
            self.assertIn("TABLE_WIDTH_DRIFT", {c for c, _ in
                          docx_package_findings(vague_doc,
                                                template=template)})

    def test_docx_width_exception_scoped_to_named_column(self):
        # Validator r2: Kontak table 4740->8895, EVERY column widened,
        # under an exception that said only Email; email still broke.
        def table(grid, rows, extra=""):
            cols = "".join(f'<w:gridCol w:w="{g}"/>' for g in grid)
            trs = ""
            for row in rows:
                cells = "".join(
                    '<w:tc><w:p><w:r><w:rPr><w:sz w:val="24"/></w:rPr>'
                    f'<w:t>{escape(c)}</w:t></w:r></w:p></w:tc>' for c in row)
                trs += f'<w:tr>{cells}</w:tr>'
            return (extra + f'<w:tbl><w:tblPr><w:tblW w:w="{sum(grid)}" '
                    f'w:type="dxa"/></w:tblPr><w:tblGrid>{cols}</w:tblGrid>'
                    f'{trs}</w:tbl>')
        headers = ["Nama", "Email", "Telepon"]
        email = "akun.uji@example.invalid"
        marker = ('<w:p><w:r><w:t>Pengecualian lebar tabel: hanya kolom '
                  'Email diperlebar karena alamat email tidak boleh pecah '
                  'di tengah token.</w:t></w:r></w:p>')
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.docx"
            with zipfile.ZipFile(template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body>' +
                            table([1500, 1740, 1500], [headers]) +
                            '</w:body></w:document>')
            # All columns widened (4740->8895): exception names only
            # Email, so Nama/Telepon drift remains a finding.
            all_wide = self._docx(
                tmp, table([2800, 3495, 2600], [headers], extra=marker))
            findings = docx_package_findings(all_wide, template=template)
            drift = [m for c, m in findings if c == "TABLE_WIDTH_DRIFT"]
            self.assertTrue(drift)
            self.assertIn("nama", drift[0])
            self.assertIn("telepon", drift[0])
            # Only Email widened: still drift under input-only, even
            # though the token now fits (remedy is ZWSP, not widening).
            only_email = self._docx(
                tmp, table([1500, 3000, 1500], [headers, ["Dummy", email,
                                                           "0800"]],
                           extra=marker))
            codes = {c for c, _ in docx_package_findings(
                only_email, template=template)}
            self.assertIn("TABLE_WIDTH_DRIFT", codes)
            self.assertNotIn("NARROW_TOKEN_COLUMN", codes)
            # Only Email widened but still too narrow: the exception
            # does not achieve its goal, NARROW_TOKEN_COLUMN remains.
            still_narrow = self._docx(
                tmp, table([1500, 1900, 1500], [headers, ["Dummy", email,
                                                           "0800"]],
                           extra=marker))
            codes = {c for c, _ in docx_package_findings(
                still_narrow, template=template)}
            self.assertIn("TABLE_WIDTH_DRIFT", codes)
            self.assertIn("NARROW_TOKEN_COLUMN", codes)
            # Column-number form of the exception also scopes correctly.
            by_number = ('<w:p><w:r><w:t>Pengecualian lebar tabel: kolom '
                         '2 diperlebar karena email harus utuh.</w:t></w:r>'
                         '</w:p>')
            numbered = self._docx(
                tmp, table([1500, 3000, 1500], [headers], extra=by_number))
            self.assertIn("TABLE_WIDTH_DRIFT", {c for c, _ in
                          docx_package_findings(numbered,
                                                template=template)})

    def test_docx_float_grid_widths_do_not_crash(self):
        # Exporters such as Google Docs write fractional twips inherited
        # from the source template (w:w="475.685"); parsing must round,
        # not raise ValueError, in both the narrow-token scan and the
        # template width/grid drift comparison.
        def table(tbl_w, grid, cell_text="Metric"):
            cols = "".join(f'<w:gridCol w:w="{g}"/>' for g in grid)
            cells = "".join(
                f'<w:tc><w:p><w:r><w:t>{h}</w:t></w:r></w:p></w:tc>'
                for h in (cell_text, "Count"))
            return (f'<w:tbl><w:tblPr><w:tblW w:w="{tbl_w}" w:type="dxa"/>'
                    f'</w:tblPr><w:tblGrid>{cols}</w:tblGrid>'
                    f'<w:tr>{cells}</w:tr></w:tbl>')
        token = "Ab3dEf6hIjKlMnOpQrStUvWxYz0123456789abcdEF"  # 42 chars
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.docx"
            with zipfile.ZipFile(template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body>' +
                            table("2476.085", ["475.685", "2000.4"]) +
                            '</w:body></w:document>')
            same = self._docx(tmp, table("2476.085", ["475.685", "2000.4"]))
            self.assertNotIn("TABLE_WIDTH_DRIFT", {c for c, _ in
                             docx_package_findings(same, template=template)})
            drifted = self._docx(tmp, table("3476.085", ["1475.685", "2000.4"]))
            self.assertIn("TABLE_WIDTH_DRIFT", {c for c, _ in
                          docx_package_findings(drifted, template=template)})
            narrow = self._docx(tmp, table("475.685", ["475.685"],
                                           cell_text=token))
            self.assertIn("NARROW_TOKEN_COLUMN",
                          {c for c, _ in docx_package_findings(narrow)})

    def test_docx_label_bold_overflow(self):
        bold = ('<w:p><w:r><w:rPr><w:b/></w:rPr><w:t>Kondisi 1: Perbaiki '
                'bug dummy dan lakukan retest sebelum rilis.</w:t></w:r></w:p>')
        label_only = ('<w:p><w:r><w:rPr><w:b/></w:rPr><w:t>Kondisi 1:</w:t>'
                      '</w:r><w:r><w:t> Perbaiki bug dummy dan lakukan '
                      'retest sebelum rilis.</w:t></w:r></w:p>')
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIn("LABEL_BOLD_OVERFLOW",
                          {c for c, _ in check_docx(self._docx(tmp, bold))})
            self.assertNotIn("LABEL_BOLD_OVERFLOW",
                             {c for c, _ in check_docx(
                                 self._docx(tmp, label_only))})
            # w:b val="0" is explicitly NOT bold (template runs carry
            # it); extraction must not mark the paragraph bold.
            not_bold = ('<w:p><w:r><w:rPr><w:b w:val="0"/></w:rPr>'
                        '<w:t>Step 1: Deskripsi dummy yang panjang.</w:t>'
                        '</w:r></w:p>')
            self.assertNotIn("LABEL_BOLD_OVERFLOW",
                             {c for c, _ in check_docx(
                                 self._docx(tmp, not_bold))})


    def test_docx_toc_field_missing(self):
        # Validator r3 (material): template TOC field/SDT replaced by a
        # static Daftar Isi without page numbers; checker passed.
        heading = ('<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>'
                   '<w:r><w:t>DAFTAR ISI</w:t></w:r></w:p>')
        static_list = "".join(
            f'<w:p><w:r><w:t>{t}</w:t></w:r></w:p>'
            for t in ("1. Pendahuluan", "2. SCOPE UAT"))
        toc_sdt = ('<w:sdt><w:sdtPr><w:docPartObj><w:docPartGallery '
                   'w:val="Table of Contents"/><w:docPartUnique w:val="1"/>'
                   '</w:docPartObj></w:sdtPr><w:sdtContent>'
                   '<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                   '<w:r><w:instrText xml:space="preserve"> TOC \\h \\u '
                   '\\z </w:instrText></w:r>'
                   '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
                   '<w:r><w:t>1. Pendahuluan 7</w:t></w:r>'
                   '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
                   '</w:sdtContent></w:sdt>')
        toc_simple = ('<w:p><w:fldSimple w:instr=" TOC \\o &quot;1-3&quot; ">'
                      '<w:r><w:t>1. Pendahuluan 7</w:t></w:r>'
                      '</w:fldSimple></w:p>')
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.docx"
            with zipfile.ZipFile(template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body>' + heading + toc_sdt +
                            '</w:body></w:document>')
            static = self._docx(tmp, heading + static_list)
            self.assertIn("TOC_FIELD_MISSING", {c for c, _ in
                          docx_package_findings(static, template=template)})
            # Without --template: DAFTAR ISI with no TOC field is flagged
            # conservatively.
            self.assertIn("TOC_FIELD_MISSING", {c for c, _ in
                          docx_package_findings(static)})
            # Preserved SDT field and fldSimple field are both clean.
            for body in (heading + toc_sdt, heading + toc_simple):
                kept = self._docx(tmp, body)
                self.assertNotIn("TOC_FIELD_MISSING", {c for c, _ in
                                 docx_package_findings(kept,
                                                       template=template)})
                self.assertNotIn("TOC_FIELD_MISSING", {c for c, _ in
                                 docx_package_findings(kept)})
            # No DAFTAR ISI at all: no conservative finding.
            bare = self._docx(tmp, '<w:p><w:r><w:t>Isi dummy</w:t></w:r></w:p>')
            self.assertNotIn("TOC_FIELD_MISSING",
                             {c for c, _ in docx_package_findings(bare)})
            # Template itself has no TOC field: static list is
            # template-faithful, not flagged.
            plain_template = Path(tmp) / "plain.docx"
            with zipfile.ZipFile(plain_template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body>' + heading + static_list +
                            '</w:body></w:document>')
            self.assertNotIn("TOC_FIELD_MISSING", {c for c, _ in
                             docx_package_findings(static,
                                                   template=plain_template)})

    def test_test_account_column_order(self):
        # Validator r3: Tujuan/Referensi swapped vs the template
        # Password position; purpose abbreviated.
        clean = (HERE / "negative/mode-c-clean.md").read_text(encoding="utf-8")
        self.assertNotIn("TEST_ACCOUNT_COLUMN_ORDER",
                         {c for c, _ in check(clean)})
        swapped = (HERE / "positive/test-account-column-order.md").read_text(
            encoding="utf-8")
        self.assertEqual(sorted({c for c, _ in check(swapped)}),
                         ["TEST_ACCOUNT_COLUMN_ORDER"])

        def account_docx(tmp, headers, name="filled.docx"):
            cells = "".join(
                f'<w:tc><w:p><w:r><w:t>{h}</w:t></w:r></w:p></w:tc>'
                for h in headers)
            document = ('<?xml version="1.0" encoding="UTF-8"?>'
                        '<w:document xmlns:w="http://schemas.openxmlformats'
                        '.org/wordprocessingml/2006/main"><w:body>'
                        f'<w:tbl><w:tr>{cells}</w:tr></w:tbl>'
                        '</w:body></w:document>')
            path = Path(tmp) / name
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("word/document.xml", document)
            return path

        def template_docx(tmp, headers):
            cells = "".join(
                f'<w:tc><w:p><w:r><w:t>{h}</w:t></w:r></w:p></w:tc>'
                for h in headers)
            path = Path(tmp) / "template.docx"
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body><w:tbl><w:tr>' + cells +
                            '</w:tr></w:tbl></w:body></w:document>')
            return path

        with tempfile.TemporaryDirectory() as tmp:
            # Canonical template: Password before Tujuan.
            tpl = template_docx(tmp, ["Role", "Username", "Password",
                                      "Tujuan"])
            good = account_docx(tmp, ["Role", "Username",
                                      "Referensi Kredensial", "Tujuan"])
            self.assertNotIn("TEST_ACCOUNT_COLUMN_ORDER",
                             {c for c, _ in check_docx(good, template=tpl)})
            bad = account_docx(tmp, ["Role", "Username", "Tujuan",
                                     "Referensi Kredensial"],
                               name="bad.docx")
            self.assertIn("TEST_ACCOUNT_COLUMN_ORDER",
                          {c for c, _ in check_docx(bad, template=tpl)})
            # Template with Tujuan before Password: filled Tujuan before
            # Referensi is template-faithful (no false positive), the
            # reverse swap is flagged.
            tpl2 = template_docx(tmp, ["Role", "Username", "Tujuan",
                                       "Password"])
            self.assertNotIn("TEST_ACCOUNT_COLUMN_ORDER",
                             {c for c, _ in check_docx(bad, template=tpl2)})
            self.assertIn("TEST_ACCOUNT_COLUMN_ORDER",
                          {c for c, _ in check_docx(good, template=tpl2)})

    def test_log_sesi_per_scenario(self):
        # Validator r3: Log Sesi UAT label on a per-scenario table.
        clean = (HERE / "negative/mode-c-clean.md").read_text(encoding="utf-8")
        self.assertNotIn("LOG_SESI_PER_SCENARIO",
                         {c for c, _ in check(clean)})
        bad = (HERE / "positive/log-sesi-per-skenario.md").read_text(
            encoding="utf-8")
        self.assertEqual(sorted({c for c, _ in check(bad)}),
                         ["LOG_SESI_PER_SCENARIO"])
        per_scenario = ("| Scenario ID | Tanggal | Tester | Status | "
                        "Evidence ID |\n| UAT-001 | 21-12-2026 | Dummy | "
                        "PASS | EV-001 |\n| UAT-002 | 21-12-2026 | Dummy "
                        "| PASS | EV-002 |\n")
        # r3 pattern: a correct per-session narrative block earlier does
        # not excuse a per-scenario table under the same label later.
        r3 = ("**Log Sesi UAT**\nSesi 1: 21-12-2026, UAT-001 s.d. "
              "UAT-002, peserta Dummy.\n\n**Log Sesi UAT**\n"
              + per_scenario)
        self.assertIn("LOG_SESI_PER_SCENARIO", {c for c, _ in check(r3)})
        # Same table correctly labelled is clean.
        relabelled = "**Log Eksekusi Skenario**\n" + per_scenario
        self.assertNotIn("LOG_SESI_PER_SCENARIO",
                         {c for c, _ in check(relabelled)})
        # Scenario IDs without a hyphen are still per-scenario rows.
        no_hyphen = ("**Log Sesi UAT**\n| Skenario | Status |\n"
                     "| UAT001 | PASS |\n| UAT002 | PASS |\n")
        self.assertIn("LOG_SESI_PER_SCENARIO",
                      {c for c, _ in check(no_hyphen)})
        # Per-session table with a Sesi column + scenario summary clean.
        per_session = ("### 6.5 Log Sesi UAT\n\n| Tanggal | Sesi | "
                       "Tester | Skenario | Status |\n| 21-12-2026 | "
                       "Sesi 1 | Dummy | UAT-001 s.d. UAT-002 | PASS |\n")
        self.assertNotIn("LOG_SESI_PER_SCENARIO",
                         {c for c, _ in check(per_session)})

    def test_skill_rules_for_non_mechanical_defects(self):
        # Feedback category / PIC synthesis cannot be detected generically
        # without false positives; the rule is pinned in skill + FIELDS.
        skill = (ROOT / "skills" / "uat-doc" / "SKILL.md").read_text(encoding="utf-8")
        fields = (ROOT / "docs" / "templates" /
                  "03_UAT_REPORT-FIELDS.md").read_text(encoding="utf-8")
        for phrase in ("never synthesise a feedback category",
                       "INPUT-ONLY",
                       "only replaces/fills text in existing placeholders",
                       "never change position, margins, sections, page",
                       "Added rows only clone an existing row",
                       "new paragraph/table is allowed only when the template has no",
                       "clone the nearest existing",
                       "sidecar exceptions file",
                       "FORMAT-EXCEPTIONS.md",
                       "never written as meta notes inside the",
                       "FORMAT_META_NOTE_IN_DOCUMENT",
                       "Template identity is preserved exactly",
                       "TEMPLATE_FORMAT_CHANGED",
                       "TEMPLATE_HEADER_FOOTER_CHANGED",
                       "Never remove, replace,",
                       "orphan media part added",
                       "bold the label only",
                       "Count is the fraction/count only",
                       "separator",
                       "zero-width space",
                       "Never widen any column",
                       "exception excuses it",
                       "Preserve the template TOC",
                       "static/manual list",
                       "TOC_FIELD_MISSING",
                       "occupies the exact position of the template",
                       "in full",
                       "never abbreviated",
                       "Log Sesi UAT (6.5) is per session",
                       "Log Eksekusi Skenario",
                       "Ordinary (non-token) words wrap at"):
            self.assertIn(phrase, skill)
        self.assertIn("jangan sintesis kategori/PIC", fields)
        self.assertIn("INPUT-ONLY", fields)
        for phrase in ("Token tidak boleh pecah di tengah",
                       "Jangan lebarkan kolom",
                       "FORMAT-EXCEPTIONS.md",
                       "bukan catatan meta di",
                       "field TOC/SDT template wajib",
                       "daftar statis/manual",
                       "menempati posisi kolom Password asal",
                       "jangan disingkat",
                       "Log Eksekusi",
                       "Kata biasa"):
            self.assertIn(phrase, fields)

    def test_input_only_format_preservation(self):
        # Samuel 23 Dec 2026: agent only fills text; position, font
        # size, alignment, spacing, numbering, table width/position,
        # header/footer must not change. Added rows/blocks clone
        # existing format; added blocks need a sidecar exception.
        para = ('<w:p><w:pPr><w:jc w:val="both"/></w:pPr>'
                '<w:r><w:rPr><w:sz w:val="24"/></w:rPr>'
                '<w:t>{}</w:t></w:r></w:p>')
        table = ('<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="dxa"/>'
                 '</w:tblPr><w:tblGrid><w:gridCol w:w="2500"/>'
                 '<w:gridCol w:w="2500"/></w:tblGrid>{}</w:tbl>')
        row = ('<w:tr><w:tc>{}</w:tc><w:tc>{}</w:tc></w:tr>')
        sect = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
                '<w:pgMar w:left="1440" w:right="1440"/></w:sectPr>')
        styles = ('<?xml version="1.0"?><w:styles xmlns:w="http://schemas.'
                  'openxmlformats.org/wordprocessingml/2006/main"/>')
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.docx"
            body = (para.format("[Nama]") +
                    table.format(row.format(para.format("Role"),
                                            para.format("[Nama]"))) + sect)
            with zipfile.ZipFile(template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body>' + body +
                            '</w:body></w:document>')
                zf.writestr("word/styles.xml", styles)

            def codes(body, extra=None, exceptions=None):
                filled = self._docx(tmp, body, extra or
                                    {"word/styles.xml": styles})
                return {c for c, _ in docx_package_findings(
                    filled, template=template,
                    format_exceptions=exceptions)}

            filled_body = (para.format("Dummy") +
                           table.format(row.format(para.format("Role"),
                                                   para.format("Dummy"))) +
                           sect)
            # Pure text fill: clean.
            self.assertNotIn("TEMPLATE_FORMAT_CHANGED", codes(filled_body))
            # Font size changed: flagged.
            bigger = filled_body.replace('w:val="24"', 'w:val="28"', 1)
            self.assertIn("TEMPLATE_FORMAT_CHANGED", codes(bigger))
            # Alignment changed: flagged.
            centered = filled_body.replace('w:val="both"',
                                           'w:val="center"', 1)
            self.assertIn("TEMPLATE_FORMAT_CHANGED", codes(centered))
            # Margin changed: flagged.
            margin = filled_body.replace('w:left="1440"', 'w:left="720"')
            self.assertIn("TEMPLATE_FORMAT_CHANGED", codes(margin))
            # Styles part rewritten: flagged.
            self.assertIn("TEMPLATE_FORMAT_CHANGED", codes(
                filled_body, {"word/styles.xml": styles + "<!--x-->"}))
            # Cloned added row: clean without exception.
            cloned_row = (para.format("Dummy") + table.format(
                row.format(para.format("Role"), para.format("Dummy")) +
                row.format(para.format("Role"), para.format("Dummy2"))) +
                sect)
            self.assertNotIn("TEMPLATE_FORMAT_CHANGED", codes(cloned_row))
            # Added cloned paragraph without sidecar exception: flagged;
            # with documented exception: clean.
            added = para.format("Dummy") + para.format("Baru") + \
                table.format(row.format(para.format("Role"),
                                        para.format("Dummy"))) + sect
            self.assertIn("TEMPLATE_FORMAT_CHANGED", codes(added))
            exc = Path(tmp) / "FORMAT-EXCEPTIONS.md"
            exc.write_text("- 1x paragraf register dummy karena template "
                           "tidak punya wadah, clone paragraf body.\n",
                           encoding="utf-8")
            self.assertNotIn("TEMPLATE_FORMAT_CHANGED",
                             codes(added, exceptions=str(exc)))
            # Added paragraph with new format: flagged even documented.
            new_fmt = para.format("Dummy") + \
                para.format("Baru").replace('w:val="24"', 'w:val="20"') + \
                table.format(row.format(para.format("Role"),
                                        para.format("Dummy"))) + sect
            self.assertIn("TEMPLATE_FORMAT_CHANGED",
                          codes(new_fmt, exceptions=str(exc)))


    def test_skill_version_validated_pass(self):
        # Samuel validated v1.2.10 PASS final on 2026-12-24 after the
        # 2026-12-23 retest (5/5 variants, 0 agent findings, 0 template
        # defects). Pin the recorded status so it cannot silently drift.
        skill = (ROOT / "skills" / "uat-doc" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("version: 1.2.10", skill)
        self.assertIn("status: PASS", skill)
        self.assertIn("validated_by: Samuel", skill)
        self.assertIn("validated_date: 2026-12-24", skill)
        self.assertNotIn("awaiting Samuel revalidation", skill)

    def test_docx_left_edge_misaligned_added_blocks(self):
        # Samuel 23 Dec 2026 "tidak lurus": heading/body/table share
        # one straight left edge (ind/tblInd 567). An added scenario
        # table cloned from a jadwal table (tblInd 1134) or a register
        # cloned from a full-width table (no tblInd), and a label
        # paragraph cloned at ind 1134, must fail even though each is
        # an exact clone of some template format.
        def para(text, ind=None, style=None, bold=False):
            ppr = ""
            if style or ind is not None:
                ppr = "<w:pPr>" + (f'<w:pStyle w:val="{style}"/>' if style else "") + (f'<w:ind w:left="{ind}"/>' if ind is not None else "") + "</w:pPr>"
            rpr = "<w:rPr><w:b/></w:rPr>" if bold else ""
            return f"<w:p>{ppr}<w:r>{rpr}<w:t>{escape(text)}</w:t></w:r></w:p>"
        def table(ind, header):
            tbl_ind = f'<w:tblInd w:w="{ind}" w:type="dxa"/>' if ind is not None else ""
            return (f'<w:tbl><w:tblPr><w:tblW w:w="4270" w:type="dxa"/>'
                    f'<w:jc w:val="left"/>{tbl_ind}</w:tblPr>'
                    '<w:tblGrid><w:gridCol w:w="2000"/>'
                    '<w:gridCol w:w="2270"/></w:tblGrid>'
                    f'<w:tr><w:tc>{para(header)}</w:tc>'
                    f'<w:tc>{para("Detail")}</w:tc></w:tr></w:tbl>')
        heading = para("Detail Hasil Testing", 567, "Heading2")
        body = para("Business Flow:", 567, bold=True)
        scenario = table(567, "Scenario ID")
        jadwal = table(1134, "Item")
        full = table(None, "No")
        label_deep = para("Mode: B dummy", 1134)
        template_body = heading + body + scenario + jadwal + full + label_deep
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.docx"
            with zipfile.ZipFile(template, "w") as zf:
                zf.writestr("word/document.xml",
                            '<?xml version="1.0"?><w:document xmlns:w="http://'
                            'schemas.openxmlformats.org/wordprocessingml/'
                            '2006/main"><w:body>' + template_body +
                            '</w:body></w:document>')
            exc = Path(tmp) / "FORMAT-EXCEPTIONS.md"
            exc.write_text("- 10x blok tambahan dummy\n", encoding="utf-8")
            def codes(body_xml):
                doc = self._docx(tmp, body_xml)
                return docx_package_findings(
                    doc, template=template, format_exceptions=str(exc))
            aligned = codes(heading + body + scenario +
                            para("Scenario #2 dummy", 567) + scenario +
                            jadwal + full + label_deep)
            self.assertNotIn("LEFT_EDGE_MISALIGNED",
                             {c for c, _ in aligned})
            for name, added in (("jadwal clone", jadwal),
                                ("full-width clone", full),
                                ("deep label", label_deep)):
                with self.subTest(added=name):
                    findings = codes(heading + body + scenario + added +
                                     jadwal + full + label_deep)
                    left = [m for c, m in findings
                            if c == "LEFT_EDGE_MISALIGNED"]
                    self.assertTrue(left, findings)
                    self.assertIn("567tw", left[0])


if __name__ == "__main__":
    unittest.main()
