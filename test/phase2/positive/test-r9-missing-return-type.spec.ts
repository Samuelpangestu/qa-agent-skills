// R9 Violation: Missing return type on exported function
// This TypeScript file deliberately violates R9

import { Page } from '@playwright/test';

// ❌ R9 VIOLATION: Exported function without return type
export async function loginHelper(page: Page, username: string, password: string) {
    await page.fill('#username', username);
    await page.fill('#password', password);
    await page.click('button[type="submit"]');
}

// ❌ R9 VIOLATION: Another exported function without return type
export function validateEmail(email: string) {
    return email.includes('@');
}

// ✅ Correct: Has return type
export async function correctFunction(page: Page): Promise<void> {
    await page.goto('https://example.com');
}
