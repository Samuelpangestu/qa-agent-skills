import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import review
import consumer_output as contract
import severity_table


class FlowBundleTests(unittest.TestCase):
    def normalize(self, source, summary='', inline=None):
        guard = SimpleNamespace(strip_ungrounded_recommendations=lambda t, _: (t, []),
                                ungrounded_suggestion_reason=lambda *a: None)
        return contract.normalize(summary, inline or [], [('case.ts', source, set(range(1, len(source.splitlines())+1)))], review, severity_table, guard)

    def test_generic_locator_duplicate_gets_policy_id_and_warning(self):
        source = "await page.getByRole('button').first().click();"
        summary = '### SUGGESTION\n<details><summary>[PLAYWRIGHT] Locator first() - case.ts:1</summary>Locator uses position.</details>\n'
        item = dict(rule_id='PLAYWRIGHT', path='case.ts', line=1, title='[PLAYWRIGHT] Locator first()', body='Position', severity='suggestion')
        text, inline = self.normalize(source, summary, [item])
        self.assertEqual(len(contract.finding_blocks(text)['WARNING']), 1)
        self.assertFalse(contract.finding_blocks(text)['SUGGESTION'])
        self.assertEqual([(f['rule_id'], f['severity'], f['_policy_severity']) for f in inline], [('R15', 'warning', 'warning')])
        self.assertNotIn('PLAYWRIGHT', text)

    def test_sleep_duplicate_gets_r4_without_double_count(self):
        source = 'public void waitForOrder() { Thread.sleep(10); }'
        summary = '### SUGGESTION\n<details><summary>[MAINTAINABILITY] Hardcoded Thread.sleep - case.ts:1</summary>Fixed sleep.</details>\n'
        # Java source/path is intentional: static sleep is a Java rule.
        guard = SimpleNamespace(strip_ungrounded_recommendations=lambda t, _: (t, []), ungrounded_suggestion_reason=lambda *a: None)
        text, inline = contract.normalize(summary.replace('case.ts','Case.java'), [], [('Case.java', source, {1})], review, severity_table, guard)
        self.assertEqual(len(contract.finding_blocks(text)['SUGGESTION']), 1)
        self.assertEqual([f['rule_id'] for f in inline], ['R4'])

    def test_same_location_is_not_enough_to_alias_unrelated_advice(self):
        source = "await page.getByRole('button').first().click();"
        summary = '### SUGGESTION\n<details><summary>[MAINTAINABILITY] Format spacing - case.ts:1</summary>Spacing.</details>\n'
        text, _ = self.normalize(source, summary)
        self.assertIn('Format spacing', text)
        self.assertEqual(len(contract.finding_blocks(text)['WARNING']), 1)

    def test_startup_leak_hypothesis_is_not_warning(self):
        summary = '### WARNING\n<details><summary>[CODE-QUALITY] Potential Resource leak - case.ts:1</summary>If server.start() throws exception, socket could leak.</details>\n'
        item = dict(rule_id='CODE-QUALITY', path='case.ts', line=1, title='Potential Resource leak', body='If server.start() throws exception, socket could leak.', severity='warning')
        text, inline = self.normalize('server.start();', summary, [item])
        self.assertFalse(any(contract.finding_blocks(text).values()))
        self.assertEqual(inline, [])

    def test_reproduction_backed_warning_is_preserved(self):
        summary = '### WARNING\n<details><summary>[CODE-QUALITY] Resource leak - case.ts:1</summary>If startup fails, socket leaks. Reproduction: java Repro; actual error: BindException.</details>\n'
        text, _ = self.normalize('server.start();', summary)
        self.assertEqual(len(contract.finding_blocks(text)['WARNING']), 1)

    def test_hypothesis_filter_does_not_hide_source_proven_credential(self):
        text, inline = self.normalize("const token = 'public-synthetic-flow';", '### WARNING\n<details><summary>[CODE-QUALITY] Potential leak - case.ts:1</summary>If startup fails, socket might leak.</details>\n')
        self.assertEqual([f['rule_id'] for f in inline], ['R10-CRED'])
        self.assertEqual(len(contract.finding_blocks(text)['BLOCKER']), 1)

    def test_metadata_cannot_remove_required_marker(self):
        for advice in ('Remove DO NOT MERGE and use Draft instead.', 'Hapus DO NOT MERGE, lebih baik gunakan label.'):
            text, inline = self.normalize('// clean', '### SUGGESTION\n<details><summary>[MR-FORMAT] Title</summary>'+advice+'</details>\n')
            self.assertNotIn(advice, text)
            self.assertEqual(inline, [])

    def test_preexisting_metadata_and_inline_marker_advice_are_protected(self):
        text, inline = self.normalize('// clean', '### MR metadata\nRemove DO NOT MERGE from the title.\n', [dict(rule_id='MR-FORMAT', title='Remove DO NOT MERGE', body='Use Draft instead', severity='suggestion')])
        self.assertNotIn('Remove DO NOT MERGE', text)
        self.assertIn('Preserve the required DO NOT MERGE', text)
        self.assertEqual(inline, [])

    def test_preserve_marker_advice_is_not_removed(self):
        text, _ = self.normalize('// clean', '### SUGGESTION\n<details><summary>[MR-FORMAT] Marker</summary>Do not remove DO NOT MERGE.</details>\n')
        self.assertIn('Do not remove DO NOT MERGE', text)

    def test_snapshot_count_and_text_advisory_are_r19_suggestion(self):
        for method in ('count', 'innerText', 'textContent'):
            source = f"const snapshot = await page.getByRole('row').{method}();\nexpect(snapshot, 'Snapshot matches').toBe(2);"
            findings = review.check_snapshot_assertions(source, 'case.ts')
            self.assertEqual([(f.rule_id, f.severity) for f in findings], [('R19','SUGGESTION')])

    def test_direct_snapshot_and_locator_alias(self):
        for source in ("expect(await page.getByRole('row').count(), 'Count').toBe(2);", "const rows = page.getByRole('row');\nconst n = await rows.count();\nexpect(n, 'Count').toBe(2);"):
            self.assertEqual(len(review.check_snapshot_assertions(source, 'case.ts')), 1)

    def test_array_snapshot_data_and_unasserted_read_are_clean(self):
        for source in ("const n = await records.count();\nexpect(n, 'Count').toBe(2);", "const n = await page.getByRole('row').count();", "// const n = await page.getByRole('row').count();\nconst example = `expect(await page.getByRole('row').count()).toBe(2)`;"):
            self.assertEqual(review.check_snapshot_assertions(source, 'case.ts'), [])

    def test_no_snapshot_assertion_borrowed_from_another_test(self):
        source = "test('Reads rows', async () => {\nconst n = await page.getByRole('row').count();\n});\ntest('Checks number', async () => {\nexpect(n, 'Count').toBe(2);\n});"
        self.assertEqual(review.check_snapshot_assertions(source, 'case.ts'), [])

    def test_processing_snapshot_exception_requires_all_evidence(self):
        source = "// speed-check-allow: intentional payment quota snapshot\nawait expect(page.getByRole('status'), 'Payment completed').toHaveText('Paid');\nconst quota = await page.getByRole('row').count();\nexpect(quota, 'Quota retained').toBe(2);\nawait expect(page.getByRole('status'), 'Final processing state').toHaveText('Paid');"
        self.assertEqual(review.check_snapshot_assertions(source, 'case.ts'), [])
        self.assertEqual(len(review.check_snapshot_assertions(source.replace('speed-check-allow', 'ordinary comment'), 'case.ts')), 1)

    def test_r19_model_category_is_coalesced_without_cosmetic_drop(self):
        source = "const n = await page.getByRole('row').count();\nexpect(n, 'Count').toBe(2);"
        summary = '### SUGGESTION\n<details><summary>[PLAYWRIGHT] Snapshot count - case.ts:1</summary>Use web-first assertion.</details>\n'
        text, inline = self.normalize(source, summary)
        self.assertEqual(len(contract.finding_blocks(text)['SUGGESTION']), 1)
        self.assertEqual([f['rule_id'] for f in inline], ['R19'])

    def test_generic_catch_category_with_no_policy_id_is_coalesced(self):
        text, inline = self.normalize('try { work(); } catch (error) {}', '### WARNING\n<details><summary>[CODE-QUALITY] Empty catch - case.ts:1</summary>Catch swallows errors.</details>\n')
        self.assertEqual(len(contract.finding_blocks(text)['WARNING']), 1)
        self.assertEqual([f['rule_id'] for f in inline], ['R23'])

    def test_negative_reproduction_phrase_does_not_validate_a_warning(self):
        self.assertTrue(contract.unsupported_hypothesis('Potential leak if startup fails. Reproduction: none'))

    def test_supported_marker_and_draft_can_coexist(self):
        self.assertFalse(contract.marker_removal_advice('Keep DO NOT MERGE and use Draft as well.'))

    def test_hypothesis_is_not_rescued_by_invented_policy_label(self):
        text, inline = self.normalize('server.start();', inline=[dict(rule_id='R23', path='case.ts', line=1, title='Startup resource leak', body='If startup fails, socket could leak.', severity='warning')])
        self.assertEqual(inline, [])
        self.assertFalse(any(contract.finding_blocks(text).values()))

    def test_ci_overlap_does_not_become_r28_code_finding(self):
        summary = '### SUGGESTION\n<details><summary>[R28] [MAINTAINABILITY] Overlap dengan MR !595 pada .gitlab-ci.yml - .gitlab-ci.yml:65</summary>Pastikan tidak ada konflik merge.</details>\n'
        item = dict(rule_id='R28', path='.gitlab-ci.yml', line=65, title='Overlap dengan MR !595', body='Rebase .gitlab-ci.yml to avoid merge conflict.', severity='suggestion')
        text, inline = self.normalize('// clean', summary, [item])
        self.assertFalse(any(contract.finding_blocks(text).values()))
        self.assertEqual(inline, [])
        self.assertIn('MR metadata', text)
        self.assertIn('MR-CONTEXT', text)

    def test_overlap_context_does_not_hide_real_assertion_rule(self):
        text, inline = self.normalize('expect(actual).toBe(expected);', '### SUGGESTION\n<details><summary>[R28] Overlap with MR !2 - case.ts:1</summary>Resolve merge conflict.</details>\n')
        self.assertEqual([f['rule_id'] for f in inline], ['R28'])
        self.assertEqual(len(contract.finding_blocks(text)['SUGGESTION']), 1)

    def test_overlap_word_alone_does_not_reclassify_source_finding(self):
        self.assertFalse(contract.mr_overlap_advice('R28 assertion message overlaps another message in case.ts:1'))

if __name__ == '__main__': unittest.main()
