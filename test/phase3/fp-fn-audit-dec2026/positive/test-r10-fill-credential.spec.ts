import { test, expect } from '@playwright/test';

test('logs in with valid account', async ({ page }) => {
  await page.goto('/login');
  await page.fill('#username', 'admin');
  await page.fill('#password', 'hardcoded_password_123');
  await page.click('#submit');
  await expect(page).toHaveURL('/dashboard');
});
