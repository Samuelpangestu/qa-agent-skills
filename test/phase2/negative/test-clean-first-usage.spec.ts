// R15 Clean: .first() used only for visibility check (allowed)
// This TypeScript test follows R15

import { test, expect } from '@playwright/test';

test('test with .first() for visibility check only', async ({ page }) => {
    await page.goto('https://example.com');
    
    // ✅ R15 COMPLIANT: .first() used for visibility check, not action
    // first-row-allow
    await expect(page.locator('table tr').first()).toBeVisible();
    
    // ✅ R15 COMPLIANT: Unique locator for action
    await page.getByRole('button', { name: 'Submit' }).click();
    
    await expect(page).toHaveURL(/dashboard/);
});
