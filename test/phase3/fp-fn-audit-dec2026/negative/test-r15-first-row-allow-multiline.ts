import { test, expect } from '@playwright/test';

test('R15 first-row-allow marker on multi-line', async ({ page }) => {
  // first-row-allow
  const row = page.locator('[data-testid="unique-row"]').first();
  await row.click();
});
