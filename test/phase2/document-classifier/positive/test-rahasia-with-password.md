# Document Classifier Test: Rahasia with Password (Valid)

**Test Type:** Positive
**Classification:** Rahasia
**Unit:** DIPO
**Display:** label,watermark
**Password:** test123 (dummy)
**Edit Password:** edit456 (dummy)
**Expected:** Label + watermark + password protection applied

## Test Steps

1. Create test PDF with 2 pages
2. Run classify_pdf.py with --classification Rahasia --unit DIPO --display label,watermark --password test123 --edit-password edit456
3. Verify output file exists
4. Verify filename format: DIPO-R-YYYYMMDD-*.pdf
5. Verify label text: "Klasifikasi: Rahasia"
6. Verify watermark text: "RAHASIA" (uppercase)
7. Verify password protection enabled
8. Verify separate edit password enabled
9. Verify permissions: print, copy allowed

## Expected Result

- Exit code: 0
- Output JSON: {"ok": true, "output": "...", "classification": "Rahasia", "password_protected": true, ...}
- Password protected: true
- Edit password separate: true
- Permissions: ["print", "copy"]
