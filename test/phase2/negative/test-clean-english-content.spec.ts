// R22 Negative Test: All comments in English
// This file should pass R22 check with no violations

import { Page } from '@playwright/test';

export async function testFunction(page: Page): Promise<void> {
    // This is a function for testing purposes
    await page.goto('https://example.com');
    
    // Click the submit button
    await page.click('.button');
    
    // Fill the input field with test data
    await page.fill('.input', 'test');
    
    // Wait for the page to load
    await page.waitForTimeout(1000);
}
