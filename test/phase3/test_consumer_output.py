import sys
import unittest
from unittest.mock import patch
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import consumer_output as contract
import review as detector
import severity_table as severity


class ConsumerOutputTests(unittest.TestCase):
    def setUp(self):
        self.guard = SimpleNamespace(
            strip_ungrounded_recommendations=lambda text, _: (text, []),
            ungrounded_suggestion_reason=lambda replacement, original, visible: 'unsupported' if 'inventedValue' in replacement else None,
        )

    def normalize(self, source='', review='', inline=None):
        return contract.normalize(review, inline or [], [('case.spec.ts', source, set(range(1, len(source.splitlines()) + 1)))], detector, severity, self.guard)

    def test_v1511_unruled_step_advice_is_not_published(self):
        summary = '### SUGGESTION\n<details><summary>[SUGGEST-001] Use test.step()</summary>case.spec.ts:1</details>\n'
        finding = dict(path='case.spec.ts', line=1, title='[SUGGEST-001] Use test.step()', body='Group steps', severity='suggestion')
        result, inline = self.normalize('// clean', review=summary, inline=[finding])
        self.assertEqual(contract.finding_blocks(result)['SUGGESTION'], [])
        self.assertEqual(inline, [])

    def test_r17_uses_table_for_summary_and_inline(self):
        text = '### 🟢 SUGGESTION\n<details><summary>[R17] Vacuous assertion</summary>case.spec.ts:1</details>\n'
        finding = dict(rule_id='R17', path='case.spec.ts', line=1, title='[R17] Vacuous', body='Check the business result', severity='suggestion')
        result, inline = self.normalize(review=text, inline=[finding])
        blocks = contract.finding_blocks(result)
        self.assertEqual(len(blocks['WARNING']), 1)
        self.assertEqual(blocks['SUGGESTION'], [])
        self.assertEqual(inline[0]['severity'], severity.get_severity('R17').lower())
        self.assertEqual(inline[0]['_policy_severity'], 'warning')

    def test_r27_r28_cannot_be_lost_by_model_omission(self):
        source = "test('test1', async () => {\n  expect(actual).toBe(expected);\n});"
        result, inline = self.normalize(source)
        actual = {(f['rule_id'], f['line'], f['evidence']) for f in inline}
        expected = {(f.rule_id, int(f.location.rsplit(':', 1)[1]), f.evidence) for f in detector.review_content(source, 'case.spec.ts') if f.rule_id in severity.get_all_rules()}
        self.assertEqual(actual, expected)
        self.assertEqual({f['rule_id'] for f in inline}, {'R4', 'R27', 'R28'})
        self.assertEqual(next(f['severity'] for f in inline if f['rule_id'] == 'R4'), 'suggestion')
        for f in inline:
            self.assertIn(f['rule_id'], result)
            self.assertTrue(f['evidence'])

    def test_empty_and_comment_only_catch_remain_r23_warning(self):
        for body in ('', '/* intentional */', '// intentional\n'):
            with self.subTest(body=body):
                _, inline = self.normalize('try { work(); } catch (e) {' + body + '}')
                self.assertTrue(any(f['rule_id'] == 'R23' and f['severity'] == 'warning' for f in inline))
                self.assertTrue(all(f['suggestion'] is None for f in inline))

    def test_unsupported_inline_replacement_is_removed(self):
        finding = dict(path='case.spec.ts', line=1, title='Fix result', body='Use verified context', severity='warning', suggestion='return inventedValue;', original='return value;')
        _, inline = self.normalize('return value;', inline=[finding])
        self.assertIsNone(inline[0]['suggestion'])
        self.assertNotIn('inventedValue', str(inline))

    def test_title_is_summary_metadata_and_clean_has_zero_code_findings(self):
        title = dict(rule_id='MR-FORMAT', path='case.spec.ts', line=1, title='[MR-FORMAT] Conventional title', body='Use a conventional title', severity='suggestion')
        result, inline = self.normalize('// clean source', review='Findings: 1', inline=[title])
        self.assertEqual(inline, [])
        self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))
        self.assertIn('MR metadata (excluded from code findings)', result)
        self.assertIn('Findings: 0', result)

    def test_rule_linking_uses_exact_line_not_numeric_prefix(self):
        self.assertTrue(contract.has_location('case.spec.ts:10', 'case.spec.ts', 10))
        self.assertFalse(contract.has_location('case.spec.ts:10', 'case.spec.ts', 1))

    def test_summary_rule_is_carried_into_inline_copy_without_id(self):
        summary = '### 🟢 SUGGESTION\n<details><summary>[TESTING] Vacuity - case.spec.ts:1</summary>Self comparison (R17).</details>\n'
        item = dict(path='case.spec.ts', line=1, title='Vacuous assertion', body='Self comparison', severity='suggestion')
        _, inline = self.normalize(source='expect(actual).toBe(actual);', review=summary, inline=[item])
        r17 = next(f for f in inline if f.get('rule_id') == 'R17')
        self.assertEqual(r17['severity'], 'warning')
        self.assertEqual(r17['_policy_severity'], 'warning')
        self.assertIn('[R17]', r17['title'])
        self.assertTrue(r17['evidence'])

    def test_r23_does_not_publish_comment_only_repair_or_stale_final_advice(self):
        summary = '### 🟡 WARNING\n<details><summary>[CODE-QUALITY] Catch - case.java:2</summary>Empty catch (R23).\n**Cara Fix:**\nAdd an intentional swallow comment.\n**Code Rekomendasi:**\n```java\n// intentional swallow\n```\n</details>\n### Final Recommendation\n**Status:** APPROVED\nAdd an intentional swallow comment.'
        item = dict(path='case.java', line=2, title='Catch (R23)', body='Add an intentional swallow comment', severity='warning', suggestion='// intentional swallow')
        result, inline = self.normalize(review=summary, inline=[item])
        self.assertNotIn('intentional swallow', result)
        self.assertNotIn('intentional swallow', str(inline))
        self.assertIn('Handle or rethrow', result)

    def test_prose_rule_id_is_not_lost_under_generic_model_category(self):
        summary = '### 🟢 SUGGESTION\n<details><summary>[TESTING] Vacuous assertion - case.spec.ts:1</summary>Self comparison (R17).\n_(Diturunkan otomatis ke SUGGESTION: style)_</details>\n'
        item = dict(path='case.spec.ts', line=1, title='[TESTING] Vacuous assertion', body='Self comparison (R17)', severity='suggestion')
        result, inline = self.normalize(review=summary, inline=[item])
        blocks = contract.finding_blocks(result)
        self.assertEqual(len(blocks['WARNING']), 1)
        self.assertEqual(blocks['SUGGESTION'], [])
        self.assertIn('[R17]', result)
        self.assertNotIn('Diturunkan otomatis', result)
        self.assertEqual(inline[0]['severity'], 'warning')

    def test_local_finding_coalesces_generic_model_category_at_same_location(self):
        source = 'try { work(); } catch (e) {}'
        summary = '### 🟢 SUGGESTION\n<details><summary>[CODE-QUALITY] Catch - case.spec.ts:1</summary>Empty catch (R23).</details>\n'
        result, inline = self.normalize(source, review=summary)
        blocks = contract.finding_blocks(result)
        self.assertEqual(len(blocks['WARNING']), 1)
        self.assertEqual(blocks['SUGGESTION'], [])
        self.assertEqual(len(inline), 1)

    def test_file_scoped_local_finding_does_not_abort_consumer_review(self):
        source = '\n'.join(['await page.click(selector);', 'await page.fill(input, value);',
                            'await page.press(input, key);'] * 3 + ['await page.press(input, key);'])
        self.assertTrue(any(f.rule_id == 'R7' and f.location == 'case.spec.ts'
                            for f in detector.review_content(source, 'case.spec.ts')))
        result, inline = self.normalize(source)
        self.assertTrue(any(f['rule_id'] == 'R29' for f in inline))
        self.assertTrue(all(isinstance(f['line'], int) for f in inline))
        self.assertNotIn('[R7]', result)

    def test_generic_evidence_advice_is_metadata_but_r3_remains_blocker(self):
        summary = ("### WARNING\n<details><summary>[TEST-EVIDENCE] Run tests</summary>"
                   "No affected application flow established.</details>\n"
                   "### BLOCKER\n<details><summary>[R3] Missing execution</summary>"
                   "Changed helper branches lack current-head evidence.</details>\n")
        result, _ = self.normalize(review=summary)
        blocks = contract.finding_blocks(result)
        self.assertEqual(len(blocks["BLOCKER"]), 1)
        self.assertEqual(blocks["WARNING"], [])
        self.assertIn("[TEST-EVIDENCE]", result.split("### MR metadata")[1])

    def test_cosmetic_framework_advice_stays_inline_only(self):
        summary = ("### SUGGESTION\n<details><summary>[PLAYWRIGHT] Use web-first assertions"
                   " - case.spec.ts:1</summary>Prefer auto-waiting.</details>\n")
        item = dict(path="case.spec.ts", line=1, title="Use web-first assertions",
                    body="Prefer auto-waiting", severity="suggestion")
        result, inline = self.normalize(review=summary, inline=[item])
        self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))
        self.assertEqual(len(inline), 1)

    def test_hypothetical_business_contract_does_not_become_code_finding(self):
        summary = ("### WARNING\n<details><summary>[CODE-QUALITY] Potensi bug"
                   " - case.spec.ts:1</summary>Jika tujuan is subtraction, change the sign.</details>\n")
        item = dict(path="case.spec.ts", line=1, title="Potential bug",
                    body="If intended to subtract", severity="warning")
        result, inline = self.normalize("return balance - adjustment;", summary, [item])
        self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))
        self.assertEqual(inline, [])

    def test_unsupported_additional_oracle_is_removed_without_losing_r15(self):
        summary = ("### SUGGESTION\n<details><summary>[TESTING] Extra oracle"
                   " - case.spec.ts:2</summary>Contoh kode tidak didukung diff/context.</details>\n")
        source = "await page.getByRole(\"button\").first().click();\nawait expect(page).toHaveURL(\"/result\");"
        result, inline = self.normalize(source, summary)
        self.assertIn("[R15]", result)
        self.assertNotIn("[TESTING]", result)
        self.assertTrue(any(f["rule_id"] == "R15" for f in inline))

    def test_java_generic_method_naming_coalesces_with_r27_warning(self):
        source = ("class Example {\n@Test\n@DisplayName(\"@e2e test1\")\n"
                  "public void test1() {\nassertNotNull(value, \"present\");\n}\n}")
        summary = ("### SUGGESTION\n<details><summary>[CODE-QUALITY] Method Naming"
                   " - case.java:4</summary>Nama method test1 tidak deskriptif.</details>\n")
        item = dict(path="case.java", line=4, title="Method Naming",
                    body="Nama method test1", severity="suggestion")
        result, inline = contract.normalize(summary, [item],
            [("case.java", source, set(range(1, 8)))], detector, severity, self.guard)
        blocks = contract.finding_blocks(result)
        self.assertEqual(len(blocks["WARNING"]), 1)
        self.assertEqual(blocks["SUGGESTION"], [])
        self.assertEqual(len(inline), 1)
        self.assertEqual(inline[0]["rule_id"], "R27")
        self.assertEqual(inline[0]["severity"], "warning")

    def test_inferred_tag_contract_does_not_survive_as_summary_or_inline(self):
        summary = ("### SUGGESTION\n<details><summary>[SPEED-PATTERN] Wrong tags"
                   " - case.spec.ts:1</summary>Pasangan tag hanya disimpulkan dari file lain,"
                   " bukan dari kebijakan tertulis.</details>\n")
        item = dict(path="case.spec.ts", line=1, title="Wrong tags",
                    body="Use inferred tag pair", severity="suggestion")
        result, inline = self.normalize(review=summary, inline=[item])
        self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))
        self.assertEqual(inline, [])

    def test_ambient_declaration_alone_is_not_runtime_scope_evidence(self):
        summary = ("### BLOCKER\n<details><summary>[CODE-QUALITY] Runtime ReferenceError"
                   " - case.spec.ts:1</summary>declare const db is erased; db is not defined.</details>\n")
        item = dict(path="case.spec.ts", line=1, title="Runtime ReferenceError",
                    body="declare const db is erased", severity="blocker")
        result, inline = self.normalize("declare const db: unknown;", summary, [item])
        self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))
        self.assertEqual(inline, [])
        # A claim with an actual runtime reproduction still needs semantic review.
        supported = summary.replace("db is not defined", "runtime trace reproduces missing db")
        result, _ = self.normalize("declare const db: unknown;", supported)
        self.assertEqual(len(contract.finding_blocks(result)["BLOCKER"]), 1)
        other_binding = summary.replace("db is not defined", "other is not defined")
        result, _ = self.normalize("declare const db: unknown; other.query(sql);", other_binding)
        self.assertEqual(len(contract.finding_blocks(result)["BLOCKER"]), 1)
        undeclared = summary.replace("declare const db is erased; ", "")
        result, _ = self.normalize("db.query(sql);", undeclared)
        self.assertEqual(len(contract.finding_blocks(result)["BLOCKER"]), 1)

    def test_unique_basename_coalesces_java_naming_with_detector(self):
        source = ('class Example {\n@Test\n@DisplayName("@e2e test1")\n'
                  'public void test1() {\nassertNotNull(value, "present");\n}\n}')
        summary = ('### SUGGESTION\n<details><summary>[CODE-QUALITY] Nama Method'
                   ' - Case.java:4</summary>Nama method test1 tidak deskriptif.</details>\n')
        result, _ = contract.normalize(summary, [],
            [('src/Case.java', source, set(range(1, 8)))], detector, severity, self.guard)
        blocks = contract.finding_blocks(result)
        self.assertEqual(len(blocks['WARNING']), 1)
        self.assertEqual(blocks['SUGGESTION'], [])

    def test_basename_rule_severity_and_duplicates_use_canonical_source(self):
        source = 'export const endpoint = "https://api.example.invalid/records";'
        summary = ('### BLOCKER\n<details><summary>[SECURITY] URL - endpoint.ts:1'
                   '</summary>Violation R10-URL.</details>\n')
        result, _ = contract.normalize(summary, [], [('src/endpoint.ts', source, {1})],
                                       detector, severity, self.guard)
        blocks = contract.finding_blocks(result)
        self.assertEqual(blocks['BLOCKER'], [])
        self.assertEqual(len(blocks['WARNING']), 1)
        self.assertIn('src/endpoint.ts:1', result)
        result, _ = contract.normalize(summary, [], [('a/endpoint.ts', '', set()),
                                       ('b/endpoint.ts', '', set())], detector, severity, self.guard)
        self.assertNotIn('a/endpoint.ts', result)
        self.assertNotIn('b/endpoint.ts', result)

    def test_public_getter_read_disproves_unused_private_field_claim(self):
        source = ('class Example {\nprivate final String endpoint = config;\n'
                  'public String endpoint() { return endpoint; }\n}')
        summary = ('### WARNING\n<details><summary>[CODE-QUALITY] Unused Private Fields'
                   ' - Case.java:2</summary>Field `endpoint` has no callers.</details>\n')
        result, _ = contract.normalize(summary, [], [('src/Case.java', source, {2, 3})],
                                       detector, severity, self.guard)
        self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))
        commented = source.replace('public String', '// public String')
        result, _ = contract.normalize(summary, [], [('src/Case.java', commented, {2, 3})],
                                       detector, severity, self.guard)
        self.assertEqual(len(contract.finding_blocks(result)['WARNING']), 1)

    def test_existing_unchanged_line_is_not_added_to_review(self):
        result, inline = contract.normalize('', [], [('case.spec.ts', "test('test1', async () => {});", set())], detector, severity, self.guard)
        self.assertEqual(inline, [])
        self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))


    def test_explicit_r23_redundant_rethrow_is_not_swallowing(self):
        for declaration in ('RuntimeException error', 'error'):
            for prefix in ('[R23]', '[CODE-QUALITY]'):
                source = 'try { work(); } catch (' + declaration + ') { /* preserved */ throw error; }'
                summary = ('### WARNING\n<details><summary>' + prefix
                           + ' Redundant Try-Catch - src/Case.java:1</summary>Redundant try-catch.</details>')
                item = dict(path='src/Case.java', line=1, title=prefix + ' Redundant Try-Catch',
                            body='Redundant try-catch', severity='warning')
                result, inline = contract.normalize(summary, [item],
                    [('src/Case.java', source, {1})], detector, severity, self.guard)
                self.assertTrue(all(not b for b in contract.finding_blocks(result).values()))
                self.assertEqual(inline, [])

    def test_rethrow_filter_preserves_other_catch_defects_and_unverified_source(self):
        summary = ('### WARNING\n<details><summary>[R23] Redundant Try-Catch'
                   ' - src/Case.java:1</summary>Redundant try-catch.</details>')
        for source in ('try { work(); } catch (RuntimeException error) {}',
                       'try { work(); } catch (RuntimeException error) { throw different; }',
                       'try { work(); } catch (RuntimeException error) { recover(); throw error; }', ''):
            result, _ = contract.normalize(summary, [], [('src/Case.java', source, {1})],
                                            detector, severity, self.guard)
            self.assertTrue(contract.finding_blocks(result)['WARNING'])
        source = ('try { work(); } catch (RuntimeException error) { throw error; }\n'
                  'try { next(); } catch (RuntimeException error) {}')
        result, inline = contract.normalize(summary, [], [('src/Case.java', source, {1, 2})],
                                            detector, severity, self.guard)
        self.assertEqual(len(contract.finding_blocks(result)['WARNING']), 1)
        self.assertEqual([(f['rule_id'], f['line']) for f in inline], [('R23', 2)])


