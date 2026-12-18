"""Replay the publication defects seen in the frozen v1.5.13 controlled cohort."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import consumer_output as contract
import review
import severity_table


class PublicationTests(unittest.TestCase):
    def normalize(self, source, summary, title, path='case.spec.ts'):
        guard = SimpleNamespace(strip_ungrounded_recommendations=lambda text, _: (text, []),
                                ungrounded_suggestion_reason=lambda *args: None)
        item = dict(path=path, line=1, title=title, body=title, severity='suggestion')
        return contract.normalize(summary, [item] if title else [], [(path, source, set(range(1, len(source.splitlines()) + 1)))],
                                  review, severity_table, guard)

    def test_ambient_hypothetical_wording_is_excluded_without_runtime_evidence(self):
        title = '[CODE-QUALITY] Ambient Declaration di File Spec'
        summary = ('### SUGGESTION\n<details><summary>' + title + ' - case.spec.ts:1</summary>'
                   'Penggunaan `declare const db` mengasumsikan variabel global. '
                   'Hal ini dapat menyebabkan ReferenceError jika db tidak di-inject.</details>')
        source = 'declare const db: unknown;'
        result, inline = self.normalize(source, summary, title)
        self.assertEqual(inline, [])
        self.assertFalse(any(contract.finding_blocks(result).values()))
        # Proven current runtime failures still require review, even with ambient types.
        result, inline = self.normalize(source, summary.replace('jika db tidak di-inject', 'runtime trace reproduced'), title)
        self.assertTrue(inline)
        self.assertTrue(contract.finding_blocks(result)['SUGGESTION'])

    def test_spec_advice_does_not_hide_literal_credential_blocker(self):
        title = '[CODE-QUALITY] File .spec.ts tanpa definisi test'
        summary = ('### BLOCKER\n*(Catatan: Nilai marker redaksi secara eksplisit dikecualikan.)*\n'
                   '### SUGGESTION\n<details><summary>' + title + ' - case.spec.ts:1</summary>'
                   'Use a fixture filename instead.</details>')
        result, inline = self.normalize("export const credentials = {password: 'public-synthetic-v1514-credential'};", summary, title)
        blocks = contract.finding_blocks(result)
        self.assertEqual(len(blocks['BLOCKER']), 1)
        self.assertEqual(blocks['SUGGESTION'], [])
        self.assertEqual([(f['rule_id'], f['severity']) for f in inline], [('R10-CRED', 'blocker')])
        self.assertIn('Review context (not code findings)', result)
        self.assertIn('Catatan:', result)

    def test_newline_claim_is_checked_against_exact_source(self):
        title = '[STATIC-CHECK] Missing Newline at End of File'
        summary = '### SUGGESTION\n<details><summary>' + title + ' - case.spec.ts:1</summary>Missing newline.</details>'
        result, inline = self.normalize('export const value = 1;\n', summary, title)
        self.assertEqual(inline, [])
        self.assertFalse(any(contract.finding_blocks(result).values()))
        result, _ = self.normalize('export const value = 1;', summary, title)
        self.assertEqual(len(contract.finding_blocks(result)['SUGGESTION']), 1)

    def test_redundant_rethrow_advice_does_not_hide_empty_catch(self):
        title = '[CODE-QUALITY] Redundant Try-Catch Block'
        summary = '### SUGGESTION\n<details><summary>' + title + ' - case.spec.ts:1</summary>Rethrow is redundant.</details>'
        result, inline = self.normalize('try { run(); } catch (error) { throw error; }', summary, title)
        self.assertEqual(inline, [])
        self.assertFalse(any(contract.finding_blocks(result).values()))
        result, inline = self.normalize('try { run(); } catch (error) {}', summary, title)
        self.assertEqual([(f['rule_id'], f['severity']) for f in inline], [('R23', 'warning')])

    def test_java_fixture_suffix_advice_is_not_a_rule_violation(self):
        title = '[CODE-QUALITY] Penamaan Class Tidak Sesuai Konten'
        summary = ('### SUGGESTION\n<details><summary>' + title + ' - Case.java:1</summary>'
                   'Class memiliki suffix Test tetapi tidak memiliki anotasi test (@Test). '
                   'Ganti nama menjadi Fixture.</details>')
        result, inline = self.normalize('public class CaseTest {}\n', summary, title, 'Case.java')
        self.assertEqual(inline, [])
        self.assertFalse(any(contract.finding_blocks(result).values()))
        result, inline = self.normalize('public class CaseTest {void run() {try {work();} catch (Exception e) {}}}\n', summary, title, 'Case.java')
        self.assertEqual([(f['rule_id'], f['severity']) for f in inline], [('R23', 'warning')])

    def test_exemption_note_wording_does_not_inflate_finding_counts(self):
        for note in (
            'Catatan: Nilai marker redaksi secara eksplisit dikecualikan.',
            'Catatan: Marker [PASSWORD_QUOTED_REDACTED] adalah redaksi gateway dan secara eksplisit dikecualikan dari aturan R10-CRED BLOCKER.',
            'Note: Gateway redaction markers are explicitly exempt from R10-CRED.',
            'Note: Exempt gateway redaction marker, not a literal credential.',
            'Catatan: Query menggunakan parameterized query sehingga aman dari SQL injection (R26). Ambient declaration valid dan tidak dilaporkan sebagai ReferenceError.',
        ):
            with self.subTest(note=note):
                summary = '### BLOCKER\n*(' + note + ')*\n'
                result, inline = self.normalize("export const password = 'public-synthetic-credential';", summary, '')
                self.assertEqual(len(contract.finding_blocks(result)['BLOCKER']), 1)
                self.assertEqual([(f['rule_id'], f['severity']) for f in inline], [('R10-CRED', 'blocker')])
                self.assertIn(note, result)
        for note in (
            '*(Catatan: Marker gateway dikecualikan dari R10-CRED).**',
            '**Catatan:** Marker gateway bukan credential.',
            '**Note**: Exempt redaction marker.',
            'Note: This is explanatory context, not a code finding.',
        ):
            summary = '### BLOCKER\n' + note + '\n'
            result, inline = self.normalize("export const password = 'public-synthetic-credential';", summary, '')
            self.assertEqual(len(contract.finding_blocks(result)['BLOCKER']), 1)
            self.assertIn(note, result)
        # Actual non-details model findings are still retained.
        summary = '### WARNING\n[R15] case.spec.ts:1 Action locator is not unique.\n'
        self.assertEqual(len(contract.finding_blocks(summary)['WARNING']), 1)

    def test_r5_unavailable_registry_advice_is_preserved_as_mr_context(self):
        title = '[TESTING] Verifikasi Execution Tag'
        summary = ('### SUGGESTION\n<details><summary>' + title + ' - case.spec.ts:1</summary>'
                   'Registry kontrak tidak tersedia. Sesuai aturan R5, verifikasi kontrak.</details>')
        result, inline = self.normalize('// clean fixture\n', summary, title)
        self.assertFalse(any(contract.finding_blocks(result).values()))
        self.assertEqual(inline, [])
        self.assertIn('Registry kontrak tidak tersedia', result.split('### MR metadata')[1])
        self.assertIn('[R5] SUGGESTION', result.split('### MR metadata')[1])
        for body in ('[R4-MISSING] Missing execution tag with proven contract.',
                     '[R5] Registry unavailable but proven tag mismatch.'):
            summary = '### SUGGESTION\n<details><summary>' + body + '</summary>case.spec.ts:1</details>'
            result, _ = self.normalize('// source\n', summary, body)
            self.assertTrue(any(contract.finding_blocks(result).values()))


if __name__ == '__main__':
    unittest.main()
