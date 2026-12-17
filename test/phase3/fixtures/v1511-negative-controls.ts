declare const db: { query: (sql: string) => Promise<unknown> };
const email = 'user@example.com';
const text = '.first().click()';
// await page.locator('.row').first().click();
await expect(page.locator('#radix-_r_0_'), 'Panel should be visible').toBeVisible();
