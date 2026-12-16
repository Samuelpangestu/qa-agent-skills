"""Regression tests for ignored destructured-option (dead option) detection."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import review  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "ignored-option"
RULE = "code.unusedDeclaration"


def dead_options(path):
    return [f for f in review.review_file(str(path)) if f.rule_id == RULE]


class IgnoredOptionTests(unittest.TestCase):
    def test_677_fixture_three_for_three_at_exact_lines(self):
        findings = dead_options(FIXTURES / "positive/test-ignored-options-677.ts")
        self.assertEqual(
            [(f.title.split("'")[1], int(f.location.rsplit(":", 1)[1]), f.severity)
             for f in findings],
            [("otpProvider", 73, "WARNING"), ("otpAccount", 74, "WARNING"),
             ("otpSubject", 75, "WARNING")],
        )

    def test_mixed_fixture_flags_only_unused_options(self):
        findings = dead_options(FIXTURES / "positive/test-ignored-option-mixed.ts")
        self.assertEqual(
            [(f.title.split("'")[1], int(f.location.rsplit(":", 1)[1])) for f in findings],
            [("subject", 14), ("account", 15)],
        )

    def test_parameter_destructure_is_supported(self):
        findings = dead_options(FIXTURES / "positive/test-ignored-option-parameter-destructure.ts")
        self.assertEqual(sorted(f.title.split("'")[1] for f in findings), ["provider", "subject"])

    def test_negative_fixtures_have_no_finding(self):
        for path in sorted((FIXTURES / "negative").glob("*.ts")):
            with self.subTest(file=path.name):
                self.assertEqual(dead_options(path), [], path.name)

    def test_comment_and_string_mentions_do_not_count_as_usage(self):
        content = """async function f(options: Opts = {}): Promise<void> {
  const { otpSubject = "Login Verification" } = options;
  // otpSubject is documented here but never read
  const note = "otpSubject";
  await send("Login Verification");
}
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.ts"
            path.write_text(content)
            findings = [f for f in review.review_file(str(path)) if f.rule_id == RULE]
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].title.split("'")[1], "otpSubject")

    def test_template_expression_usage_is_not_a_false_positive(self):
        content = """async function f(options: Opts = {}): Promise<void> {
  const { locale = "id-ID" } = options;
  const msg = `locale=${locale}`;
  await send(msg);
}
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.ts"
            path.write_text(content)
            findings = [f for f in review.review_file(str(path)) if f.rule_id == RULE]
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
