// R17 Clean: Meaningful Assertions
// This test follows R17 by including meaningful assertions

import { test, expect } from '@playwright/test';

test('@e2e login with meaningful assertions', async ({ page }) => {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  await page.click('button[type="submit"]');
  
  // R17 COMPLIANT: Multiple meaningful assertions
  await expect(page).toHaveURL(/.*dashboard/);
  await expect(page.getByRole('heading', { name: 'Welcome' })).toBeVisible();
  await expect(page.getByText('You have successfully logged in')).toBeVisible();
});
