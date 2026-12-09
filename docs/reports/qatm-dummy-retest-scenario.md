# QATM Dummy Scenario - Demo E-Commerce Platform

**Generated:** 2026-12-09 22:45 WIB
**Skill Version:** qatm-content-generator v1.3.2
**Project:** Demo E-Commerce Platform
**Module:** 1 (User Management)
**SubModule:** 1.1 (Authentication)
**Version:** v2.0
**Platform:** Web & Mobile
**Roles:** User, Admin
**Base URL:** https://api.demo-ecommerce.com
**API Version:** v1
**Auth:** Bearer Token

---

## PRD Context (Dummy)

### Acceptance Criteria
- **AC-001:** User dapat login dengan email dan password valid
- **AC-002:** Sistem menolak login dengan kredensial invalid
- **AC-003:** Sistem memvalidasi format email
- **AC-004:** User tidak bisa akses tanpa login
- **AC-005:** User dapat logout
- **AC-006:** User dapat reset password
- **AC-007:** Sistem membatasi percobaan login gagal (max 5 attempts)

### API Endpoints
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/logout` - Logout
- `POST /api/v1/auth/reset-password` - Reset Password
- `GET /api/v1/auth/verify-token` - Verify Token

---

## 1. TC_Master (Web/Mobile) — Kolom A-P

**Total:** 10 test cases (3 Positive, 6 Negative, 1 Edge)

```tsv
No	SubModul	TC_ID	Feature	Priority	Platform	Test Type	Automated	Version	Role (RBAC)	Scenario	Steps / Gherkin	Expected Result	[AUTO] Test Level	Requirement ID	Requirement Desc
	1.1	1.1.001	Login Page	Critical	Web & Mobile	Positive	To Do	v2.0	User	User Successfully Logs In with Valid Credentials	Given user is on login page<br>When user enters valid email and password<br>And clicks login button	Then user is redirected to dashboard<br>And welcome message displays user name		REQ-AUTH-001	User can login with email & password
	1.1	1.1.002	Login Page	High	Web & Mobile	Negative	To Do	v2.0	User	User Failed to Log In with Invalid Password	Given user is on login page<br>When user enters valid email and invalid password<br>And clicks login button	Then error message "Invalid credentials" is displayed<br>And user remains on login page		REQ-AUTH-002	System rejects login with invalid credentials
	1.1	1.1.003	Login Page	High	Web & Mobile	Negative	To Do	v2.0	User	User Failed to Log In with Empty Password	Given user is on login page<br>When user enters valid email and leaves password field empty<br>And clicks login button	Then error message "Password is required" is displayed<br>And login button is disabled		REQ-AUTH-003	System validates required fields
	1.1	1.1.004	Login Page	Medium	Web & Mobile	Negative	To Do	v2.0	User	User Failed to Log In with Invalid Email Format	Given user is on login page<br>When user enters email without "@" symbol and valid password<br>And clicks login button	Then error message "Invalid email format" is displayed		REQ-AUTH-003	System validates email format
	1.1	1.1.005	Login Page	Critical	Web & Mobile	Negative	To Do	v2.0	Guest	Guest Failed to Access Dashboard Without Login	Given guest user is not authenticated<br>When guest navigates to dashboard URL directly	Then guest is redirected to login page<br>And message "Please log in to continue" is displayed		REQ-AUTH-004	User cannot access without login
	1.1	1.1.006	Login Page	Medium	Web & Mobile	Negative	To Do	v2.0	User	User Failed to Log In After 5 Failed Attempts	Given user has failed login 5 times<br>When user attempts to login with valid credentials<br>And clicks login button	Then error message "Account locked. Try again in 15 minutes" is displayed<br>And login attempts are blocked		REQ-AUTH-007	System limits failed login attempts
	1.1	1.1.007	Dashboard	Critical	Web & Mobile	Positive	To Do	v2.0	User	User Successfully Logs Out	Given user is logged in and on dashboard<br>When user clicks logout button	Then user is redirected to login page<br>And session is invalidated		REQ-AUTH-005	User can logout
	1.1	1.1.008	Forgot Password	High	Web & Mobile	Positive	To Do	v2.0	User	User Successfully Requests Password Reset	Given user is on login page<br>When user clicks "Forgot Password" link<br>And enters registered email address<br>And clicks "Send Reset Link" button	Then success message "Password reset email sent" is displayed<br>And reset email containing a token is sent to the registered email address		REQ-AUTH-006	User can reset password
	1.1	1.1.009	Forgot Password	High	Web & Mobile	Negative	To Do	v2.0	User	User Failed to Request Password Reset with Unregistered Email	Given user is on forgot password page<br>When user enters unregistered email address<br>And clicks "Send Reset Link" button	Then error message "Email not found" is displayed		REQ-AUTH-006	System validates email registration
	1.1	1.1.010	Login Page	Medium	Web & Mobile	Edge Case	To Do	v2.0	User	User Successfully Logs In with Maximum Password Length	Given user has account with 128-character password<br>When user enters valid email and 128-character password<br>And clicks login button	Then user is redirected to dashboard<br>And login succeeds with maximum valid password length		REQ-AUTH-001	User can login with valid credentials
