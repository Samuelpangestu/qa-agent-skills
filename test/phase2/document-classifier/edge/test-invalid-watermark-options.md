# Document Classifier Test: Invalid Watermark Options (Edge)

**Test Type:** Edge
**Classification:** Biasa
**Unit:** DIPO
**Expected:** Out-of-range watermark opacity/size and malformed page specs fail with JSON, no traceback

## Test Steps

1. Create a 2-page PDF
2. Run each case below and capture exit code, stdout JSON, and stderr:
   - --watermark-opacity 150
   - --watermark-opacity=-1
   - --watermark-size 0
   - --watermark-size=-5
   - --label-pages abc
   - --label-pages 1-
   - --label-pages 99 (document has 2 pages)
3. Verify every case is rejected

## Expected Result

- All cases exit non-zero
- Each stdout is JSON with ok=false and a descriptive error
- Errors contain: opacity, greater than 0, invalid page number, invalid page range, or out of bounds
- No Python traceback in stderr
- No output PDFs created