import { test, expect } from '@playwright/test';

// R26 violation: SQL injection via string interpolation
test('@e2e should search users', async ({ request }) => {
  const searchTerm = 'test';
  const query = `SELECT * FROM users WHERE name = '${searchTerm}'`;
  await request.get(process.env.API_URL! + '/search?q=' + encodeURIComponent(query));
});

// R26 violation: SQL injection via string concatenation
test('@regression should filter orders', async ({ request }) => {
  const status = 'pending';
  const query = "SELECT * FROM orders WHERE status = '" + status + "'";
  await request.get(process.env.API_URL! + '/orders?q=' + encodeURIComponent(query));
});
