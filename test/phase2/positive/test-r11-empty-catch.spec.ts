// R11 Violation: Empty catch block in TypeScript
// This TypeScript test deliberately violates R11

import { test, expect } from '@playwright/test';

test('test with empty catch', async ({ page }) => {
    await page.goto('https://example.com');
    
    try {
        await page.click('.non-existent-button');
    } catch {
    }
    
    await expect(page).toHaveURL(/example/);
});
