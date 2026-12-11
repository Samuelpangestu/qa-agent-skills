// Test cases for R23-R26 detectors
// This file contains intentional violations to test the detectors

// R23: Error Handling
// Test 1: Empty catch block
try {
  const data = await fetchData();
} catch (error) {}

// Test 2: Catch with only console.log
try {
  await processData();
} catch (e) {
  console.log(e);
}

// Test 3: Try-catch around assertion
try {
  await expect(page.locator('.success')).toBeVisible();
} catch {
  // ignore
}

// R24: Schema Validation
// Test 4: API call without schema validation
const response = await request.get('/api/users');
expect(response.status()).toBe(200);

// R25: Test Data Management
// Test 5: Hardcoded email
const email = "test@example.com";
await page.fill('[data-testid="email"]', email);

// Test 6: Hardcoded phone
const phone = "+6281234567890";
await page.fill('[data-testid="phone"]', phone);

// Test 7: Hardcoded ID
const userId = "A001";
await page.click(`[data-user-id="${userId}"]`);

// R26: SQL Injection
// Test 8: String interpolation in SQL
const query = `SELECT * FROM users WHERE id = ${userId}`;
await db.execute(query);

// Test 9: String concatenation in SQL
const query2 = "SELECT * FROM users WHERE id = " + userId;
await db.execute(query2);

// Valid cases (should NOT be flagged)
// Valid 1: Proper error handling
try {
  await riskyOperation();
} catch (error) {
  console.error('Operation failed:', error);
  throw error;
}

// Valid 2: Schema validation present
const response2 = await request.get('/api/users');
await expect(response2).toMatchJsonSchema(userSchema);

// Valid 3: Test data from environment
const envEmail = process.env.TEST_EMAIL;
await page.fill('[data-testid="email"]', envEmail);

// Valid 4: Parameterized SQL query
await db.execute('SELECT * FROM users WHERE id = ?', [userId]);
