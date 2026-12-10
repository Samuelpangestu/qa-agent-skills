// R22 Clean: English Only
// This test follows R22 by using only English comments

import { test, expect } from '@playwright/test';

test('@e2e login test', async ({ page }) => {
  // Navigate to login page
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  // Enter user credentials
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  
  // Submit the form
  await page.click('button[type="submit"]');
  
  await expect(page).toHaveURL(/.*dashboard/);
});
