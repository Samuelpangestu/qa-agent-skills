# Changelog
## Unreleased — uat-doc v1.2.11 (awaiting Samuel revalidation)

- Lock the separate local v1.2.11 master for input-only Word reports. Rebuild its grids, pagination and list numbering once from the private original. Check the digest, full XML replay, printed chapter prefixes and split table labels.
- Independent review of the December 24 v1.2.11 retest rejected all five reports and the 36-case dummy. Check history, period, tester, narrative fractions, approval claims, issue closures and split content. Reconcile exact XML replay from the selected master.
- The independent review rejected all five v1.2.10 samples despite clean DOCX checks. The earlier validation entry is historical.
- Generate from the fixed master with contextual row and scenario copies. Refresh 41 TOC fields using the rendered headings and compare printed numbers.
- Reconcile scope, sessions, open bugs, conditions, actions and stakeholder evidence. Report split content and layout differences separately from package identity.

## Unreleased — ai-review-compliance v1.1.3 (awaiting Samuel validation)

- False-positive fixes from adjudication (collection batch 2: 383 findings, precision 239/376; organic v1.5.21: 131 findings, precision 106/131). R9: Cucumber glue (`@Given`/`@When`/`@Then`/`@And`/`@But`, `io.cucumber.*` imports) is exempt from the Serenity `@Step` check — 135 adjudicated FPs (281!458, 281!600); genuine Serenity methods still flagged. R26: one BLOCKER per (file, sink line) and per source expression — 3 duplicate sink BLOCKERs in 281!458 collapse to the umbrella finding. R10-CRED: format placeholders (`%s`/`%d`), `${...}`, and textual env lookups (`process.env.*`, `System.getenv(...)`) are not literal credentials (281!506); literals alongside placeholders still flag.
- Regression: `test/phase3/test_fp_adjudication_fixes.py` (8 tests). Not merged and not a PASS claim until Samuel validates.

## uat-doc v1.2.10 — 2026-12-24 (PASS, validated by Samuel)

- Samuel validated uat-doc v1.2.10 as PASS final on 2026-12-24, after the 2026-12-23 retest against the fixed template master (Password column renamed to Referensi Kredensial, Log Sesi UAT section added, 12 narrow token columns fixed — the 14 template defects found under v1.2.9).
- Retest evidence (Hermes report, 2026-12-23): 5/5 variants (APPROVED / CONDITIONAL / REJECTED / pre-execution / descope+waiver+reopened), DOCX checker exit 0 on every variant, 0 agent findings, 0 template defects, 7/7 format parts byte-identical, 965-slot harness without bypass.
- This entry records the validation only; no skill guidance, checker, or template content changes (status records plus the version-status regression pin in test/phase2/uat-doc/test_check_uat_doc.py). The v1.2.9 entry below is retained as history.

## Unreleased — uat-doc v1.2.9 (awaiting Samuel revalidation)

- Separate verified template constraints from agent findings in both text and JSON. Retain strict XML, package, credential and PDF checks.
- Prepare summary slots from all inline details with explicit descope proof, mode-specific rates and stakeholder decisions.
- Document exact values and page-by-page review for the 965-slot Word inventory.

## Unreleased — uat-doc v1.2.8 (awaiting Samuel revalidation)

- Replace the external continuation with complete, ordered scenario blocks inside Word.
- Require source-bound inputs, a visible mode and all mandatory slots. Check scenario evidence, exclusions, metrics, XML structure and unchanged package parts.
- Audit step numbering, table splits and repeated bands through the last rendered page. Retain the original page-count gate.

## Unreleased — uat-doc v1.2.7 (awaiting Samuel revalidation)

- Fill existing Word runs from a hash-bound slot inventory. Keep overflow in a separate scenario register by default.
- Compare package structure, execution evidence, group metrics and contextual scenario grids.
- Compare all pages of two local Writer PDF exports, including heading positions, table edges and repeated branding.

## Unreleased — uat-doc v1.2.4 (awaiting Samuel revalidation)

