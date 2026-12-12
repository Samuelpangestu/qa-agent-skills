# Document Classifier Test: Page-Specific Displays (Edge)

**Test Type:** Edge
**Classification:** Terbatas
**Unit:** DIPO
**Display:** label,watermark
**Label Pages:** 1,3-5
**Watermark Pages:** 2
**Expected:** Label and watermark page ranges are applied independently

## Test Steps

1. Create a 5-page PDF
2. Run classify_pdf.py with --classification Terbatas --unit DIPO --display label,watermark --label-pages 1,3-5 --watermark-pages 2
3. Extract text from every page
4. Verify label presence on pages 1,3,4,5 and absence on page 2
5. Verify watermark text TERTBATAS on page 2 and absence on pages 1,3,4,5

## Expected Result

- Exit code: 0
- Page count preserved: 5
- Page 1: label yes, watermark no
- Page 2: label no, watermark yes
- Pages 3-5: label yes, watermark no