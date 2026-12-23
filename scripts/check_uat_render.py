#!/usr/bin/env python3
"""Compare two local A4 UAT v2 PDF exports from the same renderer.

Usage: python3 scripts/check_uat_render.py TEMPLATE.pdf FILLED.pdf [INPUT.json]
Requires PyMuPDF. Prints page measurements as JSON. Exit 1 for findings,
2 for unreadable inputs or missing anchors. Never logs report text.
"""
import json
import re
import sys

# Points in the original A4 template. Ignore the repeating masthead/footer.
TOP, BOTTOM = 130, 746
TOL = 2
LABEL = re.compile(r"^(Scenario #\d+:|Business Flow:|Langkah Test:|Given\b|"
                   r"When\b|Then\b|Expected Result:|Actual Result:|Evidence:|"
                   r"Notes/Comments:)")
HEADINGS = ("Ringkasan Keseluruhan", "Hasil per Feature",
            "Hasil per Prioritas", "Detail Hasil Testing")


def measure(page):
    lines = []
    for block in page.get_text("dict", flags=0)["blocks"]:
        for line in block.get("lines", []):
            x, y, right, _ = line["bbox"]
            if (TOP if page.number else 0) < y < BOTTOM:
                value = "".join(s["text"] for s in line["spans"])
                value = " ".join(value.replace("\u200b", "").split())
                if value:
                    lines.append((round(y, 1), round(x, 1), round(right, 1), value))
    # Use the border, not the padded / centred text in the first cell.
    rules = [(round(r.y0, 1), round(r.x0, 1), round(r.width, 1))
             for drawing in page.get_drawings() for r in [drawing["rect"]]
             if TOP < r.y0 < BOTTOM and r.height < 1 and r.width > 100]
    return sorted(lines), sorted(rules)


def scan(pages):
    anchors, issues, stats = [], [], []
    body = detail = False
    pending = None
    for n, (lines, rules) in enumerate(pages, 1):
        if not lines:
            issues.append(("BLANK_PAGE", n))
            continue
        ys = sorted(set(y for y, *_ in lines))
        stats.append(dict(page=n, borders=len(rules), span=round(ys[-1]-ys[0], 1),
                          max_gap=round(max((b-a for a, b in zip(ys, ys[1:])),
                                            default=0), 1),
                          right=max(r for _, _, r, _ in lines)))
        if n > 1 and any(r > 527 or x < 70 for _, x, r, _ in lines):
            issues.append(("BODY_OVERFLOW", n))
        for y, x, _, value in lines:
            # Body starts after the TOC. Its numbered headings are split
            # into two PDF spans in Writer, sometimes a single line in Word.
            if re.fullmatch(r"(1\.\s*)?Pendahuluan", value) and n > 4:
                body = True
            if not body:
                continue
            # The original has a continuation stub, not a second table.
            # Never let the chapter 7 bug table stand in for scenario #2.
            if pending and (value in ("7.", "Keputusan Penerimaan Bug") or
                            value.startswith("7. Keputusan Penerimaan Bug")):
                pending = None
            if pending and re.match(r"Scenario #\d+:", value):
                issues.append(("MISSING_DETAIL_BORDER", n))
                pending = None
            if pending:
                border = next((rule for rule in rules if pending[1]-2 <= rule[0] <= y+3), None)
                if border:
                    anchors.append((pending[0], n, border[1], border[2]))
                    pending = None
            heading = re.sub(r"^\d+(?:\.\d+)?\.?(?:\s+|$)", "", value)
            if heading == "Keputusan Penerimaan Bug":
                detail = False
            if heading in HEADINGS:
                i = HEADINGS.index(heading)
                detail = i == 3
                start = min(a for b, a, _, _ in lines if abs(y-b) < 2)
                anchors.append((f"6.{i+1}", n, start, 0))
                if i < 3:
                    pending = (f"summary{i+1}", y+5)
            match = LABEL.match(value) if detail else None
            if match:
                key = match[1].split(" #")[0]
                anchors.append((key, n, x, 0))
                if key == "Scenario":
                    pending = ("detail", y+5)
            numbered = x < 110 and re.match(r"^\d+(?:\.\d+)?\.(?:\s|$)", value)
            if (heading in HEADINGS or numbered
                    or (match and match[1].endswith(":"))):
                if ys[-1] - y < 5:
                    issues.append(("ORPHAN_HEADING", n))
        if pending:
            pending = (pending[0], TOP)
    return anchors, sorted(set(issues)), stats