class BranchInventoryTests(unittest.TestCase):
    def setUp(self):
        self.sha = 'a' * 40
        self.env = dict(CI_PROJECT_ID='1', CI_MERGE_REQUEST_IID='2', CI_COMMIT_SHA=self.sha)
        self.source = ('public class Helper {\npublic int apply(int value) {\n'
                       'if (value < 0) { return -value; }\nreturn value;\n}\n}')
        self.sources = [('src/test/java/helpers/Helper.java', self.source, set(range(1, 7)))]
        self.mr = dict(sha=self.sha, source_branch='test/helper',
                       description='Evidence inventory: source/parser inspection only; '
                                   'no application scenario execution is claimed.')

    def collect(self, pages=None, mr=None):
        pages = [[]] if pages is None else pages
        def read(path):
            if '/discussions?' not in path:
                return self.mr if mr is None else mr
            return pages[int(path.rsplit('=', 1)[1]) - 1]
        return contract.explicit_static_branch_inventory(self.sources, detector, read, self.env)

    def test_explicit_static_inventory_identifies_both_missing_helper_branches(self):
        inventory = self.collect()
        self.assertEqual(len(inventory['impacted_scope']), 2)
        findings = detector.check_execution_evidence(inventory)
        self.assertEqual([(f.rule_id, f.severity) for f in findings], [('R3', 'BLOCKER')])
        guard = SimpleNamespace(strip_ungrounded_recommendations=lambda text, _: (text, []),
                                ungrounded_suggestion_reason=lambda *_: None)
        with patch.object(contract, 'explicit_static_branch_inventory', return_value=inventory):
            result, inline = contract.normalize('', [], self.sources, detector, severity, guard)
        self.assertEqual(len(contract.finding_blocks(result)['BLOCKER']), 1)
        self.assertIn('[R3]', result)
        self.assertEqual(inline, [])

    def test_later_discussion_page_prevents_false_missing_execution_claim(self):
        first = [dict(notes=[]) for _ in range(100)]
        second = [dict(notes=[dict(body='mvn test: PASS on current helper branches')])]
        self.assertIsNone(self.collect([first, second]))

    def test_ai_run_advice_is_not_author_execution_evidence(self):
        notes = [dict(notes=[dict(body='<!-- ai-mr-review:test --> Run mvn test.')])]
        self.assertIsNotNone(self.collect([notes]))

    def test_stale_head_external_evidence_and_uninspected_inventory_are_not_missing(self):
        self.assertIsNone(self.collect(mr={**self.mr, 'sha': 'b' * 40}))
        self.assertIsNone(self.collect(mr={**self.mr, 'description': self.mr['description']
                                           + '\nEvidence: https://reports.example.invalid/run'}))
        def unavailable(_):
            raise OSError('unavailable')
        self.assertIsNone(contract.explicit_static_branch_inventory(
            self.sources, detector, unavailable, self.env))

    def test_partial_helper_diff_and_comments_do_not_establish_new_branch_scope(self):
        self.sources = [(self.sources[0][0], self.source, {3})]
        self.assertIsNone(self.collect())
        self.sources = [(self.sources[0][0], 'public class Helper {\n// if (value) {}\n}', {1, 2, 3})]
        self.assertIsNone(self.collect())


if __name__ == '__main__':
    unittest.main()
