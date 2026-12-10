// R4 Violation: Missing Execution Tag
// This test deliberately violates R4 by missing execution tag

import { test, expect } from '@playwright/test';

// ❌ R4 VIOLATION: Missing execution tag (should have @e2e or @regression)
test('login without execution tag', async ({ page }) => {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  await page.click('button[type="submit"]');
  
  await expect(page).toHaveURL(/.*dashboard/);
});
