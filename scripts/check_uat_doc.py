#!/usr/bin/env python3
"""Validate a UAT report (template 03_UAT_REPORT v2) against uat-doc v1.2.1 rules.

Checks canonical headings/order, execution arithmetic (pass rate =
Passed / Total in-scope scenarios), narrative metric claims reconciled
against the metric table (executed = Passed + Failed; Blocked and Not
Executed are not executed), Count cells that duplicate the Persentase
column, claimed ID lengths vs the actual ID token, copyright identity,
whole-paragraph bold label overflow, bug statistics vs listed bug status,
exactly one final decision (mode C), CONDITIONAL conditions with PIC +
deadline, mode A carrying no results/decision, sourceQuote + evidence on
every scenario, traceability AC <-> scenario, no password column / secret
values, agent recommendation vs stakeholder decision, and Indonesian
narrative in 1.1 Tujuan Dokumen and the 9. KESIMPULAN & KEPUTUSAN intro.
For .docx it also flags orphan media parts (embedded but unreferenced)
and register columns too narrow for their ID/URL/hash tokens. With
--template TEMPLATE.docx, table widths (tblW/grid) of the filled copy
are compared against the template; drift needs a documented exception
marker ("pengecualian lebar tabel" / "table width exception").

Usage: python3 scripts/check_uat_doc.py [--template TEMPLATE.docx] FILE [FILE ...]
Exit 0 when no findings, 1 otherwise. Findings print as CODE: message.
"""
import posixpath
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

# Canonical headings of template 03_UAT_REPORT v2 (qa-document-templates),
# exact text + level, in order. Content without a template heading
# (AC traceability, scenarios, bug statistics, agent recommendation,
# CONDITIONAL conditions, dissent) lives in bold-labelled blocks/tables
# under these headings -- never in new H2/H3 headings.
CANONICAL_HEADINGS = [
    (2, "INFORMASI DOKUMEN"),
    (2, "HISTORY PERUBAHAN"),
    (2, "DIBUAT OLEH"),
    (2, "PERSETUJUAN UAT"),
    (2, "DAFTAR ISI"),
    (2, "DAFTAR GAMBAR"),
    (2, "DAFTAR TABEL"),
    (2, "1. Pendahuluan"),
    (3, "1.1 Tujuan Dokumen"),
    (3, "1.2 Tujuan UAT"),
    (3, "1.3 Partisipan UAT"),
    (2, "2. SCOPE UAT"),
    (3, "2.1 Yang Termasuk (In Scope)"),
    (3, "2.2 Yang Tidak Termasuk (Out of Scope)"),
    (2, "3. DETAIL PELAKSANAAN"),
    (3, "3.1 Periode Pelaksanaan"),
    (3, "3.2 Environment"),
    (3, "3.3 Device & Browser"),
    (3, "3.4 Test Accounts"),
    (2, "4. RISIKO UAT"),
    (3, "4.1 Risk Assessment"),
    (2, "5. UAT Criteria"),
    (3, "5.1 Entry Criteria"),
    (3, "5.2 Exit Criteria"),
    (2, "6. HASIL TESTING"),
    (3, "6.1 Ringkasan Keseluruhan"),
    (3, "6.2 Hasil per Feature"),
    (3, "6.3 Hasil per Prioritas"),
    (3, "6.4 Detail Hasil Testing"),
    (3, "6.5 Log Sesi UAT"),
    (2, "7. Keputusan Penerimaan Bug"),
    (2, "8. FEEDBACK & ISSUES"),
    (3, "8.1 Feedback Stakeholder"),
    (3, "8.2 Usability Issues"),
    (3, "8.3 Feature Enhancement Requests"),
    (2, "9. KESIMPULAN & KEPUTUSAN"),
    (3, "9.1 Keputusan Akhir"),
    (3, "9.2 Rekomendasi Pasca UAT"),
    (2, "10. Lampiran"),
    (3, "10.1 Referensi Test Scenarios"),
    (3, "10.2 Bug Reports"),
    (3, "10.3 Test Evidence"),
    (3, "10.4 Approval Document"),
    (3, "10.5 Referensi PRD"),
    (3, "10.6 Informasi Kontak"),
]

SAFE_SECRET_VALUES = {"", "-", "—", "n/a", "na", "redacted", "[redacted]",
                      "tidak dicatat", "not recorded", "vault", "[needs confirmation]"}
ID_STOPWORDS = {"dan", "yang", "untuk", "dengan", "adalah", "tidak", "pada",
                "dari", "ini", "dalam", "atau", "sudah", "belum", "keputusan"}


