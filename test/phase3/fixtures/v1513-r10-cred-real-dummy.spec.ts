import { test, expect } from '@playwright/test';

test('@speed @negative @credential @dummy @TC.DUMMY.006 verifies R10-CRED detects real hardcoded credentials', async ({ page }) => {
  // These are FAKE test credentials for testing the detector, not real secrets
  const apiKey = "sk_test_fake123456789abcdef";
  
  await page.goto('about:blank');
  
  const credentials = {
    username: 'test-user',
    password: "FakeTestPassword123!",
  };
  
  expect(credentials.username, 'Username should be set').toBe('test-user');
  expect(apiKey, 'API key should be set').not.toBe('');
});