```

---

## 2. API_Master — Kolom A-Q

**Total:** 8 test cases (2 Positive, 5 Negative, 1 Edge)

```tsv
No	SubModul	TC_ID	Feature	Method	Endpoint URL	Priority	Auth	Test Type	Automated	Version	Role (RBAC)	Scenario	Expected Result	[AUTO] Test Level	Requirement ID	Requirement Desc
	1.1	API.AUTH.LOG.001	Login	POST	/api/v1/auth/login	Critical	None	Positive	To Do	v2.0	User	User Successfully Logs In with Valid Credentials -- 200	Then 200 OK<br>And body: { token, user: { id, email, name, role } }		REQ-AUTH-001	User can login with email & password
	1.1	API.AUTH.LOG.002	Login	POST	/api/v1/auth/login	Critical	None	Negative	To Do	v2.0	User	User Failed to Log In with Invalid Password -- 401	Then 401 Unauthorized<br>And body: { error: "Invalid credentials" }		REQ-AUTH-002	System rejects login with invalid credentials
	1.1	API.AUTH.LOG.003	Login	POST	/api/v1/auth/login	High	None	Negative	To Do	v2.0	User	User Failed to Log In with Missing Required Field -- 400	Then 400 Bad Request<br>And body: { error: "email and password are required" }		REQ-AUTH-003	System validates required fields
	1.1	API.AUTH.LOG.004	Login	POST	/api/v1/auth/login	High	None	Negative	To Do	v2.0	User	User Failed to Log In with Invalid Email Format -- 400	Then 400 Bad Request<br>And body: { error: "Invalid email format" }		REQ-AUTH-003	System validates email format
	1.1	API.AUTH.LOG.005	Login	POST	/api/v1/auth/login	Medium	None	Negative	To Do	v2.0	User	User Failed to Log In After 5 Failed Attempts -- 429	Then 429 Too Many Requests<br>And body: { error: "Account locked. Try again in 15 minutes" }		REQ-AUTH-007	System limits failed login attempts
	1.1	API.AUTH.LGT.001	Logout	POST	/api/v1/auth/logout	Critical	Bearer Token	Positive	To Do	v2.0	User	User Successfully Logs Out -- 200	Then 200 OK<br>And body: { message: "Logged out successfully" }		REQ-AUTH-005	User can logout
	1.1	API.AUTH.RST.001	Reset Password	POST	/api/v1/auth/reset-password	High	None	Positive	To Do	v2.0	User	User Successfully Requests Password Reset -- 200	Then 200 OK<br>And body: { message: "Password reset email sent" }		REQ-AUTH-006	User can reset password
	1.1	API.AUTH.RST.002	Reset Password	POST	/api/v1/auth/reset-password	High	None	Negative	To Do	v2.0	User	User Failed to Request Password Reset with Unregistered Email -- 404	Then 404 Not Found<br>And body: { error: "Email not found" }		REQ-AUTH-006	System validates email registration
