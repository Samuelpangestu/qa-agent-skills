# Ignored Destructured Option Detection — 16 December 2026

**Task:** Follow-up audit `2c9f562b` / `outbox/mr677-audit-16dec2026.md` (501!677, read-only).
**Branch:** `fix/ignored-destructured-option-16dec2026` (from `main` 7ab387d).

## Scope / Batas

- 501!677: **read-only GET only** at head SHA `04cb8e658d2e5ee4349b7ae46129eb5c1bfe28ea`. No comment, no merge, no commit, no source write.
- Consumer pin `v1.5.5` / 281!466: untouched. No tag, no pin MR.
- HB: full freeze, no dispatch. No credentials, no OTP, no dummy MR.
- No severity-table change, no new R-rule ID, no workflow/standard change.

## 1. Root cause — why the AI review reported 1/3

| Artifact | Detection of "destructured option ignored / dead option" before this change |
|---|---|
| `skills/ai-review-compliance/SKILL.md` | Only generic "no dead code" and `check_unused_imports_typescript`; no dead-option check. |
| `rules/review-checklist/r01-r21-review-policy.md` | No dead-option clause; blanket "every finding must cite evidence" only. |
| `prompts/mr-review/web-review-prompt.md` | Generic "Unused imports/variables"; did not require checking that each destructured option is forwarded. |
| `scripts/review.py` | `check_unused_imports_typescript()` (unused **imports**) only. No check for destructured option bindings with defaults. |
| Consumer speed-check `code.unusedDeclaration` (web-test-core) | Flags a **single unused declaration** (cf. 501!663 `MAIL_PROVIDER`, WARNING), but the AI reviewer's behaviour in !677 was literal-driven. |

**Why 2/3 were missed:** on `WindigitalNeoAuthFixtures.ts` the destructured options at L73/L74/L75 are all dead, but the call at L87 replaces them with three different shapes:

1. `otpProvider` (default `"mailqa"`) → replaced by a **derived call** `detectMailProvider(resolvedEmail)`. There is no literal equal to the default, so a literal-comparison check never fires.
2. `otpAccount` (default `undefined`) → replaced by a literal **`undefined`**, which is semantically identical to the default; the reviewer treated it as "same as default / harmless" and missed that the caller can no longer override the option.
3. `otpSubject` (default `"Login Verification"`) → replaced by the **same literal**, which is visually obvious and was the only shape the reviewer reported (note 90292, WARNING).

No prompt/rule line stated the invariant "each destructured option with a default must be read in the function body"; the local self-check had no deterministic detector. Hence 1/3 reported, 2/3 missed; missed BLOCKER 0 (matches audit §2/§3).

## 2. Changes

- `scripts/review.py`: new `check_ignored_destructured_option()` + helpers `_mask_usage_sites`, `_balanced_close`, `_enclosing_brace`, `_following_body_brace`, `_split_top_level`; registered in `review_content()`. Emits rule `code.unusedDeclaration`, severity WARNING, one finding per dead option, with the binding's exact line. Handles both `const { ... } = options` and destructured parameters. Usage is scoped to the enclosing function body; comment/string mentions are masked, `${name}` template expressions count as usage; `_`-prefixed bindings and interface declarations outside the body do not count.
- `prompts/mr-review/web-review-prompt.md`: explicit dead-option check with the three replacement shapes and FP exclusions.
- `rules/review-checklist/r01-r21-review-policy.md`: clarification under existing CODE-QUAL-001 / `code.unusedDeclaration` (no new rule ID, no severity change).
- `skills/ai-review-compliance/SKILL.md`: documented capability, exclusions, Good/Bad example; `last_updated` 2026-12-16.
- Fixtures: `test/phase3/ignored-option/{positive,negative}/` (7 files, including a faithful copy of the !677 fixture).
- Tests: `test/phase3/test_ignored_option.py` (6 tests).
- Measurement: `test/phase3/measure_ignored_option.py` → `outbox/ignored-option-detection-16dec2026.json`.

## 3. Measured results (actual numbers, no projection)

| Metric | Result |
|---|---|
| Reconstructed 501!677 fixture, dead options detected | **3/3** — `otpProvider`:73, `otpAccount`:74, `otpSubject`:75 (exact audited lines) |
| All positive fixtures (677 + mixed + parameter destructure) | **7/7** detected |
| Negative fixtures | **4/4** files with 0 findings |
| False positives (positives + negatives) | **0** |
| Missed BLOCKER in this scope | **0** |
| Regression `unittest discover -s test/phase3` | **48/48** pass |
| Regression `test.test_monitor_health` | **12/12** pass |
| Bounded detection lab | **31/31** positive, negative control 0, `r10_regression_exit=0` |
| `no-internal-content` on changed rule file | 0 violations |

Severity note: emitted WARNING follows the pinned consumer speed-check `code.unusedDeclaration=warning`; `severity_table.py` is unchanged (audit's otpSubject "boundary" case is stated as-is, not resolved by projection).

## 4. Merge decision

Classified as a **detector improvement + documentation clarification of an existing rule** — no new R-rule ID, no severity-table change, no team workflow/standard change (precedent: PR#96, PR#118). Therefore **eligible for routine merge once CI is green**. Pingu is informed via the handoff/reportback; no pre-merge Pingu decision was required because this is not a standard/flow change.

## 5. Handoff

- PR [#120](https://github.com/Samuelpangestu/qa-agent-skills/pull/120) — **MERGED** `2026-12-16T02:37:51Z`, merge commit `fac3ad81e17f1aaf1dfb7e8cd0c661db4dbb0041` (merge commit, guardrail-safe).
- CI: `check-internal-content` pass, `detector-tests` pass, `sync` pass; `mergeStateStatus: CLEAN` at merge.
- Confluence: child page `1325826250` created under `1315766275` (v1, `2026-12-16T02:37:20.911Z`), read-back verified.
- Reportback: recorded for Pingu in `QA_AGENT_SKILLS_HANDOFF.md` (this repo's reportback convention). Hermes gateway is running but has no messaging platform configured, so no external-channel delivery was made. No GO/NO-GO release decision and no consumer pin/tag derived from this change.