# Heading text in Samuel's source Google Doc / Template UAT.docx is
# unnumbered; the markdown template adds numbering plus Informasi
# Dokumen/History/Log Sesi enhancements. A filled .docx copy therefore
# keeps the source headings verbatim -- the checker normalises them to
# canonical headings instead of demanding markdown numbering in Word.
DOCX_HEADING_ALIASES = {
    "DIBUAT OLEH": "DIBUAT OLEH", "PERSETUJUAN UAT": "PERSETUJUAN UAT",
    "DAFTAR ISI": "DAFTAR ISI", "DAFTAR GAMBAR": "DAFTAR GAMBAR",
    "DAFTAR TABEL": "DAFTAR TABEL", "Pendahuluan": "1. Pendahuluan",
    "Tujuan Dokumen": "1.1 Tujuan Dokumen", "Tujuan UAT": "1.2 Tujuan UAT",
    "Partisipan UAT": "1.3 Partisipan UAT", "SCOPE UAT": "2. SCOPE UAT",
    "Yang Termasuk (In Scope)": "2.1 Yang Termasuk (In Scope)",
    "Yang Tidak Termasuk (Out of Scope)": "2.2 Yang Tidak Termasuk (Out of Scope)",
    "DETAIL PELAKSANAAN": "3. DETAIL PELAKSANAAN",
    "Periode Pelaksanaan": "3.1 Periode Pelaksanaan",
    "Environment": "3.2 Environment", "Device & Browser": "3.3 Device & Browser",
    "Test Accounts": "3.4 Test Accounts", "RISIKO UAT": "4. RISIKO UAT",
    "Risk Assessment": "4.1 Risk Assessment", "UAT Criteria": "5. UAT Criteria",
    "Entry Criteria": "5.1 Entry Criteria", "Exit Criteria": "5.2 Exit Criteria",
    "HASIL TESTING": "6. HASIL TESTING",
    "Ringkasan Keseluruhan": "6.1 Ringkasan Keseluruhan",
    "Hasil per Feature": "6.2 Hasil per Feature",
    "Hasil per Prioritas": "6.3 Hasil per Prioritas",
    "Detail Hasil Testing": "6.4 Detail Hasil Testing",
    "Keputusan Penerimaan Bug": "7. Keputusan Penerimaan Bug",
    "FEEDBACK & ISSUES": "8. FEEDBACK & ISSUES",
    "Feedback Stakeholder": "8.1 Feedback Stakeholder",
    "Usability Issues": "8.2 Usability Issues",
    "Feature Enhancement Requests": "8.3 Feature Enhancement Requests",
    "KESIMPULAN & KEPUTUSAN": "9. KESIMPULAN & KEPUTUSAN",
    "Keputusan Akhir": "9.1 Keputusan Akhir",
    "Rekomendasi Pasca UAT": "9.2 Rekomendasi Pasca UAT",
    "Lampiran": "10. Lampiran",
    "Referensi Test Scenarios": "10.1 Referensi Test Scenarios",
    "Bug Reports": "10.2 Bug Reports", "Test Evidence": "10.3 Test Evidence",
    "Approval Document": "10.4 Approval Document",
    "Referensi PRD": "10.5 Referensi PRD", "Informasi Kontak": "10.6 Informasi Kontak",
}
# Markdown-template enhancements absent as headings in the source .docx.
DOCX_OPTIONAL_HEADINGS = {"INFORMASI DOKUMEN", "HISTORY PERUBAHAN",
                          "6.5 Log Sesi UAT"}


def docx_to_markdown(path):
    """Extract a filled .docx template copy to checker markdown.

    Stdlib only. Heading styles become markdown headings (source .docx
    aliases normalised to canonical), tables become pipe tables, other
    paragraphs keep their text; bold-only paragraphs stay bold blocks.
    """
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    body = root.find("w:body", ns)
    out = []

    def para_text(p):
        return "".join(t.text or "" for t in p.iterfind(".//w:t", ns)).strip()

    def para_style(p):
        el = p.find("./w:pPr/w:pStyle", ns)
        return el.get(f"{{{ns['w']}}}val", "") if el is not None else ""

    def para_bold(p):
        runs = p.findall("./w:r", ns)
        return bool(runs) and all(r.find("./w:rPr/w:b", ns) is not None
                                  for r in runs if para_text(r))

    for child in body:
        tag = child.tag.rsplit("}", 1)[-1]
        if tag == "p":
            text = para_text(child)
            if not text:
                continue
            style = para_style(child)
            m = re.match(r"Heading(\d)", style)
            if m:
                level = int(m.group(1)) + 1
                out.append("#" * level + " " +
                           DOCX_HEADING_ALIASES.get(text, text))
            elif para_bold(child):
                out.append(f"**{text}**")
            else:
                out.append(text)
        elif tag == "tbl":
            for row in child.findall("./w:tr", ns):
                cells = []
                for cell in row.findall("./w:tc", ns):
                    cells.append(" / ".join(
                        para_text(p) for p in cell.findall("./w:p", ns)
                        if para_text(p)).replace("|", "/"))
                if any(cells):
                    out.append("| " + " | ".join(cells) + " |")
            out.append("")
        elif tag == "sdt":
            text = " ".join(t.text or "" for t in child.iterfind(".//w:t", ns))
            if text.strip():
                out.append(text.strip())
    return "\n".join(out)


