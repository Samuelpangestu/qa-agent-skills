# uat-doc phase-2 fixtures

Controlled dummy fixtures for `scripts/check_uat_doc.py` (uat-doc v1.2.11).
All names, numbers, links, and credentials in these files are dummy;
`positive/password-column.md` and `positive/secret-token.md` intentionally
contain dummy secret-looking values so the checker can prove it flags them.

- `negative/` — clean documents, one per mode (A pre-execution,
  B execution results, C final acceptance). Expected findings: none.
- `positive/` — one defect per file. Expected finding codes are pinned in
  `manifest.json`; a fixture must produce exactly its listed code(s).
- `.docx` package defects (missing TOC field vs the template TOC
  field/SDT or a static DAFTAR ISI, orphan media, narrow email/URL/vault/ID/hash
  token columns — only a zero-width space after a separator counts as a
  break — long hash tokens embedded in narrative, per-column table-width
  drift vs `--template` with column-scoped documented exceptions, and
  whole-paragraph bold labels) are covered by synthetic in-test
  packages, positive + negative.
  Test Accounts Referensi/Tujuan order and Log Sesi per-scenario rows
  are covered by positive fixtures + synthetic .docx template variants.
  Synthesised feedback category/PIC (and non-token words breaking
  mid-word in narrow columns) is an authoring rule (skill + FIELDS),
  pinned by wording tests — it is not mechanically detectable without
  false positives.
- Run: `python3 -m unittest discover -s test/phase2/uat-doc -p 'test_*.py' -v`

Run `python3 -m unittest discover -s test/phase2/uat-doc`. The v2 tests
cover strict template attribution, changed headers, secret values, all
nine group rows, empty groups, rounding and mode-specific decisions.
