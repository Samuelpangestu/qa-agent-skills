# QA Web Automation Peruri — Business Test Readiness

**Date:** 2026-12-13
**Skill:** qa-web-automation-peruri (v1.0.0, P0)
**Status:** READINESS CHECKLIST — not executed, not PASS
**Prepared by:** opencode (inadigital-pro)

---

## Objective

Document exactly what is needed before business tests can be executed for
qa-web-automation-peruri. No credentials, accounts, OTP, or passwords
requested from Samuel. Test accounts come via the Test Data sheet only.

---

## 1. Test Data Sheet — Required Variables

The following variables MUST be present in the internal Test Data sheet
(Google Sheets) before any business test can run. The skill's ENV pattern
requires these.

### 1.1 COTS (Pertamina)

| Variable (Sheet / CI/CD) | Variable (Spec Code) | Description | Provider |
|---------------------------|---------------------|-------------|----------|
| `ACCOUNT_STG_COTS_USERNAME_1` | `{ACCOUNT_COTS_USERNAME_1}` | Username for COTS Pertamina staging | Test Data sheet |
| `ACCOUNT_STG_COTS_PASSWORD` | `{ACCOUNT_COTS_PASSWORD}` | Password for COTS Pertamina staging | Test Data sheet |
| `BASE_URL_STG_COTS` | `{BASE_URL_COTS}` | Base URL for COTS staging | Test Data sheet / Infra |
| `ACCOUNT_PROD_COTS_USERNAME_1` | `{ACCOUNT_COTS_USERNAME_1}` | Username for COTS production | Test Data sheet |
| `ACCOUNT_PROD_COTS_PASSWORD` | `{ACCOUNT_COTS_PASSWORD}` | Password for COTS production | Test Data sheet |
| `BASE_URL_PROD_COTS` | `{BASE_URL_COTS}` | Base URL for COTS production | Test Data sheet / Infra |

### 1.2 DigiDoc

| Variable (Sheet / CI/CD) | Variable (Spec Code) | Description | Provider |
|---------------------------|---------------------|-------------|----------|
| `ACCOUNT_STG_DIGIDOC_EMAIL` | `{ACCOUNT_DIGIDOC_EMAIL}` | Email for DigiDoc staging | Test Data sheet |
| `ACCOUNT_STG_DIGIDOC_PASSWORD` | `{ACCOUNT_DIGIDOC_PASSWORD}` | Password for DigiDoc staging | Test Data sheet |
| `BASE_URL_STG_DIGIDOC` | `{BASE_URL_DIGIDOC}` | Base URL for DigiDoc staging | Test Data sheet / Infra |

### 1.3 Perisai

| Variable (Sheet / CI/CD) | Variable (Spec Code) | Description | Provider |
|---------------------------|---------------------|-------------|----------|
| `ACCOUNT_STG_PERISAI_USERNAME_ADMIN` | `{ACCOUNT_PERISAI_USERNAME_ADMIN}` | Admin username for Perisai staging | Test Data sheet |
| `ACCOUNT_STG_PERISAI_PASSWORD` | `{ACCOUNT_PERISAI_PASSWORD}` | Password for Perisai staging | Test Data sheet |
| `BASE_URL_STG_PERISAI` | `{BASE_URL_PERISAI}` | Base URL for Perisai staging | Test Data sheet / Infra |

### 1.4 Generic / Shared

| Variable (Sheet / CI/CD) | Description | Provider |
|---------------------------|-------------|----------|
| ENV prefix configuration | `STG` / `PROD` / `DEV` — which env to target | Samuel / Pingu |
| `.npmrc` GitHub Packages config | `@peruri-qa` registry token | Already configured |
| `.env` file (local) | Local overrides for ENV-prefixed variables | Dev setup |

---

## 2. Environment Access

