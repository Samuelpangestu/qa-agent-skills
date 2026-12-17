"""R15 regression: action-locator .first() stays WARNING; non-action generic
locators and proven-unique locators stay clean. Ground truth: 501!699/!700
measured gap (v1.5.9 dummy 10/10 adjudication, 17 Dec 2026)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import review

FIXTURES = ROOT / 'test/phase3/fp-fn-audit-dec2026'


class ActionLocatorTests(unittest.TestCase):
    def test_first_action_locator_on_non_class_selector_is_warning(self):
        path = FIXTURES / 'positive/test-r15-action-locator-not-first.spec.ts'
        findings = review.review_file(str(path))
        r15 = [f for f in findings if f.rule_id == 'R15']
        self.assertEqual(len(r15), 1, [ (f.location, f.title) for f in r15 ])
        self.assertEqual(r15[0].severity, 'WARNING')
        self.assertIn('first()', r15[0].title)
        self.assertEqual(r15[0].location, f'{path}:4')

    def test_nonaction_generic_locator_and_proven_unique_are_clean(self):
        path = FIXTURES / 'negative/test-r15-nonaction-generic-locator.spec.ts'
        findings = review.review_file(str(path))
        self.assertEqual([f for f in findings if f.rule_id == 'R15'], [])

    def test_generic_class_action_without_first_is_still_warning(self):
        content = "await page.locator('.submit-button').click();\n"
        found = review.check_locator_uniqueness(content, 'case.ts')
        self.assertEqual([(f.rule_id, f.severity) for f in found], [('R15', 'WARNING')])

    def test_generic_class_read_only_is_clean(self):
        for content in (
            "await expect(page.locator('.result')).toBeVisible();\n",
            "const text = await page.locator('.summary').innerText();\n",
            "await expect(page.locator('.result')).toHaveCount(1);\n",
        ):
            with self.subTest(content=content):
                self.assertEqual(review.check_locator_uniqueness(content, 'case.ts'), [])

    def test_generic_class_assigned_variable_then_acted_on_is_warning(self):
        content = (
            "const row = page.locator('.data-row');\n"
            "await row.click();\n"
        )
        found = review.check_locator_uniqueness(content, 'case.ts')
        self.assertEqual([(f.rule_id, f.severity) for f in found], [('R15', 'WARNING')])

    def test_generic_class_assigned_variable_read_only_is_clean(self):
        content = (
            "const row = page.locator('.data-row');\n"
            "await expect(row).toBeVisible();\n"
        )
        self.assertEqual(review.check_locator_uniqueness(content, 'case.ts'), [])

    def test_fill_credential_fixture_files(self):
        # Not covered by run_detection_lab.py's isolated-copy regression check
        # (only test_r10_credentials.py is copied there, without this fixture
        # directory), so the file-path-dependent assertions live here instead.
        positive = review.review_file(str(FIXTURES / 'positive/test-r10-fill-credential.spec.ts'))
        blockers = [f for f in positive if f.rule_id == 'R10-CRED']
        self.assertEqual(len(blockers), 1, [(f.location, f.title) for f in blockers])
        self.assertEqual(blockers[0].severity, 'BLOCKER')

        negative = review.review_file(str(FIXTURES / 'negative/test-r10-fill-credential-env.spec.ts'))
        self.assertEqual([f for f in negative if f.rule_id == 'R10-CRED'], [])


if __name__ == '__main__':
    unittest.main()
