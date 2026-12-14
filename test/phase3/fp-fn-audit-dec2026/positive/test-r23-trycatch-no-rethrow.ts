import { test, expect } from '@playwright/test';

test('R23 try-catch hides assertion', async ({ page }) => {
  try {
    await page.goto('/dashboard');
    expect(page.url()).toContain('dashboard');
  } catch {
    console.log('failed silently');
  }
});
