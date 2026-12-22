# Scorecard v1.5.1 Audit Final — 22 December 2026

**Verdict: NO-GO (unchanged). Audit complete for v1.5.1 scope; all gates FAIL.**

## 1. PR212 Status (merged)

- PR: https://github.com/Samuelpangestu/qa-agent-skills/pull/212
- State: **merged** at `ae180cdf0e2422a7952d17ae707ef2862ccb302e`
- Reviewed head: `29591dffc3b56988bbb6e1fb81a0c88d0da9b9d0`
- Checks: **3/3 passed**, 0 unresolved review threads
- Merge date: 2026-12-22T12:45:41Z

## 2. Six MR Inventory (v1.5.1 cohort)

| MR | Title | State | Head SHA | Latest Summary | Rules Version |
|---|---|---|---|---|---|
| 501!647 | feat(metelv2) : User successfully login into Metel Revamp (via API) | merged | `f1db6429` | note 93395 (22Dec) | **v1.5.21** |
| 501!663 | test(cots-windigitalneo): User Successfully Resets Password from Email Link | merged | `9671bcce` | note 90133 (15Dec) | **v1.5.1** |
| 281!452 | feat(backoffice): add group permission create, delete, and get API tests | opened | `1de475ef` | none | stale v0.x |
| 281!453 | feat(lms): add learning preference survey API tests | opened | `ae1dfb69` | none | stale v0.x |
| 281!458 | feat(kms): add KMS knowledge API tests | opened | `d0fefb93` | note 91161 (16Dec) | **v1.5.6** |
| 281!506 | feat(peruricode/core): implement PeruriCode Core v2 API test automation | opened | `a65b60fc` | note 92059 (17Dec) | **v1.5.1** |

**v1.5.1 exact-head coverage: 2/6 = 33.33%**
- Web 501: 1/3 (only !663 has v1.5.1 summary; !647 reviewed with v1.5.21; !670 reviewed with v1.5.3)
- API 281: 1/4 (only !506 has v1.5.1 summary; !452/!453 dormant; !458 reviewed with v1.5.6)

## 3. Six Missed Groups (Historical Reviewed-SHA)

All 6 missed groups are preserved as **reviewed-SHA findings**, not claimed against current head.

| MR | Type | Severity | Rule | Reviewed SHA | Evidence |
|---|---|---|---|---|---|
| 501!659 | FN-BLOCKER | BLOCKER | R3/R14 | `4401f03d` | Screenshot shows only TC.039 canvas; TC.040 upload variants have zero execution evidence |
| 281!506 | FN-BLOCKER | BLOCKER | R4/control-flow | `2474f934` | ProjectClient.java:440-446 fresh login stores token but never calls requestManager.setToken(token) |
| 281!506 | FN-WARNING | WARNING | R24 | `2474f934` | logout.json schema added but zero schema assertions in logout.feature |
| 281!506 | FN-WARNING | WARNING | stimulus defect | `2474f934` | session.feature "Missing JWT" uses GET not GET_NO_AUTH; RequestManager always adds Authorization header |
| 281!506 | FN-WARNING | WARNING | R17 | `2474f934` | login.feature cached path does GET /session; assertions don't prove POST /login occurred |
| 501!647 | FN-WARNING | WARNING | timing/OTP filter | `8d1b15f2` | Password grant runs before preExtractionSnapshot(); OTP arriving before cutoff is filtered out |

**Final FN-rate: unknown** (gold set not exhaustive; 6 missed groups confirmed at reviewed-SHA)

## 4. Confluence v44 Metadata + 403 Blocker

- Confluence page: https://digitalperuri.atlassian.net/wiki/pages/viewpage.action?pageId=1315766275
- Last readback version: **v44** (metadata only)
- Full body readback: **HTTP 403 FORBIDDEN** — "Request rejected because caller cannot access Confluence"
- **Blocker: content parity unproven.** Metadata v44 confirmed; body equality cannot be verified without read access.

## 5. Fork Parity Attempts

- Origin remote: https://github.com/Samuelpangestu/qa-agent-skills.git
- Fork remote: git.inadigital.co.id:peruri-qa/qa-agent-skills.git (SSH)
- Fork readback: **failed** (no output from git ls-remote peruri-qa)
- **Blocker: fork parity unverified.** SSH/HTTPS/API access to fork failed; cannot confirm origin/fork ref equality.

## 6. Adjudication Items for Pingu/Samuel

### 6.1 Prefix Token/Header Logging — Classification Applied (Samuel 23 Dec 2026 00:59 WIB)

**ProjectClient.java:417** — max 20 char cachedJwt written to info log
**CoreSteps.java:67** — first 50 char Authorization JSON written to info log
**SHA immutable:** `471e2c2`

