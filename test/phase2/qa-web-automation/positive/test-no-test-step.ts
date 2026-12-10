import { test, expect } from '@playwright/test';

test('complete user journey without test.step', async ({ page }) => {
  await page.goto('http://localhost:3000/login');
  await page.fill('#username', 'admin');
  await page.fill('#password', 'password123');
  await page.click('button[type="submit"]');
  await expect(page.locator('.dashboard')).toBeVisible();
  await page.click('.profile-menu');
  await page.click('.logout-button');
  await expect(page.locator('#login-form')).toBeVisible();
});
