// R15 Violation: Non-Unique Locator
// This test deliberately violates R15 by using a non-unique locator

import { test } from '@playwright/test';

test('click with non-unique locator', async ({ page }) => {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  
  // ❌ R15 VIOLATION: Generic class selector may not be unique
  await page.locator('.button').click();
  
  await page.waitForURL('**/dashboard');
});
