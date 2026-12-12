# Document Classifier Test: Rahasia Without Password (Invalid)

**Test Type:** Negative
**Classification:** Rahasia
**Unit:** DIPO
**Display:** label,watermark
**Password:** none
**Expected:** Hard rule rejects the request before output is created

## Test Steps

1. Create test PDF with 2 pages
2. Run classify_pdf.py with --classification Rahasia --unit DIPO --display label,watermark (no --password)
3. Capture exit code and stdout JSON

## Expected Result

- Exit code: non-zero
- Output JSON: {"ok": false, "error": "Password required"}
- No output PDF created
- No password is invented or recorded