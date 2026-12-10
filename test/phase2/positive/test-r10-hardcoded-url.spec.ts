// R10 Violation: Hardcoded URL
// This test deliberately violates R10 by hardcoding a URL

import { test } from '@playwright/test';

test('login with hardcoded URL', async ({ page }) => {
  // ❌ R10 VIOLATION: Hardcoded URL
  await page.goto('https://staging.inadigital.com/login');
  
  await page.fill('#username', 'testuser');
  await page.fill('#password', 'testpass');
  await page.click('button[type="submit"]');
  
  await page.waitForURL('**/dashboard');
});
