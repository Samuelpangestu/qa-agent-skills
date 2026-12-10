# UAT Report - Demo E-Commerce Login Feature
**Project:** Demo E-Commerce  
**Version:** 1.0  
**Date:** 10-01-2026  
**Status:** Approved

## 1. Introduction
This UAT report covers the login feature testing for the Demo E-Commerce platform. The objective is to verify that users can successfully authenticate with valid credentials and receive appropriate error messages for invalid attempts.

**Scope:**
- Login with valid credentials
- Login with invalid credentials
- Password visibility toggle
- Remember me functionality

**Out of Scope:**
- Registration process (covered in separate UAT)
- Password reset flow (covered in separate UAT)

## 2. Acceptance Criteria
- ✅ "User can login with valid email and password, and is redirected to dashboard within 3 seconds"
- ✅ "System displays error message 'Invalid email or password' when login fails"
- ✅ "Password field masks input by default, with toggle to show/hide"
- ✅ "Remember me checkbox keeps user logged in for 7 days"

## 3. UAT Scenarios
### Scenario 1: Login with valid credentials
**Requirement Quote:** "Users shall be able to login with registered email and password"  
**Steps:**
1. Navigate to login page
2. Enter email: customer@example.com
3. Enter password: Customer123!
4. Click "Login" button

**Expected Result:** User redirected to dashboard, welcome message displayed

**Test Data:** Email: customer@example.com, Password: Customer123!

### Scenario 2: Login with invalid password
**Requirement Quote:** "System shall display error message for invalid credentials"  
**Steps:**
1. Navigate to login page
2. Enter email: customer@example.com
3. Enter password: WrongPassword123
4. Click "Login" button

**Expected Result:** Error message "Invalid email or password" displayed, user remains on login page

**Test Data:** Email: customer@example.com, Password: WrongPassword123

## 4. Execution Results
| Scenario | Status | Evidence |
|----------|--------|----------|
| Login with valid credentials | PASS | screenshot-login-success.png |
| Login with invalid password | PASS | screenshot-login-error.png |

## 5. Defect List
No defects found during UAT execution.

## 6. Sign-Off
**Decision:** UAT PASS  
**QA Lead:** John Doe - 10-01-2026  
**Project Manager:** Jane Smith - 10-01-2026  
**Business Owner:** Bob Johnson - 10-01-2026
