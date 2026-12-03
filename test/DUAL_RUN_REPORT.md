# Dual-Run Test Report: PromptBuilder Before vs After Fix

**Test Date:** 2026-12-03  
**Tester:** DeepSeek Agent  
**Method:** Actual execution of PromptBuilder.java with identical input

## Test Setup

### Input Parameters
```
Feature Name: Login
Collection Name: MBG Authentication API
Product Name: MBG
Number of Requests: 2
```

### Sample Requests
1. **Login** (POST)
   - URL: `https://api.mbg.go.id/v1/auth/login`
   - Body: `{"email": "[EMAIL_REDACTED]@example.com", "password": "password123"}`

2. **Get Profile** (GET)
   - URL: `https://api.mbg.go.id/v1/users/profile`
   - Headers: `Authorization: Bearer {{token}}`

## Execution Results

### Main Branch (Before Fix)
- **Commit:** 2557ddb
- **Output File:** `test/promptbuilder_main_output.txt`
- **Lines:** 133

### Fix Branch (After Fix)
- **Commit:** 4900e47
- **Output File:** `test/promptbuilder_fix_output.txt`
- **Lines:** 133

## Key Differences

### 1. Variable Placeholder Format

**Main Branch (Line 24):**
```
6. VARIABLE PLACEHOLDERS: Use <Variable> format for Examples table data, {VARIABLE} format for scenario headers or base url
```

**Fix Branch (Line 24):**
```
5. VARIABLE PLACEHOLDERS: Use <Variable> format for Examples table data (e.g., <Credential>, <StatusCode>), {VARIABLE} format for scenario headers or base url (e.g., {BASE_URL_<PRODUCT>})
```

**Analysis:**
- ✅ Fix branch provides concrete examples (`<Credential>`, `<StatusCode>`, `{BASE_URL_<PRODUCT>}`)
- ✅ Numbering corrected from "6." to "5." (removed duplicate)
- ✅ Clearer guidance for AI model

### 2. Credential Format (STAGING Prefix)

**Main Branch (Lines 52-56):**
```
| 1  | Valid email, invalid password          | "{ACCOUNT_STAGING_MBG_ADMIN_EMAIL}"    | "wrongpassword"                          | 400        | "Username/Password Anda Salah" |
| 2  | Invalid email, valid password          | "[EMAIL_REDACTED]@dummy.com"                          | "{ACCOUNT_STAGING_MBG_ADMIN_PASSWORD}" | 400        | "Username/Password Anda Salah" |
| 4  | Email field is empty                   | ""                                           | "{ACCOUNT_STAGING_MBG_ADMIN_PASSWORD}" | 400        | "Email is Missing, Empty, or Null." |
| 5  | Password field is empty                | "{ACCOUNT_STAGING_MBG_ADMIN_EMAIL}"    | ""                                     | 400        | "Password is Missing, Empty, or Null." |
```

**Fix Branch (Lines 52-56):**
```
| 1  | Valid email, invalid password          | "{ACCOUNT_MBG_ADMIN_EMAIL}"    | "wrongpassword"                          | 400        | "Username/Password Anda Salah" |
| 2  | Invalid email, valid password          | "[EMAIL_REDACTED]@dummy.com"                          | "{ACCOUNT_MBG_ADMIN_PASSWORD}" | 400        | "Username/Password Anda Salah" |
| 4  | Email field is empty                   | ""                                           | "{ACCOUNT_MBG_ADMIN_PASSWORD}" | 400        | "Email is Missing, Empty, or Null." |
| 5  | Password field is empty                | "{ACCOUNT_MBG_ADMIN_EMAIL}"    | ""                                     | 400        | "Password is Missing, Empty, or Null." |
```

**Analysis:**
- ✅ Fix branch removes `STAGING_` prefix from credential placeholders
- ✅ Consistent with centralized config rule (environment-agnostic)
- ✅ Aligns with qa-agent-skills rule: `ACCOUNT_{PRODUCT}_{ROLE}_EMAIL/PASSWORD`

### 3. Status Codes for Invalid Input

**Main Branch (Lines 58, 60-62):**
```
| 7  | Whitespace only in credentials         | " "                                          | " "                                    | 500        | "Login Failed"                |
| 9  | SQL injection attempt                  | "' OR 1=1 --"                               | "' OR 1=1 --"                         | 500        | "Login Failed"                |
| 10 | XSS payload                           | "<script>alert(1)</script>"                 | "<script>alert(1)</script>\"           | 500        | "Login Failed"                |
| 11 | Special characters in credentials      | "<()&*#$%!"                                 | "<()&*#$%!\"                           | 500        | "Login Failed"                |
```

