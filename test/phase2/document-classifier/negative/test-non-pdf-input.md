# Document Classifier Test: Non-PDF Input (Invalid)

**Test Type:** Negative
**Classification:** Biasa
**Unit:** DIPO
**Input:** text file renamed to .pdf
**Expected:** Invalid PDF is rejected with JSON, not a Python traceback

## Test Steps

1. Create a plain text file named not-a-pdf.pdf
2. Run classify_pdf.py with that input, --classification Biasa --unit DIPO
3. Capture exit code, stdout JSON, and stderr

## Expected Result

- Exit code: non-zero
- stdout JSON: {"ok": false, "error": "Input is not a valid PDF"}
- stderr contains no Python traceback
- No output PDF created