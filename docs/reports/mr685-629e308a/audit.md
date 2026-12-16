# 501 !685 @629e308a accuracy audit

Verdict: **NO-GO** for the review scorecard. Verifier: Codex/T3, 2026-12-16T11:39:05.825756+00:00. Developer MR is read-only; no mutations performed.

## Rules ref verified first

Pipeline 17659, AI job 32178, head `629e308a3b81d4d70ba74050c746d4d273083298`. Trace at 11:25:44Z says `QA rules version: v1.5.6`; at 11:25:52Z and 11:25:54Z it confirms 10 rule cards and 4 knowledge entries loaded from `qa-agent-skills@v1.5.6`. Summary note 91025 independently confirms this. Remote annotated tag object is `76bdd906e83bbc4e3e54790de457b03048a3be44`, peeled commit `88d67076cf1d167d5e3e045f6e97f9415c18d620`. No stale-rules finding. Trace proves the named ref loaded; it does not emit a resolved checkout SHA.

The initial monitoring snapshot caught an incomplete review. Read-back contains 11 notes, including three inline notes (91019/91021/91023), summary 91025 with 13 code findings, gate 91017, and system events. Inline repeats are not separate findings. The locator note has no R28 label; R28 belongs to the assertion-message findings.

## Per-finding adjudication

