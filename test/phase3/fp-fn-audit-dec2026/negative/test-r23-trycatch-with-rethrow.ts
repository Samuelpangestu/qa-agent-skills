import { test, expect } from '@playwright/test';

test('R23 try-catch with rethrow is OK', async ({ page }) => {
  try {
    await page.goto('/dashboard');
    expect(page.url()).toContain('dashboard');
  } catch (error) {
    console.error('Error:', error);
    throw error;
  }
});
