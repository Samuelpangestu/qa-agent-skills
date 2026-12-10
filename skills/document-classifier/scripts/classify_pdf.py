#!/usr/bin/env python3
"""Classify & protect PDF documents — FixHub Document Classifier replica.

Verified from original tool output (tested with dummy PDFs in Mac browser,
Dec 10, 2026; output analyzed per text span):
- Text Label (default active): "Klasifikasi: <Classification>", Helvetica-Bold
  12pt, black, top-right corner (margin ~20pt), all pages.
  Other positions: left/right top/bottom. Apply: all/first/last/select pages.
- Watermark (separate toggle, can be combined with label):
  "<CLASSIFICATION>" uppercase, Helvetica-Bold 36pt, gray #666666,
  opacity 25%, tilted 45 degrees from center. Opacity & font size adjustable;
  apply to same pages as label.
- Output filename: <UNIT>-<code>-<YYYYMMDD>-<original name>.pdf
  codes: Biasa=B, Terbatas=T, Rahasia=R, Sangat Rahasia=SR.
  Custom filename optional.
- Work Unit required; Classification required; PDF max 15 MB.
- Open password mandatory for Rahasia & Sangat Rahasia ("Password required");
  separate password for edit/print/copy (owner password).
  Default permissions matching original tool not yet verified (password field
  in Mac browser cannot be filled by agent) — set via --permissions.
- Original tool process is client-side (producer pdf-lib).
"""
import argparse
import datetime
import io
import json
import os
import sys

MAX_BYTES = 15 * 1024 * 1024
CODES = {"Biasa": "B", "Terbatas": "T", "Rahasia": "R", "Sangat Rahasia": "SR"}
PASSWORD_REQUIRED = {"Rahasia", "Sangat Rahasia"}


def parse_pages(spec, total):
    """'semua' | 'pertama' | 'terakhir' | '1,3-5' -> set of 0-based indices."""
    spec = (spec or "semua").strip().lower()
    if spec == "semua":
        return set(range(total))
    if spec == "pertama":
        return {0}
    if spec == "terakhir":
        return {total - 1}
    pages = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            pages.update(range(int(a) - 1, int(b)))
        elif part:
            pages.add(int(part) - 1)
    return {p for p in pages if 0 <= p < total}


def stamp_page(width, height, classification, displays, label_position,
               watermark_opacity, watermark_size):
    from reportlab.lib.colors import Color, black
    from reportlab.pdfgen import canvas

    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(width, height))

    if "watermark" in displays:
        # Original pdf-lib: x = center - text_width/2, y = center, rotation 45
        # degrees around text origin point.
        text = classification.upper()
        text_w = c.stringWidth(text, "Helvetica-Bold", watermark_size)
        c.saveState()
        c.translate(width / 2 - text_w / 2, height / 2)
        c.rotate(45)
        c.setFillColor(Color(0.4, 0.4, 0.4, alpha=watermark_opacity / 100))
        c.setFont("Helvetica-Bold", watermark_size)
        c.drawString(0, 0, text)
        c.restoreState()

    if "label" in displays:
        text = f"Klasifikasi: {classification}"
        c.setFillColor(Color(0, 0, 0, alpha=0.8))
        c.setFont("Helvetica-Bold", 12)
        margin = 20
        if label_position.endswith("atas"):
            y = height - margin - 12
        else:
            y = margin
        if label_position.startswith("kanan"):
            c.drawRightString(width - margin, y, text)
        else:
            c.drawString(margin, y, text)

    c.showPage()
    c.save()
    buf.seek(0)
    return buf


