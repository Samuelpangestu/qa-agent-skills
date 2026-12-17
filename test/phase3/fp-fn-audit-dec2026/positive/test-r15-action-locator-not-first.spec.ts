import { test, expect } from '@playwright/test';

test('submits the form', async ({ page }) => {
  await page.locator('button.submit').first().click();
  await expect(page.locator('.result')).toBeVisible();
});
