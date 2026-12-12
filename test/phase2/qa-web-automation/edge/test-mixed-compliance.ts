import { test, expect } from '@playwright/test';

test.describe('Login with mixed compliance issues', () => {
  test('login with some good and some bad practices', async ({ page }) => {
    await page.goto('http://localhost:3000/login');
    
    await test.step('Enter credentials', async () => {
      await page.fill('input[name="username"]', 'admin');
      await page.fill('input[name="password"]', 'password123');
    });
    
    await test.step('Submit form', async () => {
      await page.click('button[type="submit"]');
    });
    
    await test.step('Verify success', async () => {
      await expect(page.locator('div.dashboard-container')).toBeVisible();
    });
    
    await test.step('Logout', async () => {
      await page.click('button:has-text("Logout")');
    });
  });
});