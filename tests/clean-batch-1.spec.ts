import { test, expect } from '@playwright/test';

test('@e2e should navigate to dashboard', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.click('[data-testid="dashboard-link"]');
  await expect(page).toHaveURL('/dashboard');
});

test('@smoke should load homepage', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await expect(page.getByRole('heading', { name: 'Home' })).toBeVisible();
});

test('@regression should show user menu', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.click('[data-testid="user-menu"]');
  await expect(page.getByRole('menu')).toBeVisible();
});
