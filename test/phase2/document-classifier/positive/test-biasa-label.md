# Document Classifier Test: Biasa Classification (Valid)

**Test Type:** Positive
**Classification:** Biasa
**Unit:** DIPO
**Expected:** Label applied, no password required

## Test Steps

1. Create test PDF with 2 pages
2. Run classify_pdf.py with --classification Biasa --unit DIPO
3. Verify output file exists
4. Verify filename format: DIPO-B-YYYYMMDD-*.pdf
5. Verify label text: "Klasifikasi: Biasa"
6. Verify no password protection

## Expected Result

- Exit code: 0
- Output JSON: {"ok": true, "output": "...", "classification": "Biasa", ...}
- Password protected: false
