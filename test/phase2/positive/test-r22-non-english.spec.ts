// R22 Violation: Non-English Content
// This test deliberately violates R22 by using non-English comments

import { test, expect } from '@playwright/test';

test('login test', async ({ page }) => {
  // ❌ R22 VIOLATION: Comment in Chinese
  // 
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  // ❌ R22 VIOLATION: Comment in Spanish
  // Ingresar credenciales de usuario
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  
  // ❌ R22 VIOLATION: Comment in Japanese
  // 
  await page.click('button[type="submit"]');
  
  await expect(page).toHaveURL(/.*dashboard/);
});
