import { test, expect } from '@playwright/test';

test('login with valid credentials using test.step @smoke', async ({ page }) => {
  await test.step('Navigate to login page', async () => {
    await page.goto('http://localhost:3000/login');
  });
  
  await test.step('Fill login form', async () => {
    await page.fill('input[name="username"]', process.env.TEST_USERNAME || 'admin');
    await page.fill('input[name="password"]', process.env.TEST_PASSWORD || 'password123');
    await page.click('button[type="submit"]');
  });
  
  await test.step('Verify dashboard is visible', async () => {
    await expect(page.locator('div.dashboard-container')).toBeVisible();
  });
});
