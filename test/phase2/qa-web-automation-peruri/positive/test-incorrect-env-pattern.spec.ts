// R10 Violation: Incorrect ENV Variable Pattern
// This test deliberately violates Speed ENV variable pattern requirements

import { test, expect } from '@playwright/test';

test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful', async ({ page }) => {
  // ❌ R10 VIOLATION: Incorrect ENV pattern
  // Should be: {BASE_URL_COTS}, {ACCOUNT_COTS_USERNAME_1}, {ACCOUNT_COTS_PASSWORD}
  // Using deprecated/incorrect pattern instead
  const baseUrl = process.env.GMAIL_STAGING_USERNAME;
  const username = process.env.TEST_USER;
  const password = process.env.TEST_PASS;
  
  await page.goto(`${baseUrl}/login`);
  await page.fill('#username', username);
  await page.fill('#password', password);
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL(/.*dashboard/);
});
