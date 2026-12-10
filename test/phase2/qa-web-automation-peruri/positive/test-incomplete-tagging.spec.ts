// R4 Violation: Incomplete Speed Tagging
// This test deliberately violates Speed tagging requirements

import { test, expect } from '@playwright/test';

// ❌ R4 VIOLATION: Missing @speed, polarity, severity, run-suite, feature, TC-ID
test('login test', async ({ page }) => {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  await page.fill('#username', process.env.USERNAME || 'testuser');
  await page.fill('#password', process.env.PASSWORD || '[PASSWORD_QUOTED_REDACTED]');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL(/.*dashboard/);
});