def headings(text):
    return [(len(m.group(1)), m.group(2).strip())
            for m in re.finditer(r"^(#{1,6})\s+(.+?)\s*$", text, re.M)]


def section(text, title):
    """Return body under heading containing title, up to next same/higher heading."""
    lines = text.splitlines()
    out, level = [], None
    for line in lines:
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if m:
            if level is not None and len(m.group(1)) <= level:
                break
            if level is None and title.lower() in m.group(2).lower():
                level = len(m.group(1))
                continue
        if level is not None:
            out.append(line)
    return "\n".join(out)


def section_intro(text, title):
    """Body directly under heading containing title, before any subheading."""
    lines, out, active = text.splitlines(), [], False
    for line in lines:
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if m:
            if active:
                break
            if title.lower() in m.group(2).lower():
                active = True
                continue
        if active:
            out.append(line)
    return "\n".join(out)


def block(text, label):
    """Body of a bold-labelled block (**Label**) up to next block/heading."""
    lines, out, active = text.splitlines(), [], False
    for line in lines:
        if re.match(r"^\*\*.+\*\*\s*$", line.strip()):
            if active:
                break
            if label.lower() in line.lower():
                active = True
                continue
        if active and re.match(r"^#{1,6}\s+", line):
            break
        if active:
            out.append(line)
    return "\n".join(out)


def tables(text):
    """Yield lists of rows; each row is a list of trimmed cells (separator dropped)."""
    rows = []
    for line in text.splitlines() + [""]:
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cells):
                continue
            rows.append(cells)
        elif rows:
            yield rows
            rows = []


def find_table(text, header_needles):
    for rows in tables(text):
        if rows and all(any(n.lower() in c.lower() for c in rows[0])
                        for n in header_needles):
            return rows
    return None


def metric_map(text):
    """Metric|Count style rows anywhere -> {normalised metric: value string}."""
    out = {}
    for rows in tables(text):
        for row in rows[1:]:
            if len(row) >= 2:
                out[row[0].strip().strip("*").lower()] = row[1].strip().strip("*")
    return out


def as_int(value):
    m = re.search(r"-?\d+", value or "")
    return int(m.group()) if m else None


COPYRIGHT_GENERIC = {"pt", "cv", "inc", "ltd", "llc", "tbk", "the", "and",
                     "dan", "dummy", "copyright", "all", "rights",
                     "reserved", "hak", "cipta", "dilindungi"}


