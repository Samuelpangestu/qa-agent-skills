// R9 Violation: Naming Inconsistency
// This test deliberately violates R9 by mixing naming conventions

import { test, expect } from '@playwright/test';

test('inconsistent naming conventions', async ({ page }) => {
  // ❌ R9 VIOLATION: Mixing camelCase and snake_case
  const baseUrl = process.env.BASE_URL || 'https://example.com';
  const test_user = process.env.TEST_USER || 'testuser';  // snake_case
  const testPassword = process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]';  // camelCase
  
  await page.goto(`${baseUrl}/login`);
  await page.fill('#username', test_user);
  await page.fill('#password', testPassword);
  await page.click('button[type="submit"]');
  
  await expect(page).toHaveURL(/.*dashboard/);
});
