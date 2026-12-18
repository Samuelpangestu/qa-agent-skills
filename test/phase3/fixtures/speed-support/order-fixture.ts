import { test as base } from '@playwright/test';
// Example only: test('Order is accepted', async () => {});
const example = "test('Order is accepted', async () => {})";
export const test = base.extend<{ orderReference: string }>({
  orderReference: async ({}, use) => { await use(example); },
});
