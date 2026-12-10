// ✅ Clean Code: Compliant Speed Test with OTP
// This test follows all Speed lane requirements correctly including OTP flow

import { test, expect } from '@playwright/test';
import { resolveUtils } from '@peruri-qa/web-test-core';

// ✅ Correct path: tests/speed/inadigital/digidoc/digidoc2/auth/otp-verification.spec.ts
// ✅ Complete tagging with all required components
// ✅ Proper ENV variable pattern
// ✅ Semantic locators (getByLabel, getByRole)
// ✅ Web-first assertions
test('@speed @positive @high @digidoc-digidoc2-smoke-staging @auth HCDPN.013 OTP verification successful', async ({ page }) => {
  const baseUrl = resolveUtils.resolvedValue('{BASE_URL_DIGIDOC}');
  const email = resolveUtils.resolvedValue('{ACCOUNT_DIGIDOC_EMAIL}');
  const password = resolveUtils.resolvedValue('{ACCOUNT_DIGIDOC_PASSWORD}');

  await test.step('Navigate to login page', async () => {
    await page.goto(`${baseUrl}/login`);
  });

  await test.step('Input email and password', async () => {
    await page.getByLabel('Email').fill(email);
    await page.getByLabel('Password').fill(password);
    await page.getByRole('button', { name: 'Sign In' }).click();
  });

  await test.step('Verify OTP page', async () => {
    await expect(page).toHaveURL(/.*otp-verification/);
    await expect(page.getByRole('heading', { name: 'Enter OTP Code' })).toBeVisible();
  });

  await test.step('Input OTP and verify success', async () => {
    // OTP would be retrieved from email helper in real scenario
    const otp = '123456'; // Placeholder - would use email helper
    await page.getByLabel('OTP Code').fill(otp);
    await page.getByRole('button', { name: 'Verify' }).click();
    await expect(page).toHaveURL(/.*dashboard/);
  });
});
