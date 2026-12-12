# Document Classifier Test: Terbatas with Label + Watermark (Valid)

**Test Type:** Positive
**Classification:** Terbatas
**Unit:** DIPO
**Display:** label,watermark
**Expected:** Both label and watermark applied, no password required

## Test Steps

1. Create test PDF with 2 pages
2. Run classify_pdf.py with --classification Terbatas --unit DIPO --display label,watermark
3. Verify output file exists
4. Verify filename format: DIPO-T-YYYYMMDD-*.pdf
5. Verify label text: "Klasifikasi: Terbatas"
6. Verify watermark text: "TERBATAS" (uppercase)
7. Verify watermark opacity: 25%
8. Verify no password protection

## Expected Result

- Exit code: 0
- Output JSON: {"ok": true, "output": "...", "classification": "Terbatas", "display": ["label", "watermark"], ...}
- Password protected: false