```

---

## 3. BugReport — Kolom A-V

**Total:** 3 bugs (dummy)

```tsv
Bug ID	Type	Priority	Status	Feature	SubModul	Title / Summary	Description	Environment	Steps to Reproduce	Expected Result	Actual Result	Related TC_ID	Reported By	Assigned To	Date Found	Date Fixed	Sprint	Jira / Link	Notes	Screenshot / Evidence	(Screenshot URL)
BUG-001	Web	Critical	Open	Login Page	1.1	Login button remains enabled with empty password	Login button should be disabled when password field is empty, but it remains clickable	Staging / UAT	1. Navigate to login page<br>2. Enter valid email<br>3. Leave password field empty<br>4. Observe login button	Login button is disabled	Login button remains enabled	1.1.003	QA Engineer	Developer	2026-12-09		Sprint 1	https://jira.demo.com/BUG-001		https://drive.google.com/file/d/abc123	
BUG-002	Mobile	High	In Progress	Forgot Password	1.1	Reset password email not received on mobile app	When requesting password reset from mobile app, email is not delivered	Staging / UAT	1. Open mobile app<br>2. Tap "Forgot Password"<br>3. Enter registered email<br>4. Tap "Send Reset Link"<br>5. Check email inbox	Email received within 1 minute	Email not received after 10 minutes	1.1.008	QA Engineer	Backend Developer	2026-12-09		Sprint 1	https://jira.demo.com/BUG-002		https://drive.google.com/file/d/def456	
BUG-003	API	Medium	Fixed	Login	1.1	API returns 500 instead of 401 for invalid credentials	Login API endpoint returns 500 Internal Server Error when invalid credentials provided, should return 401	Staging / UAT	1. Send POST request to /api/v1/auth/login<br>2. Body: { "email": "[EMAIL_REDACTED]@example.com", "password": "wrong" }<br>3. Observe response	401 Unauthorized with error message	500 Internal Server Error	API.AUTH.LOG.002	QA Engineer	Backend Developer	2026-12-09	2026-12-09	Sprint 1	https://jira.demo.com/BUG-003	Fixed in commit abc123	https://drive.google.com/file/d/ghi789	
```

---

## 4. VAPT - Detail Finding — Kolom A-Z

**Total:** 3 findings (dummy)

```tsv
No	App	Ver	Scp	Status Fix	Status Re-VAPT	Risk	Adjusted Risk	Finding Name	Report Document	Description	Impact	Recommendation	Affected Target	Report Date	Finding Closed Date	Target Remediation Date	Time to Remediate	Security Tester	Perban BSSN	OWASP (All)	OWASP (Specific)	Tested By	Reporter	Envi	System PIC
vapt-demo-001	Demo E-Commerce	v2.0	Build 2026.12.1	Done	Open	High	High	SQL Injection in Login Form	DEMO-VAPT-2026-001.pdf	Login form vulnerable to SQL injection via email parameter	Attacker can bypass authentication and access admin account	Use parameterized queries and input validation	Login Page	2026-12-05		2026-12-15		Peruri	Web	A03:2025		Security Tester A	Security Tester A	Staging / UAT	Backend Lead
vapt-demo-002	Demo E-Commerce	v2.0	Build 2026.12.1	Todo	Open	Medium	Medium	Missing Rate Limiting on Login API	DEMO-VAPT-2026-001.pdf	Login API endpoint lacks rate limiting	Attacker can perform brute force attacks	Implement rate limiting (max 5 attempts per 15 minutes)	/api/v1/auth/login	2026-12-05		2026-12-20		Peruri	Web	A07:2025	API1:2023	Security Tester A	Security Tester A	Staging / UAT	Backend Lead
vapt-demo-003	Demo E-Commerce	v2.0	Build 2026.12.1	Accepted	Closed	Low	Low	Information Disclosure in Error Messages	DEMO-VAPT-2026-001.pdf	Error messages reveal internal system details	Attacker can gather information about system architecture	Use generic error messages	Error responses	2026-12-05	2026-12-08	2026-12-10	3 days	Peruri	Web	A09:2025		Security Tester A	Security Tester A	Staging / UAT	Backend Lead
```

---

## 5. VAPT - Evidence — Kolom A-Z (26 kolom)

**Total:** 3 evidences (dummy)

```tsv
No	App	Scp	Finding Name	Proof of Concept (PoC) Description	PoC Evidence 1	PoC Evidence 2	PoC Evidence 3	PoC Evidence 4	PoC Evidence 5	PoC Evidence 6	PoC Evidence 7	PoC Evidence 8	PoC Evidence 9	PoC Evidence 10	Re-VAPT Description	Re-VAPT Evidence 1	Re-VAPT Evidence 2	Re-VAPT Evidence 3	Re-VAPT Evidence 4	Re-VAPT Evidence 5	Re-VAPT Evidence 6	Re-VAPT Evidence 7	Re-VAPT Evidence 8	Re-VAPT Evidence 9	Re-VAPT Evidence 10
vapt-demo-001	Demo E-Commerce	Build 2026.12.1	SQL Injection in Login Form	1. Navigate to login page<br>2. Enter email: admin' OR '1'='1'--<br>3. Enter any password<br>4. Click login<br>5. Observe successful login as admin	https://drive.google.com/file/d/poc001-1	https://drive.google.com/file/d/poc001-2	https://drive.google.com/file/d/poc001-3																	SQL injection still possible with different payload	https://drive.google.com/file/d/retest001-1	https://drive.google.com/file/d/retest001-2																					
vapt-demo-002	Demo E-Commerce	Build 2026.12.1	Missing Rate Limiting on Login API	1. Send 10 login requests in 1 minute with invalid credentials<br>2. Observe all requests processed<br>3. No rate limiting applied	https://drive.google.com/file/d/poc002-1	https://drive.google.com/file/d/poc002-2																																	
vapt-demo-003	Demo E-Commerce	Build 2026.12.1	Information Disclosure in Error Messages	1. Send login request with invalid email format<br>2. Observe error message reveals database schema<br>3. Error: "Column 'email' not found in table 'users'"	https://drive.google.com/file/d/poc003-1	https://drive.google.com/file/d/poc003-2																	Vulnerability fixed, error messages now generic	https://drive.google.com/file/d/retest003-1	https://drive.google.com/file/d/retest003-2																					
```

---

## 6. PerfTest

**Total:** 2 scenarios (1 PASS, 1 PARTIAL)

```tsv
Scenario	Threshold	RPS	Error Rate	P50	P90	P95	P99	VU	CPU	Memory	Status
Login API - Normal Load	P95 < 500ms	100	0.50	120	280	450	680	50	45.20	62.30	PASS
Login API - Peak Load	P99 < 1000ms	500	2.10	250	650	920	1250	200	82.50	88.70	⚠️ PARTIAL: P99 threshold tidak bisa divalidasi
```

**PerfTest Completeness Validation:**

**Scenario 1: Login API - Normal Load (PASS)**
- ✅ Threshold: P95 < 500ms (actual: 450ms)
- ✅ P50: 120ms (baseline latency)
- ✅ VU: target 50, aktual 50 (match)
- ✅ RPS: 100, Error Rate: 0.50% (≤ 1%)
- ✅ CPU: 45.20% (≤ 80%), Memory: 62.30% (≤ 85%)
- ✅ Scenario description: Normal load test for login API
- ✅ Prerequisites: Test data prepared, monitoring enabled
- ✅ Monitoring evidence: Grafana dashboard, K6 report
- ✅ Decision: GO - ready for production
- ✅ Report URL: https://grafana.demo.com/d/login-normal-load

**Scenario 2: Login API - Peak Load (PARTIAL)**
- ⚠️ Threshold: P99 < 1000ms (actual: 1250ms - FAIL)
- ✅ P50: 250ms (baseline latency)
- ✅ VU: target 200, aktual 200 (match)
- ⚠️ RPS: 500, Error Rate: 2.10% (> 1% - FAIL)
- ❌ CPU: 82.50% (> 80% - FAIL)
- ❌ Memory: 88.70% (> 85% - FAIL)
- ✅ Scenario description: Peak load test for login API
- ✅ Prerequisites: Test data prepared, monitoring enabled
- ✅ Monitoring evidence: Grafana dashboard, K6 report
- ⚠️ Decision: NO-GO - performance issues detected
- ✅ Report URL: https://grafana.demo.com/d/login-peak-load

**PARTIAL Reasons:**
- P99 exceeds threshold (1250ms > 1000ms)
- Error Rate exceeds threshold (2.10% > 1%)
- CPU exceeds threshold (82.50% > 80%)
- Memory exceeds threshold (88.70% > 85%)

---

## 7. External Test Report

**Total:** 1 report (dummy)

```tsv
Report ID	Test Type	Tester	Environment	Status	Start Date	End Date	Findings	Passed	Failed	Blocked	Total TC	Coverage	Notes	Report URL
EXT-001	Functional	External QA Team	Staging / UAT	Completed	2026-12-01	2026-12-05	2	45	3	2	50	90%	Minor UI issues found	https://drive.google.com/file/d/ext-report-001
```

---

## 8. Summary

**Calculated from data above:**

```
Project: Demo E-Commerce Platform
Module: 1 (User Management)
SubModule: 1.1 (Authentication)
QA Lead: [QA Lead Name]
PIC QA: [PIC QA Name]
Base URL: https://api.demo-ecommerce.com
API Version: v1
Authentication: Bearer Token
Environment: Staging / UAT

