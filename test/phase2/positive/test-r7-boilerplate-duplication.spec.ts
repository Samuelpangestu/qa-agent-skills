// R7 Violation: Boilerplate Duplication
// This test deliberately violates R7 by repeating the same code block 3+ times

import { test, expect } from '@playwright/test';

test('repeated login boilerplate', async ({ page }) => {
  // ❌ R7 VIOLATION: Same 3-line block repeated 3 times
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  
  await expect(page).toHaveURL(/.*dashboard/);
  
  // Second occurrence of the same block
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  
  await expect(page).toHaveURL(/.*dashboard/);
  
  // Third occurrence of the same block
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  
  await expect(page).toHaveURL(/.*dashboard/);
});