def narrative_metric_findings(text, total, passed, failed, blocked, not_exec):
    """Reconcile narrative number claims against the 6.1 metric table.

    Executed = Passed + Failed (Blocked / Not Executed were not executed).
    Only non-table lines are scanned; patterns cover Indonesian + English.
    """
    if None in (total, passed, failed, blocked, not_exec):
        return []
    executed = passed + failed
    expect = {"executed": executed, "total": total, "passed": passed,
              "failed": failed, "blocked": blocked, "not_exec": not_exec}
    out = []
    seen = set()

    def claim(kind, value, line):
        key = (kind, value, line.strip())
        if value != expect[kind] and key not in seen:
            seen.add(key)
            out.append(("NARRATIVE_METRIC_MISMATCH",
                        f"narrative claims {kind}={value} but the metric "
                        f"table gives {expect[kind]} (Total={total}, "
                        f"Passed={passed}, Failed={failed}, "
                        f"Blocked={blocked}, Not Executed={not_exec}, "
                        f"Executed=Passed+Failed={executed}): "
                        f"{line.strip()[:120]!r}"))

    scen = r"(?:skenario|scenarios?)"
    for line in text.splitlines():
        if line.strip().startswith(("|", "#")):
            continue
        low = line.lower()
        # "N dari M skenario ... dieksekusi" / "N of M scenarios executed"
        for m in re.finditer(
                r"\b(\d+)\s+(?:dari|of)\s+(\d+)\s+" + scen +
                r"\b[^.\n]{0,40}?\b(?:dieksekusi|tereksekusi|executed)\b", low):
            claim("executed", int(m.group(1)), line)
            claim("total", int(m.group(2)), line)
        # "N/M skenario dieksekusi" fraction form
        for m in re.finditer(
                r"\b(\d+)\s*/\s*(\d+)\s+" + scen +
                r"\b[^.\n]{0,40}?\b(?:dieksekusi|tereksekusi|executed)\b", low):
            claim("executed", int(m.group(1)), line)
            claim("total", int(m.group(2)), line)
        # "N skenario ... dieksekusi" (not the dari/of form handled above)
        for m in re.finditer(
                r"(?<!dari )(?<!of )\b(\d+)\s+" + scen +
                r"\b[^.\n]{0,30}?\b(?:dieksekusi|tereksekusi|executed)\b", low):
            claim("executed", int(m.group(1)), line)
        # "dieksekusi sebanyak N" / "executed N scenarios"
        for m in re.finditer(
                r"\b(?:dieksekusi|tereksekusi)\s+sebanyak\s+(\d+)", low):
            claim("executed", int(m.group(1)), line)
        for m in re.finditer(r"\bexecuted\s+(\d+)\s+" + scen, low):
            claim("executed", int(m.group(1)), line)
        # execution rate percentage
        for m in re.finditer(
                r"(?:execution rate|tingkat eksekusi|persentase eksekusi|"
                r"rate eksekusi)[^%\n]{0,40}?(\d+(?:[.,]\d+)?)\s*%", low):
            if total:
                want = executed / total * 100
                got = float(m.group(1).replace(",", "."))
                if abs(got - want) > 0.11:
                    out.append(("NARRATIVE_METRIC_MISMATCH",
                                f"narrative execution rate {got}% != "
                                f"Executed/Total {executed}/{total} = "
                                f"{want:.1f}%: {line.strip()[:120]!r}"))
        # total / passed / failed / blocked / not-executed claims
        for kind, pat in (
                ("total", r"\btotal\s+(?:sebanyak\s+)?(\d+)\s+" + scen),
                ("total", r"\b(\d+)\s+" + scen + r"\s+(?:in-scope|total)\b"),
                ("passed", r"\b(\d+)\s+(?:" + scen + r"\s+)?"
                           r"(?:lulus|passed)\b"),
                ("failed", r"\b(\d+)\s+(?:" + scen + r"\s+)?"
                           r"(?:gagal|failed)\b"),
                ("blocked", r"\b(\d+)\s+(?:" + scen + r"\s+)?"
                            r"(?:blocked|terblokir)\b"),
                ("not_exec", r"\b(\d+)\s+(?:" + scen + r"\s+)?"
                             r"(?:belum dieksekusi|not executed)\b")):
            for m in re.finditer(pat, low):
                claim(kind, int(m.group(1)), line)
    return out


def id_length_findings(text):
    """Flag "N karakter/characters" claims that disagree with the ID token
    on the same line (e.g. spreadsheet ID said to be 44 chars, actually 42).
    Lines without a long ID-like token are ignored (no false positives on
    generic length rules)."""
    out = []
    for line in text.splitlines():
        claims = [int(n) for n in re.findall(
            r"(\d+)\s*(?:karakter|characters?|chars?)\b", line, re.I)]
        claims += [int(n) for n in re.findall(
            r"(\d+)[- ]character\b", line, re.I)]
        if not claims:
            continue
        tokens = [t for t in re.findall(r"[A-Za-z0-9][A-Za-z0-9_-]{15,}", line)
                  if not t.isdigit()]
        if not tokens or any(len(t) in claims for t in tokens):
            continue
        token = max(tokens, key=len)
        out.append(("ID_LENGTH_MISMATCH",
                    f"claimed ID length {claims[0]} karakter but the ID "
                    f"token on the line is {len(token)} characters: "
                    f"{line.strip()[:120]!r}"))
    return out


def copyright_findings(text):
    """Flag a copyright line naming an owner that appears nowhere else in
    the document identity (leftover template owner). Conservative: the
    name must have a distinctive token and none of its distinctive tokens
    may appear outside copyright lines."""
    lines = text.splitlines()
    body = "\n".join(l for l in lines
                     if not re.search(r"©|copyright|hak cipta", l, re.I)).lower()
    out = []
    for line in lines:
        if not re.search(r"©|copyright|hak cipta", line, re.I):
            continue
        m = re.search(r"(?:©|copyright|hak cipta)\s*(?:\d{4}\s*)?"
                      r"([A-Za-z][A-Za-z0-9&.'-]*(?:\s+[A-Za-z][A-Za-z0-9&.'-]*){0,5})",
                      line, re.I)
        if not m:
            continue
        name = m.group(1).split(". ")[0].strip(" .")
        distinctive = [w.lower().strip(".'-") for w in name.split()
                       if w.lower().strip(".'-") not in COPYRIGHT_GENERIC
                       and len(w) > 2]
        if distinctive and not any(
                re.search(r"\b" + re.escape(w) + r"\b", body)
                for w in distinctive):
            out.append(("COPYRIGHT_IDENTITY_MISMATCH",
                        f"copyright names {name!r} which appears nowhere "
                        "else in the document identity; the input/dummy "
                        "identity applies to copyright/header/footer/cover "
                        "too — replace it or remove it"))
    return out


