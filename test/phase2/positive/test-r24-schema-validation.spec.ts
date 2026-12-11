// R24: Schema validation - test without schema validation
test('@api should get users', async ({ request }) => {
  const response = await request.get('/api/users');
  
  // Only checking status code, no schema validation
  expect(response.status()).toBe(200);
  const body = await response.json();
  expect(body.length).toBeGreaterThan(0);
  // Should be WARNING per R24 - no schema validation
});
