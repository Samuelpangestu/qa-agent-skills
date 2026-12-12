import { test, expect } from '@playwright/test';

test.describe('Speed test with mixed compliance', () => {
  test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login with some violations', async ({ page }) => {
    const baseUrl = process.env.BASE_URL_COTS;
    
    await test.step('Navigate to login', async () => {
      await page.goto(`${baseUrl}/login`);
    });
    
    await test.step('Enter hardcoded credentials', async () => {
      await page.fill('#username', 'admin123');
      await page.fill('#password', 'password123');
    });
    
    await test.step('Submit and verify', async () => {
      await page.click('button[type="submit"]');
      await expect(page).toHaveURL(/.*dashboard/);
    });
  });
});