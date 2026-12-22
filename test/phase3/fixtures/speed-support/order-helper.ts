import type { Page } from '@playwright/test';
export async function openOrders(page: Page): Promise<void> {
  await page.setContent('<h1>Orders</h1>');
}
