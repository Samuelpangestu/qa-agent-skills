# Dual-Run Test Plan

## Objective
Verify that the new centralized rules produce consistent and correct test scenarios compared to the old PromptBuilder.

## Test Setup

### Sample Input
- **Postman Collection:** `test/sample-collection.json`
- **Product Name:** `EXAMPLE`
- **Feature Name:** `User Authentication`

### Test Scenarios

#### Scenario 1: Login Endpoint
**Input:**
- Endpoint: `POST /v1/auth/login`
- Body: `{ "email": "[EMAIL_REDACTED]@example.com", "password": "password123" }`

**Expected Output (New Rules):**
```gherkin
@negative
Scenario Outline: User failed to login due to invalid credentials
  When user sends POST request to "{BASE_URL_EXAMPLE}/v1/auth/login" with body:
    | email    | <email>              |
    | password | <password>           |
  Then response status code should be <status_code>
  
  Examples:
    | email              | password    | status_code |
    | [EMAIL_REDACTED]@example.com | wrongpass   | 400         |
    | [EMAIL_REDACTED]@example.com | password123 | 400         |
    |                    | password123 | 400         |
    | [EMAIL_REDACTED]@example.com |             | 400         |
    | " "                | " "         | 400         |
    | ' OR 1=1 --        | ' OR 1=1 -- | 400         |
    | <script>alert(1)   | <script>alert(1) | 400    |
```

**Key Verifications:**
1. ✅ Credential format: `ACCOUNT_EXAMPLE_{ROLE}` (no STAGING prefix)
2. ✅ Variable placeholder: `<email>`, `<password>`, `<status_code>` (angle brackets for Examples table)
3. ✅ Base URL: `{BASE_URL_EXAMPLE}` (curly braces for scenario headers)
4. ✅ Status codes: `400` for all invalid inputs (not `500`)
5. ✅ Scenario naming: "User failed to login due to invalid credentials" (consistent pattern)

#### Scenario 2: Get User Profile
**Input:**
- Endpoint: `GET /v1/users/profile`
- Header: `Authorization: Bearer {{token}}`

**Expected Output (New Rules):**
```gherkin
@positive
Scenario: User successfully retrieves profile
  Given user is authenticated with valid token
  When user sends GET request to "{BASE_URL_EXAMPLE}/v1/users/profile"
  Then response status code should be 200
  And response body should match schema "example/users-profile.json"

@negative
Scenario: User fails to retrieve profile without authentication
  When user sends GET request to "{BASE_URL_EXAMPLE}/v1/users/profile"
  Then response status code should be 401
```

**Key Verifications:**
1. ✅ Schema path: `example/users-profile.json` (lowercase product name)
2. ✅ Execution tags: `@positive`, `@negative` (consistent)
3. ✅ Base URL: `{BASE_URL_EXAMPLE}` (consistent format)

## Comparison Matrix

| Aspect | Old PromptBuilder | New Rules | Status |
|--------|------------------|-----------|--------|
| Credential format | `ACCOUNT_STAGING_EXAMPLE_{ROLE}` | `ACCOUNT_EXAMPLE_{ROLE}` | ✅ Fixed |
| Variable placeholder (Examples) | Inconsistent (`{email}` or `<email>`) | `<email>` (angle brackets) | ✅ Fixed |
| Variable placeholder (Headers) | Inconsistent | `{BASE_URL_EXAMPLE}` (curly braces) | ✅ Fixed |
| Status code (invalid input) | `500` | `400` | ✅ Fixed |
| Environment naming | Hardcoded `STAGING` | Dynamic `DEV/STAGING/PROD` | ✅ Fixed |
| Scenario naming | Inconsistent patterns | Consistent "User successfully/failed to..." | ✅ Fixed |
| Schema path | `EXAMPLE/{feature}.json` | `example/{feature}.json` (lowercase) | ✅ Fixed |

## Execution Steps

### Step 1: Generate with Old PromptBuilder (Baseline)
```bash
cd /Users/qainadigital/IdeaProjects/api-test-core
git checkout main  # Before fix
# Run PromptBuilder with sample collection
# Save output to: test/old-prompt-output.md
```

### Step 2: Generate with New PromptBuilder (Fixed)
```bash
cd /Users/qainadigital/IdeaProjects/api-test-core
git checkout fix/prompt-builder-contradictions  # After fix
# Run PromptBuilder with same sample collection
# Save output to: test/new-prompt-output.md
```

### Step 3: Compare Outputs
```bash
diff test/old-prompt-output.md test/new-prompt-output.md
```

### Step 4: Verify Against Rules
- Check each output against `rules/qa-generation/api-test-generation.md`
- Verify all 8 contradictions are resolved
- Document any remaining inconsistencies

## Success Criteria

✅ All 8 contradictions resolved:
1. Credential format consistent (no STAGING prefix)
2. Variable placeholder format clear (<Variable> vs {VARIABLE})
3. Status codes correct (400 for invalid input)
4. Environment naming dynamic
5. Scenario naming consistent
6. Schema path lowercase
7. Base URL format consistent
8. Execution tags present

✅ No new inconsistencies introduced
✅ Generated scenarios follow all rules in `rules/qa-generation/api-test-generation.md`

## Notes

- Dual-run test should be performed by Pingu or Samuel with access to AI model
- This document provides the test plan and expected outputs
- Actual generation requires AI model integration (not available in current environment)
