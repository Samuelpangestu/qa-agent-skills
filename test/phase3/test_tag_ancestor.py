import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from review import check_tag_path_consistency


class TagAncestorTests(unittest.TestCase):
    def test_tenant_above_feature(self):
        source = "test('@app-tenant-daily-dev @app-tenant-daily-staging', async () => {});"
        self.assertEqual([], check_tag_path_consistency(source, "tests/speed/app/tenant/products/a.spec.ts"))

    def test_unmatched_project_still_reported(self):
        source = "test('@app-other-daily-dev', async () => {});"
        self.assertEqual(1, len(check_tag_path_consistency(source, "tests/speed/app/tenant/products/a.spec.ts")))

    def test_non_spec_ignored(self):
        self.assertEqual([], check_tag_path_consistency("test('@app-other-daily-dev', async () => {});", "helper.ts"))
