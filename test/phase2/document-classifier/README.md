# Document Classifier — Phase 2

Executable smoke suite (lives with the skill):

```bash
.venv-pdf/bin/python skills/document-classifier/test_document_classifier.py
```

Expected result: **4/4 PASS**.

Phase 2 scenario fixtures (11 total: 4 positive, 4 negative, 3 edge) live under
`positive/`, `negative/`, and `edge/`. They cover the hard password rule,
encryption/permissions, page scoping, `display=none`, custom output, invalid
inputs, and the 15 MB limit. They are for manual review; the Python suite is the
smoke evidence.

Current skill: `skills/document-classifier/SKILL.md` v1.1.0 (2026-12-13), status
`Not validated by Samuel`, priority `Not determined`, awaiting Samuel validation.