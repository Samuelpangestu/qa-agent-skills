# TEST PLAN — HR Management System

## Document Information
| Field | Value |
|-------|-------|
| Document Number | TP/HRMS/LEAVE/2026 |
| Version | 1.0 |
| Date | 10-12-2026 |
| Status | Draft |
| Classification | Internal |

## Section 1: Introduction

### Purpose
Testing the Leave Management module to ensure it works properly.

### Project Structure
- Project: HR Management System
- Module: Employee Self Service
- SubModule: Leave Management

### Scope Description
This module handles employee leave requests and approvals.

## Section 2: Testing Strategy

### Test Levels
- System Testing: QA Team

### Testing Types
- Functional testing
- Regression testing

## Section 3: Testing Scope

### In Scope
| No | Feature | Priority | Test Type |
|----|---------|----------|-----------|
| 1 | Leave Request | Critical | Functional |
| 2 | Approval Workflow | Critical | Functional |
| 3 | Balance Tracking | High | Functional |

## Section 4: Test Environment

| Field | Value |
|-------|-------|
| Environment | Staging |
| URL | https://hrms-staging.company.com/leave |
| Database | PostgreSQL 15 |

## Section 5: Testing Schedule

| Milestone | Date |
|-----------|------|
| Test Execution | 15-12-2026 - 18-12-2026 |
| Test Closure | 20-12-2026 |

## Section 7: Entry & Exit Criteria

### Entry Criteria
- [x] Requirements finalized
- [x] Environment ready

### Exit Criteria
- [x] Testing selesai dilakukan
- [x] Semua fitur sudah diuji
- [x] Tidak ada masalah yang blocking
- [x] Kualitas aplikasi sudah memadai

## Section 8: Defect Management

### Defect Workflow
Open → In Progress → Fixed → Verified → Closed

## Section 9: Risk Management

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Email notification delay | Medium | Medium | Implement retry mechanism |

## Section 10: References
- PRD: HRMS Leave Management v2.0
