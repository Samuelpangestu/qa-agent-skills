# uat-doc phase-2 fixtures

Controlled dummy fixtures for `scripts/check_uat_doc.py` (uat-doc v1.2.1).
All names, numbers, links, and credentials in these files are dummy;
`positive/password-column.md` and `positive/secret-token.md` intentionally
contain dummy secret-looking values so the checker can prove it flags them.

- `negative/` — clean documents, one per mode (A pre-execution,
  B execution results, C final acceptance). Expected findings: none.
- `positive/` — one defect per file. Expected finding codes are pinned in
  `manifest.json`; a fixture must produce exactly its listed code(s).
- `.docx` package defects (orphan media, narrow ID/URL/hash register
  columns, table-width drift vs `--template`, whole-paragraph bold
  labels) are covered by synthetic in-test packages, positive + negative.
  Synthesised feedback category/PIC is an authoring rule (skill + FIELDS),
  pinned by wording tests — it is not mechanically detectable without
  false positives.
- Run: `python3 -m unittest discover -s test/phase2/uat-doc -p 'test_*.py' -v`
