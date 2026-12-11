// Clean test file - should have ZERO findings
// Used to measure false positive rate after PR #50

import { test, expect } from '@playwright/test';

test('@e2e should login successfully', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.fill('[data-testid="username"]', process.env.TEST_USERNAME!);
  await page.fill('[data-testid="password"]', process.env.TEST_PASSWORD!);
  await page.click('[data-testid="login-button"]');
  await expect(page).toHaveURL('/dashboard');
  await expect(page.getByRole('heading', { name: 'Welcome' })).toBeVisible();
});

test('@regression should display user profile', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.click('[data-testid="profile-link"]');
  await expect(page.getByRole('banner')).toBeVisible();
});
