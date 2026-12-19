"""Executable code, rather than comment or string examples, defines R17/R4 findings."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import review


class CommentStringTests(unittest.TestCase):
    def test_fake_tests_do_not_produce_findings(self):
        fake = "test('untagged', async () => {});"
        for source in ('// ' + fake, '/* ' + fake + ' */', 'const example = "' + fake + '";', 'const example = `' + fake + '`;'):
            with self.subTest(source=source):
                self.assertEqual(review.check_vacuous_assertion(source, 'a.spec.ts'), [])
                self.assertEqual(review.check_execution_tag(source, 'a.spec.ts'), [])

    def test_assertion_examples_do_not_hide_missing_assertion(self):
        for example in ('// expect(value)', '/* assert(value) */', 'const message = "expect(value)";', 'const message = `.should(value)`;'):
            source = "test('@speed real', async () => {\n" + example + "\n});"
            findings = review.check_vacuous_assertion(source, 'a.spec.ts')
            self.assertEqual([(f.rule_id, f.severity, f.location) for f in findings], [('R17', 'WARNING', 'a.spec.ts:1')])

    def test_next_test_cannot_supply_assertion(self):
        source = "test('@speed empty', async () => {});\ntest('@speed checked', async () => { expect(value).toBe(1); });"
        self.assertEqual(len(review.check_vacuous_assertion(source, 'a.spec.ts')), 1)

    def test_delimiters_in_strings_preserve_body_and_line(self):
        source = "/* example */\ntest('untagged', async () => { const text = '}'; expect (value).toBe(1); });"
        self.assertEqual(review.check_vacuous_assertion(source, 'a.spec.ts'), [])
        findings = review.check_execution_tag(source, 'a.spec.ts')
        self.assertEqual([(f.rule_id, f.severity, f.location) for f in findings], [('R4', 'SUGGESTION', 'a.spec.ts:2')])

    def test_tagged_title_retains_execution_tag(self):
        self.assertEqual(review.check_execution_tag("test('@speed real', async () => {});", 'a.spec.ts'), [])


if __name__ == '__main__':
    unittest.main()
