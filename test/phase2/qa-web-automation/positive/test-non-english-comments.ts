import { test, expect } from '@playwright/test';

// Test login dengan kredensial valid
test('login dengan kredensial valid', async ({ page }) => {
  await page.goto('http://localhost:3000/login');
  await page.fill('#username', 'admin');
  await page.fill('#password', 'password123');
  await page.click('button[type="submit"]');
  await expect(page.locator('.dashboard')).toBeVisible();
});