- Template identity preservation (Samuel, 23 Dec 2026): template
  testing copies the ORIGINAL template and fills that copy in place.
  The template logo (cover + header), branding, colours, header,
  footer, copyright, and END OF REPORT stay exactly as in the original;
  only fields/placeholders and content change. Removing/replacing/
  rebranding template logo/media/copyright/header/footer is a defect
  unless the input explicitly orders rebranding. This reverses the
  v1.2.1-era rule that treated a leftover template logo/copyright owner
  as a defect to clean (that rule stripped the Peruri logo in r4).
- Checker: with `--template`, TEMPLATE_MEDIA_MISSING /
  TEMPLATE_MEDIA_CHANGED / TEMPLATE_LOGO_REFERENCE_MISSING /
  TEMPLATE_HEADER_FOOTER_MISSING fail a filled copy that lost or
  altered template media, logo image references, or header/footer
  parts. The copyright-identity check is removed (template copyright
  is preserved identity). Orphan-media guidance now says restore the
  reference; only media added during filling may be removed.
- v1.2.4 is not validated yet: the v1.1.0 PASS does not carry over.

## Unreleased — uat-doc v1.2.3 (awaiting Samuel revalidation)

- Validator r3 fixes (isi 100/103, format 12/14): (1, material) the
  template TOC field/SDT must be preserved and updated (field/page
  numbers) after filling — never replaced by a static Daftar Isi list
  without page numbers; (2) Referensi Kredensial occupies the exact
  template Password column position (canonical Role | Username |
  Referensi Kredensial | Tujuan, other columns keep template order)
  and the Tujuan content is written in full from the input, never
  abbreviated; (3) Log Sesi UAT is per session (Tanggal | Sesi |
  Tester | Skenario ringkas) — a per-scenario log is labelled Log
  Eksekusi Skenario. Ordinary non-token words must not break mid-word
  in narrow columns (wrap at spaces or widen only that column; never
  abbreviate, never shrink the font) — authoring/render rule, not
  mechanically checked.
- Checker: TOC_FIELD_MISSING for .docx (template TOC field/SDT lost in
  the filled copy; without --template, DAFTAR ISI with no TOC field is
  flagged conservatively; a template without a TOC field is not
  flagged); TEST_ACCOUNT_COLUMN_ORDER (canonical Referensi-before-
  Tujuan, or the template Password/Tujuan order with --template);
  LOG_SESI_PER_SCENARIO (every Log Sesi UAT heading/block scanned).
  Example/fixtures/FIELDS aligned to the corrected column order and
  per-session log; positive+negative tests per rule.
- v1.2.3 is not validated yet: the v1.1.0 PASS does not carry over.

## Unreleased — uat-doc v1.2.2 (awaiting Samuel revalidation)

- Validator r2 token-break fixes: email/URL/vault/ID/hash tokens must not
  break mid-token. A separator alone is not a render break opportunity —
  remedies in order: zero-width space after a separator (@ . / - _ :),
  else widen ONLY the token column minimally (never all columns, never a
  shrunk font); long narrative hashes (>=32 hex) go alone on their own
  full-width line; a documented width exception must name its column +
  reason and verifiably achieve its goal.
- Checker: NARROW_TOKEN_COLUMN now covers email/vault/URL/ID cells
  (unbreakable segment vs column width at context font, ZWSP after a
  separator counts as a break, tokens split across runs included);
  LONG_HASH_NARRATIVE flags long hash/hex tokens embedded in narrative
  or in a too-narrow indented line; TABLE_WIDTH_DRIFT is per-column — an
  exception suppresses only the column it names with a reason, other
  changed columns (and widening every column) stay findings.
- v1.2.2 is not validated yet: the v1.1.0 PASS does not carry over.

## Unreleased — uat-doc v1.2.1 (awaiting Samuel revalidation)

- Dummy-run defect fixes: narrative executed/total/passed/failed/blocked
  claims reconciled against the metric table (Executed = Passed + Failed,
  Indonesian + English, incl. execution rate); Count cells may not
  duplicate the Persentase column; claimed ID lengths checked against the
  actual token; copyright identity and whole-paragraph bold labels
  flagged; .docx orphan media parts and register columns too narrow for
  ID/URL/hash tokens flagged; new `--template` option compares filled
  table widths (tblW/grid) against the template, drift needs a documented
  `pengecualian lebar tabel`.
