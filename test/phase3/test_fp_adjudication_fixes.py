"""Adjudication FP regressions (collection batch 2 + organic v1.5.21, 28 Dec 2026).

Collection: 383 findings, precision 239/376; 115/137 FPs from 281!458.
Organic: 131 findings, precision 106/131; 25/25 FPs one R9 pattern in 281!600.
Each fix must remove the adjudicated FP shape while a similar true positive
stays flagged.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from review import (check_hardcoded_credentials, check_missing_step_annotation,
                    check_sql_injection)


class R9CucumberGlueTest(unittest.TestCase):
    def test_cucumber_glue_annotations_are_exempt(self):
        # 281!458 KmsKnowledgeAuthoringSteps @When/@And; 281!600 TsaSteps.
        content = (
            "import io.cucumber.java.en.When;\n"
            "import io.cucumber.java.en.And;\n"
            "public class KmsKnowledgeAuthoringSteps {\n"
            "    @When(\"user opens the editor\")\n"
            "    public void userOpensEditor() {}\n"
            "    @And(\"user saves the draft\")\n"
            "    public void userSavesDraft() {}\n"
            "}\n"
        )
        self.assertEqual(
            check_missing_step_annotation(content, "KmsKnowledgeAuthoringSteps.java"), [])

    def test_cucumber_annotation_without_import_is_exempt(self):
        content = (
            "public class TsaSteps {\n"
            "    @Given(\"a TSA request\")\n"
            "    public void aTsaRequest() {}\n"
            "    @Then(\"the status is verified\")\n"
            "    public void statusVerified() {}\n"
            "    @io.cucumber.java.en.But(\"not before signing\")\n"
            "    public void notBeforeSigning() {}\n"
            "}\n"
        )
        self.assertEqual(check_missing_step_annotation(content, "TsaSteps.java"), [])

    def test_serenity_method_without_step_still_flagged(self):
        content = (
            "public class CheckoutSteps {\n"
            "    public void payWithCard() {}\n"
            "    @Step(\"pay with transfer\")\n"
            "    public void payWithTransfer() {}\n"
            "}\n"
        )
        found = check_missing_step_annotation(content, "CheckoutSteps.java")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].rule_id, "R9")
        self.assertIn("payWithCard", found[0].title)


class R26SinkDedupTest(unittest.TestCase):
    def test_same_sink_line_reported_once(self):
        # Two dynamic-SQL sinks on one line = one umbrella finding, not two.
        content = (
            "class Repo { void run(String id) {\n"
            "  String a = \"SELECT * FROM t WHERE id = \" + id;\n"
            "  String b = \"DELETE FROM t WHERE id = \" + id;\n"
            "  db.query(a); db.query(b);\n"
            "} }\n"
        )
        found = check_sql_injection(content, "Repo.java")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].rule_id, "R26")

    def test_same_source_expression_two_sinks_reported_once(self):
        content = (
            "class Repo { void run(String id) {\n"
            "  String sql = \"SELECT * FROM t WHERE id = \" + id;\n"
            "  db.query(sql);\n"
            "  db.execute(sql);\n"
            "} }\n"
        )
        self.assertEqual(len(check_sql_injection(content, "Repo.java")), 1)

    def test_distinct_sinks_still_flagged(self):
        content = (
            "class Repo { void run(String id) {\n"
            "  db.query(\"SELECT * FROM t WHERE id = \" + id);\n"
            "  db.query(\"DELETE FROM t WHERE id = \" + id);\n"
            "} }\n"
        )
        self.assertEqual(len(check_sql_injection(content, "Repo.java")), 2)


class R10CredPlaceholderTest(unittest.TestCase):
    def test_format_and_env_placeholders_are_exempt(self):
        # 281!506 ProjectClient.java:436 — password was only "%s" from env.
        cases = [
            'String body = "{\\"password\\": \\"%s\\"}";',
            '{"password": "%s"}',
            '{"password": "%d"}',
            '{"password": "${TEST_PASSWORD}"}',
            'const password = "process.env.TEST_PASSWORD";',
            'String password = "System.getenv(\\"TEST_PASSWORD\\")";',
        ]
        for source in cases:
            with self.subTest(source=source):
                self.assertEqual(check_hardcoded_credentials(source, "ProjectClient.java"), [])

    def test_literal_credential_still_flagged(self):
        value = "synthetic-" + "not-a-live-secret-937!"
        for source in [f'{{"password": "{value}"}}',
                       f'{{"password": "{value}%s"}}']:
            with self.subTest(source=source.split(":")[0]):
                found = check_hardcoded_credentials(source, "ProjectClient.java")
                self.assertEqual(len(found), 1)
                self.assertEqual(found[0].rule_id, "R10-CRED")


if __name__ == "__main__":
    unittest.main()
