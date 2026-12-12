# Document Classifier Test: Output Overwrites Input (Invalid)

**Test Type:** Negative
**Classification:** Biasa
**Unit:** DIPO
**Input:** existing PDF
**Expected:** Refuses to overwrite the source file

## Test Steps

1. Create test PDF with 2 pages
2. Run classify_pdf.py with that input and -o pointing to the same input path
3. Capture exit code and stdout JSON

## Expected Result

- Exit code: non-zero
- Output JSON: {"ok": false, "error": "Output cannot overwrite input"}
- Input file remains unchanged