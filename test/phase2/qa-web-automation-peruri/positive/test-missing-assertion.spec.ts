// R17 Violation: Missing Assertion
// This test deliberately violates R17 by having no meaningful assertion

import { test, expect } from '@playwright/test';

test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful', async ({ page }) => {
  const baseUrl = process.env.BASE_URL_COTS;
  const username = process.env.ACCOUNT_COTS_USERNAME_1;
  const password = process.env.ACCOUNT_COTS_PASSWORD;
  
  await page.goto(`${baseUrl}/login`);
  await page.fill('#username', username);
  await page.fill('#password', password);
  await page.click('button[type="submit"]');
  
  // ❌ R17 VIOLATION: No meaningful assertion - only actions, no verification
});
