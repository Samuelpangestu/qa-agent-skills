---
name: document-classifier
description: "Classify & protect PDF documents like FixHub Document Classifier PERURI, without opening the website: add classification labels/watermarks (Biasa, Terbatas, Rahasia, Sangat Rahasia) + work unit to PDF, plus open/edit password protection and print/copy/edit permission controls. Use when PDF documents need classification, labels/watermarks, or password protection according to classification level."
version: 1.1.0
last_updated: 2026-12-13
status: Not validated by Samuel
priority: Not determined
---

# Document Classifier (FixHub Replica)

Replica of FixHub Document Classifier functionality so it can be used as a skill without opening the website. Built and verified from the original tool's output with dummy PDFs in a Mac browser, Dec 10, 2026.

## Original Tool Functions (Verified)

1. **Document Upload** — PDF, max 15 MB, preview per page.
2. **Classification & Department** — Work Unit required (search by name/code; observed examples: BAL Business Alliance Department, CEA Certificate Authority Department, CISO, DICO Digital Commercial Division, DIPO Digital Product & Operation Division, DISA Digital Strategy, Planning, & Architecture Division — complete list not yet extracted, accept any code the user provides) and Classification required:
   - **Biasa** (green) — public documents.
   - **Terbatas** (blue) — internal documents.
   - **Rahasia** (orange) — sensitive documents.
   - **Sangat Rahasia** (red) — highly sensitive documents.
   
   Classification display is two separate toggles (can be both, can be none): **Text Label** default active, **Watermark** default off.

3. **Password Protection** — password to open PDF; **mandatory for Rahasia and Sangat Rahasia** (toggle auto-activates, validation "Password required"); separate password for edit/print/copy.
4. **Watermark Settings** — Auto (Center) position / Manual Drag, default opacity 25%, default font size 36pt, apply to all/first/last/select pages.
5. **Text Label Settings** — left/right top/bottom position, default **right top** (although description says right bottom), apply to same pages as watermark.
6. Summary + **output filename**: `<UNIT>-<code>-<YYYYMMDD>-<name>.pdf`, codes Biasa=B, Terbatas=T, Rahasia=R, Sangat Rahasia=SR; custom filename optional; Download PDF button. Process is client-side (pdf-lib).

Output format verified per text span:
- Label: `Klasifikasi: <Classification>`, Helvetica-Bold 12pt, black alpha 80%, margin ~20pt from edge, all pages by default.
- Watermark: `<CLASSIFICATION>` uppercase, Helvetica-Bold 36pt, gray #666666, opacity 25%, tilted 45° from page center.
- Skill output matches original: watermark bbox identical, label difference <0.5pt.

## Installation

Script: `scripts/classify_pdf.py` (in this skill directory)

Requires Python virtual environment with pypdf + reportlab + cryptography:

```bash
# Create virtual environment (one-time setup)
python3 -m venv .venv-pdf

# Install dependencies
.venv-pdf/bin/pip install pypdf reportlab cryptography
```

## Usage

```bash
# Classification label (default), auto filename DIPO-T-20261210-document.pdf
.venv-pdf/bin/python skills/document-classifier/scripts/classify_pdf.py \
  document.pdf --classification Terbatas --unit DIPO

# Label + watermark + password (Rahasia/Sangat Rahasia require password)
.venv-pdf/bin/python skills/document-classifier/scripts/classify_pdf.py \
  document.pdf --classification Rahasia --unit DIPO --display label,watermark \
  --password '<open-password>' --edit-password '<edit-password>'

# No classification display, protection only
.venv-pdf/bin/python skills/document-classifier/scripts/classify_pdf.py \
  document.pdf --classification "Sangat Rahasia" --unit DIPO --display none \
  --password '<open-password>' --permissions ''
```

**Options:**
- `-o` custom output path
- `--label-position kanan-atas|kanan-bawah|kiri-atas|kiri-bawah`
- `--label-pages` / `--watermark-pages` semua|pertama|terakhir|1,3-5
- `--watermark-opacity` percent
- `--watermark-size` pt
- `--permissions print,copy,edit` (default `print,copy`)

**Script output:** JSON with status, output path, classification, unit, pages, protection.

## Rules

- Ask for classification and work unit if not provided; do not guess document classification. Both are required, same as original tool.
- **HARD RULE:** Rahasia / Sangat Rahasia without open password = reject ("Password required"). Ask user for password; never invent password and never record password in memory/file/chat afterwards.
- Max 15 MB, same as original tool.
- Verify result before delivery: output file exists, page count same, label/watermark text readable, encrypted file prompts for correct password.

## Limitations Not Yet Verified

Default edit/print/copy permissions exactly matching original tool not yet verified because password field in Mac browser cannot be filled by agent; skill uses default permissions `print,copy` and can be changed via `--permissions`. Complete work unit list also not yet extracted — accept codes user provides.

## Changelog

- **v1.1.0** (2026-12-13) — Phase 2 review:
  - Standardized metadata: status "Not validated by Samuel", priority "Not determined".
  - Added Phase 2 scenario fixtures (11: 4 positive, 4 negative, 3 edge) covering the hard password rule, encryption/permissions, page scoping, display=none, custom output, invalid inputs, and the 15 MB limit.
  - Python smoke suite remains 4/4; the fixtures are the expanded Phase 2 evidence.
