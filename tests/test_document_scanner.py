import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("document_scanner", ROOT / "scripts/document_scanner.py")
scanner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scanner)


class DocumentScannerTests(unittest.TestCase):
    def test_frozen_ground_truth_and_hashes(self):
        truth = json.loads((ROOT / "docs/reports/qa-skills-scanner-19dec2026/ground-truth.json").read_text())
        for case in truth["cases"]:
            with self.subTest(path=case["path"]):
                result = scanner.scan(ROOT / case["path"])
                self.assertEqual(result["sha256"], case["sha256"])
                self.assertEqual(result["gaps"], case["expected_gaps"])
                self.assertEqual(result["execution_verification"], "UNVERIFIED")
                self.assertTrue(all(row["source_anchor"] for row in result["structure"]))

    def test_content_in_other_sections_cannot_replace_required_section(self):
        for gap in ["methodology", "evidence"]:
            with self.subTest(gap=gap):
                path = ROOT / f"test/phase2/qa-skills-testing/isolated/{gap}-gap.md"
                self.assertEqual(scanner.scan(path)["gaps"], [gap])

    def test_empty_placeholder_and_fenced_headings_do_not_satisfy_requirements(self):
        for content in ["", "TODO", "TBD", "placeholder", "N/A"]:
            with self.subTest(content=content), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "renamed.md"
                path.write_text("\n".join("## " + title + "\n" + content for title, _ in scanner.REQUIREMENTS.values()))
                self.assertEqual(len(scanner.scan(path)["gaps"]), 6)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "control-gap-misleading-name.md"
            control = (ROOT / "test/phase2/qa-skills-testing/isolated/scope-control.md").read_text()
            path.write_text(control)
            self.assertEqual(scanner.scan(path)["gaps"], [])
            path.write_text("```markdown\n" + control + "\n```\n")
            self.assertEqual(len(scanner.scan(path)["gaps"]), 6)


if __name__ == "__main__":
    unittest.main()