def main():
    ap = argparse.ArgumentParser(description="Classify & protect PDF documents")
    ap.add_argument("input", help="Input PDF path (max 15 MB)")
    ap.add_argument("-o", "--output",
                    help="Output path (default: <UNIT>-<code>-<YYYYMMDD>-<name>.pdf)")
    ap.add_argument("--classification", required=True, choices=list(CODES),
                    help="Biasa | Terbatas | Rahasia | Sangat Rahasia")
    ap.add_argument("--unit", required=True, help="Work unit code, e.g. DIPO (required)")
    ap.add_argument("--unit-name", default="", help="Full work unit name (info only)")
    ap.add_argument("--display", default="label",
                    help="label | watermark | label,watermark | none (default label)")
    ap.add_argument("--label-position", default="kanan-atas",
                    choices=["kanan-atas", "kanan-bawah", "kiri-atas", "kiri-bawah"])
    ap.add_argument("--label-pages", default="semua",
                    help="semua | pertama | terakhir | 1,3-5")
    ap.add_argument("--watermark-pages", default="semua",
                    help="semua | pertama | terakhir | 1,3-5")
    ap.add_argument("--watermark-opacity", type=float, default=25, help="Percent (default 25)")
    ap.add_argument("--watermark-size", type=float, default=36, help="pt (default 36)")
    ap.add_argument("--password", default="", help="Password to open PDF")
    ap.add_argument("--edit-password", default="",
                    help="Separate password for edit/print/copy (owner password)")
    ap.add_argument("--permissions", default="print,copy",
                    help="Allowed permissions: print,copy,edit (default print,copy)")
    args = ap.parse_args()

    displays = set() if args.display == "none" else {
        d.strip() for d in args.display.split(",") if d.strip()}
    if not displays <= {"label", "watermark"}:
        print(json.dumps({"ok": False, "error": f"Unknown display: {args.display}"}))
        return 1
    if not os.path.isfile(args.input):
        print(json.dumps({"ok": False, "error": f"File not found: {args.input}"}))
        return 1
    if os.path.getsize(args.input) > MAX_BYTES:
        print(json.dumps({"ok": False, "error": "File exceeds max 15 MB"}))
        return 1
    if args.classification in PASSWORD_REQUIRED and not args.password:
        print(json.dumps({"ok": False, "error": "Password required"}))
        return 1

    from pypdf import PdfReader, PdfWriter
    from pypdf.constants import UserAccessPermissions

    reader = PdfReader(args.input)
    if reader.is_encrypted:
        print(json.dumps({"ok": False, "error": "Input PDF is already encrypted"}))
        return 1

    writer = PdfWriter(clone_from=reader)
    total = len(writer.pages)
    label_pages = parse_pages(args.label_pages, total)
    watermark_pages = parse_pages(args.watermark_pages, total)
    for i, page in enumerate(writer.pages):
        page_displays = set()
        if "label" in displays and i in label_pages:
            page_displays.add("label")
        if "watermark" in displays and i in watermark_pages:
            page_displays.add("watermark")
        if page_displays:
            overlay = PdfReader(stamp_page(
                float(page.mediabox.width), float(page.mediabox.height),
                args.classification, page_displays, args.label_position,
                args.watermark_opacity, args.watermark_size))
            page.merge_page(overlay.pages[0])

    allowed = {p.strip().lower() for p in args.permissions.split(",") if p.strip()}
    if args.password or args.edit_password:
        perms = UserAccessPermissions(0)
        if "print" in allowed:
            perms |= UserAccessPermissions.PRINT | UserAccessPermissions.PRINT_TO_REPRESENTATION
        if "copy" in allowed:
            perms |= UserAccessPermissions.EXTRACT
        if "edit" in allowed:
            perms |= (UserAccessPermissions.MODIFY | UserAccessPermissions.ANNOTATE
                      | UserAccessPermissions.FILL_FORM_FIELDS
                      | UserAccessPermissions.ASSEMBLE_DOC)
        try:
            writer.encrypt(user_password=args.password,
                           owner_password=args.edit_password or args.password,
                           permissions_flag=perms, algorithm="AES-256")
        except Exception:
            writer.encrypt(user_password=args.password,
                           owner_password=args.edit_password or args.password,
                           permissions_flag=perms)

    output = args.output
    if not output:
        base = os.path.splitext(os.path.basename(args.input))[0]
        date = datetime.date.today().strftime("%Y%m%d")
        output = os.path.join(os.path.dirname(os.path.abspath(args.input)),
                              f"{args.unit.upper()}-{CODES[args.classification]}-{date}-{base}.pdf")
    if os.path.abspath(output) == os.path.abspath(args.input):
        print(json.dumps({"ok": False, "error": "Output cannot overwrite input"}))
        return 1
    with open(output, "wb") as fh:
        writer.write(fh)

    print(json.dumps({
        "ok": True, "output": output, "classification": args.classification,
        "unit": args.unit.upper(), "display": sorted(displays) or ["none"],
        "pages": total, "password_protected": bool(args.password),
        "edit_password_separate": bool(args.edit_password),
        "permissions_allowed": sorted(allowed) if (args.password or args.edit_password) else None,
        "bytes": os.path.getsize(output),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