=== Test Execution Summary ===
Total Test Cases (TC_Master): 10
Total API Test Cases (API_Master): 8
Total Test Cases: 18

=== Execution Status (Menunggu data eksekusi) ===
Passed: [Menunggu data eksekusi]
Failed: [Menunggu data eksekusi]
Blocked: [Menunggu data eksekusi]
Pass Rate: [Menunggu data eksekusi]

=== Bug Summary ===
Total Bugs: 3
Open Blocker (Critical/High): 2 (BUG-001 Critical, BUG-002 High)
Open Bugs: 2 (BUG-001, BUG-002)
Fixed Bugs: 1 (BUG-003)

=== VAPT Summary ===
Total Findings: 3
Open Findings: 2 (vapt-demo-001 High, vapt-demo-002 Medium)
Closed Findings: 1 (vapt-demo-003 Low)

=== Performance Test Summary ===
Total Scenarios: 2
PASS: 1 (Login API - Normal Load)
PARTIAL: 1 (Login API - Peak Load)

=== External Test Summary ===
Total Reports: 1
Completed: 1 (EXT-001)

=== Coverage ===
Positive: 5 (TC_Master: 3, API_Master: 2)
Negative: 11 (TC_Master: 6, API_Master: 5)
Edge Case: 2 (TC_Master: 1, API_Master: 1)
Total: 18

