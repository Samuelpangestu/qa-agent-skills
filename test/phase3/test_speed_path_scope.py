"""SPEED-PATH must not rename helpers/fixtures or hide their real findings."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import review

FIXTURES = Path(__file__).parent / 'fixtures/speed-support'


class SpeedPathScopeTests(unittest.TestCase):
    def check(self, name, path):
        return review.review_content((FIXTURES / name).read_text(), path)

    def test_support_files_do_not_receive_scenario_path_findings(self):
        cases = [
            ('order-helper.ts', 'tests/speed/helpers/order-helper.ts'),
            ('order-helper.ts', 'tests/speed/orders/order-helper.spec.ts'),
            ('order-fixture.ts', 'tests/speed/fixtures/order-fixture.ts'),
            ('order-fixture.ts', 'tests/speed/inadigital/review-lab/local/orders/order-fixture.ts'),
            ('order-fixture.ts', 'tests/speed/fixtures/order-fixture.spec.ts'),
        ]
        for name, path in cases:
            with self.subTest(path=path):
                self.assertNotIn('SPEED-PATH', [f.rule_id for f in self.check(name, path)])

    def test_helper_and_fixture_still_receive_applicable_rules(self):
        for name in ('unsafe-helper.ts', 'unsafe-fixture.ts'):
            with self.subTest(name=name):
                findings = self.check(name, 'tests/speed/support/' + name)
                self.assertNotIn('SPEED-PATH', [f.rule_id for f in findings])
                self.assertIn(('R10-CRED', 'BLOCKER'), [(f.rule_id, f.severity) for f in findings])
                self.assertIn(('R23', 'WARNING'), [(f.rule_id, f.severity) for f in findings])

    def test_valid_scenario_and_invalid_scenario_layouts(self):
        source = (FIXTURES / 'order-scenario.spec.ts').read_text()
        valid = 'tests/speed/inadigital/orders/local/validation/order-reference.spec.ts'
        self.assertEqual(review.check_speed_path_structure(valid, source), [])
        for path in ('tests/speed/order-reference.spec.ts',
                     'tests/speed/inadigital/orders/local/validation/order-reference.ts'):
            with self.subTest(path=path):
                self.assertEqual([(f.rule_id, f.severity) for f in
                                  review.check_speed_path_structure(path, source)],
                                 [('SPEED-PATH', 'WARNING')])

    def test_examples_and_fixture_test_exports_are_not_scenarios(self):
        source = (FIXTURES / 'order-fixture.ts').read_text()
        self.assertEqual(review.check_speed_path_structure('tests/speed/fixtures/orders.ts', source), [])

    def test_existing_path_only_callers_keep_spec_validation(self):
        self.assertEqual(review.check_speed_path_structure('tests/speed/fixtures/orders.ts'), [])
        self.assertEqual([f.rule_id for f in review.check_speed_path_structure('tests/speed/orders.spec.ts')], ['SPEED-PATH'])

    def test_focused_and_disabled_scenarios_keep_path_validation(self):
        for method in ('test', 'test.only', 'test.skip', 'test.fixme', 'it'):
            with self.subTest(method=method):
                source = f"{method}('Order is rejected', async () => {{}});"
                self.assertEqual([f.rule_id for f in review.check_speed_path_structure('tests/speed/orders.ts', source)], ['SPEED-PATH'])


if __name__ == '__main__':
    unittest.main()
