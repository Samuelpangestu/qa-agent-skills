# Document Classifier Test: Invalid Display (Invalid)

**Test Type:** Negative
**Classification:** Biasa
**Unit:** DIPO
**Display:** foo
**Expected:** Unknown display value is rejected with JSON

## Test Steps

1. Create test PDF with 2 pages
2. Run classify_pdf.py with --classification Biasa --unit DIPO --display foo
3. Capture exit code and stdout JSON

## Expected Result

- Exit code: non-zero
- Output JSON: {"ok": false, "error": "Unknown display: foo"}
- No output PDF created