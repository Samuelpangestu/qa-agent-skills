import { test, expect } from '@playwright/test';

// Test error handling
test('@e2e should handle API error', async ({ page }) => {
  await page.route('**/api/data', route => route.abort());
  await page.goto(process.env.BASE_URL!);
  await expect(page.getByRole('alert')).toContainText('Error');
});

test('@regression should retry failed request', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.click('[data-testid="retry-button"]');
  await expect(page.getByRole('alert')).toContainText('Success');
});

test('@smoke should display loading state', async ({ page }) => {
  await page.goto(process.env.BASE_URL!);
  await page.click('[data-testid="load-data"]');
  await expect(page.getByRole('status')).toBeVisible();
  await expect(page.getByText('Data loaded')).toBeVisible();
});
