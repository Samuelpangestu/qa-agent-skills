// R17 Violation: Vacuous Assertion
// This test deliberately violates R17 by having no meaningful assertion

import { test } from '@playwright/test';

test('login without assertion', async ({ page }) => {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  await page.click('button[type="submit"]');
  
  // ❌ R17 VIOLATION: No assertion - test will always pass
  await page.waitForURL('**/dashboard');
});
