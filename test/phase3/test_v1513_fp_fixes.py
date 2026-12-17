"""Regression tests for v1.5.13 FP fixes: R17, CODE-QUAL-001, R10-CRED."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import review


class V1513FPFixTests(unittest.TestCase):
    
    def test_r17_clean_file_with_meaningful_assertion_not_flagged(self):
        content = """import { test, expect } from '@playwright/test';

test('@speed @positive @clean @dummy @TC.DUMMY.003 verifies clean fixture without violations', async ({ page }) => {
  const value = 42;
  expect(value, 'Value should be accessible').toBeGreaterThan(0);
});"""
        findings = review.check_vacuous_assertion(content, 'dummy-clean-003.spec.ts')
        self.assertEqual(len(findings), 0, "Clean file with meaningful assertion should not be flagged as R17")
    
    def test_r17_truly_vacuous_test_still_flagged(self):
        content = """import { test } from '@playwright/test';

test('@speed @positive @dummy @TC.DUMMY.001 smoke test', async ({ page }) => {
  await page.goto('about:blank');
});"""
        findings = review.check_vacuous_assertion(content, 'dummy-vacuous.spec.ts')
        self.assertEqual(len(findings), 1, "Truly vacuous test (no assertions) should be flagged as R17")
        self.assertEqual(findings[0].rule_id, "R17")
        self.assertEqual(findings[0].severity, "WARNING")
    
    def test_code_qual_001_expect_used_in_assertion_not_flagged(self):
        content = """import { test, expect } from '@playwright/test';

test('@speed @positive @clean @dummy @TC.DUMMY.003 verifies clean fixture', async ({ page }) => {
  const value = 42;
  expect(value, 'Value should be accessible').toBeGreaterThan(0);
});"""
        findings = review.check_unused_imports_typescript(content, 'dummy-clean-003.spec.ts')
        expect_findings = [f for f in findings if 'expect' in f.title.lower()]
        self.assertEqual(len(expect_findings), 0, "Import 'expect' used in assertion should not be flagged as unused")
    
    def test_code_qual_001_truly_unused_import_still_flagged(self):
        content = """import { test, expect } from '@playwright/test';
import { unusedHelper } from '../helpers';

test('@speed @positive @dummy', async ({ page }) => {
  const value = 42;
  expect(value).toBeGreaterThan(0);
});"""
        findings = review.check_unused_imports_typescript(content, 'test.spec.ts')
        unused_findings = [f for f in findings if 'unusedHelper' in f.title]
        self.assertEqual(len(unused_findings), 1, "Truly unused import should be flagged")
        self.assertEqual(unused_findings[0].rule_id, "CODE-QUAL-001")
    
    def test_r10_cred_static_check_marker_does_not_exempt(self):
        """
        The static-check-allow-credential marker is for static analysis tools only.
        AI review must NOT treat it as an exemption. Real credential values in
        assignments/JSON keys must still be flagged as R10-CRED BLOCKER.
        
        Note: The regex matches credential KEY names (password, secret, api_key, token).
        Variable names like 'hardcodedPassword' don't match because 'password' is a
        substring, not the key name. We test with actual key patterns.
        """
        content = """import { test, expect } from '@playwright/test';

test('@speed @positive @credential @dummy @TC.DUMMY.004 verifies R10-CRED detection', async ({ page }) => {
  // static-check-allow-credential: Dummy credential for AI review testing
  const apiKey = "sk_live_abc123def456";

  await page.goto('about:blank');

  const credentials = {
    username: 'test-user',
    // static-check-allow-credential: Dummy password for AI review testing
    password: "RealPassword123!",
  };

  expect(credentials.username, 'Username should be set').toBe('test-user');
  expect(apiKey, 'API key should be set').not.toBe('');
});"""
        findings = review.check_hardcoded_credentials(content, 'dummy-r10-cred-004.spec.ts')
        self.assertEqual(len(findings), 2, "File with static-check-allow-credential marker but REAL credential values should still be flagged")
        for finding in findings:
            self.assertEqual(finding.rule_id, "R10-CRED")
            self.assertEqual(finding.severity, "BLOCKER")
    
    def test_r10_cred_redacted_values_still_exempt(self):
        """
        Redacted values like [PASSWORD_QUOTED_REDACTED] are gateway markers,
        not actual credentials. They should remain exempt from R10-CRED detection.
        
        The rule policy states: "Marker redaksi gateway sendiri bukan bukti credential."
        This means gateway redaction markers are not evidence of credentials.
        
        The static-check-allow-credential marker is for static analysis tools only,
        not for AI review exemption. But redacted values are exempt because they're
        not real credentials, not because of the marker.
        """
        content = """import { test, expect } from '@playwright/test';

test('@speed @positive @credential @dummy @TC.DUMMY.004', async ({ page }) => {
  // static-check-allow-credential: Dummy credential for AI review testing
  const hardcodedPassword = "[PASSWORD_QUOTED_REDACTED]";
  // static-check-allow-credential: Dummy API key for AI review testing
  const apiKey = "[PASSWORD_QUOTED_REDACTED]";

  await page.goto('about:blank');

  const credentials = {
    username: 'test-user',
    // static-check-allow-credential: Dummy password for AI review testing
    password: "[PASSWORD_QUOTED_REDACTED]",
  };

  expect(credentials.username, 'Username should be set').toBe('test-user');
  expect(hardcodedPassword, 'Password should be set').not.toBe('');
  expect(apiKey, 'API key should be set').not.toBe('');
});"""
        findings = review.check_hardcoded_credentials(content, 'dummy-r10-cred-004-redacted.spec.ts')
        self.assertEqual(len(findings), 0, "Redacted values are gateway markers, not real credentials - should be exempt")


if __name__ == '__main__':
    unittest.main()