def label_bold_findings_md(text):
    """Markdown form of label bold overflow: a whole line bolded as
    **Label: long content** — only the label may be bold."""
    out = []
    for line in text.splitlines():
        m = re.match(r"^\s*(?:[-*]\s*)?\*\*([^*:\n]{2,40}):\s+([^*]{20,})\*\*\s*$",
                     line)
        if m and len(m.group(2).strip()) > len(m.group(1)):
            out.append(("LABEL_BOLD_OVERFLOW",
                        f"whole paragraph is bold ({m.group(1).strip()!r}: "
                        "...); bold the label only, the content stays "
                        "regular in its context font"))
    return out


def check(text, docx=False):
    findings = []

    def add(code, msg):
        findings.append((code, msg))

    # --- canonical headings present and in order ---
    found = headings(text)
    positions = []
    for want in CANONICAL_HEADINGS:
        match = [i for i, h in enumerate(found) if h == want]
        if not match and not (docx and want[1] in DOCX_OPTIONAL_HEADINGS):
            add("MISSING_HEADING",
                f"canonical heading missing: {'#' * want[0]} {want[1]!r}")
        elif match:
            positions.append(match[0])
    if positions != sorted(positions):
        add("HEADING_ORDER", "canonical headings are out of order")
    for level, title in found:
        if level in (2, 3) and (level, title) not in CANONICAL_HEADINGS:
            add("NON_CANONICAL_HEADING",
                f"non-canonical heading {'#' * level} {title!r}; use a "
                "bold-labelled block/table under a canonical heading")

    # --- surviving template placeholders (SDT cover included via extraction) ---
    for m in re.finditer(r"\[([^\[\]\n]{1,80})\](?!\()", text):
        token = m.group(1).strip()
        if token.lower() in ("", "x", "needs confirmation", "redacted",
                             "dummy"):
            continue
        add("TEMPLATE_PLACEHOLDER",
            f"template placeholder [{token}] survives; fill it from source "
            "data or mark [Needs confirmation]")

    # --- mode ---
    m = re.search(r"(?im)^\s*(?:\*\*)?Mode(?:\*\*)?\s*[:|]\s*([ABC])\b", text)
    mode = m.group(1).upper() if m else None
    if mode is None:
        add("MISSING_MODE", "document must declare Mode: A, B, or C")

    # --- password column / secret values ---
    for rows in tables(text):
        if rows and any(c.lower() == "password" for c in rows[0]):
            add("PASSWORD_PRESENT", "test-account table has a Password column; "
                "record a vault reference only, never a password")
    for m in re.finditer(r"(?im)\b(password|kata sandi|api[_ -]?key|access[_ -]?token|"
                         r"secret|token)\s*[:=]\s*(\S+)", text):
        value = m.group(2).strip("`*.,;").lower()
        if value not in SAFE_SECRET_VALUES and not value.startswith("["):
            add("SECRET_PRESENT", f"possible secret value after {m.group(1)!r}; "
                "secrets/PII must never be recorded in a UAT report")
    if re.search(r"-----BEGIN [A-Z ]*PRIVATE KEY-----", text):
        add("SECRET_PRESENT", "private key material present")

    # --- execution arithmetic: pass rate = Passed / Total in-scope ---
    metrics = metric_map(section(text, "6. HASIL TESTING"))
    total = as_int(metrics.get("total scenario") or metrics.get("total skenario")
                   or metrics.get("total"))
    passed = as_int(metrics.get("passed"))
    failed = as_int(metrics.get("failed"))
    blocked = as_int(metrics.get("blocked"))
    not_exec = as_int(metrics.get("not executed") or metrics.get("belum dieksekusi"))
    if None not in (total, passed, failed, blocked, not_exec):
        if passed + failed + blocked + not_exec != total:
            add("ARITHMETIC_TOTAL",
                f"Passed+Failed+Blocked+Not Executed = "
                f"{passed+failed+blocked+not_exec} != Total {total}")
        rate_raw = metrics.get("pass rate", "")
        rate = re.search(r"(\d+(?:[.,]\d+)?)\s*%", rate_raw)
        if rate and total:
            expected = passed / total * 100
            if abs(float(rate.group(1).replace(",", ".")) - expected) > 0.11:
                add("ARITHMETIC_PASS_RATE",
                    f"pass rate {rate.group(1)}% != Passed/Total in-scope "
                    f"{passed}/{total} = {expected:.1f}% (denominator is Total, "
                    "never Executed)")

    # --- narrative claims reconciled against the metric table ---
    for code, msg in narrative_metric_findings(
            text, total, passed, failed, blocked, not_exec):
        add(code, msg)

    # --- Count cell must not duplicate the Persentase column ---
    for rows in tables(text):
        if not rows:
            continue
        header = [c.lower() for c in rows[0]]
        count_i = next((i for i, c in enumerate(header)
                        if c.strip() in ("count", "jumlah")), None)
        pct_i = next((i for i, c in enumerate(header)
                      if "persentase" in c or "percentage" in c
                      or c.strip() == "percent"), None)
        if count_i is None or pct_i is None:
            continue
        for row in rows[1:]:
            if len(row) > count_i and "%" in row[count_i]:
                add("COUNT_PERCENT_DUPLICATION",
                    f"Count cell {row[count_i]!r} contains a percentage "
                    "while a Persentase column exists; Count is the "
                    "fraction/count only, the percentage lives in its "
                    "own column")

    # --- claimed ID length vs actual token; copyright identity; bold label ---
    for code, msg in id_length_findings(text):
        add(code, msg)
    for code, msg in copyright_findings(text):
        add(code, msg)
    for code, msg in label_bold_findings_md(text):
        add(code, msg)

    # --- bug statistics vs listed bugs (Reopened counts as open) ---
    bug_sec = section(text, "7. Keputusan Penerimaan Bug")
    bug_metrics = metric_map(bug_sec)
    bug_total = as_int(bug_metrics.get("total bug"))
    bug_resolved = as_int(bug_metrics.get("resolved"))
    bug_open = as_int(bug_metrics.get("open"))
    if None not in (bug_total, bug_resolved, bug_open):
        if bug_resolved + bug_open != bug_total:
            add("ARITHMETIC_BUG_TOTAL",
                f"Resolved+Open = {bug_resolved+bug_open} != Total Bug {bug_total}")
    sev = find_table(bug_sec, ["severity", "ditemukan"])
    if sev:
        found_sum = 0
        for row in sev[1:]:
            nums = [as_int(c) for c in row[1:4]]
            if None in nums:
                continue
            found_sum += nums[0]
            if nums[1] + nums[2] != nums[0]:
                add("ARITHMETIC_BUG_SEVERITY",
                    f"severity {row[0]}: Resolved+Open != Ditemukan")
        if bug_total is not None and found_sum != bug_total:
            add("ARITHMETIC_BUG_SEVERITY",
                f"severity Ditemukan sum {found_sum} != Total Bug {bug_total}")
    bug_list = find_table(bug_sec, ["bug id", "status"])
    if bug_list and bug_open is not None:
        listed_open = sum(1 for row in bug_list[1:]
                          if any(s in " ".join(row).lower()
                                 for s in ("open", "reopened", "in progress")))
        if listed_open != bug_open:
            add("BUG_STATUS_MISMATCH",
                f"listed Open/Reopened bugs = {listed_open} != Open metric "
                f"{bug_open} (Reopened counts as open)")

    # --- final decision: exactly one in mode C, none in mode A ---
    decision_sec = section(text, "9.1 Keputusan Akhir")
    checked = re.findall(r"(?im)^\s*-\s*\[[xX]\]\s*\*{0,2}"
                         r"(APPROVED|CONDITIONAL|REJECTED)\b", decision_sec)
    if mode == "C" and len(checked) != 1:
        add("DECISION_COUNT",
            f"mode C needs exactly one final decision checked, found "
            f"{len(checked)}: {checked}")
    if mode == "A" and checked:
        add("MODE_A_HAS_RESULTS", "mode A (pre-execution) must not carry a "
            "final decision")
    if checked == ["CONDITIONAL"]:
        cond = block(text, "Syarat bila CONDITIONAL")
        rows = [r for rows_ in tables(cond) for r in rows_[1:]
                if any(c and c not in ("-", "—") for c in r)]
        ok = any(len(r) >= 3 and re.search(r"\d{2}-\d{2}-\d{4}", " ".join(r))
                 for r in rows)
        if not ok:
            add("CONDITIONAL_WITHOUT_CONDITIONS",
                "CONDITIONAL requires at least one condition with PIC and "
                "deadline (DD-MM-YYYY)")

    # --- mode A must not report results ---
    if mode == "A" and passed:
        add("MODE_A_HAS_RESULTS",
            f"mode A (pre-execution) reports Passed={passed}; results belong "
            "to mode B/C")

    # --- agent recommends, stakeholders decide ---
    if re.search(r"(?i)\b(agent|ai)\b[^.\n]{0,40}\b(memutuskan|decides?|"
                 r"final decision|keputusan final)\b", text) and \
            not re.search(r"(?i)(bukan keputusan final|not a final decision|"
                          r"tidak mencentang|tetap kosong|only recommends|"
                          r"hanya memberi rekomendasi)", text):
        add("AGENT_DECISION",
            "agent only recommends; the final decision belongs to Business "
            "Owner + Product Manager + QA Lead")

    # --- dissent must not be contradicted by a unanimity claim ---
    dissent = block(text, "Dissent")
    has_dissent = bool(re.search(r"(?i)(tidak setuju|dissent dari|keberatan dari|"
                                 r"menolak)", dissent)) and \
        not re.search(r"(?i)tidak ada dissent", dissent)
    if has_dissent and re.search(r"(?i)unanimous|semua menyetujui|"
                                 r"seluruhnya setuju", text):
        add("DISSENT_CONTRADICTION",
            "dissent is recorded but the document claims unanimous approval")

    # --- scenarios: sourceQuote, evidence, traceability ---
    scen = find_table(text, ["skenario", "sourcequote", "expected result"])
    scen_ids, scen_ac = set(), set()
    if scen:
        header = [c.lower() for c in scen[0]]
        id_i = next((i for i, c in enumerate(header) if "id" in c), 0)
        ac_i = next((i for i, c in enumerate(header) if c.strip() == "ac"), None)
        sq_i = next(i for i, c in enumerate(header) if "sourcequote" in c)
        st_i = next((i for i, c in enumerate(header) if "status" in c), None)
        ev_i = next((i for i, c in enumerate(header) if "evidence" in c), None)
        for row in scen[1:]:
            if len(row) <= max(sq_i, id_i):
                continue
            sid = row[id_i].strip()
            scen_ids.add(sid)
            if ac_i is not None and len(row) > ac_i:
                scen_ac.add(row[ac_i].strip())
            if row[sq_i].strip() in ("", "-", "—", "TBD") or \
                    "needs confirmation" in row[sq_i].lower():
                add("MISSING_SOURCE_QUOTE",
                    f"scenario {sid} has no verbatim sourceQuote")
            if st_i is not None and ev_i is not None and len(row) > max(st_i, ev_i):
                if row[st_i].strip().upper() == "PASS" and \
                        row[ev_i].strip() in ("", "-", "—"):
                    add("MISSING_EVIDENCE",
                        f"scenario {sid} is PASS without evidence")
    trace = find_table(section(text, "2. SCOPE UAT"), ["ac", "skenario"])
    if trace:
        header = [c.lower() for c in trace[0]]
        ac_i = next(i for i, c in enumerate(header) if "ac" in c)
        sc_i = next(i for i, c in enumerate(header) if "skenario" in c)
        for row in trace[1:]:
            if len(row) <= max(ac_i, sc_i):
                continue
            refs = re.findall(r"UAT-\d+", row[sc_i])
            if not refs:
                add("TRACEABILITY_GAP",
                    f"{row[ac_i]} has no linked UAT scenario")
            for ref in refs:
                if scen_ids and ref not in scen_ids:
                    add("TRACEABILITY_GAP",
                        f"{row[ac_i]} links {ref} which is not in the "
                        "scenario table")
            if scen_ac and row[ac_i].strip() not in scen_ac:
                add("TRACEABILITY_GAP",
                    f"{row[ac_i]} has no scenario carrying that AC id")

    # --- narrative language: Indonesian in Pendahuluan + Kesimpulan ---
    narrative = section_intro(text, "1.1 Tujuan Dokumen") + section_intro(text, "9. KESIMPULAN & KEPUTUSAN")
    words = set(re.findall(r"[a-z]+", narrative.lower()))
    if narrative.strip() and not (words & ID_STOPWORDS):
        add("LANGUAGE_NARRATIVE",
            "narrative sections must be Bahasa Indonesia (technical terms "
            "stay English)")

    return findings