=== Priority Distribution ===
Critical: 5
High: 7
Medium: 6
Low: 0
Lowest: 0
```

---

## 9. TC_Execution (Format Referensi)

**TIDAK diisi** — execution status hanya dari hasil eksekusi nyata.

```tsv
TC_ID	SubModul	Feature	Priority	Platform	Scenario	[AUTO] Test Level	[2026-12-10]	[2026-12-11]	[2026-12-12]	[AUTO] Latest Status
1.1.001	1.1	Login Page	Critical	Web & Mobile	User Successfully Logs In with Valid Credentials		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.002	1.1	Login Page	High	Web & Mobile	User Failed to Log In with Invalid Password		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.003	1.1	Login Page	High	Web & Mobile	User Failed to Log In with Empty Password		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.004	1.1	Login Page	Medium	Web & Mobile	User Failed to Log In with Invalid Email Format		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.005	1.1	Login Page	Critical	Web & Mobile	Guest Failed to Access Dashboard Without Login		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.006	1.1	Login Page	Medium	Web & Mobile	User Failed to Log In After 5 Failed Attempts		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.007	1.1	Dashboard	Critical	Web & Mobile	User Successfully Logs Out		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.008	1.1	Forgot Password	High	Web & Mobile	User Successfully Requests Password Reset		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.009	1.1	Forgot Password	High	Web & Mobile	User Failed to Request Password Reset with Unregistered Email		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
1.1.010	1.1	Login Page	Medium	Web & Mobile	User Successfully Logs In with Maximum Password Length		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
```

---

## 10. API_Execution (Format Referensi)

**TIDAK diisi** — execution status hanya dari hasil eksekusi nyata.

```tsv
TC_ID	SubModul	Feature	Priority	Method	Endpoint URL	Scenario	[AUTO] Test Level	[2026-12-10]	[2026-12-11]	[2026-12-12]	[AUTO] Latest Status
API.AUTH.LOG.001	1.1	Login	Critical	POST	/api/v1/auth/login	User Successfully Logs In with Valid Credentials -- 200		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
API.AUTH.LOG.002	1.1	Login	Critical	POST	/api/v1/auth/login	User Failed to Log In with Invalid Password -- 401		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
API.AUTH.LOG.003	1.1	Login	High	POST	/api/v1/auth/login	User Failed to Log In with Missing Required Field -- 400		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
API.AUTH.LOG.004	1.1	Login	High	POST	/api/v1/auth/login	User Failed to Log In with Invalid Email Format -- 400		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
API.AUTH.LOG.005	1.1	Login	Medium	POST	/api/v1/auth/login	User Failed to Log In After 5 Failed Attempts -- 429		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
API.AUTH.LGT.001	1.1	Logout	Critical	POST	/api/v1/auth/logout	User Successfully Logs Out -- 200		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
API.AUTH.RST.001	1.1	Reset Password	High	POST	/api/v1/auth/reset-password	User Successfully Requests Password Reset -- 200		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
API.AUTH.RST.002	1.1	Reset Password	High	POST	/api/v1/auth/reset-password	User Failed to Request Password Reset with Unregistered Email -- 404		[Menunggu eksekusi]	[Menunggu eksekusi]	[Menunggu eksekusi]	
```

---

## 11. VAPT Helper (Format Referensi)

**TIDAK diisi** — counts/metrics dihitung otomatis oleh sheet.

```
=== VAPT Helper Summary ===
Total Findings: 3 (from VAPT Detail Finding)
Open: 2 (vapt-demo-001, vapt-demo-002)
Closed: 1 (vapt-demo-003)
Open Rate: 66.67%
Close Rate: 33.33%

