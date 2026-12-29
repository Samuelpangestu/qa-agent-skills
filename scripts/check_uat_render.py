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


def table_token_checks(pages, values):
    """Catch unexpected splits even when a proportional-font width estimate fits."""
    from collections import Counter
    from check_uat_doc import _is_token_like, _token_segments

    expected = Counter()
    for key, value in values.items():
        block, run, _ = map(int, key.split("."))
        if not (block == 109 and run >= 4 and run % 4 in (1, 2)
                or block == 362 and run >= 4 and run % 4 == 2):
            continue
        for word in value.split():
            token = _is_token_like(word)
            if token:
                expected.update(_token_segments(token))
    # Never echo potentially sensitive text. Consume occurrences, not just
    # unique matches. A repeated vault prefix must survive in every row.
    seen = Counter(word for n, (lines, _) in enumerate(pages, 1) if n >= 7
                   for _, _, _, value in lines for word in value.split())
    missing = 0
    for segment, count in expected.items():
        occurrences = sum(n * word.count(segment) for word, n in seen.items())
        missing += max(0, count - occurrences)
    return [("SPLIT_TOKEN_RENDER", missing)] if missing else []


def toc_updates(pages, values):
    """Resolve existing cached digits only. Fail on missing or ambiguous headings."""
    updates = {}
    for key, title in values.items():
        if not key.startswith("32.") or not key.endswith(".0") or not title:
            continue
        name = re.sub(r"^[.0-9]+ ", "", title)
        matches = [n for n, (lines, _) in enumerate(pages, 1)
                   if any(x <= 155 and re.sub(r"^[.0-9]+ ", "", text) == name
                          and (n >= 7 or (name.startswith("DAFTAR ") and y < 170))
                          for y, x, _, text in lines)]
        if len(matches) != 1:
            raise ValueError("check the TOC heading for " + key)
        updates[key[:-1] + "1"] = str(matches[0])
    return updates


def heading_numbers(pages, values):
    """Compare chapter prefixes even if Writer draws them as separate spans."""
    issues = []
    for key, title in values.items():
        if not key.startswith("32.") or not key.endswith(".0"):
            continue
        prefix, _, name = title.partition(" ")
        if not re.fullmatch(r"(?:\d+\.)+", prefix):
            continue
        hits = []
        for n, (lines, _) in enumerate(pages[6:], 7):
            for y, x, _, value in lines:
                if x > 155 or re.sub(r"^[.0-9]+ ", "", value) != name:
                    continue
                row = " ".join(t for _, t in sorted(
                    (a, t) for z, a, _, t in lines if a <= x and abs(y-z) < TOL))
                if re.match(r"^[0-9.]+ ", row):
                    hits.append((n, row == title))
        if len(hits) != 1 or not hits[0][1]:
            issues.append(("HEADING_NUMBER", prefix, [n for n, _ in hits]))
    return issues


def split_labels(pages):
    """Find fragments inside the same column, even in the reference PDF."""
    labels = {"N": "o", "Priorita": "s", "Tracebi": "lity", "Faile": "d",
              "Mediu": "m", "Feasibilit": "y", "Probabilita": "s", "Dampa": "k"}
    pairs = set(labels.items())
    for label in ("Prioritas", "Traceability", "Tracebility", "Kredensial", "Feasibility"):
        pairs.update((label[:i], label[i:]) for i in range(1, len(label)))
    starts = {a for a, _ in pairs}
    results = []
    for n, (lines, rules) in enumerate(pages, 1):
        if n < 7 or not rules:
            continue
        for y, x, right, word in lines:
            if word not in starts:
                continue
            options = [(n, z, a, b, t) for z, a, b, t in lines if 5 < z-y < 24]
            if n < len(pages) and y > BOTTOM-48:
                options.extend((n+1, z, a, b, t) for z, a, b, t in pages[n][0] if z < TOP+35)
            for page, _, left, end, text in options:
                if (word, text) in pairs and (abs(left-x) <= TOL or abs(left+end-x-right) <= 2*TOL):
                    results.append(("SPLIT_CELL_WORD", n, page, word+text, x))
                    break
    return results