- Skill/FIELDS rules: input/dummy identity in copyright/header/footer/
  cover, table widths follow the template, register tokens break only at
  separators without shrinking fonts, bold label only, and no synthesised
  feedback category/PIC/owner (`[Needs confirmation]` instead).
- v1.2.1 is not validated yet: the v1.1.0 PASS does not carry over.

## Unreleased — uat-doc v1.2.0 (awaiting Samuel revalidation)

- uat-doc phase 2: canonical 03_UAT_REPORT v2 structure 1:1 across SKILL.md,
  docs/templates/03_UAT_REPORT-FIELDS.md, and the dummy example; modes
  A (pre-execution) / B (execution results) / C (final acceptance).
- Pass rate denominator pinned to Total in-scope scenarios; bug statistics
  reconcile with Reopened counted Open; agent only recommends, decision by
  Business Owner + Product Manager + QA Lead, exactly one final decision,
  CONDITIONAL requires PIC + deadline conditions, dissent recorded.
- Test-account table drops the Password column (vault reference only);
  no secret values or unnecessary PII in UAT documents.
- New scripts/check_uat_doc.py + one-defect fixtures with manifest-pinned
  expected findings (test/phase2/uat-doc/) wired into CI.
- v1.2.0 is not validated yet: the v1.1.0 PASS does not carry over.

## v1.5.21 — 2026-12-18

- Keep cross-MR overlap/merge-coordination advice in metadata even when the model invents an assertion rule ID.
- Preserve independently source-proven assertion findings; no detector or severity-table changes.
- Prior v1.5.20 retest exposed one clean-control publication FP; fresh source-bound retest follows green merge.

## v1.5.20 — 2026-12-18

- Review-flow bundle: coalesce source-proven generic finding categories into policy IDs; keep summary/inline severity consistent.
- Suppress unreproduced conditional failure warnings and preserve required DO NOT MERGE metadata markers.
- Scope SPEED-PATH to scenarios while reviewing helpers/fixtures; add bounded R19 locator snapshot advice without changing severity tables.
- Controlled post-merge MR retest is pending; R17/R4 example-text findings remain out of scope.

## v1.5.19 — 2026-12-18

- Verify rethrow-only catch bodies before publishing model-assigned R23 redundant-catch advice; preserve actual swallowing findings.
- Add source-bound summary and inline regressions, including mixed rethrow/empty catches.
- Live v1.5.18 remains NO-GO4/6; a fresh pinned controlled cohort is required for acceptance.

## v1.5.18 — 2026-12-18

- Recognize explanatory review notes by their label prefix, independent of closing punctuation, parentheses or bold/italic formatting. Preserve the note text as context and keep finding counts tied to actual findings.
- Add the live v1.5.17 punctuation variant and formatting controls; preserve literal credential and non-note finding recall.
- Existing cohort outcomes and release tags remain immutable; post-pin live verification remains required.

## v1.5.17 — 2026-12-18

- Preserve parenthesized explanatory notes in a separate review-context section instead of counting them as code findings.
- Retain R5 unavailable-registry verification advice as MR context at SUGGESTION severity. Proven tag defects remain code findings.
- Retain actual non-details model findings and literal credential BLOCKERs. Add regressions for the live v1.5.16 count mismatch and wording variants.
- Prior tags remain immutable; fresh consumer verification is required.

## v1.5.16 — 2026-12-18

- Extend the existing unruled fixture-filename advice exclusion to Java `Test` class suffixes without test annotations. Naming a synthetic helper `Test` is not itself a policy violation.
- Preserve independent credential, error-handling and execution findings. Add a Java naming regression with R23 recall.
- The immutable v1.5.15 cohort remains NO-GO after a new Java naming false positive; fresh post-pin live acceptance is required.

## v1.5.15 — 2026-12-18

- Check missing-EOF-newline claims against exact-head source and omit disproved claims from summary and inline findings.
- Omit unruled redundant-rethrow advice while preserving R23 empty-catch detection.
- These two additional false positives arrived late in the frozen v1.5.13 cohort, after v1.5.14 was released. Neither version is certified by that cohort; fresh live acceptance remains required.

