# TEST PLAN — Demo Login App

## Document Information
| Field | Value |
|-------|-------|
| Document Number | TP/DEMO/LOGIN/2026 |
| Version | 1.0 |
| Date | 10-12-2026 |
| Status | Draft |
| Classification | Internal |

## Section 1: Introduction

### Purpose
This test plan defines the testing approach for the Demo Login App.

### Project Structure
- Project: Demo Login App
- Module: Authentication
- SubModule: Login
- Feature: User login with credentials

### Scope Description
This module handles user authentication with email and password.

### Key Features
- Login with valid credentials
- Login with invalid credentials
- Form validation for required fields

## Section 2: Testing Strategy

### Test Levels
- System Testing: QA Team, functional validation

### Testing Types
- Functional: Positive and negative scenarios

## Section 3: Testing Scope

### In Scope
| No | Feature | Sub-Feature | Priority | Test Type |
|----|---------|-------------|----------|-----------|
| 1 | Login | Valid credentials | Critical | Functional |
| 2 | Login | Invalid username | High | Functional |
| 3 | Login | Invalid password | High | Functional |
| 4 | Login | Empty credentials | Medium | Functional |

### Out of Scope
| Feature | Reason |
|---------|--------|
| Registration | Will be tested in next sprint |
| Forgot password | Not in requirements yet |

## Section 4: Test Environment

| Field | Value |
|-------|-------|
| Environment | Development |
| URL | http://localhost:3000 |
| Database | SQLite |
| Test Data | Test users in fixtures |

## Section 5: Testing Schedule

| Milestone | Date | Deliverable |
|-----------|------|-------------|
| Test Execution | 02-12-2026 - 03-12-2026 | Execution results |
| Test Closure | 03-12-2026 | Test Summary Report |

## Section 7: Entry & Exit Criteria

### Entry Criteria
- [x] Requirements finalized and approved
- [x] Test environment ready (localhost:3000)
- [x] Test data available

### Exit Criteria
- [x] 0 open Critical defects
- [x] Max 2 open Major defects
- [x] Pass rate >= 95%
- [x] All 4 test cases executed

## Section 8: Defect Management

### Defect Workflow
Open → Fixed → Verified → Closed

### Severity Classification
| Severity | Definition | SLA |
|----------|-----------|-----|
| Critical | Login completely broken | 1 day |
| High | Major functionality issue | 2 days |
| Medium | Minor issue | 5 days |
| Low | Cosmetic | Next release |

## Section 9: Risk Management

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Server not running during test | Low | Medium | Use webServer config in Playwright |

## Section 10: References
- User Stories: US-LOGIN-001 to US-LOGIN-004
