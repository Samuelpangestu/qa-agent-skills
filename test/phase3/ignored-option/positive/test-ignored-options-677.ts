import { Page, expect } from "@playwright/test";
import { resolveUtils, detectMailProvider, getOtpFromEmail } from "@peruri-qa/web-test-core";
import type { OtpProvider } from "@peruri-qa/web-test-core";

/**
 * Auth Fixtures for WinDigital NEO Portal
 *
 * Mirrors the AuthFixtures loginToCOTSWithOTP pattern:
 * open portal -> fill email + password -> click "Masuk" ->
 * fetch OTP from mailqa -> fill 6-digit OTP -> click "Verifikasi" ->
 * verify the landing page for the requested role.
 *
 * ENV tokens follow the repo convention (no ENV prefix; resolveUtils adds it):
 * - {BASE_URL_WINDIGITAL_NEO}
 * - {ACCOUNT_WINDIGITAL_NEO_DEFAULT_PASSWORD}
 * - {ACCOUNT_WINDIGITAL_NEO_INTERNAL_WNI_EMAIL}
 * - {ACCOUNT_WINDIGITAL_NEO_MITRA_WNI_EMAIL}
 * - {ACCOUNT_WINDIGITAL_NEO_PELANGGAN_WNI_EMAIL}
 * - {ACCOUNT_WINDIGITAL_NEO_SUPER_ADMIN_EMAIL}
 * - {ACCOUNT_WINDIGITAL_NEO_ADMIN_OU_EMAIL}
 *
 * Roles and their landing pages:
 * - internal / mitra / pelanggan -> Beranda
 * - super-admin / admin-ou       -> Admin Page
 */

export type WinDigitalNeoRole = "internal" | "mitra" | "pelanggan" | "super-admin" | "admin-ou";

const OTP_LENGTH = 6;

const ROLE_EMAIL_TOKEN: Record<WinDigitalNeoRole, string> = {
  internal: "{ACCOUNT_WINDIGITAL_NEO_INTERNAL_WNI_EMAIL}",
  mitra: "{ACCOUNT_WINDIGITAL_NEO_MITRA_WNI_EMAIL}",
  pelanggan: "{ACCOUNT_WINDIGITAL_NEO_PELANGGAN_WNI_EMAIL}",
  "super-admin": "{ACCOUNT_WINDIGITAL_NEO_SUPER_ADMIN_EMAIL}",
  "admin-ou": "{ACCOUNT_WINDIGITAL_NEO_ADMIN_OU_EMAIL}",
};

export interface LoginToWinDigitalNeoWithOTPOptions {
  /** Role being signed in; controls the default email token and landing assertion. */
  role?: WinDigitalNeoRole;
  /** Explicit email token (defaults to the token for `role`). */
  email?: string;
  /** Explicit password token (default: {ACCOUNT_WINDIGITAL_NEO_DEFAULT_PASSWORD}). */
  password?: string;
  /** OTP provider passed to getOtpFromEmail (default: 'mailqa'). */
  otpProvider?: OtpProvider;
  /** OTP account key passed to getOtpFromEmail (default: undefined). */
  otpAccount?: string;
  /** OTP subject passed to getOtpFromEmail (default: 'Login Verification'). */
  otpSubject?: string;
}

/**
 * Login to WinDigital NEO Portal with Email, Password and OTP Email.
 *
 * @example
 * // Internal user (default) -> Beranda
 * await loginToWinDigitalNeoWithOTP(page);
 *
 * @example
 * // Super Admin -> Admin Page
 * await loginToWinDigitalNeoWithOTP(page, { role: 'super-admin' });
 */
export async function loginToWinDigitalNeoWithOTP(
  page: Page,
  options: LoginToWinDigitalNeoWithOTPOptions = {},
): Promise<void> {
  const {
    role = "internal",
    email = ROLE_EMAIL_TOKEN[role],
    password = "{ACCOUNT_WINDIGITAL_NEO_DEFAULT_PASSWORD}",
    otpProvider = "mailqa",
    otpAccount = undefined,
    otpSubject = "Login Verification",
  } = options;

  await page.goto(resolveUtils.resolvedValue("{BASE_URL_WINDIGITAL_NEO}"));

  const resolvedEmail = resolveUtils.resolvedValue(email);
  const resolvedPassword = resolveUtils.resolvedValue(password);

  await page.getByPlaceholder("Masukkan email").fill(resolvedEmail);
  await page.getByPlaceholder("Masukkan kata sandi").fill(resolvedPassword);
  await page.getByRole("button", { name: /^masuk$/i }).click();

  const otp = await getOtpFromEmail(detectMailProvider(resolvedEmail), resolvedEmail, undefined, "Login Verification");
  if (!otp) throw new Error(`Login OTP not retrieved for: ${resolvedEmail}`);
  if (!new RegExp(`^\\d{${OTP_LENGTH}}$`).test(otp))
    throw new Error(`Login OTP is not exactly ${OTP_LENGTH} digits for: ${resolvedEmail}`);
  const otpBoxes = page.locator("input[maxlength='1']");
  await expect(otpBoxes).toHaveCount(OTP_LENGTH);
  for (let index = 0; index < OTP_LENGTH; index++) {
    await otpBoxes.nth(index).fill(otp.charAt(index));
  }
  for (let index = 0; index < OTP_LENGTH; index++) {
    await expect(otpBoxes.nth(index)).toHaveValue(otp.charAt(index));
  }

  await page.getByRole("button", { name: /^verifikasi$/i }).click();

  await expect(page).toHaveURL(/\/perisai-telkomgroup-neo\/index$/);
}