def compare(reference, filled, count=None):
    ref, original_issues, _ = reference
    anchors, issues, stats = filled
    baseline = {}
    for key, _, x, width in ref:
        baseline.setdefault(key, (x, width))
    required = {"6.1", "6.2", "6.3", "6.4", "summary1", "summary2", "summary3",
                "Scenario", "detail", "Business Flow:", "Langkah Test:"}
    if not required <= baseline.keys():
        raise ValueError("cannot locate reference headings and borders")
    findings = list(issues)
    for key in sorted(baseline):
        if not any(a[0] == key for a in anchors):
            findings.append(("MISSING_ANCHOR", key))
    for key, page, x, width in anchors:
        if key not in baseline:
            continue
        left, expected_width = baseline[key]
        if abs(x-left) > TOL:
            findings.append(("LEFT_EDGE_RENDER", page, key, round(x-left, 1)))
        if abs(width-expected_width) > TOL:
            findings.append(("TABLE_WIDTH_RENDER", page, key, round(width-expected_width, 1)))
    titles = count if count is not None else sum(a[0] == "Scenario" for a in ref)
    grids = count if count is not None else sum(a[0] == "detail" for a in ref)
    if sum(a[0] == "Scenario" for a in anchors) != titles:
        findings.append(("SCENARIO_COUNT_RENDER",))
    if sum(a[0] == "detail" for a in anchors) != grids:
        findings.append(("MISSING_DETAIL_BORDER",))
    return dict(findings=findings, anchors=anchors, pages=stats,
                template_findings=original_issues)


