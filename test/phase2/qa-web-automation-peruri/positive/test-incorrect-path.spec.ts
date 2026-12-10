// Path Structure Violation: Incorrect Speed Path
// This test deliberately violates Speed path structure requirements

import { test, expect } from '@playwright/test';

// ❌ VIOLATION: File should be at tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts
// Current location is incorrect - not following Speed structure
test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful', async ({ page }) => {
  const baseUrl = process.env.BASE_URL_COTS;
  const username = process.env.ACCOUNT_COTS_USERNAME_1;
  const password = process.env.ACCOUNT_COTS_PASSWORD;
  
  await page.goto(`${baseUrl}/login`);
  await page.fill('#username', username);
  await page.fill('#password', password);
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL(/.*dashboard/);
});
