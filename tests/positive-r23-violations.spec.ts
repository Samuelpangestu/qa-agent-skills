import { test, expect } from '@playwright/test';

// R23 violation: empty catch block
test('@e2e should handle error', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  try {
    await page.click('[data-testid="missing-element"]');
  } catch (e) {}
});

// R23 violation: try-catch around assertion
test('@regression should verify element', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  try {
    await expect(page.getByRole('heading')).toBeVisible();
  } catch {
    // ignore
  }
});

// R23 violation: catch with only console.log
test('@smoke should process data', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  try {
    await page.click('[data-testid="process"]');
  } catch (e) {
    console.log(e);
  }
});
