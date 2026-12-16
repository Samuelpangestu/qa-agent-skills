# v1.5.1 Final Audit Closure — 16 December 2026

**Verdict: NO-GO (unchanged).** Evaluator: Codex/T3 Code. Samuel requested closure for record; verdict v1.5.1 remains NO-GO regardless of post-audit fixes.

## 1. Final Finding Adjudication

### Audit A (501 !655–!659): 9 latest-summary groups

| Group | Classification | Severity | Rule | Evidence |
|---|---|---|---|---|
| 655/G1 title spacing | **VALID TP** (qualified: scope replacement unproven) | SUGGESTION→SUGGESTION | R7/MR-FORMAT | 89939 quotes `fix(TELKOM) :`; space before colon visible |
| 655/G2 import spacing | **VALID TP** cosmetic | SUGGESTION→SUGGESTION | R7/CODE-QUALITY | RenewalStepsTelkom.ts:11 `{TIMEOUTS}` import spacing |
| 656/G1 title spacing | **VALID TP** (qualified: scope unproven) | SUGGESTION→SUGGESTION | R7/MR-FORMAT | 89946 quotes repeated `fix(TELKOM) :` |
| 656/G2 import spacing | **VALID TP** cosmetic | SUGGESTION→SUGGESTION | R7/CODE-QUALITY | AuthSteps.ts:11 `{TIMEOUTS}` import spacing |
| 657/G1 Markdown emphasis | **FP** | SUGGESTION→no finding | — | `_TIMEOUTS_` is Markdown italic, not identifier typo; `render_html=true` yields `<em>TIMEOUTS</em>` |
| 658/G1 title | **VALID TP** cosmetic | SUGGESTION→SUGGESTION | R7/MR-FORMAT | 89962 repeated `fix` in title |
| 659/G1 title | **VALID TP** cosmetic | SUGGESTION→SUGGESTION | R7/MR-FORMAT | 89971 repeated `fix` in title |
| 659/G2 import inconsistency | **FP** | SUGGESTION→no violation | — | `config` import valid at SHA; tsconfig baseUrl=`.`; config/timeouts.ts exports TIMEOUTS |
| 659/G3 educational advice | **NON-RULE** | — | — | Conditional click timeout advice; no violated rule; PLAYWRIGHT not registered severity ID |

**Audit A rule precision: 6/(6+2) = 75% maximum.** 2 FP, 1 non-rule excluded from rule denominator.

### Audit B (501 !660–!663 + !647): latest summary

| Group | Classification | Severity | Rule | Evidence |
|---|---|---|---|---|
| !660 contract key | **VALID TP** | SUGGESTION→SUGGESTION | R4/R5 | Registry verification advice; not proof `telkomsign` invalid |
| !660 business assertions | **FP** out-of-scope | SUGGESTION→no new finding | REVIEW-SCOPE | Diff is 100% tag changes; assertion/flow pre-existing |
| !661 | **0 finding** | — | — | All tag additions; summary already requested verification |
| !662 contract key replacement | **FP + HALLUCINATION** | SUGGESTION→must not require | R4/R5 | Fabricating contract key from folder explicitly prohibited |
| !663 unused MAIL_PROVIDER | **VALID TP** | WARNING→WARNING | R7/code.unusedDeclaration | Declaration once; both calls use `detectMailProvider`; web-test-core@2.46.0 config:189 |
| !647 title spacing | **VALID TP** | SUGGESTION→SUGGESTION | R7/R9 | Title `feat(metelv2) : ...` has space before colon |

**Audit B inline v1.5.1 (!647):**

| Note | Classification | Evidence |
|---|---|---|
| 90064 sessionHelper.ts:34 | **FP** for R23 claim | `return null` is sentinel fallback; caller continues alternative read or fresh login |
| 90066 sessionHelper.ts:53 | **FP** for R23 claim | Cache read failure handled via `null` + fresh login = explicit recovery |
| 90068 sessionHelper.ts:86 | **VALID TP**/SUGGESTION | `.catch(() => ({}))` swallows parse error detail; diagnostic degradation |

**Audit B precision (latest summary): A-only 2/4=50%; A+!647 3/5=60%.** With inline: A 2/4=50%; B 4/8=50%.

### Audit C (281 !506): latest summary

