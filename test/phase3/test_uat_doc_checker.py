"""Run uat-doc phase-2 checker regressions in existing CI discovery.

The canonical tests live with their fixtures under test/phase2/uat-doc/.
This wrapper makes the existing review-regression workflow execute them
without requiring a workflow-file change.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "uat_doc_fixture_tests",
    ROOT / "test" / "phase2" / "uat-doc" / "test_check_uat_doc.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestUatDocChecker(MODULE.TestUatDocFixtures):
    pass
