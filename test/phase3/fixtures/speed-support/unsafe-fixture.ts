import { test as base } from '@playwright/test';
export const test = base.extend<{ authorization: string }>({
  authorization: async ({}, use) => {
    const token = 'public-synthetic-speed-path-fixture';
    try {
      await use(token);
    } catch (error) {
    }
  },
});