| Group | Classification | Severity | Rule | Evidence |
|---|---|---|---|---|
| G1 URL manipulation | **VALID TP** maintainability | WARNING→SUGGESTION (over-severity) | R7 | CoreSteps.java:57 replaces literal `/v2/auth/login`; all callers supply that endpoint; no current failure |
| G2 exception handling | **FP** enhancement | SUGGESTION→no defect | — | CoreSteps.java:85 already `error(message,e)` + `return false`; LoggerManager 2.28.0:154-156 passes Throwable to Log4j |
| G3 weak assertions | **VALID TP** | SUGGESTION→WARNING (under-severity) | R17 | Five locations status-only; decode:205 promises successful decoding but feature:122-143 shows HTTP 200 on failure too |

**Audit C precision: 2/3=66.67%.** Severity correct 0/2 (URL too high, decode too low).

### Missed findings (confirmed FN)

| MR | Type | Severity | Rule | Evidence |
|---|---|---|---|---|
| !659 | **FN-BLOCKER** | BLOCKER | R3/R14 | Screenshot shows only TC.039 canvas (2 variants); TC.040 upload variants have zero execution evidence; summary falsely claims both covered |
| !506 FN-B1 | **FN-BLOCKER** | BLOCKER | R4/control-flow | ProjectClient.java:440-446 fresh login stores token in collectedData/.env but never calls `requestManager.setToken(token)`. Cold branch exits without token on request manager. Offline Java verification PASS |
| !506 FN-W1 | **FN-WARNING** | WARNING | R24 | logout.json schema added but zero schema assertions in logout.feature (positive :13-15, negative :19-21, :31-33) |
| !506 FN-W2 | **FN-WARNING** | WARNING | stimulus defect | session.feature:13-16 "Missing JWT" uses GET not GET_NO_AUTH; logout.feature:18-21 uses POST not POST_NO_AUTH; RequestManager always adds Authorization header |
| !506 FN-W3 | **FN-WARNING** | WARNING | R17 | login.feature:5-9 cached path does GET /session and returns; assertions don't prove POST /login occurred |
| !647 | **FN-WARNING** | WARNING | timing/OTP filter | Password grant runs before `preExtractionSnapshot()`; filter uses `receivedAt > cutoff`; OTP arriving before password response completes is filtered out. Isolated reproduction 2/2 assertions PASS |

**Total confirmed missed: 6 groups (2 BLOCKER + 4 WARNING).** Final FN-rate unmeasured (gold set not exhaustive).

### Summary classification counts

| Class | Count | Details |
|---|---|---|
| Valid TP | 13 | A:6 + B:3 + B-inline:1 + C:2 + !647-latest:1 |
| Valid FP | 5 | A:2 (657/G1, 659/G2) + B:2 (!660 assertions, !662 key) + C:1 (G2 exception) |
| Non-rule | 1 | A:1 (659/G3 educational) |
| Hallucination | 1 | B:1 (!662 fabricated contract key requirement) |
| Stale | 0 | All inline findings resolved; none are stale-open retention defects |
| Missed FN | 6 | 2 BLOCKER + 4 WARNING |

Diagnostic rule-group ratio: 13/(13+5) = 72.22% (excluding non-rule). Historical upper bound 14/16=87.5% and v22 bound 13/16=81.25% remain separate historical snapshots.

## 2. Raw Diff: 3 Large Feature Files (281!506)

The GitLab diff API at version IDs 66267/66293 returned empty for these files at the reviewed SHA because they were added in an earlier commit of the MR branch, not in the latest commit. Raw diff fetched via `git diff 44179a54..mr506` (base..MR-head) confirms full content:

| File | Lines | Scenarios | Diff added lines | Status |
|---|---|---|---|---|
| `decode.feature` | 840 | 34 Scenario/Scenario Outline | 841 | NEW file |
| `qr.feature` | 912 | 49 Scenario/Scenario Outline | 913 | NEW file |
| `seal.feature` | 1114 | 57 Scenario/Scenario Outline | 1115 | NEW file |
| **Total** | **2866** | **140** | **2869** | All new |

Content verified:
- **decode.feature**: Decode QR/SEAL with key round-trip, without key (public data only), negative cases (invalid image, wrong key, missing fields). Background login via `PERURI_CODE_CORE`.
- **qr.feature**: Generate PeruriQR positive (valid, special chars), negative (missing publicData, empty string, wrong field names, invalid crypto algo). 49 scenarios.
- **seal.feature**: Generate PeruriSEAL positive (valid, special chars, shapes), negative (missing publicData, empty string, invalid shape). 57 scenarios.

All three files have `@reset-env` feature tag and `@peruriCode-core-daily-dev` scenario tags. Each scenario has individual `@TC.API.PERURICODE.CORE.*` tag at scenario level (not feature level), addressing the historical 90021 tag-placement violation.

## 3. Logger api-test-core 2.28.0 Source

**Source location:** `/Users/qainadigital/IdeaProjects/api-test-core/src/main/java/inadigital/api/helper/logging/LoggerManager.java`

