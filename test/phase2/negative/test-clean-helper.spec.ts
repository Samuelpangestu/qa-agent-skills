// R7 Clean: No Boilerplate Duplication
// This test follows R7 by using helper functions

import { test, expect } from '@playwright/test';

// R7 COMPLIANT: Helper function to avoid duplication
async function performLogin(page: any) {
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  await page.click('button[type="submit"]');
}

test('@e2e login using helper function', async ({ page }) => {
  await performLogin(page);
  await expect(page).toHaveURL(/.*dashboard/);
});

test('@regression another test using same helper', async ({ page }) => {
  await performLogin(page);
  await expect(page.getByRole('heading', { name: 'Welcome' })).toBeVisible();
});