| Resource | Status | Provider | Notes |
|----------|--------|----------|-------|
| `inadigital-web-test-automation-playwright` repo | ACCESSIBLE | Already cloned | Git access verified 2026-12-12 |
| `@peruri-qa/web-test-core` v2.47.2 | INSTALLED | GitHub Packages | `.npmrc` configured |
| COTS staging | NEEDS CONFIRMATION | Infra / Samuel | URL reachable from test machine? |
| DigiDoc staging | NEEDS CONFIRMATION | Infra / Samuel | URL reachable from test machine? |
| Perisai staging | NEEDS CONFIRMATION | Infra / Samuel | URL reachable from test machine? |
| VPN / network access | NEEDS CONFIRMATION | Infra | Required to reach staging? |
| CI/CD runner | AVAILABLE | GitLab CI | Pipeline #16863/#16864 verified |

---

## 3. Test Account Data — Per Module

### 3.1 COTS Pertamina Login

| Data Item | Value Source | Notes |
|-----------|-------------|-------|
| Username | `{ACCOUNT_COTS_USERNAME_1}` from sheet | Resolved by `resolveUtils` |
| Password | `{ACCOUNT_COTS_PASSWORD}` from sheet | Resolved by `resolveUtils` |
| Expected post-login URL | `/dashboard` or equivalent | Must be verified |
| Post-login element | Heading `Dashboard` or equivalent | Web-first assertion target |

### 3.2 DigiDoc OTP Verification

| Data Item | Value Source | Notes |
|-----------|-------------|-------|
| Email | `{ACCOUNT_DIGIDOC_EMAIL}` from sheet | Resolved by `resolveUtils` |
| Password | `{ACCOUNT_DIGIDOC_PASSWORD}` from sheet | Resolved by `resolveUtils` |
| OTP source | Email inbox / helper | Reuse existing OTP helper in repo |
| Mailbox baseline | Before triggering email | Exclude old messages |

### 3.3 Perisai Admin

| Data Item | Value Source | Notes |
|-----------|-------------|-------|
| Admin username | `{ACCOUNT_PERISAI_USERNAME_ADMIN}` from sheet | Resolved by `resolveUtils` |
| Password | `{ACCOUNT_PERISAI_PASSWORD}` from sheet | Resolved by `resolveUtils` |

---

## 4. Existing Specs — Pre-Flight Checklist

Before running business tests, these repo-wide blockers must be addressed
(not skill-related, but affect business test execution):

| # | Blocker Type | Count | Resolution | Owner |
|---|-------------|-------|------------|-------|
| 1 | Missing feature tag (TC ID present, no `@feature`) | 18 | Add `@feature` tag before TC ID in title | Spec authors |
| 2 | Naming violation | 1 | Fix spec name to follow pattern | Spec authors |
| 3 | Excessive `.nth()` usage | 61 (warning) | Replace with `getByRole`/`getByTestId`/`filter()` | Spec authors |

**Note:** These 19 blocking errors prevent `speed check` from passing on
existing specs. They are repo-wide, not introduced by this skill.

---

## 5. Business Test Scenarios — Candidate List

### 5.1 Priority: High (Core Flows)

| # | Scenario | Module | TC ID (if exists) | Test Data Needed |
|---|----------|--------|-------------------|------------------|
| 1 | Login successful | cots/pertamina | TC-LOGIN-001 | COTS account + URL |
| 2 | Login failed — wrong password | cots/pertamina | TC-LOGIN-002 | COTS account + URL |
| 3 | Login failed — empty fields | cots/pertamina | TC-LOGIN-003 | COTS URL only |
| 4 | OTP verification | digidoc/digidoc2 | HCDPN.013 | DigiDoc account + email access |
| 5 | OTP expired / invalid | digidoc/digidoc2 | — | DigiDoc account + email access |

### 5.2 Priority: Medium (Extended)

| # | Scenario | Module | Test Data Needed |
|---|----------|--------|------------------|
| 6 | Dashboard navigation post-login | cots/pertamina | COTS account |
| 7 | Logout flow | cots/pertamina | COTS account |
| 8 | Session timeout | cots/pertamina | COTS account |
| 9 | Perisai admin login | perisai | Perisai admin account |
| 10 | Perisai admin CRUD | perisai | Perisai admin account |

