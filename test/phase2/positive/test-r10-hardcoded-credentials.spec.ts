// R10 Violation: Hardcoded Credentials
// This test deliberately violates R10 by hardcoding credentials

import { test } from '@playwright/test';

test('login with hardcoded credentials', async ({ page }) => {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  // ❌ R10 VIOLATION: Hardcoded username
  const username = 'admin';
  
  // ❌ R10 VIOLATION: Hardcoded password
  const password = 'SuperSecret123!';
  
  await page.fill('#username', username);
  await page.fill('#password', password);
  await page.click('button[type="submit"]');
  
  await page.waitForURL('**/dashboard');
});
