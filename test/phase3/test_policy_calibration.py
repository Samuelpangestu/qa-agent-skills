"""Existing-policy regressions; historical alerts retain their adjudication."""
import json
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import review
import consumer_output
import severity_table

ICON = 'page.locator("button:has(svg.icon-copy)")'
GUARD = SimpleNamespace(strip_ungrounded_recommendations=lambda text, _: (text, []),
                        ungrounded_suggestion_reason=lambda *args: None)


class PolicyCalibrationTests(unittest.TestCase):
    def test_page_wide_icon_action_requires_uniqueness_evidence(self):
        for action in ('click()', 'hover()', "press('Enter')"):
            findings = review.check_locator_uniqueness(f'await {ICON}.{action};', 'case.ts')
            self.assertEqual([(f.rule_id, f.severity) for f in findings], [('R15', 'WARNING')])
            self.assertIn('unverified', findings[0].impact)
            self.assertNotIn('Submit', findings[0].suggestion)

    def test_icon_css_is_not_a_ban(self):
        for source in (
            f'await expect({ICON}).toBeVisible();',
            'await dialog.locator("button:has(svg.icon-copy)").click();',
            'await page.locator("#copy-link").click();',
            f'// await {ICON}.click();',
            f"const example = 'await {ICON}.click();';",
            f'await expect({ICON}).toHaveCount(1);\nawait {ICON}.click();',
            f'await expect({ICON}, "Copy target must be unique").toHaveCount(1);\nawait {ICON}.click();',
        ):
            self.assertEqual(review.check_locator_uniqueness(source, 'case.ts'), [], source)
        source = f'// expect({ICON}).toHaveCount(1);\nawait {ICON}.click();'
        self.assertEqual(len(review.check_locator_uniqueness(source, 'case.ts')), 1)
        source = f'await expect({ICON}).toHaveCount(1);\nawait page.reload();\nawait {ICON}.click();'
        self.assertEqual(len(review.check_locator_uniqueness(source, 'case.ts')), 1)
        source = f'await expect({ICON}).toHaveCount(2);\nawait {ICON}.click();'
        self.assertEqual(len(review.check_locator_uniqueness(source, 'case.ts')), 1)

    def test_java_annotations_do_not_hide_generic_names(self):
        for annotations in ('@Test', '@Test\n@DisplayName("@e2e test1")',
                            '@DisplayName("@e2e test1")\n@Test', '@Test\n@Disabled'):
            findings = review.check_non_descriptive_test_name(annotations + '\npublic void test1() {}', 'Case.java')
            self.assertEqual([(f.rule_id, f.severity) for f in findings], [('R27', 'WARNING')])
        for source in ('@DisplayName("@e2e saves the amended record")\n@Test\npublic void test1() {}',
                       '@Test\n@DisplayName("@e2e saves the amended record")\npublic void test1() {}',
                       '@Test\n@DisplayName("@e2e saves the amended record")\npublic void savesRecord() {}',
                       '// @Test void test1() {}',
                       'String example = "@Test void test1() {}";'):
            self.assertEqual(review.check_non_descriptive_test_name(source, 'Case.java'), [], source)

    def test_r13_and_future_only_non_rule_advice_are_omitted(self):
        for title, body in (('[R13] Future null config', 'Future-only failure'),
                            ('[PLAYWRIGHT] Locator CSS :has(svg) kurang resilien',
                             'Jika ikon berubah di masa depan (migrasi library ikon), test akan gagal.'),
                            ('Prefer role/label locator over CSS :has(svg)',
                             'Locator bergantung pada ikon yang bisa berubah.')):
            summary = f'### SUGGESTION\n<details><summary>{title}</summary>case.ts:1 {body}</details>'
            item = dict(title=title, body=body, path='case.ts', line=1, severity='suggestion')
            result, inline = consumer_output.normalize(summary, [item], [], review, severity_table, GUARD)
            self.assertEqual(inline, [])
            self.assertTrue(all(not group for group in consumer_output.finding_blocks(result).values()))
        self.assertFalse(consumer_output.ignored_future_advice('[R15] Locator SVG uniqueness unverified; future migration irrelevant', 'R15'))
        self.assertFalse(consumer_output.ignored_future_advice('[R23] catch swallows actual error', 'R23'))

    def test_java_empty_catch_and_literal_controls(self):
        for source in ('try { run(); } catch (Exception e) {}',
                       'try { run(); } catch (IOException | RuntimeException e) {\n /* ignore */\n}'):
            found = review.check_empty_catch_typescript(source, 'Case.java')
            self.assertEqual([(f.rule_id, f.severity) for f in found], [('R23', 'WARNING')])
        for source in ('// catch (Exception e) {}',
                       'String example = "catch (Exception e) {}";',
                       'try { run(); } catch (Exception e) { throw e; }',
                       'try { run(); } catch (Exception e) { recover(e); }'):
            self.assertEqual(review.check_empty_catch_typescript(source, 'Case.java'), [])

    def test_r4_existing_context_severities(self):
        for rid, level in (('R4', 'SUGGESTION'), ('R4-SUGGEST', 'SUGGESTION'),
                           ('R4-CONTRACT', 'BLOCKER'), ('R4-MISSING', 'BLOCKER')):
            summary = f'### WARNING\n<details><summary>[{rid}] Execution tag</summary>case.ts:1</details>'
            item = dict(rule_id=rid, title=f'[{rid}] Execution tag', body='Verify contract',
                        path='case.ts', line=1, severity='warning')
            text, inline = consumer_output.normalize(summary, [item], [], review, severity_table, GUARD)
            self.assertEqual(inline[0]['severity'], level.lower())
            self.assertEqual(len(consumer_output.finding_blocks(text)[level]), 1)

    def test_r4_contract_alias_is_not_duplicated_as_unknown_registry(self):
        source = "test('saves record', async () => {});"
        for items in ([], [dict(rule_id='R4-CONTRACT', title='[R4-CONTRACT] Missing tag',
                               body='Registered contract requires tag', path='case.ts', line=1)]):
            text, inline = consumer_output.normalize(
                '### BLOCKER\n<details><summary>[R4-CONTRACT] Missing tag</summary>case.ts:1</details>',
                items, [('case.ts', source, {1})], review, severity_table, GUARD)
            self.assertFalse(any(f['rule_id'] == 'R4' for f in inline))
            self.assertEqual(len(consumer_output.finding_blocks(text)['BLOCKER']), 1)
            self.assertFalse(consumer_output.finding_blocks(text)['SUGGESTION'])

    def test_historical_r4_summary_and_inline_are_suggestions(self):
        for name in ('test-clean-catch-handling.spec.ts', 'test-clean-first-usage.spec.ts'):
            path = 'test/phase2/negative/' + name
            source = (ROOT / path).read_text()
            summary = f'### WARNING\n<details><summary>[R4] Missing tag</summary>{path}:6</details>'
            item = dict(rule_id='R4', title='[R4] Missing tag', body='Check tags',
                        path=path, line=6, severity='warning')
            text, inline = consumer_output.normalize(summary, [item],
                [(path, source, set(range(1, len(source.splitlines()) + 1)))], review, severity_table, GUARD)
            r4 = [f for f in inline if f['rule_id'] == 'R4']
            self.assertEqual([(f['line'], f['severity']) for f in r4], [(6, 'suggestion')])
            self.assertFalse(any('[R4]' in b for b in consumer_output.finding_blocks(text)['WARNING']))
            self.assertEqual(sum('[R4]' in b for b in consumer_output.finding_blocks(text)['SUGGESTION']), 1)

    def test_historical_adjudicated_alerts(self):
        ledger = json.loads((ROOT / 'docs/reports/v152-negative-adjudication.json').read_text())
        by_file = {}
        for row in ledger['alerts']:
            by_file.setdefault(row['file'], []).append(row)
        removed = {'R29': 0, 'CODE-QUAL-003': 0}
        retained = {'R28': 0, 'R4': 0}
        for path, rows in by_file.items():
            findings = review.review_file(str(ROOT / path))
            actual = {(f.rule_id, int(f.location.rsplit(':', 1)[1]), f.severity)
                      for f in findings if f.location.rsplit(':', 1)[-1].isdigit()}
            for row in rows:
                key = row['rule'], row['line'], ('SUGGESTION' if row['rule'] == 'R4' else row['severity'])
                if row['rule'] in removed:
                    self.assertNotIn(key, actual)
                    removed[row['rule']] += 1
                else:
                    self.assertIn(key, actual)
                    retained[row['rule']] += 1
        self.assertEqual(removed, {'R29': 10, 'CODE-QUAL-003': 1})
        # Historical R4 WARNINGs now retain the anchor at the existing SUGGESTION severity.
        self.assertEqual(retained, {'R28': 24, 'R4': 2})


if __name__ == '__main__':
    unittest.main()
