/**
 * CONTOH TERISI — Spec Playwright General
 * Sumber: template qa-web-automation skill
 *
 * CATATAN: Ini adalah contoh untuk menunjukkan struktur spec Playwright yang benar.
 * Field bertanda [....] harus diisi sesuai proyek yang sebenarnya.
 * JANGAN menggunakan data fiktif atau kredensial nyata.
 */

import { test, expect } from '@playwright/test';

test.describe('[Nama Modul] - [Nama Fitur]', () => {

  test.beforeEach(async ({ page }) => {
    // Setup: navigasi ke halaman yang akan diuji
    await page.goto(process.env.BASE_URL || '[Base URL Aplikasi]');
  });

  test('@positive @high @login TC-LOGIN-001 Login berhasil dengan kredensial valid', async ({ page }) => {
    // Arrange
    const username = process.env.TEST_USERNAME || '[Username Test]';
    const password = process.env.TEST_PASSWORD || '[Password Test]';

    // Act
    await page.getByLabel('Username').fill(username);
    await page.getByLabel('Password').fill(password);
    await page.getByRole('button', { name: 'Login' }).click();

    // Assert
    await expect(page).toHaveURL('[URL setelah login berhasil]');
    await expect(page.getByRole('heading', { name: '[Judul Halaman Dashboard]' })).toBeVisible();
  });

  test('@negative @high @login TC-LOGIN-002 Login gagal dengan password salah', async ({ page }) => {
    // Arrange
    const username = process.env.TEST_USERNAME || '[Username Test]';
    const wrongPassword = process.env.TEST_WRONG_PASSWORD || '[Wrong Password Test]';

    // Act
    await page.getByLabel('Username').fill(username);
    await page.getByLabel('Password').fill(wrongPassword);
    await page.getByRole('button', { name: 'Login' }).click();

    // Assert
    await expect(page.getByText('[Pesan error login gagal]')).toBeVisible();
    await expect(page).toHaveURL('[URL halaman login]');
  });

  test('@positive @medium @form TC-FORM-001 Submit form berhasil', async ({ page }) => {
    // Arrange
    const testData = {
      nama: '[Nama Test]',
      email: '[Email Test]',
      pesan: '[Pesan Test]',
    };

    // Act
    await page.getByLabel('Nama').fill(testData.nama);
    await page.getByLabel('Email').fill(testData.email);
    await page.getByLabel('Pesan').fill(testData.pesan);
    await page.getByRole('button', { name: 'Submit' }).click();

    // Assert
    await expect(page.getByText('[Pesan sukses submit]')).toBeVisible();
  });

  test('@positive @medium @table TC-TABLE-001 Filter tabel berfungsi dengan benar', async ({ page }) => {
    // Arrange
    const filterValue = '[Nilai Filter Test]';

    // Act
    await page.getByPlaceholder('[Placeholder filter]').fill(filterValue);
    await page.getByRole('button', { name: 'Filter' }).click();

    // Assert
    const rows = page.locator('[Selector baris tabel]');
    await expect(rows).toHaveCount([Jumlah baris yang diharapkan]);

    // Verifikasi setiap baris mengandung nilai filter
    for (let i = 0; i < await rows.count(); i++) {
      await expect(rows.nth(i)).toContainText(filterValue);
    }
  });

});

/**
 * CATATAN STANDAR:
 *
 * 1. Gunakan locator yang stabil: getByRole, getByLabel, getByTestId (prioritas)
 * 2. Gunakan web-first assertion: expect(locator).toBeVisible(), toHaveText(), dll
 * 3. JANGAN gunakan waitForTimeout - gunakan auto-waiting Playwright
 * 4. JANGAN hardcode kredensial - gunakan environment variables
 * 5. Berikan tag yang jelas: @positive/@negative, @high/@medium/@low, @fitur
 * 6. Satu test = satu skenario bisnis
 * 7. Gunakan test.step() untuk langkah kompleks jika perlu
 * 8. Cleanup data test jika membuat data baru
 */
