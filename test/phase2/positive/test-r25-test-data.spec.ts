// R25: Test data management - hardcoded test data
test('@web should create user', async ({ page }) => {
  await page.goto('/users/new');
  
  // Hardcoded test data - should be WARNING per R25
  await page.fill('[data-testid="name"]', 'John Doe');
  await page.fill('[data-testid="email"]', 'john.doe@tenant.invalid');
  await page.fill('[data-testid="phone"]', '+1234567890');
  await page.fill('[data-testid="address"]', '123 Main Street, City, Country');
  
  await page.click('[data-testid="submit"]');
  await expect(page).toHaveURL('/users');
});
