import { test, expect } from '@playwright/test';

test('@e2e should submit form', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.fill('[data-testid="name"]', 'Test User');
  await page.fill('[data-testid="email"]', process.env.TEST_EMAIL!);
  await page.click('[data-testid="submit"]');
  await expect(page.getByRole('alert')).toContainText('Success');
});

test('@regression should validate required fields', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.click('[data-testid="submit"]');
  await expect(page.getByText('Required')).toBeVisible();
});

test('@smoke should display error message', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.fill('[data-testid="email"]', 'invalid-email');
  await page.click('[data-testid="submit"]');
  await expect(page.getByText('Invalid email')).toBeVisible();
});
