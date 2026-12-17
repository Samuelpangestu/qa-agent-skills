"""Parser regression controls from the v1.5.1 lab audit."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import review


class DetectionTests(unittest.TestCase):
    def test_v1511_r15_ignores_pattern_text_but_keeps_actions(self):
        source = """test('first().click() and .first().click()', async ({ page }) => {
            const prose = ".first().click()";
            // await page.locator('.row').first().click();
            /* await page.locator('.row').first().fill('x'); */
            await expect(page.locator('#radix-_r_0_'), 'Panel visible').toBeVisible();
            await page.locator('.row').first().click();
            const selected = page.locator('.row').first();
            const message = 'selected.fill()';
            await selected.fill(value);
        });"""
        findings = review.check_first_action_locator(source, 'sample.spec.ts')
        self.assertEqual([(f.severity, f.location) for f in findings],
                         [('WARNING', 'sample.spec.ts:6'), ('WARNING', 'sample.spec.ts:7')])
        for method in review.ACTION_METHODS:
            self.assertEqual(len(review.check_first_action_locator(
                f"await page.locator('.row').first().{method}();", 'sample.ts')), 1)
        self.assertEqual(review.check_first_action_locator(
            "// first-row-allow: deterministic snapshot\nawait rows.first().click();", 'sample.ts'), [])

    def test_v1511_negative_fixture(self):
        content = (Path(__file__).parent / 'fixtures/v1511-negative-controls.ts').read_text()
        self.assertEqual(review.review_content(content, 'negative-controls.ts'), [])

    def test_v1511_static_email_and_real_configuration(self):
        for email in ('user@example.com', 'user@sub.example.org', 'user@example.net',
                      '[EMAIL_REDACTED]@example.com', '[EMAIL_REDACTED]'):
            self.assertEqual(review.check_test_data_management(f'const email = "{email}";', 'sample.ts'), [])
        for email in ('user@tenant.co.id', 'user@example.com.evil.test', 'user@notexample.com'):
            self.assertEqual([(f.rule_id, f.severity) for f in review.check_test_data_management(
                f'const email = "{email}";', 'sample.ts')], [('R25', 'WARNING')])
        self.assertEqual(len(review.check_hardcoded_credentials(
            'const password = "public-synthetic-v1511";', 'sample.ts')), 1)
        self.assertEqual(len(review.check_hardcoded_credentials(
            'await page.fill("#password", "public-synthetic-v1511");', 'sample.ts')), 1)
        self.assertEqual(len(review.check_hardcoded_credentials(
            'String password = "public-synthetic-v1511";', 'Sample.java')), 1)

    def test_v1511_no_unruled_step_style_or_ambient_db_findings(self):
        source = """declare const db: { query: (sql: string) => Promise<unknown> };
        test('@e2e edits the record', async ({ page }) => {
        // one
        await page.a();
        // two
        await page.b();
        // three
        await page.c();
        await page.d();
        await page.e();
        await page.f();
        await expect(page, 'Record should be saved').toHaveURL('/saved');
        });"""
        findings = review.review_content(source, 'sample.spec.ts')
        self.assertEqual([f.rule_id for f in findings if f.rule_id in
                          ('SUGGEST-001', 'code.unusedDeclaration', 'R26')], [])

    def test_url_suffix_and_no_final_newline(self):
        for tld in ('dev', 'technology', 'co.id', 'io'):
            self.assertEqual(len(review.check_hardcoded_urls(
                f'const url = "https://service.invalid.{tld}/login";', 'test.ts')), 1)
        self.assertEqual(len(review.check_hardcoded_urls('const url = "https://localhost.evil.dev";', 'test.ts')), 1)
        self.assertEqual(len(review.check_hardcoded_urls('const url = "https://evil.dev/path/example.com";', 'test.ts')), 1)
        for url in ('http://localhost:3000', 'http://127.0.0.1', 'https://example.com'):
            self.assertEqual(review.check_hardcoded_urls(f'const url = "{url}";', 'test.ts'), [])

    def test_generic_names_with_execution_tags(self):
        for name in ('test1', '@e2e test1', 'test1 @regression', '@e2e @web should work'):
            self.assertEqual(len(review.check_non_descriptive_test_name(
                f"test('{name}', async () => {{}});", 'test.ts')), 1)
        self.assertEqual(review.check_non_descriptive_test_name(
            "test('@e2e saves the amended record', async () => {});", 'test.ts'), [])

    def test_nested_assertions_without_messages(self):
        for expression in (
            'expect(response.status()).toBe(200);',
            'expect(fn(a, b)).not.toEqual([1, 2]);',
            'expect({a: 1, b: call(2)}).toEqual({a: 1});',
            'expect.soft(result()).toBeTruthy();',
            'expect(\n response.status()\n).toBe(200);',
        ):
            self.assertEqual(len(review.check_assertion_without_message(expression, 'test.ts')), 1, expression)

    def test_custom_messages_and_comments_are_clean(self):
        for expression in (
            "expect(value, 'Value should equal one').toBe(1);",
            "expect(response.status(), 'Expected status (200), got other').toBe(200);",
            'expect(value, `status ${status}`).toBe(200);',
            "expect.soft(fn(1, 2), makeMessage(1, 2)).toBe(1);",
            '// expect(value).toBe(1);',
            '/* expect(value).toBe(1); */',
            "const text = 'expect(value).toBe(1);';",
        ):
            self.assertEqual(review.check_assertion_without_message(expression, 'test.ts'), [], expression)

    def test_empty_catch_has_one_r23_no_r11(self):
        for expression in ('try { run(); } catch {}', 'try { run(); } catch (e) {\n}',
                           'try { run(); } catch (e) { /* ignored */\n}'):
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'helper.ts'
                path.write_text(expression)
                findings = review.review_file(str(path))
            relevant = [f for f in findings if f.rule_id in ('R11', 'R23')]
            self.assertEqual([(f.rule_id, f.severity) for f in relevant], [('R23', 'WARNING')])
        for expression in ('// catch (e) {}', 'catch (e) { throw e; }', "const x = 'catch {}';"):
            self.assertEqual(review.check_empty_catch_typescript(expression, 'test.ts'), [])

    def test_duplicate_steps_do_not_leak_between_tests(self):
        content = """
        test('@e2e opens dashboard', async ({ page }) => {
            await page.goto(baseUrl);
        });
        it.only('@smoke opens home', async ({ page }) => {
            await page.goto(baseUrl);
        });
        """
        self.assertEqual(review.check_duplicate_test_steps(content, 'test.ts'), [])

    def test_duplicate_steps_still_detect_within_callback(self):
        content = """
        test('@e2e reloads', async ({ page }) => {
            await page.reload();
            await page.reload();
        });
        test('@smoke reloads', async ({ page }) => {
            await page.reload();
        });
        """
        findings = review.check_duplicate_test_steps(content, 'test.ts')
        self.assertEqual([(f.rule_id, f.location) for f in findings], [('R29', 'test.ts:4')])
        self.assertEqual(review.check_duplicate_test_steps(
            "// await page.reload();\nawait page.reload();\n", 'test.ts'), [])

    def test_r29_state_boundaries_and_multiline_prefixes(self):
        for content in (
            'if (open) {\nawait button.click();\n} else {\nawait button.click();\n}',
            'async function a() {\nawait page.reload();\n}\nasync function b() {\nawait page.reload();\n}',
            'await button.click();\nconst state = await readState();\nawait button.click();',
            'await expect(value).toEqual(\n first);\nawait expect(value).toEqual(\n second);',
            'await expect\n .poll(readState).toBe(1);\nawait expect\n .poll(readState).toBe(2);',
            'await check(parts);\nparts = nextParts;\nawait check(parts);',
            'await button.click();\nawait page.waitForResponse(url);\nawait button.click();',
        ):
            self.assertEqual(review.check_duplicate_test_steps(content, 'test.ts'), [], content)
        for content in ('await page.reload();\nawait page.reload();',
                        'await check(value);\n// same state\n\nawait check(value);'):
            self.assertEqual(len(review.check_duplicate_test_steps(content, 'test.ts')), 1)

    def test_r26_requires_sql_syntax_and_sink(self):
        negatives = [
            "expect(selectedLabel, `Expected '${filterKey}' option '${preferredOption}' to be selected`).toBe(preferredOption);",
            "expect(label, `SELECT option ${option}`).toBe(option);",
            "console.log(`SELECT * FROM users WHERE id = ${id}`);",
            "const query = `SELECT * FROM users WHERE id = ${id}`;",
            "const query = 'SELECT * FROM users WHERE id = ?'; db.execute(query, [id]);",
            "db.query('SELECT * FROM users WHERE id = ?', [id]);",
            "db.query('SELECT * FROM users' + ' WHERE active = true');",
            "// db.query(`SELECT * FROM users WHERE id = ${id}`);",
            "const q = `SELECT * FROM users WHERE id = ${id}`; q = safe; db.query(q);",
            "function a() { const q = `SELECT * FROM users WHERE id = ${id}`; } function b() { db.query(q); }",
        ]
        positives = [
            ('test.ts', 'db.query(`SELECT * FROM users WHERE id = ${id}`);'),
            ('test.ts', 'const q = `DELETE FROM users WHERE id = ${id}`;\ndb.execute(q);'),
            ('test.ts', "const q = 'SELECT * FROM users WHERE id = ' + id;\ndb.query(q);"),
            ('test.ts', 'db.query(\n `SELECT * FROM users WHERE id = ${id}`\n);'),
            ('Test.java', 'String q = "DELETE FROM users WHERE id = " + id;\nstmt.executeUpdate(q);'),
            ('Test.java', 'conn.prepareStatement("SELECT * FROM users WHERE id = " + id);'),
        ]
        for content in negatives:
            self.assertEqual(review.check_sql_injection(content, 'test.ts'), [], content)
        for path, content in positives:
            self.assertEqual([(f.rule_id, f.severity) for f in review.check_sql_injection(content, path)],
                             [('R26', 'BLOCKER')], content)

    def test_line_distance_is_not_assertion_scope_evidence(self):
        content = """import { test, expect } from '@playwright/test';
        test('@e2e submits form', async ({ page }) => {
            await page.goto(baseUrl);
        """ + "\n" * 12 + """
            await page.getByRole('button', { name: 'Submit' }).click();
            await expect(page, 'Submit should open dashboard').toHaveURL('/dashboard');
        });
        """
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'scope.spec.ts'
            path.write_text(content)
            self.assertEqual([f for f in review.review_file(str(path))
                              if f.rule_id == 'CODE-QUAL-003'], [])
        self.assertEqual(len(review.check_vacuous_assertion(
            "test('@e2e does nothing', async () => {});", 'test.ts')), 1)


if __name__ == '__main__':
    unittest.main()
