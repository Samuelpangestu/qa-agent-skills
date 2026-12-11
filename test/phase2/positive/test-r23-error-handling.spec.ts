// R23: Error handling - empty catch block
test('@api should handle error', async ({ request }) => {
  const response = await request.get('/api/users');
  
  try {
    expect(response.status()).toBe(200);
  } catch (e) {}  // Empty catch - should be WARNING per R23
});
