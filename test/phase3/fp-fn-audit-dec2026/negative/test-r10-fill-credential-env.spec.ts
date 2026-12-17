import { test, expect } from '@playwright/test';

test('logs in with env-sourced account', async ({ page }) => {
  await page.goto('/login');
  await page.fill('#username', process.env.ACCOUNT_USERNAME);
  await page.fill('#password', process.env.ACCOUNT_PASSWORD);
  await page.click('#submit');
  await expect(page).toHaveURL('/dashboard');
});

test('rejects invalid credentials', async ({ page }) => {
  await page.goto('/login');
  await page.fill('#username', 'admin');
  await page.fill('#password', 'wrong-password');
  await page.click('#submit');
  await expect(page.locator('.error')).toBeVisible();
});
