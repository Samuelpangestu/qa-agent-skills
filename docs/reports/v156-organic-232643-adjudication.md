# v1.5.6 organic adjudication — run 232643 (16 Dec 2026, 23:26 WIB)

Scheduled run `scheduled-task:f406bd99` under new binding `mcp:f2ee8f00-18e1-459a-9273-a562a83a259d` (rebound this cycle from exhausted thread `f6e5f97e`). Mandatory batch (`v156_monitor_batch.py`) executed first; inventory `docs/reports/v156-monitor-232643.json`, report `docs/outbox/SCORECARD-V156-MONITOR-16DEC2026-232643.md`.

Batch flagged 4 MRs `eligible; adjudication required` (exact v1.5.6 rules_ref, full-40 SHA = current live head): `501!685`, `501!679`, `501!678`, `281!458`.

## Already covered — no new evidence this cycle

- **501!678** live head `722ac2a3...` — identical to the head already audited in `docs/reports/mr678-722ac2a3/` (NO-GO, F01/F05). No re-adjudication performed; nothing new to add.
- **501!679** live head `7bf3951e...` — identical to the head already audited in `docs/reports/mr679-7bf3951e/` (NO-GO, F01/F03/F04). No re-adjudication performed.

## New evidence — 501!685 (note 91038, head `93261146`)

Not a tag-only reshuffle: live diff adds 2 brand-new Playwright specs (`HOME.003` negative credential test, `HOME.012` join-via-direct-link). Verified both of the AI review's 2 SUGGESTION findings directly against the diff:

| # | Rule | File:line cited | Verified against diff | Verdict |
|---|------|------------------|------------------------|---------|
| 1 | CORE-PRINCIPLE/R1 (no meeting cleanup) | `user-successfully-joins-meeting-via-direct-link.spec.ts:65` | `finally { await guestContext.close(); }` at line 65-67 only closes the guest browser context; no "Akhiri" step ends the meeting itself, matching the described orphaned-data risk exactly | **TP** |
| 2 | PLAYWRIGHT (avoid `..` parent traversal) | same file, line 28 | `await page.locator("#room-url-display").locator("..").getByRole("button").click();` at line 28 — exact match | **TP** |

0 BLOCKER, 0 WARNING in this note; 2/2 SUGGESTION confirmed TP; 0 FP; 0 hallucination; no missed BLOCKER observed in the 2-file diff reviewed.

## New evidence — 281!458 (note 91161, head `d0fefb93`) — PARTIAL, large MR

API test MR: 37 files, 102 new Cucumber scenarios (INAgov KMS). AI review counted 13 BLOCKER + 3 WARNING + 113 SUGGESTION. Given the size, this cycle verified the two higher-severity bands plus a 2-item spot-check of SUGGESTION; **the remaining ~111 SUGGESTION findings were not individually verified this cycle** — flagged below for a dedicated follow-up, not claimed clean or dirty.

### BLOCKER (13/13 reviewed — same underlying pattern, verified at source)

`[SECURITY] SQL Injection via String Concatenation` (R26), repeated identically across 3 step classes' test-data cleanup helpers (`KmsKnowledgeAuthoringSteps.java:365-368`, `KmsKnowledgeReviewSteps.java:540-543`, `KmsKnowledgeSupportingSteps.java:582-585`). Verified exact source at the authoring-class instance:
```java
String escaped = id.replace("'", "''");
DatabaseManager.executeUpdate("DELETE FROM kms_review_logs WHERE knowledge_id = '" + escaped + "'");
```
Matches the finding's own citation ("id divalidasi sebagai UUID via regex, namun R26 menyatakan validasi UUID saja tidak cukup; parameterized query wajib") exactly — regex-validated but still string-concatenated SQL. **13/13 TP** (1 consolidated summary + 12 per-line R26 evidence items, all the same code smell copy-pasted 3×4 lines). No credential/secret values were read or recorded — only query-shape code was inspected.

### WARNING (3/3 reviewed)

| # | Rule | File:line | Verified | Verdict |
|---|------|-----------|----------|---------|
| 1 | CODE-QUALITY (inconsistent `requireLastObject` status check) | `KmsKnowledgeAuthoringSteps.java:558` | Source confirms this `requireLastObject` parses the response body without checking `response.statusCode()`, unlike the finding's claimed sibling implementations | **TP** |
| 2 | R10-URL hardcoded URL (`youtube.com/watch?v=...`) | `KmsKnowledgeSupportingSteps.java:66` | Source: `YOUTUBE_URL` constant is test **input data** for a "validate supported video URL" feature (`clientValidatesSupportedYouTubeVideoUrl`), not an infra/service base URL — the same file correctly uses `{BASE_URL_INAGOV_BACKOFFICE}` templating for actual endpoints (`LOGIN_PATH`), showing the author does use config placeholders where it matters | **Likely FP** — R10-URL's env-config rationale doesn't fit a literal domain-under-test value |
| 3 | R10-URL hardcoded URL (`vimeo.com/123456789`) | same file, line 103 | Same pattern: literal value for `clientValidatesUnsupportedVideoUrl` (negative case, asserting an unsupported domain is rejected) | **Likely FP**, same reasoning as #2 |

### SUGGESTION — 2/113 spot-checked (not representative of the full 113)

| # | Rule | File:line | Verified | Verdict |
|---|------|-----------|----------|---------|
| 1 | R9 missing `@Step` annotation | `KmsKnowledgeAuthoringSteps.java:67` | `public void clientChecksKnowledgeTitleForNewTitle()` has `@When` but no `@Step` — matches | **TP** |
| 2 | CODE-QUALITY no-op `encode()` | `KmsKnowledgeAuthoringSteps.java:~538` | `private String encode(String value) { /* comment */ return value; }` — confirmed no-op | **TP** |

**Remaining 111 SUGGESTION findings: not verified this cycle.** This MR alone (119 total findings) is large enough that it could materially move the organic sample toward the n≥50 threshold once fully adjudicated, but rushing all 113 line-by-line checks in one pass risks sloppy verification — left as the top candidate for the next dedicated audit pass.

## Cycle totals (verified-against-source only)

- **501!685:** 2/2 SUGGESTION TP, 0 FP, 0 missed BLOCKER observed.
- **281!458 (partial):** 13/13 BLOCKER TP, 1/3 WARNING TP + 2/3 WARNING likely-FP, 2/2 spot-checked SUGGESTION TP. 111 SUGGESTION unverified (not counted either way).
- **Combined verified this cycle: 18 findings cross-checked against source** (16 TP, 2 likely-FP, 0 hallucination, 0 confirmed-missed BLOCKER in the diffs read). This is incremental organic evidence, not a final sample — still short of the n≥50 threshold for a final gate verdict, and does not by itself change any release decision.

## No action beyond read-only review

Both MRs were read via GET-only GitLab API (notes, diffs, raw file content). No comment posted, no MR state changed, no rerun triggered, no tag/pin/release touched, no credentials/OTP/token values read or recorded. HariBahagia untouched. 281!466 untouched.

## Batas / what this does NOT prove

- No GO claim. Precision/detection/severity/missed-BLOCKER/coverage/composite gates remain unmeasured in aggregate; this cycle only added verified point evidence for 2 MRs.
- 281!458's 111 unverified SUGGESTION findings are not assumed clean.
- !678/!679 NO-GO status is unchanged (same heads, no new notes to adjudicate).