## v1.5.14 — 2026-12-18

- Exclude speculative ambient-declaration runtime advice unless the current failure has execution evidence; retain failures for other undeclared bindings.
- Exclude unruled file-extension advice about helper exports in `.spec.ts` files from summary and inline findings. Actual credential and execution findings remain enforced.
- Do not count a gateway-redaction explanatory note as an additional code finding.
- Add publication regressions from the frozen v1.5.13 controlled cohort. That cohort is NO-GO; this release requires a fresh consumer retest.

## v1.5.12 — 2026-12-17

- R17 clarifies meaningful assertions on local variables are not vacuous (fixes FP on `expect(value).toBeGreaterThan(0)` patterns).
- CODE-QUAL-001 adds explicit verification procedure for unused imports to prevent false positives on framework imports (test, expect, hooks).
- Adds out-of-scope guidance: compiler warnings and deprecation notices are not review findings unless they cause runtime errors.

## v1.5.11 — 2026-12-17

- R15 ignores pattern text in titles, strings and comments while preserving executable action detection.
- R25 excludes reserved example-domain static email inputs; real tenant data and credential gates remain enforced.
- Remove unruled cosmetic test.step() findings; add negative and recall regression controls.

## [1.5.10] - 2026-12-17

- PR #162 merged as c10dd40: close R10-CRED UI-fill gap (`.fill()` credential detector) and R15 non-action mis-flag (generic-class locator now only fires on action chains).
- Consumer pin required: 501 (web) + 281 (API) must pin to v1.5.10 rules head.
- v1.5.9 tag remains immutable. No rule IDs, severity standards or acceptance gates change.

## [1.5.8] - 2026-12-17

- Include PR #147 typed TypeScript credential literal detection, merged as 7280ac39 after the immutable v1.5.7 tag. Include PR #149 publication evidence and severity repairs, merged as a35ea70, on top of PR #148.
- Preserve rule IDs, severity standards and acceptance thresholds. LAB/DUMMY acceptance and organic field confirmation use separate cohorts and denominators.
- Consumer pins, exact-head live retests, monitor proof and Confluence readback require their own receipts. No v1.5.8 acceptance PASS is asserted by this metadata release.

## [1.5.7] - 2026-12-16

- Release the merged R13/R15/R27, Java R23/R4, contextual evidence-binding and literal-regex enforcement repairs through c71f71dd. No rule IDs, severity standards or acceptance gates change.
- Accept the existing English standards heading in the legacy repository validator.
- Correct plugin release metadata to 1.5.7; the existing v1.5.6 tag remains immutable.
- Close v1.5.6 NO-GO and start a separate v1.5.7 organic baseline at n=0. Controlled local 8/8 is not live consumer or organic certification. Consumer rollout, live retest, monitoring and Confluence readback require separate receipts.

## [1.5.5] - 2026-12-15

- Do not parse a file-scoped detector location as a line number in consumer normalization. File-scoped advice stays with contextual review; line-scoped findings at added lines still carry through with evidence.
- Recognize explicit rule IDs in model prose under generic category headings; coalesce local duplicates, restore R17/R23 table severity and remove stale demotion notes. Recount quick code statistics without title metadata.
- Add regressions for live generic-category output and real R7 file-level/R29 line-level output. v1.5.4 remains immutable; organic verdict remains NO-GO.

## [1.5.4] - 2026-12-15

- Add a consumer output contract that carries local detector rule IDs and evidence into final summary and inline findings at the exact reviewed source SHA.
- Resolve R17/R23/R27/R28 severity through severity_table.py, retain empty/comment-only catches, remove unsupported replacement examples, and separate MR title metadata from code finding counts.
- Expose review_content() for the consumer path without changing local detector checks. Consumer core integration and v1.5.4 pin are required to activate this contract.
- Add six contract regressions. Offline consumer lab: local target carry-through 5/8, two clean controls zero code findings; live dummy and organic gates remain separate and pending.

## v1.5.2 — 2026-12-15