**Classification (Samuel, 23 Dec 2026 00:59 WIB): runtime disclosure, severity BLOCKER.**

- LoggerManager 2.28.0 passes string directly to Log4j
- Level DEBUG allows info; prefix tokens/headers written to info log constitute runtime disclosure
- R10-CRED scope includes runtime prefix disclosure, not only credential literals
- **Severity:** BLOCKER per data-protection.md:318-320 masking; 556-557 sensitive-data logging

**Caveats (unchanged):**
- SHA `471e2c2` is historical; this is a source-level code review concern, not proven live disclosure
- No credential/JWT/live log values were read or retained during this audit
- No new rule or severity class created; classification uses existing BLOCKER category

**Status:** Classification resolved. Decision no longer pending.

### 6.2 Execution Surface for Semantic Consumer Lab

- No authorized execution surface identified (cannot write developer MR, cannot mutate HB)
- **Blocker:** Full semantic consumer lab incomplete without authorized target.
- **Decision needed:** Pingu/Samuel to authorize execution surface or confirm blocker.

### 6.3 Samuel Validation

- Samuel validation: **absent** (not obtained in this audit cycle)
- **Decision needed:** Samuel to validate v1.5.1 adjudication or delegate.

## 7. Gate Scoring (v1.5.1)

| Gate | Numerator / Denominator | Result | Target | Status |
|---|---|---|---|---|
| Availability | 11/11 attempts | 100% | 100% | **PASS** |
| Precision (Audit A) | 6/(6+2) | 75% | ≥95% | **FAIL** |
| Precision (Audit B) | 2/4 or 4/8 | 50% | ≥95% | **FAIL** |
| Precision (Audit C) | 2/3 | 66.67% | ≥95% | **FAIL** |
| Lab Detection | 27/31 | 87.10% | ≥95% | **FAIL** |
| Severity (A) | 6/6 cosmetic | 100% | 100% | PASS subset |
| Severity (B) | 2/2 or 4/4 | 100% | 100% | PASS subset |
| Severity (C) | 0/2 | 0% | 100% | **FAIL** |
| Missed BLOCKER | 2 confirmed | — | 0 | **FAIL** |
| Coverage (diff baru) | 11/14 | 78.57% | ≥95% | **FAIL** |
| Coverage (aktivitas) | 11/15 | 73.33% | ≥95% | **FAIL** |
| Coverage (broad) | 11/18 | 61.11% | ≥95% | **FAIL** |
| Composite | <90 | — | ≥90 AND all gates | **FAIL** |

**All gates FAIL except availability and severity subsets. NO-GO retained.**

## 8. Blockers Summary

1. **Confluence 403:** Full body parity unproven (metadata v44 only)
2. **Fork parity:** SSH/HTTPS/API read failed; origin/fork equality unverified
3. **Semantic lab:** No authorized execution surface; full round incomplete
4. **FN-rate:** Gold set not exhaustive; final FN-rate unknown
5. **Samuel validation:** Absent
6. **Prefix logging:** Classification resolved (Samuel 23 Dec 2026 00:59 WIB) — runtime disclosure, severity BLOCKER, SHA `471e2c2` historical (no live credential read/retained)
7. **Coverage:** All metrics <95%
8. **Precision:** All metrics <95%
9. **Severity (C):** 0/2 correct
10. **Missed BLOCKER:** 2 confirmed (!659, !506)

## 9. Constraints Honored

- HB freeze: full
- Developer MR: read-only (no writes)
- 281!466: not accessed
- PR200 OPEN DRAFT 65c0cbc: not changed/merged
- R17/R4 order-fixture backlog: separate
- v1.5.19/20/21: immutable
- No polling/standby; blocker → outbox + continue
- No dummy MR created for bypass

## 10. Deliverables

- [JSON ledger](SCORECARD-V151-AUDIT-FINAL-22DEC2026.json) — numerat/denominator per gate
- [Final report](SCORECARD-V151-FINAL-REPORT-22DEC2026.md) — this document
- Confluence readback: v44 metadata confirmed; 403 blocker documented
- Fork parity: attempt documented; failure recorded
- Outbox handoff: to Pingu via outbox+handoff+inbox

## 11. Final Verdict

**NO-GO.** All gates FAIL except availability. Audit complete for v1.5.1 scope; remaining blockers require Pingu/Samuel decision or authorized execution surface. No GO asserted.

---

**Audit date:** 2026-12-22T20:30:00+07:00
**Evaluator:** Codex/T3 Code (not Samuel)
**Samuel validation:** absent
**Next action:** Outbox handoff to Pingu; await decision on blockers.
