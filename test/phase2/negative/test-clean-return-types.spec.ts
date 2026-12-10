// R22 Clean: All exported functions have return types
// This TypeScript file follows R22

import { Page } from '@playwright/test';

// ✅ R22 COMPLIANT: Exported function with return type
export async function loginHelper(page: Page, username: string, password: string): Promise<void> {
    await page.fill('#username', username);
    await page.fill('#password', password);
    await page.click('button[type="submit"]');
}

// ✅ R22 COMPLIANT: Another exported function with return type
export function validateEmail(email: string): boolean {
    return email.includes('@');
}

// ✅ R22 COMPLIANT: Has return type
export async function navigateToDashboard(page: Page): Promise<void> {
    await page.goto('https://example.com/dashboard');
}