**Fix Branch (Lines 58, 60-62):**
```
| 7  | Whitespace only in credentials         | " "                                          | " "                                    | 400        | "Invalid credentials format"      |
| 9  | SQL injection attempt                  | "' OR 1=1 --"                               | "' OR 1=1 --"                         | 400        | "Invalid input format"            |
| 10 | XSS payload                           | "<script>alert(1)</script>"                 | "<script>alert(1)</script>\"           | 400        | "Invalid input format"            |
| 11 | Special characters in credentials      | "<()&*#$%!"                                 | "<()&*#$%!\"                           | 400        | "Invalid input format"            |
```

**Analysis:**
- ✅ Fix branch changes status code from 500 to 400 for all invalid input scenarios
- ✅ More descriptive error messages ("Invalid credentials format", "Invalid input format")
- ✅ Aligns with HTTP standards (400 = Bad Request, 500 = Internal Server Error)
- ✅ Consistent with qa-agent-skills rule: invalid input → 400

### 4. Environment Configuration

**Main Branch (Line 88):**
```
- Environment: STAGING (default)
```

**Fix Branch (Line 88):**
```
- Environment: DEV/STAGING/PROD (sesuai environment variable)
```

**Analysis:**
- ✅ Fix branch removes hardcoded "STAGING (default)"
- ✅ Supports multiple environments via environment variables
- ✅ Aligns with centralized config rule

### 5. Credential Naming Convention

**Main Branch (Line 89):**
```
- Credentials: ACCOUNT_STAGING_MBG_{ROLE}_EMAIL/PASSWORD
```

**Fix Branch (Line 89):**
```
- Credentials: ACCOUNT_MBG_{ROLE}_EMAIL/PASSWORD
```

**Analysis:**
- ✅ Fix branch removes `STAGING_` prefix
- ✅ Consistent with credential placeholder format in test scenarios
- ✅ Aligns with qa-agent-skills rule

### 6. Base URL Format

**Main Branch (Line 90):**
```
- Base URL: BASE_URL_MBG
```

**Fix Branch (Line 90):**
```
- Base URL: {BASE_URL_MBG}
```

**Analysis:**
- ✅ Fix branch adds curly braces `{}` around placeholder
- ✅ Consistent with variable placeholder format
- ✅ Aligns with qa-agent-skills rule: `{VARIABLE}` for scenario headers

### 7. Variable Placeholder Instruction (FINAL REQUIREMENTS)

**Main Branch (Line 120):**
```
5. Use {VARIABLE} format for placeholders, not <Variable>
```

**Fix Branch (Line 120):**
```
5. VARIABLE PLACEHOLDERS: Use <Variable> format for Examples table data (e.g., <Credential>, <StatusCode>), {VARIABLE} format for scenario headers or base url (e.g., {BASE_URL_<PRODUCT>})
```

**Analysis:**
- ✅ Fix branch resolves contradiction (main branch said "not <Variable>" but earlier said "Use <Variable> format for Examples table data")
- ✅ Clear distinction: `<Variable>` for Examples table, `{VARIABLE}` for headers/base URL
- ✅ Provides concrete examples
- ✅ Consistent with FRAMEWORK ALIGNMENT RULES section

## Summary of Fixes

| # | Issue | Main Branch | Fix Branch | Status |
|---|-------|-------------|------------|--------|
| 1 | Variable placeholder examples | No examples | Concrete examples provided | ✅ Fixed |
| 2 | Credential format | `ACCOUNT_STAGING_MBG_{ROLE}` | `ACCOUNT_MBG_{ROLE}` | ✅ Fixed |
| 3 | Status codes (invalid input) | 500 | 400 | ✅ Fixed |
| 4 | Error messages | "Login Failed" | "Invalid credentials format" / "Invalid input format" | ✅ Fixed |
| 5 | Environment config | Hardcoded STAGING | DEV/STAGING/PROD via env var | ✅ Fixed |
| 6 | Base URL format | `BASE_URL_MBG` | `{BASE_URL_MBG}` | ✅ Fixed |
| 7 | Variable placeholder instruction | Contradictory | Clear and consistent | ✅ Fixed |

## Conclusion

The fix branch (commit 4900e47) successfully resolves all 7 identified contradictions:

1. ✅ Removes STAGING prefix from credentials (environment-agnostic)
2. ✅ Corrects status codes for invalid input (500 → 400)
3. ✅ Improves error messages (more descriptive)
4. ✅ Adds curly braces to Base URL placeholder (consistent format)
5. ✅ Resolves variable placeholder contradiction (clear distinction between `<Variable>` and `{VARIABLE}`)
6. ✅ Provides concrete examples for variable placeholders
7. ✅ Supports multiple environments via environment variables

All changes align with qa-agent-skills rules and centralized config standards.

## Recommendation

**APPROVE** merge of PR #108 (fix/prompt-builder-contradictions) into main branch.

The fix improves:
- Code quality (removes contradictions)
- Consistency (aligns with qa-agent-skills rules)
- Maintainability (environment-agnostic credentials)
- Correctness (proper HTTP status codes)