- Correct arbitrary-TLD URL detection, generic names with tags, nested assertion/message parsing,
  and empty-catch mapping to R23 without changing policy severity or gate thresholds.
- Add reproducible bounded lab and Python regression CI; distinguish pattern detection from
  semantic review and consumer execution coverage.
- Require per-scenario evidence, auth-branch propagation and response-capture ordering checks;
  exclude non-rule advice from summary findings and TP credit.
- Measure updated activity and all-open-at-pin re-review cohorts separately by project and
  combined, with exact rules version/head matching and separate summary/inline coverage.
- Organic precision, consumer availability, pin adoption and release lifecycle require their
  own evidence. A passing local lab does not certify those gates.


All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.5.0] - 2026-12-13

### Added
- **Severity deterministik** — `scripts/severity_table.py`: single source of truth for rule_id → severity mapping. AI reviewer outputs rule_id + evidence only; severity is assigned deterministically post-review, eliminating model hallucination on severity levels.
- Severity table covers all rules R1-R26 plus CODE-QUAL, AUTO-CONT, TM, SPEED-PATH, BDD-PATTERN, TEST-EVIDENCE, CORE-PRINCIPLE, MR-FORMAT, QA-PRD-003, SUGGEST-001.

### Changed
- **prompts/mr-review/api-review-prompt.md**: Removed severity assignment from AI reviewer. Reviewer now outputs rule_id + evidence only. Severity section replaced with deterministic table reference.
- **prompts/mr-review/web-review-prompt.md**: Same deterministic architecture applied. Output format changed from BLOCKER/WARNING/SUGGESTION sections to flat Findings section with rule_id only.
- **review.py**: Severity constants unchanged (already correct). Severity table consumed as import.

### Fixed
- **R17 severity** — Now WARNING in severity_table.py (was at risk of model de-escalation to SUGGESTION in old prompts). Target: R17/R24/R10 no longer downgraded.
- **R24 severity** — Now WARNING in severity_table.py (was at risk of model de-escalation).
- **R10 severity** — split into R10-URL (WARNING) and R10-CRED (BLOCKER) for precision.

### Validated
- ai-review-compliance skill: PASS Samuel (2026-12-13, catatan R17) — not revoked; this is improvement on top.

## [1.4.3] - 2026-12-11

### Fixed
- **Severity consistency in multi-violation scenarios** — Added explicit clarification that R17, R23, and R25 are ALWAYS WARNING (never BLOCKER or SUGGESTION), even when combined with BLOCKER violations
- **Multi-violation severity isolation** — Added critical rule: when a test has multiple violations, each violation must be reported at ITS OWN severity level. Do not escalate all violations to BLOCKER just because one BLOCKER exists.

### Changed
- prompts/mr-review/api-review-prompt.md: Enhanced severity guidelines with explicit "never BLOCKER or SUGGESTION" for R17/R23/R25 and added multi-violation isolation rule
- prompts/mr-review/web-review-prompt.md: Synced with API prompt, added same severity consistency rules
- plugin.json: version 1.4.2 → 1.4.3

### Validated
- **ai-review-compliance skill: PASS** — Validated by Samuel (11 Des 2026, 20:22 WIB), dengan catatan R17
- Round 4 severity recount: 14/20 rule instance (70%), 10/16 MR (62.5%); semua miss di R17 (0/4) dan R24 (0/2)
- Round 4 evidence: 29 MR, trigger 29/29, deteksi 27/29 (93%), multi 4/4, R26 BLOCKER correct, clean 0 FP rule

### Backlog (Samuel 11 Des 2026)
- R17 severity masih SUGGESTION (policy WARNING)
- R24 satu tingkat rendah
- CODE-QUAL/QA-PRD-003 = rule aplikasi/SAST, di luar MR test-code

### Context
Round 3 deep test revealed that in multi-violation scenarios, WARNING-level violations (R17, R23, R25) were being incorrectly escalated to BLOCKER when combined with actual BLOCKER violations. This patch adds explicit clarification that severity levels must remain isolated per violation, regardless of other violations present in the same test.

## [1.4.2] - 2026-12-11

