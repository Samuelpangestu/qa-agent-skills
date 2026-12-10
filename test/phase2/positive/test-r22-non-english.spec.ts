// R22 Violation: Non-English content in comments
// This file contains comments in non-English languages

import { Page } from '@playwright/test';

export async function testFunction(page: Page): Promise<void> {
    // Esta es una función de prueba en español
    await page.goto('https://example.com');
    
    // Ceci est un commentaire en français
    await page.click('.button');
    
    // Dies ist ein Kommentar auf Deutsch mit Umlauten
    await page.fill('.input', 'test');
    
    // 
    await page.waitForTimeout(1000);
}
