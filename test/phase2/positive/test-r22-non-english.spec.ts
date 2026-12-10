// R22 Violation: Non-English Content
// This test deliberately violates R22 by using non-English comments

import { test, expect } from '@playwright/test';

test('@e2e login test', async ({ page }) => {
  // R22 VIOLATION: Comment in Chinese
  // 请求登录页面
  await page.goto(process.env.BASE_URL || 'https://example.com/login');
  
  // R22 VIOLATION: Comment in Japanese
  // ユーザー名を入力
  await page.fill('#username', process.env.TEST_USER || 'testuser');
  await page.fill('#password', process.env.TEST_PASS || '[PASSWORD_QUOTED_REDACTED]');
  
  // R22 VIOLATION: Comment in Korean
  // 비밀번호를 입력하세요
  await page.click('button[type="submit"]');
  
  await expect(page).toHaveURL(/.*dashboard/);
});
