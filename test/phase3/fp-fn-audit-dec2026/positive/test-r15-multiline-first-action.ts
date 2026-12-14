import { test, expect } from '@playwright/test';

test('R15 multi-line first action', async ({ page }) => {
  const row = page.locator('.data-row').first();
  await row.click();
});
