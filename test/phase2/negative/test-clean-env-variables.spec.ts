// R10 Clean: Environment Variables
// This test follows R10 by using environment variables

import { test, expect } from '@playwright/test';

test('login with environment variables', async ({ page }) => {
  // ✅ R10 COMPLIANT: Using environment variable
  const baseUrl = process.env.BASE_URL || 'https://example.com';
  await page.goto(`${baseUrl}/login`);
  
  // ✅ R10 COMPLIANT: Using environment variables
  const username = process.env.TEST_USER || 'testuser';
  const password = process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]';
  
  await page.fill('#username', username);
  await page.fill('#password', password);
  await page.click('button[type="submit"]');
  
  // ✅ R17 COMPLIANT: Has meaningful assertion
  await expect(page).toHaveURL(/.*dashboard/);
});
