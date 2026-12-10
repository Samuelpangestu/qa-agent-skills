// R15 Violation: Using .first() on action locator
// This TypeScript test deliberately violates R15

import { test, expect } from '@playwright/test';

test('test with .first() on action', async ({ page }) => {
    await page.goto('https://example.com');
    
    // ❌ R15 VIOLATION: Using .first() on click action
    await page.locator('.submit-button').first().click();
    
    await expect(page).toHaveURL(/dashboard/);
});
