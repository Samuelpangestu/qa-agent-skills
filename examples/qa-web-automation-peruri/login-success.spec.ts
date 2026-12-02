/**
 * CONTOH TERISI — Spec Speed Lane Playwright (Peruri)
 * Sumber: template qa-web-automation-peruri skill
 *
 * CATATAN: Ini adalah contoh untuk menunjukkan struktur spec Speed yang benar.
 * Field bertanda [....] harus diisi sesuai proyek yang sebenarnya.
 * JANGAN menggunakan data fiktif atau kredensial nyata.
 *
 * Path file ini harus mengikuti pola:
 * tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts
 */

import { test, expect } from '@playwright/test';
import { resolveUtils } from '@peruri-qa/web-test-core';

test.describe('[Nama Project] - [Nama Module]', () => {

  test.beforeEach(async ({ page }) => {
    // Setup: navigasi ke base URL project
    await page.goto(resolveUtils.resolvedValue('{BASE_URL_[PROJECT]}'));
  });

  test('@speed @positive @critical @[module]-[submodule]-smoke-staging @[feature] TC-[FEATURE]-001 [Skenario bisnis yang jelas]', async ({ page }) => {
    // Arrange
    const username = resolveUtils.resolvedValue('{ACCOUNT_[PROJECT]_USERNAME}');
    const password = resolveUtils.resolvedValue('{ACCOUNT_[PROJECT]_PASSWORD}');

    // Act - Login
    await page.getByLabel('Username').fill(username);
    await page.getByLabel('Password').fill(password);
    await page.getByRole('button', { name: 'Masuk' }).click();

    // Assert - Verifikasi login berhasil
    await expect(page).toHaveURL(resolveUtils.resolvedValue('{BASE_URL_[PROJECT]}') + '/dashboard');
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible();
  });

  test('@speed @positive @high @[module]-[submodule]-regression-staging @[feature] TC-[FEATURE]-002 [Skenario CRUD - Create]', async ({ page }) => {
    // Arrange - Login terlebih dahulu
    await page.getByLabel('Username').fill(resolveUtils.resolvedValue('{ACCOUNT_[PROJECT]_USERNAME}'));
    await page.getByLabel('Password').fill(resolveUtils.resolvedValue('{ACCOUNT_[PROJECT]_PASSWORD}'));
    await page.getByRole('button', { name: 'Masuk' }).click();
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible();

    // Act - Navigasi ke halaman create
    await page.getByRole('link', { name: '[Nama Menu]' }).click();
    await page.getByRole('button', { name: 'Tambah Data' }).click();

    // Act - Isi form
    const uniqueName = `Test-${Date.now()}`;
    await page.getByLabel('Nama').fill(uniqueName);
    await page.getByLabel('Deskripsi').fill('[Deskripsi test]');
    await page.getByRole('button', { name: 'Simpan' }).click();

    // Assert - Verifikasi data berhasil dibuat
    await expect(page.getByText('Data berhasil disimpan')).toBeVisible();
    await expect(page.getByText(uniqueName)).toBeVisible();

    // Cleanup - Hapus data yang dibuat
    await page.getByRole('button', { name: 'Hapus' }).click();
    await page.getByRole('button', { name: 'Ya, Hapus' }).click();
    await expect(page.getByText('Data berhasil dihapus')).toBeVisible();
  });

  test('@speed @negative @medium @[module]-[submodule]-regression-staging @[feature] TC-[FEATURE]-003 [Skenario validasi error]', async ({ page }) => {
    // Arrange - Login terlebih dahulu
    await page.getByLabel('Username').fill(resolveUtils.resolvedValue('{ACCOUNT_[PROJECT]_USERNAME}'));
    await page.getByLabel('Password').fill(resolveUtils.resolvedValue('{ACCOUNT_[PROJECT]_PASSWORD}'));
    await page.getByRole('button', { name: 'Masuk' }).click();
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible();

    // Act - Navigasi ke form dan submit tanpa isi
    await page.getByRole('link', { name: '[Nama Menu]' }).click();
    await page.getByRole('button', { name: 'Simpan' }).click();

    // Assert - Verifikasi error validasi muncul
    await expect(page.getByText('[Pesan error validasi]')).toBeVisible();
  });

});

/**
 * CATATAN STANDAR SPEED LANE:
 *
 * 1. Path file HARUS mengikuti pola:
 *    tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts
 *
 * 2. Tagging HARUS lengkap:
 *    - @speed (wajib untuk speed lane)
 *    - @positive atau @negative
 *    - @critical, @high, @medium, atau @low
 *    - @[module]-[submodule]-[suite]-[env] (contoh: @cots-pertamina-smoke-staging)
 *    - @[feature] (contoh: @login, @dashboard)
 *    - TC-[FEATURE]-[NNN] (contoh: TC-LOGIN-001)
 *
 * 3. Environment variables HARUS pakai pola:
 *    - {BASE_URL_[PROJECT]} untuk base URL
 *    - {ACCOUNT_[PROJECT]_USERNAME} untuk username
 *    - {ACCOUNT_[PROJECT]_PASSWORD} untuk password
 *    - resolveUtils.resolvedValue() untuk resolve di runtime
 *
 * 4. Verifikasi WAJIB sebelum commit:
 *    - npm run speed -- doctor (cek prasyarat)
 *    - npm run speed -- check (cek standar)
 *    - npm run speed -- run <path-spec> (jalankan test)
 *
 * 5. JANGAN:
 *    - Hardcode kredensial
 *    - Gunakan waitForTimeout
 *    - Commit test.only
 *    - Skip verifikasi speed check
 */