W_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}


def _twips(value):
    """Width attribute as int twips. Some exporters (e.g. Google Docs)
    write fractional twips inherited from the source template
    (w:w="475.685"); round to the nearest twip instead of crashing."""
    try:
        return round(float(value or 0))
    except (TypeError, ValueError):
        return 0


def _docx_tables(path):
    """[(header_signature, tblW_twips|None, [gridCol twips])] per table."""
    with zipfile.ZipFile(path) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    out = []
    for tbl in root.iterfind(".//w:tbl", W_NS):
        tbl_w = tbl.find("./w:tblPr/w:tblW", W_NS)
        width = None
        if tbl_w is not None and tbl_w.get(f"{{{W_NS['w']}}}type") == "dxa":
            width = _twips(tbl_w.get(f"{{{W_NS['w']}}}w", "0"))
        grid = [_twips(g.get(f"{{{W_NS['w']}}}w", "0"))
                for g in tbl.findall("./w:tblGrid/w:gridCol", W_NS)]
        first_row = tbl.find("./w:tr", W_NS)
        signature = ""
        if first_row is not None:
            signature = " | ".join(
                "".join(t.text or "" for t in cell.iterfind(".//w:t", W_NS)).strip().lower()
                for cell in first_row.findall("./w:tc", W_NS))
        out.append((signature, width, grid))
    return out