def flow_checks(pages, values=None):
    """Flag content that has lost its table, condition or heading across a page."""
    issues = []
    pic_page = None
    deadline_page = None
    tails = {"Must be resolved before release", "Can be resolved post-release dengan monitoring"}
    for n in (270, 275):
        value = (values or {}).get(f"{n}.0.0", "").strip()
        if value not in ("", "—", "Tidak berlaku"):
            tails.add(" ".join(value.split()))
    for n, (lines, rules) in enumerate(pages, 1):
        if n < 7 or not lines:
            continue
        if rules and lines[-1][0] < TOP + 100 and n < len(pages):
            issues.append(("TABLE_FRAGMENT", n))
        for i, (y, x, right, value) in enumerate(lines):
            if value in ("Screenshot:", "Video:") and i+1 < len(lines):
                z, left, _, _ = lines[i+1]
                if abs(z-y) < TOL and left-right > 36:
                    issues.append(("EVIDENCE_GAP", n, round(left-right, 1)))
            if (re.search(r"\b\d{2}-(?:\d{2}-)?$", value)
                    and i+1 < len(lines) and re.match(r"^(?:\d{2}-)?\d{4}\b", lines[i+1][3])):
                issues.append(("SPLIT_DATE", n))
            if (value in ("Jenis Device", "Screen Resolution", "Versi OS", "Model")
                    and rules and lines[-1][0] - y < 22 and n < len(pages)
                    and any(v.startswith(("Desktop", "Mobile")) for _, _, _, v in pages[n][0][:8])):
                issues.append(("ORPHAN_TABLE_HEADER", n))
            if n < len(pages) and value in ("Notes/Comments:", "Actual Result:", "Expected Result:",
                                             "Langkah Test:", "Business Flow:", "Evidence:") and y == lines[-1][0]:
                issues.append(("ORPHAN_LABEL", n))
            if value in ("Software", "Hardware", "Issue", "Scenario ID", "Bug ID"):
                # A header at the bottom has no data row beneath it.
                if lines[-1][0] - y < 5 and rules and value != "Scenario ID":
                    issues.append(("ORPHAN_TABLE_HEADER", n))
            if value.startswith("PIC:"):
                pic_page = n
            if re.match(r"Target: \d\d-\d\d-\d{4}", value):
                if pic_page and n != pic_page:
                    issues.append(("SPLIT_CONDITION", pic_page, n))
                pic_page = None
                deadline_page = n
            if value in tails:
                if deadline_page and n != deadline_page:
                    issues.append(("SPLIT_CONDITION", deadline_page, n))
                deadline_page = None
            if re.match(r"X[A-Z]", value) and 140 < x < 148:
                issues.append(("CHECKBOX_SPACING", n))
    return sorted(set(issues))


def flow_evidence(filled, pages, findings, bands):
    """Keep strict findings intact. Measure comparable anchors to explain drift."""
    details = []
    for n, (lines, rules) in enumerate(pages, 1):
        for y, x, _, value in lines:
            if re.match(r"Scenario #\d+:", value):
                border = next((r for r in rules if r[0] > y), None)
                details.append(dict(page=n, left=x, top_border=border))
    return dict(page_count=len(pages), strict_count=len(findings), scenario_positions=details,
                running_pages=len(filled)-1, running_errors=bands,
                fragments=[dict(page=i+1, lines=len(lines), borders=rules)
                           for i, (lines, rules) in enumerate(pages)
                           if ("TABLE_FRAGMENT", i+1) in findings])


def toc_mismatches(pages, values):
    """Compare all three sources: printed TOC, cached input and rendered headings."""
    updates = toc_updates(pages, values)
    printed = {}
    for lines, _ in pages[2:4]:
        for y, x, _, page in lines:
            if x > 460 and page.isdigit():
                for z, left, _, title in lines:
                    if left < 230 and abs(z-y) < 2:
                        printed[title] = page
    errors = []
    for key, actual in updates.items():
        cached = values.get(key)
        visible = printed.get(values[key[:-1]+"0"])
        if visible != actual or cached != actual:
            errors.append(dict(slot=key, printed=visible, cached=cached, expected=actual))
    return errors, len(updates), len(printed)


def main(argv):
    if len(argv) == 4 and argv[0] == "--toc":
        import pymupdf
        with open(argv[2], encoding="utf-8") as f:
            data = json.load(f)
        with pymupdf.open(argv[1]) as pdf:
            updates = toc_updates(list(map(measure, pdf)), data["values"])
        if len(updates) != 41:
            raise ValueError("supply the full revised TOC inventory")
        data["values"].update(updates)
        with open(argv[3], "x", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return 0

    if len(argv) not in (2, 3):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        import pymupdf
        with pymupdf.open(argv[0]) as source, pymupdf.open(argv[1]) as filled:
            pages = list(map(measure, filled))
            reference = list(map(measure, source))
            scenarios = None
            if len(argv) == 3:
                with open(argv[2], encoding="utf-8") as f:
                    data = json.load(f)
                    scenarios = data["scenarios"]
                if not isinstance(scenarios, list) or not scenarios:
                    raise ValueError("expected nonempty scenario inventory")
            result = compare(scan(reference), scan(pages),
                             len(scenarios) if scenarios else None)
            if scenarios:
                result["findings"].extend(scenario_checks(pages, scenarios))
                bands = all_bands(source, filled)
                result["findings"].extend(bands)
                values = data.get("values", {})
                result["findings"].extend(table_token_checks(pages, values))
                result["findings"].extend(flow_checks(pages, values))
                result["findings"].extend(split_labels(pages))
                result["template_findings"].extend(split_labels(reference))
                if any("Log Sesi UAT" in v for lines, _ in pages[6:] for _, _, _, v in lines):
                    result["findings"].extend(heading_numbers(pages, values))
                    result["template_findings"].extend(heading_numbers(reference, values))
                    errors, count, printed = toc_mismatches(pages, values)
                    result["toc"] = dict(entries=count, printed=printed, mismatches=errors,
                                         printed_errors=sum(e["printed"] != e["expected"] for e in errors),
                                         cache_errors=sum(e["cached"] != e["expected"] for e in errors))
                    if errors or count != 41 or printed != 41:
                        result["findings"].append(("STALE_TOC", len(errors)))
            issues, result["positions"] = page_checks(source, filled)
            result["findings"].extend(issues)
            if scenarios:
                result["evidence"] = flow_evidence(filled, pages, result["findings"], bands)
    except (ImportError, ValueError, OSError, RuntimeError, KeyError, TypeError, IndexError) as exc:
        print(f"Render check unavailable: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(bool(result["findings"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
