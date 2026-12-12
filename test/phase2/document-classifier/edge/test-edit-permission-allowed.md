# Document Classifier Test: Edit Permission Allowed (Edge)

**Test Type:** Edge
**Classification:** Biasa
**Unit:** DIPO
**Display:** label
**Password:** dummy-open-123
**Permissions:** print,copy,edit
**Expected:** edit flag sets modify, fill-form, and assemble permission bits

## Test Steps

1. Create a 2-page PDF
2. Run classify_pdf.py with --classification Biasa --unit DIPO --password «redacted-secret» --permissions print,copy,edit -o out.pdf
3. Decrypt out.pdf with the open password
4. Read the PDF user access permissions

## Expected Result

- Exit code: 0
- JSON permissions_allowed includes "edit"
- Output is encrypted
- MODIFY, FILL_FORM_FIELDS, and ASSEMBLE_DOC permission bits are set
- PRINT and EXTRACT bits remain set for print,copy