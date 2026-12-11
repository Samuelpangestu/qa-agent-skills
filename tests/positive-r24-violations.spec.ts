import { test, expect } from '@playwright/test';

// R24 violation: API call without schema validation
test('@e2e should fetch user data', async ({ request }) => {
  const response = await request.get(process.env.API_URL! + '/users/1');
  expect(response.status()).toBe(200);
  const data = await response.json();
  expect(data.id).toBe(1);
});

// R24 violation: POST without schema validation
test('@regression should create user', async ({ request }) => {
  const response = await request.post(process.env.API_URL! + '/users', {
    data: { name: 'Test', email: process.env.TEST_EMAIL! }
  });
  expect(response.status()).toBe(201);
});

// R24 violation: PUT without schema validation
test('@smoke should update user', async ({ request }) => {
  const response = await request.put(process.env.API_URL! + '/users/1', {
    data: { name: 'Updated' }
  });
  expect(response.status()).toBe(200);
});
