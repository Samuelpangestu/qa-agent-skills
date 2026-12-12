// R10 Violation: Hardcoded Credentials
// This test deliberately violates R10 by hardcoding credentials

import { test, expect } from '@playwright/test';

test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful', async ({ page }) => {
  // R10 VIOLATION: Hardcoded credentials instead of ENV variables
  const username = 'admin123';
  const password = '[PASSWORD_QUOTED_REDACTED]';
  
  await page.goto('https://staging.example.com/login');
  await page.fill('#username', username);
  await page.fill('#password', password);
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL(/.*dashboard/);
});
