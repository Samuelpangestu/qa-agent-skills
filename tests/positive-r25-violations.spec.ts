import { test, expect } from '@playwright/test';

// R25 violation: hardcoded email
test('@e2e should register user', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.fill('[data-testid="email"]', 'test@example.com');
  await page.click('[data-testid="register"]');
  await expect(page.getByText('Success')).toBeVisible();
});

// R25 violation: hardcoded phone number
test('@regression should update profile', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.fill('[data-testid="phone"]', '+6281234567890');
  await page.click('[data-testid="save"]');
  await expect(page.getByText('Updated')).toBeVisible();
});

// R25 violation: hardcoded user ID
test('@smoke should view user', async ({ page }) => {
  await page.goto(process.env.BASE_URL! + '/users/12345');
  await expect(page.getByRole('heading')).toBeVisible();
});