### Fixed
- **Severity de-escalation prevention** — Added explicit "DO NOT de-escalate WARNING to SUGGESTION" rules to both API and web review prompts
- **R17 severity clarification** — Explicitly documented R17 (Vacuous assertions) as ALWAYS WARNING, never SUGGESTION
- **R25 severity clarification** — Explicitly documented R25 (Test data management) as ALWAYS WARNING, never SUGGESTION
- **Multi-violation detection** — Added requirement that ALL violations must be detected and reported at their correct severity in multi-violation scenarios (e.g., R17+R22+R23)

### Changed
- prompts/mr-review/api-review-prompt.md: Enhanced severity guidelines with de-escalation rules and explicit ALWAYS WARNING annotations for R17/R23/R25
- prompts/mr-review/web-review-prompt.md: Synced with API prompt, added same de-escalation rules and ALWAYS WARNING annotations
- plugin.json: version 1.4.1 → 1.4.2

### Context
Round 2 cross-check revealed severity de-escalation issues: R17 and R25 were being reported as SUGGESTION instead of WARNING in multi-violation cases. This patch adds explicit anti-de-escalation guidance and clarifies that R17/R23/R25 are ALWAYS WARNING regardless of context.

## [1.4.1] - 2026-12-11

### Fixed
- **Severity escalation prevention** — Added explicit "NO SEVERITY ESCALATION" guidance to both API and web review prompts to prevent AI reviewer from upgrading WARNING to BLOCKER in multi-violation cases
- **R23 severity clarification** — Explicitly documented R23 (Error handling) as ALWAYS WARNING, never BLOCKER, in both prompts
- **Multi-violation handling** — Clarified that each violation must be reported at its defined severity (e.g., R17=WARNING + R22=SUGGESTION, not escalated to BLOCKER)
- **R26 severity confirmation** — Explicitly listed R26 (SQL injection) as BLOCKER in severity guidelines

### Changed
- prompts/mr-review/api-review-prompt.md: Added "CRITICAL: NO SEVERITY ESCALATION" section with explicit rules
- prompts/mr-review/web-review-prompt.md: Added same severity escalation prevention guidance
- plugin.json: version 1.4.0 → 1.4.1

### Context
Round 2 deep test (v1.4.0) revealed severity accuracy regression: 67% (6/9) vs baseline 100%. Root cause: AI reviewer was escalating WARNING to BLOCKER in multi-violation cases despite no escalation rule in prompts. This patch adds explicit anti-escalation guidance to prevent misinterpretation.

Metrics after fix: Target 100% severity accuracy, 0% FP on clean tests (clean-web-a/b).

## [1.4.0] - 2026-12-11

