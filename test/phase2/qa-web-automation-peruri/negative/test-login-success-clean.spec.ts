// ✅ Clean Code: Compliant Speed Test
// This test follows all Speed lane requirements correctly

import { test, expect } from '@playwright/test';
import { resolveUtils } from '@peruri-qa/web-test-core';

// ✅ Correct path: tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts
// ✅ Complete tagging: @speed @polarity @severity @run-suite @feature @TC-ID
// ✅ ENV variables: {BASE_URL_<PROJECT>}, {ACCOUNT_<PROJECT>_<FIELD>}
// ✅ Web-first assertions with meaningful expect()
test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login successful', async ({ page }) => {
  const baseUrl = resolveUtils.resolvedValue('{BASE_URL_COTS}');
  const username = resolveUtils.resolvedValue('{ACCOUNT_COTS_USERNAME_1}');
  const password = resolveUtils.resolvedValue('{ACCOUNT_COTS_PASSWORD}');

  await test.step('Navigate to login page', async () => {
    await page.goto(`${baseUrl}/login`);
  });

  await test.step('Input credentials', async () => {
    await page.getByLabel('Username').fill(username);
    await page.getByLabel('Password').fill(password);
  });

  await test.step('Submit and verify dashboard', async () => {
    await page.getByRole('button', { name: 'Login' }).click();
    await expect(page).toHaveURL(/.*dashboard/);
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible();
  });
});
