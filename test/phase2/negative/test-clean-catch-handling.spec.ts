// R11 Clean: Catch block with proper error handling
// This TypeScript test follows R11

import { test, expect } from '@playwright/test';

test('test with proper catch handling', async ({ page }) => {
    await page.goto('https://example.com');
    
    try {
        await page.click('.optional-button');
    } catch (error) {
        // ✅ R11 COMPLIANT: Proper error handling
        console.error('Optional button not found:', error);
        // Continue with alternative flow
    }
    
    await expect(page).toHaveURL(/example/);
});
