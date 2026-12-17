import { test, expect } from '@playwright/test';

test('reads the result without acting on it', async ({ page }) => {
  await expect(page.locator('.result')).toBeVisible();
  const text = await page.locator('.summary').innerText();
  expect(text).toContain('done');
});

test('acts on a proven-unique icon button', async ({ page }) => {
  await expect(page.locator('button:has(svg.icon-copy)'), 'Copy target must be unique').toHaveCount(1);
  await page.locator('button:has(svg.icon-copy)').click();
});
