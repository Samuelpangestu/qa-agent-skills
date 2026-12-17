"""R10 regression: original-source detection and safe severity evidence."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from review import check_hardcoded_credentials, check_hardcoded_urls
from severity_table import get_severity


class CredentialDetectionTest(unittest.TestCase):
    def test_quoted_json_in_gherkin_and_assignments(self):
        value = "synthetic-" + "not-a-live-secret-937!"
        cases = [json.dumps({"password": value}), f"String password = '{value}';",
                 f"const secret = '{value}';", json.dumps({"api_key": value}),
                 json.dumps({"token": value}), f"const password = \"escaped\\\"{value}\";",
                 f"export const password: string = '{value}';",
                 f"const apiKey : string = '{value}';"]
        for source in cases:
            with self.subTest(source_type=source.split('=')[0]):
                found = check_hardcoded_credentials("Feature: fixture\n" + source, "test.feature")
                self.assertEqual(len(found), 1)
                self.assertEqual(found[0].rule_id, "R10-CRED")
                self.assertEqual(found[0].severity, get_severity("R10-CRED"))
                self.assertEqual(found[0].location, "test.feature:2")
                self.assertNotIn(value, json.dumps(found[0].to_dict()))

    def test_config_redactions_comments_and_invalid_auth_are_clean(self):
        cases = ['const password = process.env.TEST_PASSWORD;',
                 'String password = System.getenv("TEST_PASSWORD");',
                 'const password = "${settings.password}";',
                 'const notpassword = "synthetic-value";',
                 '// password = "synthetic-value";', '# password = "synthetic-value";',
                 'const password: string = process.env.TEST_PASSWORD;',
                 'type Options = { password: string };',
                 'const password: string = "{ACCOUNT_PORTAL_PASSWORD}";',
                 'const password: string = "[PASSWORD_REDACTED]";']
        for value in ["{ACCOUNT_PORTAL_PASSWORD}", "<Password>", "[PASSWORD_QUOTED_REDACTED]",
                      "[TOKEN_REDACTED]", "REDACTED", "***", "<redacted>", "",
                      "wrong-password", "invalid", "expired-token", "dummy-token", "fake-api-key"]:
            cases.append(json.dumps({"password": value}))
        for source in cases:
            with self.subTest(source=source):
                self.assertEqual(check_hardcoded_credentials(source, "clean.feature"), [])

    def test_url_remains_warning_with_its_own_rule_id(self):
        found = check_hardcoded_urls('const url = "https://service.invalid.io/login";\n', "test.ts")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].rule_id, "R10-URL")
        self.assertEqual(found[0].severity, get_severity("R10-URL"))

    def test_fill_credential_in_positive_login_scenario_is_blocker(self):
        # Ground-truth shape from 501!700: literal password via page.fill(), not assignment.
        content = (
            "test('logs in', async ({ page }) => {\n"
            "  await page.goto('/login');\n"
            "  await page.fill('#username', 'admin');\n"
            "  await page.fill('#password', 'hardcoded_password_123');\n"
            "  await page.click('#submit');\n"
            "});\n"
        )
        found = check_hardcoded_credentials(content, "policy.spec.ts")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].rule_id, "R10-CRED")
        self.assertEqual(found[0].severity, get_severity("R10-CRED"))
        self.assertEqual(found[0].location, "policy.spec.ts:4")
        self.assertNotIn("hardcoded_password_123", json.dumps(found[0].to_dict()))

    def test_fill_credential_negative_controls_are_clean(self):
        cases = [
            "await page.fill('#password', process.env.TEST_PASSWORD);",
            "await page.fill('#password', '{ACCOUNT_PASSWORD}');",
            "await page.fill('#password', 'wrong-password');",
            "await page.fill('#password', 'invalid');",
            "await page.fill('#password', '');",
            # Non-credential field: literal value in a username field is not a secret.
            "await page.fill('#username', 'admin');",
            # Commented-out fill must not be scanned.
            "// await page.fill('#password', 'hardcoded_password_123');",
        ]
        for source in cases:
            with self.subTest(source=source):
                self.assertEqual(check_hardcoded_credentials(source, "clean.spec.ts"), [])


if __name__ == "__main__":
    unittest.main()