def page_checks(source, filled):
    """Fixed-layout Writer exports: check repeated bands, headings and table edges."""
    import pymupdf

    def markers(page):
        labels = {}
        for block in page.get_text("dict", flags=0)["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    x, y = span["bbox"][:2]
                    value = span["text"].strip()
                    if not value or not TOP < y < BOTTOM:
                        continue
                    if (span["size"] >= 14 or value == "END OF REPORT"
                            or value in ("Business Flow:", "Langkah Test:",
                                         "Expected Result:", "Actual Result:",
                                         "Evidence:", "Notes/Comments:")):
                        labels[value] = (page.number + 1, round(x, 1), round(y, 1),
                                         span["font"], round(span["size"], 1))
        return labels

    issues, positions = [], []
    if len(source) != len(filled):
        issues.append(("PAGE_COUNT", len(filled), len(source)))
    before, after = {}, {}
    for original, page in zip(source, filled):
        n = page.number + 1
        if original.rect != page.rect:
            issues.append(("PAGE_SIZE", n))
            continue
        bands = [(0, TOP), (766, page.rect.height)] if n > 1 else [(0, 215)]
        for start, end in bands:
            clip = pymupdf.Rect(0, start, page.rect.width, end)
            if original.get_pixmap(clip=clip).digest != page.get_pixmap(clip=clip).digest:
                issues.append(("HEADER_RENDER" if start == 0 else "FOOTER_RENDER", n))
        if n > 1:
            before.update(markers(original))
            after.update(markers(page))
        ref = measure(original)[1]
        actual = measure(page)[1]
        if len(ref) != len(actual):
            issues.append(("BORDER_COUNT", n, len(actual), len(ref)))
        for i, ((y0, x0, w0), (y, x, w)) in enumerate(zip(ref, actual), 1):
            if abs(y - y0) > TOL:
                issues.append(("BORDER_VERTICAL", n, i, round(y-y0, 1)))
            if abs(x - x0) > TOL or abs(w - w0) > TOL:
                issues.append(("BORDER_DRIFT", n, i, round(x-x0, 1), round(w-w0, 1)))
    # Report displaced headings on their actual pages, even after the
    # reference ends. Keep both page-count and vertical drift findings.
    for index in range(len(filled), len(source)):
        before.update(markers(source[index]))
    for index in range(len(source), len(filled)):
        after.update(markers(filled[index]))
    for i, (key, (n, x, y, font, size)) in enumerate(before.items(), 1):
        if key not in after:
            issues.append(("MISSING_MARKER", n, i))
            continue
        pn, px, py, face, pt = after[key]
        positions.append(dict(marker=i, source_page=n, page=pn, dx=round(px-x, 1),
                              dy=round(py-y, 1) if n == pn else None))
        if pn != n or abs(py-y) > TOL:
            issues.append(("MARKER_VERTICAL", pn, i, n, round(py-y, 1)))
        if abs(px-x) > TOL:
            issues.append(("MARKER_LEFT", pn, i, round(px-x, 1)))
        if (font, size) != (face, pt):
            issues.append(("MARKER_FONT", pn, i))
    return issues, positions


def scenario_checks(pages, scenarios):
    """Check each occurrence, including pages beyond the end of the original."""
    issues, sequence = [], []
    current = None
    in_steps = False
    for n, (lines, rules) in enumerate(pages, 1):
        if not lines:
            continue
        if n > 6 and re.fullmatch(r"[a-zA-Z]", lines[0][-1]) and rules:
            issues.append(("SPLIT_TABLE_WORD", n))
        if lines[-1][-1].startswith("Feedback dari "):
            issues.append(("ORPHAN_HEADING", n))
        for y, x, _, value in lines:
            if value in ("7.", "Keputusan Penerimaan Bug") and x < 110:
                current = None
            match = re.match(r"Scenario #(\d+):", value)
            if match:
                current = dict(number=int(match[1]), page=n, labels=[], steps=[])
                sequence.append(current)
                in_steps = False
            if current is None:
                continue
            if value in ("Scenario ID", "Status") and n != current["page"]:
                issues.append(("SPLIT_DETAIL_TABLE", n))
            label = LABEL.match(value)
            if label and not match:
                current["labels"].append(label[1])
                in_steps = value == "Langkah Test:"
            if in_steps and re.fullmatch(r"\d+\.", value):
                current["steps"].append(int(value[:-1]))
                if abs(x - 114.7) > TOL or not any(
                        abs(y-b) < 2 and abs(a-144.1) <= TOL for b, a, _, _ in lines):
                    issues.append(("STEP_LEFT", n))
    if len(sequence) != len(scenarios):
        issues.append(("SCENARIO_COUNT_RENDER", len(sequence), len(scenarios)))
    for i, (group, row) in enumerate(zip(sequence, scenarios), 1):
        if group["number"] != i or group["labels"] != [
                "Business Flow:", "Given", "When", "Then", "Langkah Test:",
                "Expected Result:", "Actual Result:", "Evidence:", "Notes/Comments:"]:
            issues.append(("DETAIL_ORDER_RENDER", group["page"], i))
        if group["steps"] != list(range(1, len(row["steps"])+1)):
            issues.append(("STEP_ORDER_RENDER", group["page"], i))
    return issues


def all_bands(source, filled):
    """Independently verify the v2 running bands, including dynamic page numbers."""
    import pymupdf

    def bands(page):
        # Exclude only the page counter. Validate its text separately below.
        boxes = [(0, 0, 595, 89), (0, 89, 436, 102), (490, 89, 595, 102),
                 (0, 102, 595, TOP), (0, 746, 595, 842)]
        return [page.get_pixmap(clip=pymupdf.Rect(*box)).digest for box in boxes]

    issues = []
    expected = bands(source[1])
    for n in range(1, len(filled)):
        page = filled[n]
        if page.rect != source[1].rect or bands(page) != expected:
            issues.append(("RUNNING_BAND", n+1))
        if not re.search(rf"Halaman\s*:\s*{n+1}\s+dari\s+{len(filled)}\b",
                         page.get_text(clip=pymupdf.Rect(355, 85, 534, 105))):
            issues.append(("PAGE_FIELD", n+1))
    return issues


def main(argv):
    if len(argv) not in (2, 3):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        import pymupdf
        with pymupdf.open(argv[0]) as source, pymupdf.open(argv[1]) as filled:
            pages = list(map(measure, filled))
            scenarios = None
            if len(argv) == 3:
                with open(argv[2], encoding="utf-8") as f:
                    scenarios = json.load(f)["scenarios"]
                if not isinstance(scenarios, list) or not scenarios:
                    raise ValueError("expected nonempty scenario inventory")
            result = compare(scan(map(measure, source)), scan(pages),
                             len(scenarios) if scenarios else None)
            if scenarios:
                result["findings"].extend(scenario_checks(pages, scenarios))
                result["findings"].extend(all_bands(source, filled))
            issues, result["positions"] = page_checks(source, filled)
            result["findings"].extend(issues)
    except (ImportError, ValueError, OSError, RuntimeError, KeyError, TypeError, IndexError) as exc:
        print(f"Render check unavailable: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(bool(result["findings"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