def docx_package_findings(path, template=None):
    """Package-level .docx checks: orphan media, register token columns
    too narrow for ID/URL/hash tokens, and (with template) table-width
    drift vs the source template."""
    findings = []
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        referenced = set()
        for name in names:
            if name.endswith(".rels"):
                base = posixpath.dirname(posixpath.dirname(name))
                rel_root = ET.fromstring(zf.read(name))
                for rel in rel_root:
                    target = rel.get("Target", "")
                    if target and "://" not in target:
                        referenced.add(posixpath.normpath(
                            posixpath.join(base, target)))
        for name in names:
            if name.startswith("word/media/") and name not in referenced:
                findings.append(("ORPHAN_MEDIA",
                                 f"media part {name} is embedded but "
                                 "referenced by no relationship (orphan "
                                 "template logo?); remove the part and "
                                 "its relationship or replace it with the "
                                 "document identity"))
        root = ET.fromstring(zf.read("word/document.xml"))

    # Register columns: a long ID/URL/hash token whose longest
    # unbreakable segment (breaks allowed after / - _ . and at zero-width
    # spaces) cannot fit the grid column at the run font size will break
    # mid-token. Estimate average glyph width 0.45em (conservative).
    for tbl in root.iterfind(".//w:tbl", W_NS):
        grid = [_twips(g.get(f"{{{W_NS['w']}}}w", "0"))
                for g in tbl.findall("./w:tblGrid/w:gridCol", W_NS)]
        if not grid:
            continue
        for row in tbl.findall("./w:tr", W_NS):
            col = 0
            for cell in row.findall("./w:tc", W_NS):
                span_el = cell.find("./w:tcPr/w:gridSpan", W_NS)
                span = int(span_el.get(f"{{{W_NS['w']}}}val", "1")) \
                    if span_el is not None else 1
                width_pt = sum(grid[col:col + span]) / 20.0
                col += span
                if width_pt <= 0:
                    continue
                for run in cell.iterfind(".//w:r", W_NS):
                    text = "".join(t.text or ""
                                   for t in run.iterfind(".//w:t", W_NS))
                    sz = run.find("./w:rPr/w:sz", W_NS)
                    font_pt = int(sz.get(f"{{{W_NS['w']}}}val", "24")) / 2.0 \
                        if sz is not None else 12.0
                    for token in re.findall(r"\S{20,}", text):
                        if not re.search(r"[/._-]|^[A-Za-z0-9]{20,}$", token):
                            continue
                        segments = re.split(r"(?<=[/._-])|\u200b", token)
                        longest = max((len(s) for s in segments), default=0)
                        if longest * 0.45 * font_pt > width_pt - 8:
                            findings.append((
                                "NARROW_TOKEN_COLUMN",
                                f"token {token[:40]!r}... has an "
                                f"unbreakable segment of {longest} chars "
                                f"that cannot fit its {width_pt:.0f}pt "
                                f"column at {font_pt:.0f}pt; widen the "
                                "ID column, allow breaks at / - _ . (or "
                                "zero-width spaces), split the register, "
                                "or document a landscape exception — "
                                "never shrink the font below its context"))
                            break

    if template:
        filled_text = docx_to_markdown(path)
        exception = re.search(
            r"(?i)(pengecualian|exception)[^\n]{0,60}"
            r"(lebar tabel|table width)|(lebar tabel|table width)"
            r"[^\n]{0,60}(pengecualian|exception)", filled_text)
        if not exception:
            template_tables = {}
            for signature, width, grid in _docx_tables(template):
                template_tables.setdefault(signature, []).append((width, grid))
            for signature, width, grid in _docx_tables(path):
                candidates = template_tables.get(signature)
                if not candidates:
                    continue
                t_width, t_grid = candidates.pop(0)
                if (width, grid) != (t_width, t_grid):
                    findings.append((
                        "TABLE_WIDTH_DRIFT",
                        f"table {signature[:60]!r} width/grid changed "
                        f"from template (tblW {t_width}->{width}, grid "
                        f"{t_grid}->{grid}); table widths follow the "
                        "template — restore them or document an explicit "
                        "'pengecualian lebar tabel' with its reason"))
    return findings


def check_docx(path, template=None):
    return check(docx_to_markdown(path), docx=True) + \
        docx_package_findings(path, template=template)


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    template = None
    paths = []
    i = 0
    while i < len(argv):
        if argv[i] == "--template" and i + 1 < len(argv):
            template = argv[i + 1]
            i += 2
        elif argv[i].startswith("--template="):
            template = argv[i].split("=", 1)[1]
            i += 1
        else:
            paths.append(argv[i])
            i += 1
    if not paths or (template and not template.lower().endswith(".docx")):
        print(__doc__)
        return 2
    bad = 0
    for path in paths:
        if path.lower().endswith(".docx"):
            findings = check_docx(path, template=template)
        else:
            with open(path, encoding="utf-8") as fh:
                findings = check(fh.read())
        for code, msg in findings:
            print(f"{path}: {code}: {msg}")
        bad += bool(findings)
        if not findings:
            print(f"{path}: OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
