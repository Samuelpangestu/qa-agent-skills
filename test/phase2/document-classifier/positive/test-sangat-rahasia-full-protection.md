# Document Classifier Test: Sangat Rahasia with Full Protection (Valid)

**Test Type:** Positive
**Classification:** Sangat Rahasia
**Unit:** DIPO
**Display:** label,watermark
**Password:** secret123 (dummy)
**Edit Password:** edit789 (dummy)
**Expected:** Full protection applied

## Test Steps

1. Create test PDF with 2 pages
2. Run classify_pdf.py with --classification "Sangat Rahasia" --unit DIPO --display label,watermark --password secret123 --edit-password edit789
3. Verify output file exists
4. Verify filename format: DIPO-SR-YYYYMMDD-*.pdf
5. Verify label text: "Klasifikasi: Sangat Rahasia"
6. Verify watermark text: "SANGAT RAHASIA" (uppercase)
7. Verify password protection enabled
8. Verify separate edit password enabled

## Expected Result

- Exit code: 0
- Output JSON: {"ok": true, "output": "...", "classification": "Sangat Rahasia", "password_protected": true, ...}
- Password protected: true
- Edit password separate: true