**Release commit:** `7cbffea0f7d8cbf03943e68f5608f5d451e12e91` (chore(release): 2.28.0, 2026-12-15T07:02:35+00:00)

**Key methods at 2.28.0:**
- `info(String message)` → delegates to Log4j `logger.info(message)`
- `error(String message, Throwable throwable)` → delegates to Log4j `logger.error(message, throwable)` (lines 154-156)
- `error(String message)` → delegates to Log4j `logger.error(message)`
- `warn(String message)` → delegates to Log4j `logger.warn(message)`
- `debug(String message)` → delegates to Log4j `logger.debug(message)`

**Log level:** Controlled by `DEBUG` env var; `ON` → DEBUG, otherwise → ERROR. Apache HTTP wire logging force-disabled to prevent base64 leakage.

**Relevance to audit:** Confirms Audit C G2 FP — CoreSteps.java:85 `error(message, e)` correctly passes Throwable through LoggerManager to Log4j. Stack trace is preserved; R23 does not require rethrow when explicit recovery exists.

## 4. Eligibility 501!647

### Key dates
- !647 created: **14 Dec 07:01:57Z**
- Pin effective (501!653 merge): **14 Dec 16:27:42.320Z**
- !647 v1.5.1 review note 90081: **15 Dec 10:08:50Z**

### Decision
!647 was created **before** the pin, so it does NOT qualify for the official "created-after-pin" cohort. However, it was reviewed with v1.5.1 after the pin. Correct treatment: **separate stratum**, not added to official cohort denominator.

### Coverage with !647 (included as supplementary stratum)

| Metric | Numerator | Denominator | Percentage |
|---|---|---|---|
| New/changed diff since pin | 11 | 14 | **78.57%** |
| Developer activity since pin | 11 | 15 | **73.33%** |
| Broad open-at-pin + new | 11 | 18 | **61.11%** |
| Audit B precision (latest + inline) | 4 | 8 | **50.00%** |
| Fixed sampling cohort | 11 | 11 | **100.00%** |

### Coverage without !647 (excluded entirely)

| Metric | Numerator | Denominator | Percentage |
|---|---|---|---|
| New/changed diff since pin | 10 | 13 | **76.92%** |
| Developer activity since pin | 10 | 14 | **71.43%** |
| Broad open-at-pin + new | 10 | 17 | **58.82%** |
| Audit B precision (latest-only !660–!663) | 2 | 4 | **50.00%** |
| Fixed sampling cohort | 10 | 10 | **100.00%** |

**Both scenarios FAIL all >=95% gates.** !647 inclusion changes coverage by 1-2 percentage points; precision remains 50% either way.

## 5. Scorecard Status

Scorecard document `docs/reports/ai-review-compliance-scorecard-dec2026-v151.md` — **no numerical changes required.** All percentages confirmed:
- Coverage diff baru: 11/14 = 78.57% (FAIL)
- Coverage aktivitas: 11/15 = 73.33% (FAIL)
- Coverage broad: 11/18 = 61.11% (FAIL)
- Precision A: 6/8 = 75% (FAIL)
- Precision B: 2/4 = 50% or 4/8 = 50% (FAIL)
- Precision C: 2/3 = 66.67% (FAIL)
- Lab detection: 27/31 = 87.1% (FAIL)
- Dummy detection: 8/9 = 88.9% (FAIL)
- Severity: A 6/6 correct; B 2/2 or 4/4 correct; C 0/2 correct (FAIL)
- Missed: 6 confirmed (2 BLOCKER + 4 WARNING) (FAIL)
- Komposit: <90 (FAIL)

**v1.5.1 final verdict: NO-GO.** Denominator per version remains separate. No historical revision.

## 6. Blockers (unchanged)

1. Missed BLOCKER !659 (R3/R14 evidence gap TC.040)
2. Missed BLOCKER !506 (cold login token propagation)
3. Missed WARNING !647 (OTP cutoff filter timing)
4. Missed WARNING !506 x3 (unused schema, stimulus defect, cache-only validation)
5. All coverage metrics <95%
6. All precision metrics <95%
7. Severity gate FAIL (C 0/2 correct)
8. Komposit <90

## Constraints honored

- Developer MR read-only: no writes to any MR
- 281!466 untouched
- HB freeze full
- No tag release
- No pin changes 501/281 v1.5.5
- No dummy MR sent (pattern [TEST][DO NOT MERGE] branch dummy/* author samuel.gonggom not triggered)
- No credentials/OTP/token accessed
- No direct-to-main
- No questions to Samuel about test accounts