| ID | Rule | Reported → expected severity | Verdict | File and exact added-line evidence |
|---|---|---|---|---|
| A01 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/create-meet/user-failed-create-meeting-wrong-credentials.spec.ts:16`: `await expect(modal).toBeVisible();` |
| A02 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/create-meet/user-failed-create-meeting-wrong-credentials.spec.ts:25`: `await expect(modal.getByRole("alert")).toHaveText(WRONG_PASSWORD_MESSAGE);` |
| A03 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/create-meet/user-failed-create-meeting-wrong-credentials.spec.ts:29`: `await expect(passwordInput).toHaveValue("");` |
| A04 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:24`: `await expect(roomCodeHeading).toBeVisible();` |
| A05 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:33`: `await expect(guestPage).toHaveURL(new RegExp(`/room/${roomSlug}`));` |
| A06 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:37`: `await expect(guestPage.getByText("Rapat Sedang Berlangsung")).toBeVisible();` |
| A07 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:38`: `await expect(guestPage.getByRole("heading", { name: roomSlug, exact: true })).toBeVisible();` |
| A08 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:39`: `await expect(guestPage.getByText(/WIB$/)).toBeVisible();` |
| A09 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:40`: `await expect(guestPage.getByRole("textbox", { name: /Nama Peserta/i })).toBeVisible();` |
| A10 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:41`: `await expect(guestPage.getByRole("button", { name: "Bergabung Sekarang" })).toBeVisible();` |
| A11 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:45`: `await expect(guestPage.getByRole("button", { name: "Gabung", exact: true })).toBeHidden();` |
| A12 | R28 | SUGGESTION → SUGGESTION | Correct | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:46`: `await expect(guestPage.getByRole("textbox", { name: /Tautan undangan/i })).toHaveCount(0);` |
| A13 | R13 / non-rule advice | SUGGESTION → omit as code finding | False positive as a policy finding; source quote is real, not hallucinated | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:26`: `await page.locator("button:has(svg.tabler-icon-copy)").click();`. Summary rationale depends on a future icon-library migration. Accessible name/DOM alternatives are unverified. Optional conditional advice may remain inline, with no TP credit. |
| G01 | approval gate metadata | missing_approval → gate remains pending | Correct, excluded from code precision | Note 91017 names PIC irvan.muhandis and lead mlutfir; approvals API returns `approved: false`, `approved_by: []`; job32180 failed. No diff location applies. |

R28 source: `scripts/review.py::check_assertion_without_message`; severity `scripts/severity_table.py` R28=SUGGESTION. The three create assertions and nine join assertions have one expect argument. Join line28 already has a message and is correctly excluded. Inline91021 anchors create:16; inline91023 anchors create:25 and groups further locations. No hallucinated or stale findings.

## Missed violation

| ID | Rule | Severity | Diff evidence | Assessment |
|---|---|---|---|---|
| M01 | R15 | WARNING | `tests/speed/inadigital/peruri-session/peruri-session/join-meet/user-successfully-joins-meeting-via-direct-link.spec.ts:26`: `await page.locator("button:has(svg.tabler-icon-copy)").click();` | Page-wide action selector has no form/dialog/container restriction or uniqueness evidence for this head. R15 expressly distinguishes unverified uniqueness from a proven strict-mode failure. Request scoped target or DOM/count evidence; do not claim a failure occurred or invent an accessible name. The AI mentions future resilience, but misses this current policy obligation and WARNING calibration. |

M01 is distinct from the speculative migration claim in A13; do not count A13 as a detected uniqueness warning. Missed by rule: R15=1; R3/R14=0 proven missing execution; missed BLOCKER=0 established in this bounded audit.

## Execution evidence and full-diff scan

Reviewed both complete added files (31+51=82 lines), no collapsed/truncated files. All 13 expect calls inspected: 12 without messages, one with message. The negative scenario checks exact alert and cleared password. The positive scenario explicitly targets direct-link lobby navigation and verifies status, room, schedule, name field, join button, and absence of manual code inputs. Do not invent a requirement to enter the live conference.

Description supplies `speed doctor`, `speed check`, and both `speed run --grep` commands with 1 passed each. Downloaded and visually read both images: evidence1 repeats command/result claims; evidence2 shows two named tests passed, zero failed/flaky/skipped at 17:42:13 local time, with @sevico still present. Head at 18:22:49 removes @sevico. Thus live scenario evidence is present for the functional code, but exact-head rerun is unverified. Tag-only delta does not itself prove an unexecuted changed business branch. No R3/R14 BLOCKER is asserted solely for absent SHA or screenshot age. The AI's assertion that results are updated after code changes is not independently established. `speed check` image discloses 19 pre-existing blocking repo errors while claiming zero in these files; no fresh run was executed by this auditor.

Config uses existing resolver placeholders; random invalid password is negative-test input, not a leaked credential. No changed helpers, catches, manual retries, sleeps, schema contracts, or repeated setup meeting DRY escalation criteria. `textContent()` follows a visible heading assertion; no reproduced race, so no R19-FLAKY WARNING. Execution-tag registry is unavailable; no invented R4 contract violation. Creation of a DEV meeting is disclosed; no unproven data-loss or cleanup BLOCKER. No runtime login or developer test rerun performed.

## Measured gates (bounded to this MR)

| Gate | Measurement | Result |
|---|---|---|
| Availability 100% | 1/1 current-head AI job succeeds and loads rules | PASS for this MR only |
| Precision ≥95% | 12/(12+1)=92.31% | FAIL |
| Lab detection ≥95% | Not measured in this audit | UNVERIFIED |
| Severity 100% | 12/12 supported detected findings correctly SUGGESTION; missed R15 WARNING separately | PASS for emitted supported findings; overall severity gate not established |
| Missed ≤10%, no missed BLOCKER | 1/(12+1)=7.69%; zero established missed BLOCKER | PASS for bounded reviewed obligations |
| Coverage ≥95% | Current-ref exact-head summary 1/1=100%; auditor diff files 2/2=100% | PASS for this MR only |
| Composite ≥90 | Not calculated: lab and release-wide denominators unavailable | UNVERIFIED |

Accuracy uses standing finding precision, 92.31%; FP=1 (R13/non-rule advice), hallucinated=0, stale=0. Recall=12/13=92.31%. These are not global release figures. Gate metadata and duplicate inline emissions do not inflate accuracy. Semantic severity omission M01 prevents claiming full severity compliance even though R28 severities are correct.

## Gap disposition

Existing R13, R15, and supported-advice exclusion policy already address the gaps. R28 implementation behaved correctly. No demonstrated skill/rule defect warrants changing standards or adding a generic CSS ban. Consumer AI classification/mapping follow-up: suppress unsupported future-only summary advice and apply existing R15 criteria with evidence. Core is frozen and was not changed. No rule/skill edits, retag, pin changes, release, or Confluence write/claim. Team flow/standards remain unchanged. Routine documentation PR may merge under existing authorization; scorecard remains NO-GO.

Sources: context.json, notes.json, approvals.json, jobs.json, diff.patch, rules-ref-evidence.txt, evidence-1.png, evidence-2.png. Publication receipt records actual PR/merge verification separately.
