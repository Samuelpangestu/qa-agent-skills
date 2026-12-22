"""The same immutable detector must have the same lab obligations for every ref."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class LabTargetIdentityTest(unittest.TestCase):
    def test_short_and_full_sha_have_identical_manifest_and_results(self):
        root = Path(__file__).resolve().parents[2]
        results = []
        with tempfile.TemporaryDirectory() as tmp:
            for index, ref in enumerate(("471e2c2", "471e2c29935419257cbbd5030e445eb1007f127a")):
                output = Path(tmp) / f"{index}.json"
                subprocess.run([sys.executable, str(root / "test/phase3/run_detection_lab.py"),
                                "--target", ref, "--output", str(output)],
                               cwd=root, check=True, capture_output=True, text=True)
                results.append(json.loads(output.read_text()))
        for key in ("target_sha", "working_tree_detector_sha256", "positive_manifest",
                    "positive_detected", "positive_expected", "negative_control", "scans"):
            self.assertEqual(results[0][key], results[1][key], key)
        self.assertEqual((results[0]["positive_detected"], results[0]["positive_expected"]), (27, 31))
        self.assertEqual(results[0]["negative_control"]["rules"], ["R28"])


if __name__ == "__main__":
    unittest.main()