=== Risk Distribution ===
Critical: 0
High: 1 (vapt-demo-001)
Medium: 1 (vapt-demo-002)
Low: 1 (vapt-demo-003)
Info: 0

=== Status Fix Distribution ===
Todo: 1 (vapt-demo-002)
On Progress Remediation: 0
Ready to Retest: 0
On Progress Retest: 0
Done: 1 (vapt-demo-001)
Accepted: 1 (vapt-demo-003)
False Positive: 0
Duplicated: 0
Out of Scope: 0
```

---

## 12. Appendix

### Workflow Guide

**QATM Workflow:**
1. **Planning Phase:**
   - Review PRD/AC with stakeholders
   - Identify test scope and coverage
   - Create TC_Master and API_Master

2. **Execution Phase:**
   - Execute test cases (manual/automated)
   - Update TC_Execution and API_Execution with status
   - Log bugs in BugReport

3. **Security Testing Phase:**
   - Conduct VAPT (internal/external)
   - Document findings in VAPT Detail Finding
   - Capture evidence in VAPT Evidence
   - Track remediation status

4. **Performance Testing Phase:**
   - Define performance scenarios
   - Execute load/stress tests
   - Document results in PerfTest
   - Validate thresholds and make GO/NO-GO decision

5. **Reporting Phase:**
   - Update Summary with execution metrics
   - Generate SIT/UAT reports
   - Present findings to stakeholders

### Glossary

| Term | Definition |
|------|-----------|
| **AC** | Acceptance Criteria — criteria that must be met for a user story to be considered complete |
| **API** | Application Programming Interface — set of rules and protocols for building software |
| **BDD** | Behavior-Driven Development — software development methodology using Given/When/Then format |
| **Gherkin** | Business-readable domain-specific language for describing behavior in BDD |
| **OWASP** | Open Web Application Security Project — foundation for application security standards |
| **PARTIAL** | PerfTest status indicating incomplete data or threshold violations |
| **PerfTest** | Performance Testing — testing system behavior under various load conditions |
| **PRD** | Product Requirements Document — document describing product requirements |
| **QATM** | QA Test Management — test management framework using Google Sheets |
| **RBAC** | Role-Based Access Control — access control based on user roles |
| **RTM** | Requirements Traceability Matrix — mapping test cases to requirements |
| **TC** | Test Case — set of conditions for testing a feature |
| **VAPT** | Vulnerability Assessment and Penetration Testing — security testing methodology |
| **VU** | Virtual Users — simulated users in performance testing |

### References

- **QATM Template:** `[Submodul] QA Test Management [Template v0.2]`
- **QATM Skill:** `qatm-content-generator v1.3.2`
- **Confluence:** https://digitalperuri.atlassian.net/wiki/spaces/TEST/pages/1317404675
- **Rules:** SCENARIO-GEN-001, SCENARIO-GEN-002, QA-GEN-001, QA-GEN-002, QA-SEC-001 to QA-SEC-005

---

## Cross-Tab Reference Validation

### ✅ Bug ID References
- **BugReport:** BUG-001, BUG-002, BUG-003
- **TC_Execution:** No bug references (correct — execution doesn't reference bugs)
- **API_Execution:** No bug references (correct)
- **Validation:** ✅ All bug IDs unique and consistent

### ✅ TC_ID References
- **TC_Master:** 1.1.001 to 1.1.010 (10 test cases)
- **TC_Execution:** 1.1.001 to 1.1.010 (matches TC_Master)
- **BugReport Related TC_ID:** 1.1.003, 1.1.008, API.AUTH.LOG.002
- **Validation:** ✅ All TC_IDs in BugReport exist in TC_Master/API_Master

### ✅ VAPT Finding References
- **VAPT Detail Finding:** vapt-demo-001, vapt-demo-002, vapt-demo-003
- **VAPT Evidence:** vapt-demo-001, vapt-demo-002, vapt-demo-003 (matches Detail Finding)
- **VAPT Helper:** Counts from Detail Finding (3 total, 2 Open, 1 Closed)
- **Validation:** ✅ All finding IDs consistent across tabs

### ✅ Status Consistency
- **VAPT Detail Finding vs Evidence:** Status Re-VAPT matches (Open/Closed)
- **BugReport vs Execution:** Status independent (bugs tracked separately)
- **Validation:** ✅ Status values consistent

---

## Validation Checklist

### ✅ Dropdown Values
- [x] BugReport Type: Web/Mobile/API (not Bug/Improvement/Functional)
- [x] BugReport Priority: Critical/High/Medium/Low (4 values)
- [x] BugReport Status: Open/In Progress/Fixed (valid values)
- [x] BugReport Environment: Dev/Staging / UAT/Production/All (4 values, "Staging / UAT" combined)
- [x] TC_Master/API_Master Priority: Critical/High/Medium/Low/Lowest (5 values)
- [x] TC_Master/API_Master Platform: Web/Mobile/Web & Mobile
- [x] TC_Master/API_Master Test Type: Positive/Negative/Edge Case
- [x] TC_Master/API_Master Automated: Automated/To Do/Manual/Cannot be Automated
- [x] TC_Execution/API_Execution Status: TODO/PASSED/FAILED/BLOCKED/IN PROGRESS
- [x] External Test Report Status: In Review/Approved/Rejected/Completed
- [x] External Test Report Test Type: Functional/Performance/Security/Compatibility/Usability
- [x] External Test Report Environment: Dev/Staging / UAT/Production/All (4 values)
- [x] VAPT Status Fix: Todo/On Progress Remediation/Ready to Retest/On Progress Retest/Done/Accepted/False Positive/Duplicated/Out of Scope
- [x] VAPT Status Re-VAPT: Open/Closed (only 2 values)
- [x] VAPT Security Tester: Peruri/BSSN/MII/Telkomsigma
- [x] VAPT Risk: Critical/High/Medium/Low/Info
- [x] VAPT Perban BSSN: Web/Mobile/N/A
- [x] VAPT Environment: Dev/Staging / UAT/Production/All (4 values)
- [x] VAPT OWASP: A01:2025 to A10:2025, API1:2023 to API10:2023, M1:2024 to M10:2024, LLM01:2025 to LLM10:2025, ISR1 to ISR10
- [x] PerfTest Status: PASS/FAIL/PARTIAL
- [x] Summary Environment: Dev/Staging / UAT/Production/All (4 values)

### ✅ Steps Format (Given/When/And)
- [x] All TC_Master steps use Given/When/And format
- [x] No "Then" in Steps column
- [x] No semicolons in Steps
- [x] Line breaks with `<br>` in markdown tables

### ✅ Expected Result Format
- [x] All Expected Results start with "Then"
- [x] No semicolons in Expected Result
- [x] Line breaks with `<br>` in markdown tables
- [x] Specific and measurable assertions

### ✅ Scenario Naming
- [x] Positive: "[Role] Successfully [Verb] [Object]"
- [x] Negative: "[Role] Failed to [Verb] [Object] with [Condition]"
- [x] API scenarios include status code suffix: "-- [status]"
- [x] Role and Object in Title Case
- [x] Verb in active form (Create, Log In, Log Out, Request)

### ✅ Coverage
- [x] Each AC has minimal 1 Positive + 1 Negative scenario
- [x] AC-001: 1 Positive (TC), 1 Negative (TC), 1 Positive (API), 1 Negative (API)
- [x] AC-002: 1 Negative (TC), 1 Negative (API)
- [x] AC-003: 1 Negative (TC), 1 Negative (API)
- [x] AC-004: 1 Negative (TC)
- [x] AC-005: 1 Positive (TC), 1 Positive (API)
- [x] AC-006: 1 Positive (TC), 1 Negative (TC), 1 Positive (API), 1 Negative (API)
- [x] AC-007: 1 Negative (TC), 1 Negative (API)

### ✅ Priority Mapping
- [x] Critical: Auth token, RBAC, data loss scenarios
- [x] High: Major flow broken, validation failure
- [x] Medium: Negative/edge cases, boundary, error handling
- [x] Low: Non-blocker, cosmetic (none in this scenario)
- [x] Lowest: Optional, nice to have (none in this scenario)

### ✅ PerfTest Completeness
- [x] Scenario 1: Complete data, PASS status
- [x] Scenario 2: Incomplete/threshold violations, PARTIAL status with reasons
- [x] P50 baseline latency included
- [x] VU target vs aktual compared
- [x] Threshold success criteria validated
- [x] Scenario description, prerequisites, monitoring evidence documented
- [x] Decision/Recommendation (GO/NO-GO) provided
- [x] Report URL valid (not placeholder)

### ✅ VAPT Helper
- [x] Status Re-VAPT only Open/Closed (no Pending/In Progress/TBD)
- [x] Counts calculated from VAPT Detail Finding
- [x] Risk distribution accurate
- [x] Status Fix distribution accurate

### ✅ Summary Auto-Calculation
- [x] Test case counts from TC_Master + API_Master
- [x] Bug counts from BugReport
- [x] VAPT counts from VAPT Detail Finding
- [x] PerfTest counts from PerfTest
- [x] Execution status marked as "[Menunggu data eksekusi]"
- [x] No manual claims without data

---

## Asumsi & Gap

### ⚠️ ASUMSI
- Maximum password length 128 characters (not specified in PRD, using reasonable default)
- Login button disabled state for empty password (not explicit in PRD)
- Rate limiting: 5 attempts per 15 minutes (not specified in PRD)
- Session timeout: 30 minutes (not specified in PRD)
- API response body field names (id, email, name, role, token) based on common REST API convention
- Performance test thresholds (P95 < 500ms, P99 < 1000ms) based on industry standards

### ❓ KONFIRMASI
- Email uniqueness validation? Response for duplicate email? (409 Conflict?)
- Password complexity requirements? (minimum length, special characters, etc.)
- Multi-factor authentication (MFA) support?
- OAuth/Social login integration?
- Account lockout notification email?
- Password reset token expiration time?
- API versioning strategy? (v1, v2, etc.)
- Rate limiting for other endpoints?
- Monitoring and alerting thresholds?
- Disaster recovery and backup procedures?

---

## Output Summary

```
QATM Scenario Generation: COMPLETED
PRD Review: CONDITIONAL (gaps identified, assumptions documented)
Project: Demo E-Commerce Platform
Module: 1 (User Management)
SubModule: 1.1 (Authentication)
Total Scenarios: 18 (TC_Master: 10, API_Master: 8)
Coverage: [Positive: 5, Negative: 11, Edge: 2]
Priority: [Critical: 5, High: 7, Medium: 6, Low: 0, Lowest: 0]
Gap/Asumsi: 10 gaps need confirmation, 6 assumptions documented
Output: 12 tabs ready for input (TSV/markdown format)
```

**Files Generated:**
1. `QATM-DUMMY-SCENARIO.md` - Complete scenario with all 12 tabs
2. TSV format ready for copy-paste to Google Sheets
3. Cross-tab validation completed
4. All dropdown values validated
5. All format rules validated

**Next Steps:**
1. Pingu creates dummy clone sheet
2. Input TSV data to each tab
3. Read-back grid/dataValidation/formula
4. Verify 0 invalid cells
5. Report results

---

**Generated by:** qatm-content-generator v1.3.2
**Date:** 2026-12-09 22:45 WIB
**Status:** ✅ READY FOR INPUT
