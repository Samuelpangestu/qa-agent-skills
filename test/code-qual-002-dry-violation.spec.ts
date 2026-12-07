import { test, expect } from '@playwright/test';

// CODE-QUAL-002 DRY violation test - this file should be flagged for code duplication

test('user login with valid credentials', async ({ page }) => {
  // Repeated setup code
  await page.goto('https://example.com/login');
  await page.fill('[data-testid="username-input"]', 'admin');
  await page.fill('[data-testid="password-input"]', 'password123');
  await page.click('[data-testid="login-button"]');
  await page.waitForURL('**/dashboard');
  await expect(page.locator('[data-testid="welcome-message"]')).toBeVisible();
});

test('admin login with valid credentials', async ({ page }) => {
  // DUPLICATE: Same setup code as above
  await page.goto('https://example.com/login');
  await page.fill('[data-testid="username-input"]', 'superadmin');
  await page.fill('[data-testid="password-input"]', 'adminpass456');
  await page.click('[data-testid="login-button"]');
  await page.waitForURL('**/dashboard');
  await expect(page.locator('[data-testid="welcome-message"]')).toBeVisible();
});

test('manager login with valid credentials', async ({ page }) => {
  // DUPLICATE: Same setup code again
  await page.goto('https://example.com/login');
  await page.fill('[data-testid="username-input"]', 'manager');
  await page.fill('[data-testid="password-input"]', 'manager789');
  await page.click('[data-testid="login-button"]');
  await page.waitForURL('**/dashboard');
  await expect(page.locator('[data-testid="welcome-message"]')).toBeVisible();
});

test('create user with valid data', async ({ page }) => {
  // Repeated navigation and setup
  await page.goto('https://example.com/login');
  await page.fill('[data-testid="username-input"]', 'admin');
  await page.fill('[data-testid="password-input"]', 'password123');
  await page.click('[data-testid="login-button"]');
  await page.waitForURL('**/dashboard');
  
  // Navigate to users
  await page.click('[data-testid="users-menu"]');
  await page.click('[data-testid="create-user-button"]');
  
  // Fill user form
  await page.fill('[data-testid="user-name"]', 'John Doe');
  await page.fill('[data-testid="user-email"]', 'john@example.com');
  await page.fill('[data-testid="user-role"]', 'viewer');
  await page.click('[data-testid="save-button"]');
  await expect(page.locator('[data-testid="success-message"]')).toBeVisible();
});

test('create product with valid data', async ({ page }) => {
  // DUPLICATE: Same login and navigation code
  await page.goto('https://example.com/login');
  await page.fill('[data-testid="username-input"]', 'admin');
  await page.fill('[data-testid="password-input"]', 'password123');
  await page.click('[data-testid="login-button"]');
  await page.waitForURL('**/dashboard');
  
  // Navigate to products
  await page.click('[data-testid="products-menu"]');
  await page.click('[data-testid="create-product-button"]');
  
  // Fill product form
  await page.fill('[data-testid="product-name"]', 'Laptop');
  await page.fill('[data-testid="product-price"]', '999');
  await page.click('[data-testid="save-button"]');
  await expect(page.locator('[data-testid="success-message"]')).toBeVisible();
});