### 5.3 Priority: Low (Edge/Regression)

| # | Scenario | Module | Test Data Needed |
|---|----------|--------|------------------|
| 11 | Concurrent sessions | cots/pertamina | 2 COTS accounts |
| 12 | Browser back button after logout | cots/pertamina | COTS account |
| 13 | Refresh token expiry | cots/pertamina | COTS account |

---

## 6. Regression Test Scope

Once core flows pass, regression should cover:

1. **All existing 867 specs** in `tests/speed/` (after fixing 19 blockers)
2. **All modules with Speed tests**: COTS, DigiDoc, Perisai, and any others
3. **Cross-browser**: Chromium (default), Firefox, WebKit (if configured)
4. **Both environments**: staging first, then production (if approved)

---

## 7. Execution Prerequisites (Step-by-Step)

```bash
# 1. Ensure repo is up to date
cd /path/to/inadigital-web-test-automation-playwright
git pull origin main

# 2. Install dependencies
npm install

# 3. Verify toolchain
npm run speed -- doctor

# 4. Check standards (will show 19 existing blockers)
npm run speed -- check

# 5. Run dummy test (confirm env works)
# Create tests/speed/inadigital/dummy/dummy/dummy/dummy-check.spec.ts
npm run speed -- run tests/speed/inadigital/dummy/dummy/dummy/dummy-check.spec.ts

# 6. Run individual business test
npm run speed -- run tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts
```

---

## 8. Dependencies — Who Provides What

| Item | Provider | Status |
|------|----------|--------|
| Test Data sheet (accounts) | QA Lead / Test Data team | NEEDS CONFIRMATION |
| Staging URL reachability | Infra / DevOps | NEEDS CONFIRMATION |
| VPN access (if needed) | Infra | NEEDS CONFIRMATION |
| Feature tag fixes (19 blockers) | Spec authors / QA team | NEEDS ACTION |
| OTP mailbox helper | Already exists in repo | AVAILABLE |
| GitLab CI runner | Already configured | AVAILABLE |
| `.npmrc` GitHub Packages | Already configured | AVAILABLE |
| Repo access | Already cloned | AVAILABLE |

---

## 9. What Is NOT Needed (Do Not Request)

- **Accounts, usernames, passwords, OTP codes** — these come from the Test
  Data sheet, not from Samuel or any individual
- **New environment setup** — staging already exists, just needs URL
  confirmation
- **New tooling** — Playwright, Speed CLI, `@peruri-qa/web-test-core` all
  verified working
- **New repo access** — already cloned and verified

---

## 10. Decision Gates (Needs Samuel / Pingu)

| Decision | Why | Who |
|----------|-----|-----|
| Which environment to target first? (STG vs PROD) | Risk management | Samuel / Pingu |
| Which modules to test first? (COTS / DigiDoc / Perisai) | Priority | Samuel / Pingu |
| Is staging URL reachable from test machine? | Technical | Samuel / Pingu → Infra |
| Should we fix 19 existing blockers before or after business test? | Workflow | Samuel / Pingu |
| Approval to run against production? | Risk management | Samuel / Pingu |

---

## 11. Readiness Verdict

**Current State:** NOT READY for business test execution.

**Missing:**
1. Test Data sheet with account variables (Section 1)
2. Staging environment URL confirmation (Section 2)
3. Decision on priority module and environment (Section 10)

**Ready:**
- Toolchain: `speed doctor` + `speed check` + `speed run` all verified
- Dummy test: passes end-to-end (5.7s)
- Skill docs: complete, verified via review.py (0 BLOCKER)
- Example spec: compliant template available

**Next Action:** Samuel / Pingu confirms Test Data sheet availability and
staging access. No credentials needed from Samuel — just confirmation that
the sheet exists and staging URLs are reachable.

---

*Document prepared 2026-12-13. No PASS claimed. No credentials requested.*
