"""uat-doc v1.2.0 checker regressions: one-defect fixtures vs manifest."""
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
                           check, docx_to_markdown, headings)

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

    def test_skill_version_awaiting_revalidation(self):
        skill = (ROOT / "skills" / "uat-doc" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("version: 1.2.0", skill)
        self.assertIn("awaiting Samuel revalidation", skill)
        self.assertNotIn("status: PASS", skill)


if __name__ == "__main__":
    unittest.main()
