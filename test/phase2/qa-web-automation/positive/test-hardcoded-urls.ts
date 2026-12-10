import { test, expect } from '@playwright/test';

test('login with hardcoded URL', async ({ page }) => {
  await page.goto('https://staging.example.com/login');
  await page.fill('#username', 'admin');
  await page.fill('#password', 'password123');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('https://staging.example.com/dashboard');
});