### Added
- **R23 Error Handling detector** — flags empty catch blocks and try-catch around assertions (WARNING)
- **R24 Schema Validation detector** — flags API response checks without JSON schema validation (WARNING)
- **R25 Test Data Management detector** — flags hardcoded email, phone numbers, and IDs (WARNING)
- **R26 SQL Injection detector** — flags string interpolation/concatenation in SQL queries (BLOCKER)
- Deep test report for ai-review-compliance skill (PR #49)
- Incident report for 281!466 accidental closure (PR #49)
- R23-R26 positive/negative test files in test/phase2/ and tests/

### Changed
- **R4 (Execution Tags) detector** — fixed false positive: now only flags test/it blocks, skips skip/fixme/todo markers
- **SUGGEST-001 (test.step) detector** — fixed false positive: threshold raised to 5+ actions AND multiple sections
- Detection rate: 31% (8/26) → 46% (12/26)
- False positive rate: 58% (7/12) → 0% (0/4 clean files)
- plugin.json version: 1.0.0 → 1.4.0

### Fixed
- R4 false positive on non-test files (skip/fixme/todo markers no longer flagged)
- SUGGEST-001 false positive on tests with fewer than 5 actions or no logical sections
- Audit backlog: ID remap R18→R24, R22→R23, R08→R25, R25→R26 (PR #48)

### Documented
- AI Review Compliance report (PR #46): accuracy audit with 12/26 detectors
- Rule gap analysis R23-R26 (PR #47)
- Backlog corrections: scope/kriteria, R26 prompt checks, count 51 (PR #48)
- Deep test validation: 100% detection, 0% FP on clean files (PR #49)
- Confluence page 1315766275 synced to v:10

## [1.0.0] - 2026-12-09

### Added
- **qa-skills-testing** skill (v1.1.0) - Loop MR test per rule, positif/negatif/edge verification
- **product-knowledge** skill (v1.1.0) - Product documentation with mandatory visuals (architecture, user journey, capability matrix)
- **qatm-content-generator** skill (v1.0.0) - Generate TC_Master and API_Master from PRD
- **qa-application-review** skill (v1.0.0) - Static analysis for application-level QA rules (QA-PRD-002/004, QA-SEC-001..005)
- Comprehensive test evidence package for all 11 skills
- Workaround analysis for 7 FAIL rules (QA-PRD-002/004, QA-SEC-001..005)
- SAST implementation proposal document
- Validation scripts: `validate-qa-prd-rules.sh`, `validate-qa-sec-rules.sh`
- Example specs for all automation skills
- Demo application for qa-web-automation testing

### Changed
- **test-plan-doc** v0.5.0 → v1.0.0 - Added comprehensive workflow and verification steps
- **test-manager** v0.5.0 → v1.0.0 - Enhanced GO/NO-GO decision framework
- **test-reporting** v0.5.0 → v1.0.0 - Improved SIT Report and Execution Summary generation
- **uat-doc** v0.5.0 → v1.0.0 - Added sourceQuote verbatim enforcement
- **qa-web-automation** v0.5.0 → v1.0.0 - Added demo app integration and test.step() enforcement
- **qa-web-automation-peruri** v0.5.0 → v1.0.0 - Documented PARTIAL status with explicit blockers
- **ai-review-compliance** v0.7.0 → v1.0.0 - Added 5 audit clarifications (R1-R21 enforcement)
- plugin.json now includes all 11 skills with version tracking
- Confluence documentation: 11 child pages (1:1 with SKILL.md), parent v:13
- Jira TEST-7409 updated with complete handoff (commentId 32538)

### Fixed
- qa-web-automation demo test: 3/3 PASS (2.5s) after fixing demo-test.spec.ts → demo-login.spec.ts
- uat-doc examples: Full 10-section 03_UAT_REPORT.md template compliance
- qa-application-review: Static analysis patterns for 7 FAIL rules documented

### Documented
- 10 DONE, 1 PARTIAL (qa-web-automation-peruri)
- External blockers: SAST installation, 5 stale MRs, 501!546 BLOCKER, peruri live run
- Recommendation: tag v1.0.0, pin consumer 501/281 to v1.0.0 (awaiting approval)

## [0.7.0] - 2026-12-07

### Added
- ai-review-compliance skill (v0.7.0) - R1-R21 review policy enforcement
- review.py script for automated compliance checking
- Rule test checklist (47 rules tracked)
- MR test methodology documentation

### Changed
- 6 rules tested OK via MR loop: CODE-QUAL-001..004, AUTO-CONT-001..002
- 1 rule PARTIAL: QA-PRD-003 (enforcement via qa-application-review)
- 7 rules FAIL via MR: QA-PRD-002/004, QA-SEC-001..005 (workaround documented)

## [0.6.0] - 2026-12-06

### Added
- test-plan-doc skill (v0.5.0)
- test-manager skill (v0.5.0)
- test-reporting skill (v0.5.0)
- uat-doc skill (v0.5.0)
- qa-web-automation skill (v0.5.0)
- qa-web-automation-peruri skill (v0.5.0)

### Changed
- Initial 6 skills published
- Confluence parent page created with skill status table
- Jira TEST-7409 created for skill validation tracking

## [0.5.0] - 2026-12-05

### Added
- Initial repository structure
- Skill template framework
- Documentation standards

[1.0.0]: https://github.com/Samuelpangestu/qa-agent-skills/compare/v0.7.0...v1.0.0
[0.7.0]: https://github.com/Samuelpangestu/qa-agent-skills/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/Samuelpangestu/qa-agent-skills/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Samuelpangestu/qa-agent-skills/releases/tag/v0.5.0
