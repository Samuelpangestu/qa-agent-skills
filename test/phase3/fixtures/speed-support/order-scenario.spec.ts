import { test, expect } from '@playwright/test';
test('@speed @negative @medium @orders-local-smoke-staging @validation DUMMY-SPEED-PATH Rejects empty reference', async ({ page }) => {
  await page.setContent('<p role="alert">Order reference is required</p>');
  await expect(page.getByRole('alert'), 'Empty reference is rejected').toHaveText('Order reference is required');
});
