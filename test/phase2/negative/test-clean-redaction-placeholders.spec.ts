// R10 Negative Test: Redaction placeholders should NOT be flagged
// This file contains redaction markers that must be excluded

import { Page } from '@playwright/test';

export async function testFunction(page: Page): Promise<void> {
    // These are redaction placeholders, not real credentials
    const password = "[PASSWORD_QUOTED_REDACTED]";
    const secret = "[REDACTED]";
    const apiKey = "[SECRET_REDACTED]";
    const token = "REDACTED";
    const masked = "***";
    const hidden = "<redacted>";
    
    await page.fill('#password', password);
}
