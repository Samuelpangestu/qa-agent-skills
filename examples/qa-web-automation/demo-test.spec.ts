import { test, expect } from '@playwright/test';

test.describe('Demo Login App', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('http://localhost:3000');
  });

  test('should login successfully with valid credentials', async ({ page }) => {
    await page.getByLabel('Username').fill('admin');
    await page.getByLabel('Password').fill('password123');
    await page.getByRole('button', { name: 'Login' }).click();
    
    const message = page.locator('#message');
    await expect(message).toBeVisible();
    await expect(message).toHaveClass(/success/);
    await expect(message).toContainText('Login berhasil');
  });

  test('should show error with invalid credentials', async ({ page }) => {
    await page.getByLabel('Username').fill('wronguser');
    await page.getByLabel('Password').fill('wrongpass');
    await page.getByRole('button', { name: 'Login' }).click();
    
    const message = page.locator('#message');
    await expect(message).toBeVisible();
    await expect(message).toHaveClass(/error/);
    await expect(message).toContainText('Login gagal');
  });

  test('should show error with empty credentials', async ({ page }) => {
    await page.getByRole('button', { name: 'Login' }).click();
    
    const username = page.getByLabel('Username');
    const password = page.getByLabel('Password');
    
    await expect(username).toHaveAttribute('required', '');
    await expect(password).toHaveAttribute('required', '');
  });
});
