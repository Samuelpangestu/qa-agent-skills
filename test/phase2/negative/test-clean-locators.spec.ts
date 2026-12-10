// R15 Clean: Unique Locators
// This test follows R15 by using unique, specific locators

import { test, expect } from '@playwright/test';

test('@e2e login with unique locators', async ({ page }) => {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  // R15 COMPLIANT: Using specific role-based locators
  await page.getByRole('textbox', { name: 'Username' }).fill(process.env.TEST_USER || 'testuser');
  await page.getByRole('textbox', { name: 'Password' }).fill(process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  await page.getByRole('button', { name: 'Submit' }).click();
  
  await expect(page).toHaveURL(/.*dashboard/);
});
