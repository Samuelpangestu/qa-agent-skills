#!/usr/bin/env python3
"""Validate a UAT report (template 03_UAT_REPORT v2) against uat-doc v1.2.11 rules.

Checks canonical headings/order, execution arithmetic (pass rate =
Passed / Total in-scope scenarios), narrative metric claims reconciled
against the metric table (executed = Passed + Failed; Blocked and Not
Executed are not executed), Count cells that duplicate the Persentase
column, claimed ID lengths vs the actual ID token,
whole-paragraph bold label overflow, bug statistics vs listed bug status,
exactly one final decision (mode C), CONDITIONAL conditions with PIC +
deadline, mode A carrying no results/decision, sourceQuote + evidence on
every scenario, traceability AC <-> scenario, no password column / secret
values, agent recommendation vs stakeholder decision, Indonesian
narrative in 1.1 Tujuan Dokumen and the 9. KESIMPULAN & KEPUTUSAN intro,
Test Accounts column order (Referensi Kredensial occupies the template
Password column position -- canonical: before Tujuan), and a Log Sesi
UAT block whose rows are per scenario without a session column (a
per-scenario log is labelled Log Eksekusi Skenario; Log Sesi UAT is per
session: tanggal/sesi/tester/skenario ringkas).
For .docx it also flags a missing TOC field (TOC_FIELD_MISSING: the
template TOC field/SDT was replaced by a static Daftar Isi list, or --
without --template, conservatively -- a DAFTAR ISI with no TOC field at
all), orphan media parts (embedded but unreferenced),
table columns too narrow for their email/URL/vault/ID/hash tokens (a
separator alone is not a render break opportunity; only a zero-width
space after a separator @ . / - _ : counts), and long hash/hex tokens
embedded in narrative instead of on their own full-width line. With
--template TEMPLATE.docx, the Test Accounts Referensi/Tujuan order is
taken from the template Password/Tujuan positions, and INPUT-ONLY
format preservation is enforced (Samuel, 23 Dec 2026): the agent only
fills text into existing placeholders/paragraphs/cells and must not
change position, margins, sections, page breaks, styles, font
family/size, bold/italic, alignment, spacing, indent, numbering, table
width/position, or header/footer/logo. Format parts (styles, numbering,
theme, fonts, settings, header/footer, media) and section properties
must be byte-/XML-identical to the template; existing paragraph/table
format fingerprints must survive in order. The default rejects structural
edits outside the canonical repeatable scenario block. Use --input to verify all values.
Only in explicitly expanded mode (--format-exceptions), added rows clone an
existing row exactly; an added paragraph/table is allowed only when the
template has no container for the content, must clone the nearest
existing format exactly, and must be recorded in a sidecar exceptions
file (--format-exceptions), never as a meta note inside the report.
Table width/grid drift is never excused: widening a column to fit a
token is a defect; use zero-width-space break opportunities instead.

In strict v2 template mode, inherited constraints are reported separately.
--json returns code counts for agent_findings and template_defects without values.
Usage: python3 scripts/check_uat_doc.py [--json] [--template TEMPLATE.docx]
       [--input values.json | --format-exceptions EXCEPTIONS.md] FILE [FILE ...]
Exit 0 without blockers, 1 for blockers and 2 for invalid usage. Findings print as CODE: message.
"""
from collections import Counter
import difflib
import hashlib
import json
from pathlib import Path
import uat_inline as inline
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
    "Log Sesi UAT": "6.5 Log Sesi UAT",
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
        def run_bold(r):
            b = r.find("./w:rPr/w:b", ns)
            return b is not None and b.get(f"{{{ns['w']}}}val", "1") \
                not in ("0", "false", "off")
        runs = [r for r in p.findall("./w:r", ns) if para_text(r)]
        return bool(runs) and all(run_bold(r) for r in runs)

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
        # Ticket IDs such as "BUG-01 gagal" are not narrative counts.
        low = re.sub(r"\b[A-Za-z][\w]*-\d+\b", "ID", line).lower()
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


def _header_index(header, needles):
    """First header cell containing any needle (header already lowered)."""
    return next((i for i, c in enumerate(header)
                 if any(n in c for n in needles)), None)


def account_column_order_findings(text, expected=("referensi", "tujuan")):
    """Test Accounts: Referensi Kredensial replaces the template Password
    column IN ITS POSITION; every other column keeps template order.
    Canonical template order is Role | Username | Password | Tujuan, so
    Referensi Kredensial comes before Tujuan -- Tujuan before Referensi
    is the validator-r3 swap. With --template the expected pair order is
    read from the template Password/Tujuan positions instead."""
    out = []
    for rows in tables(text):
        if not rows:
            continue
        header = [c.strip().lower() for c in rows[0]]
        if _header_index(header, ["username"]) is None:
            continue
        ref_i = _header_index(header, ["referensi", "vault reference",
                                       "credential reference"])
        tuj_i = _header_index(header, ["tujuan", "purpose"])
        if ref_i is None or tuj_i is None:
            continue
        actual = ("referensi", "tujuan") if ref_i < tuj_i \
            else ("tujuan", "referensi")
        if actual != tuple(expected):
            first, second = ("Referensi Kredensial", "Tujuan") \
                if expected[0] == "referensi" else ("Tujuan",
                                                    "Referensi Kredensial")
            out.append((
                "TEST_ACCOUNT_COLUMN_ORDER",
                f"Test Accounts header order is "
                f"{' | '.join(rows[0])!r}; {first} must come before "
                f"{second} -- Referensi Kredensial occupies the exact "
                "position of the template Password column and every "
                "other column keeps its template order (do not swap "
                "Tujuan/Referensi, and write the Tujuan content in full "
                "from the input, never abbreviated)"))
    return out


def log_sesi_findings(text):
    """Log Sesi UAT is a per-session log (tanggal / sesi / tester /
    skenario ringkas). A block under that label whose table rows are
    one row per scenario ID and which has no session column is a
    per-scenario execution log mislabelled -- that log is labelled
    Log Eksekusi Skenario. Every Log Sesi UAT heading/bold block is
    scanned (a correct per-session narrative block earlier in the
    document does not excuse a per-scenario table later)."""
    lines = text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        is_heading = bool(re.match(r"^#{1,6}\s+.*log sesi uat\b", line, re.I))
        is_block = bool(re.match(r"^\*\*[^*]*log sesi uat[^*]*\*\*\s*$",
                                 line, re.I))
        if not (is_heading or is_block):
            i += 1
            continue
        span = []
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if re.match(r"^#{1,6}\s+", nxt) or \
                    re.match(r"^\*\*.+\*\*\s*$", nxt):
                break
            span.append(lines[i])
            i += 1
        for rows in tables("\n".join(span)):
            if not rows:
                continue
            header = [c.strip().lower() for c in rows[0]]
            if any(re.search(r"\b(sesi|session)\b", c) for c in header):
                continue  # per-session table: session column present
            scen_i = _header_index(header, ["skenario", "scenario"])
            if scen_i is None:
                continue
            single_id = [r for r in rows[1:] if len(r) > scen_i and
                         re.fullmatch(r"[A-Za-z][\w]*-?\d+",
                                      r[scen_i].strip().strip("*"))]
            if len(single_id) >= 2:
                out.append((
                    "LOG_SESI_PER_SCENARIO",
                    "Log Sesi UAT table "
                    f"{' | '.join(rows[0])!r} has one row per scenario "
                    f"({len(single_id)} scenario-ID rows) and no Sesi "
                    "column; Log Sesi UAT is per session (Tanggal | Sesi "
                    "| Tester | Skenario ringkas) -- label a per-scenario "
                    "log Log Eksekusi Skenario instead"))
                break
    return out


def text_only_findings(path, template):
    """Compare the entire package, including fields, drawings and relationships."""
    with zipfile.ZipFile(template) as source, zipfile.ZipFile(path) as filled:
        part = "word/document.xml"
        if (len(set(filled.namelist())) != len(filled.namelist()) or
                sorted(source.namelist()) != sorted(filled.namelist()) or
                any(source.read(k) != filled.read(k) for k in source.namelist()
                    if k != part)):
            return [("PACKAGE_DRIFT", "only word/document.xml may change")]
        roots = [ET.fromstring(z.read(part)) for z in (source, filled)]

    try:
        inline.align_template(*roots)
    except ValueError:
        return [("SCENARIO_STRUCTURE", "expected complete scenario blocks in 6.4")]

    def structure(node):
        # Only an empty run may gain one plain text element. Preserve
        # positions of existing text nodes relative to tabs and fields.
        if node.tag == "{%s}t" % W_NS["w"]:
            node.text = None
        return (node.tag, node.attrib, node.text, node.tail,
                tuple(structure(child) for child in node))

    # A blank paragraph touching a table is layout, not a spare field.
    # Text there touches the border even when all coordinates still match.
    before, after = (list(r.find("w:body", W_NS)) for r in roots)
    for i, (original, actual) in enumerate(zip(before, after)):
        if original.tag != "{%s}p" % W_NS["w"]:
            continue
        neighbors = before[max(0, i - 1):i] + before[i+1:i+2]
        if (any(e.tag == "{%s}tbl" % W_NS["w"] for e in neighbors)
                and _block_preview(original) == "(empty)"
                and _block_preview(actual) != "(empty)"):
            return [("TABLE_SPACER_FILLED", f"keep paragraph {i} clear of table borders")]

    for original, actual in zip(*(r.iterfind(".//w:p", W_NS) for r in roots)):
        old, new = ("".join(t.text or "" for t in p.iterfind(".//w:t", W_NS))
                    for p in (original, actual))
        if old == new:
            continue
        style = original.find("w:pPr/w:pStyle", W_NS)
        if style is not None and style.get("{%s}val" % W_NS["w"], "").startswith("Heading"):
            return [("HEADING_DRIFT", "preserve original heading labels")]
        if new.strip() and (re.match(r"^\s{2,}", new) or re.search(r"[\r\n\t]", new)):
            return [("TEXT_PADDING", "do not create indentation or breaks with text")]

    for original, actual in zip(*(r.iterfind(".//w:r", W_NS) for r in roots)):
        if (all(c.tag == "{%s}rPr" % W_NS["w"] for c in original)
                and len(actual) == len(original) + 1
                and actual[-1].tag == "{%s}t" % W_NS["w"]
                and not len(actual[-1]) and not actual[-1].attrib):
            actual.remove(actual[-1])

    def identity(root):
        paragraphs = root.findall(".//w:body/w:p", W_NS)
        texts = ["".join(t.text or "" for t in p.findall(".//w:t", W_NS))
                 for p in paragraphs]
        return texts[texts.index("END OF REPORT"):] if "END OF REPORT" in texts else []

    if identity(roots[0]) != identity(roots[1]):
        return [("IDENTITY_DRIFT", "original end matter must be retained")]
    if structure(roots[0]) != structure(roots[1]):
        return [("STRUCTURE_DRIFT", "only text inside existing runs may change")]
    return []


def session_matches(value, mode, records):
    from uat_contract import valid_date

    if mode == "A":
        return value == "Belum dilaksanakan · Mode A"
    expected = {r["id"] for r in records if r["status"] != "Not Executed"}
    if not expected:
        return value.startswith("Belum dilaksanakan · ") and inline.plain(value.partition(" · ")[2])
    covered, sessions = set(), set()
    for entry in value.split(" | "):
        fields = entry.split(" · ")
        if len(fields) != 4 or not all(inline.plain(f) for f in fields):
            return False
        date, session, _, ids = fields
        date = date.replace("-\u2060", "-")
        if not valid_date(date):
            return False
        if session in sessions:
            return False
        sessions.add(session)
        covered.update(x.strip() for x in ids.split(","))
    return covered == expected


def acceptance_findings(root, mode):
    """Read the filled Word slots independently, including repeated scenario data."""
    body = list(root.find(inline.W + "body"))
    labels = [inline.text(p).strip() for p in body]
    issues = []
    if "Keputusan Akhir" not in labels:
        return [("RECOMMENDATION_MISSING", "check 9.1 and its recommendation slot")], {}, None
    decision = labels.index("Keputusan Akhir")
    reason = decision + (291 - 243)
    match = re.fullmatch(r"Rekomendasi QA: (APPROVED|CONDITIONAL|REJECTED|DITUNDA)",
                         labels[decision+1] if decision+1 < len(labels) else "")
    recommendation = match[1] if match else None
    if not match or (mode == "A") != (recommendation == "DITUNDA"):
        issues.append(("RECOMMENDATION_MISSING", "fill QA recommendation under 9.1 for this mode"))
    rejected = recommendation == "REJECTED" or any(
        s.startswith("[x] REJECTED") for s in labels[decision:reason])
    value = labels[reason] if reason < len(labels) else ""
    inactive = "Alasan: Tidak berlaku"
    if ((not rejected and value != inactive) or
            (rejected and (value == inactive or not value.startswith("Alasan: ")
                           or not inline.plain(value[8:])))):
        issues.append(("REJECTION_NARRATIVE", "reconcile rejection reason with 9.1 and recommendation"))

    bugs = {}
    if "Keputusan Penerimaan Bug" not in labels:
        return issues + [("BUG_REGISTER", "missing section 7")], {}, recommendation
    index = labels.index("Keputusan Penerimaan Bug") + 1
    if index >= len(body) or body[index].tag != inline.W + "tbl":
        return issues + [("BUG_REGISTER", "missing section 7 table")], {}, recommendation
    for row in body[index].findall("w:tr", W_NS)[1:]:
        cells = [inline.text(c).strip() for c in row.findall("w:tc", W_NS)]
        if cells == ["—"] * 5:
            continue
        if len(cells) != 5 or not all(inline.plain(c) for c in cells) or cells[0].upper() in bugs:
            issues.append(("BUG_REGISTER", "use unique IDs and complete rows or five em dashes"))
            continue
        bugs[cells[0].upper()] = cells
    for group in inline.blocks(root):
        actual = inline.text(group[-9])
        if list(group[1].iter(inline.W + "t"))[-1].text == "Descoped":
            continue
        refs = list(re.finditer(r"\b(?:BUG|DEF|JIRA)-[A-Z0-9_-]*\d+\b", actual))
        for i, ref in enumerate(refs):
            detail = actual[ref.end():refs[i+1].start() if i+1 < len(refs) else None]
            status = re.search(r"(?i)\b(?:status\s*:\s*)?(reopened|open|resolved|closed|in progress)\b", detail)
            waiver = re.search(r"(?i)\bwaiver\s*:?\s*(pending|approved|rejected)\b", detail)
            row = bugs.get(ref[0])
            if (not row or (status and status[1].lower() != row[2].lower())
                    or (waiver and not re.search(r"(?i)\bwaiver\s*:?\s*" + waiver[1] + r"\b",
                                                " ".join(row[3:])))):
                issues.append(("BUG_STATUS_MISMATCH", "reconcile bug ID, status and waiver with 6.4"))
    return issues, bugs, recommendation


def inline_findings(text, root, mode, counts):
    try:
        issues, records = inline.inspect(root, mode)
    except ValueError:
        return [("SCENARIO_STRUCTURE", "missing or incomplete inline scenario")]
    statuses = inline.STATUSES
    results = [r["status"] for r in records]
    if re.search(r"(?i)register\.md", text):
        issues.append(("EXTERNAL_SCENARIOS", "all scenarios must be inside the DOCX"))
    declarations = re.findall(r"(?i)\bMode:\s*([ABC])\b", text)
    if (set(declarations) != {mode} or
            not re.search(r"(?m)^Mode: [ABC] · Tujuan User Acceptance Testing$", text)):
        issues.append(("MODE_BODY", "mode must be visible in the purpose paragraph"))
    if "6.5 Log Sesi UAT" in [title for _, title in headings(text)]:
        if not session_matches(section(text, "6.5 Log Sesi UAT").strip(), mode, records):
            issues.append(("SESSION_LOG", "match dated session entries and tested IDs in 6.5"))
    elif not re.search(r"Log Sesi UAT · \S", section(text, "10.3 Test Evidence")):
        issues.append(("SESSION_LOG", "include session log or reason in 10.3"))
    if "9.1 Keputusan Akhir" in [h for _, h in headings(text)] or any(
            inline.text(p) == "Keputusan Akhir" for p in root.find(inline.W + "body")):
        acceptance, bugs, recommendation = acceptance_findings(root, mode)
        issues.extend(acceptance)
        if "6.5 Log Sesi UAT" in [title for _, title in headings(text)]:
            from uat_contract import inspect_report
            try:
                issues.extend(inspect_report(root, mode, records, bugs, recommendation))
            except (IndexError, KeyError, ValueError, TypeError):
                issues.append(("REPORT_STRUCTURE", "invalid table or missing required block"))
    summary = section(text, "6.1 Ringkasan Keseluruhan")
    if as_int(metric_map(summary).get("dieksekusi")) != sum(
            results.count(k) for k in statuses[:2]):
        issues.append(("EXECUTED_TOTAL", "executed = passed + failed"))
    if [len(records)] + [results.count(k) for k in statuses] != counts:
        issues.append(("SCENARIO_TOTAL", "reconcile details and summary"))
    critical = [r for r in records if r["priority"] == "Critical"]
    passed = sum(r["status"] == "PASS" for r in critical)
    expected = f"{passed}/{len(critical)}"
    pct = ("—" if mode == "A" else "N/A" if not critical else
           f"{100 * passed / len(critical):.1f}%")
    if f"Critical pass rate = {expected} ({pct})" not in text.replace(",", "."):
        issues.append(("CRITICAL_RATE", f"write Critical pass rate = {expected} ({pct})"))
    for title, col in (("6.2 Hasil per Feature", "feature"), ("6.3 Hasil per Prioritas", "priority")):
        table = find_table(section(text, title), ["total", "passed", "blocked"]) or [[]]
        groups = set()
        for number, row in enumerate(table[1:], 1):
            if row[0] in groups:
                issues.append(("GROUP_TOTAL", f"duplicate group in {title}"))
            groups.add(row[0])
            subset = [r["status"] for r in records if row[0] in (r[col], "TOTAL")]
            expected = [len(subset)] + [subset.count(s) for s in statuses[:3]]
            rate = ("—" if mode == "A" else "N/A" if not subset else
                    f"{100 * expected[1] / len(subset):.1f}%")
            if (len(row) != 7 or list(map(as_int, row[1:5])) != expected
                    or row[5].replace(",", ".") != rate):
                issues.append(("GROUP_TOTAL", f"{title} row {number} expects "
                               f"Total/Passed/Failed/Blocked {expected}, rate {rate}"))
        if not {"TOTAL", *(r[col] for r in records)} <= groups:
            issues.append(("GROUP_TOTAL", f"missing group in {title}"))
    return issues


def detail_findings(text, mode, counts):
    """Check the repeated 6.4 pattern of the source Word document."""
    detail = section(text, "6.4 Detail Hasil Testing").replace("**", "")
    chunks = re.split(r"(?im)^Scenario\s*#(\d+)\s*:", detail)
    findings = []
    statuses = {}
    trace = section(text, "2. SCOPE UAT")
    register = find_table(section(text, "3.4 Test Accounts"),
                          ["skenario", "ac", "status", "evidence"])
    index = {}
    if register:
        header = [c.lower() for c in register[0]]
        id_i = next((i for i, h in enumerate(header) if h in
                     ("id", "scenario id", "skenario id", "id skenario")), 0)
        for row in register[1:]:
            if len(row) == len(header):
                index[row[id_i]] = dict(zip(header, row))
    for n, (num, chunk) in enumerate(zip(chunks[1::2], chunks[2::2]), 1):
        labels = re.findall(
            r"(?im)^(Business Flow:|Given\b|When\b|Then\b|Langkah Test:|"
            r"Expected Result:|Actual Result:|Evidence:|Notes/Comments:)", chunk)
        expected = ["Business Flow:", "Given", "When", "Then", "Langkah Test:",
                    "Expected Result:", "Actual Result:", "Evidence:", "Notes/Comments:"]
        steps = re.findall(r"(?m)^(\d+)[.)]\s", chunk.partition("Langkah Test:")[2]
                           .partition("Expected Result:")[0])
        if (int(num) != n or labels != expected or
                (steps and list(map(int, steps)) != list(range(1, len(steps)+1))) or
                "Log Sesi UAT" in chunk.partition("Notes/Comments:")[0]):
            findings.append(("SCENARIO_ORDER", f"check sequence, labels and steps at #{n}"))
        tables_ = [t for t in tables(chunk) if t[0][0].lower() == "scenario id"]
        if len(tables_) != 1:
            findings.append(("SCENARIO_DETAIL", f"expected one detail table at #{n}"))
            continue
        fields = {r[0].lower(): r[1] for r in tables_[0] if len(r) == 2}
        sid = fields.get("scenario id", "")
        status = fields.get("status", "").upper()
        row = index.get(sid, {})
        if (not sid or sid in statuses or status not in
                ("PASS", "FAIL", "BLOCKED", "NOT EXECUTED") or
                (mode == "A" and status != "NOT EXECUTED") or
                row.get("status", "").upper() != status):
            findings.append(("SCENARIO_DETAIL", f"ID/status mismatch at #{n}"))
        statuses[sid] = status
        ac = row.get("ac") or row.get("ac id")
        if not ac or not any(ac in line and sid in line for line in trace.splitlines()):
            findings.append(("TRACEABILITY_GAP", f"check AC link at #{n}"))
        ev = row.get("evidence", "")
        proof = chunk.partition("Evidence:")[2].partition("Notes/Comments:")[0]
        if status in ("PASS", "FAIL", "BLOCKED") and (
                ev.lower() in ("", "-", "—", "n/a", "tbd", "[needs confirmation]")
                or ev not in proof):
            findings.append(("MISSING_EVIDENCE", f"check register and detail at #{n}"))
    actual = [len(statuses)] + [list(statuses.values()).count(k) for k in
                               ("PASS", "FAIL", "BLOCKED", "NOT EXECUTED")]
    if not statuses or set(index) != set(statuses) or actual != counts:
        findings.append(("SCENARIO_TOTAL", "reconcile register, 6.4 and 6.1"))
    return findings


def check(text, docx=False, account_order=("referensi", "tujuan"), inline_root=None):
    findings = []

    def add(code, msg):
        findings.append((code, msg))

    text = text.replace("\u200b", "")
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
    combined = text
    for rows in tables(combined):
        if rows and any(c.lower() == "password" for c in rows[0]):
            add("PASSWORD_PRESENT", "test-account table has a Password column; "
                "record a vault reference only, never a password")
    for m in re.finditer(r"(?im)\b(password|otp|kata sandi|api[_ -]?key|access[_ -]?token|"
                         r"secret|token)\s*[:=]\s*(\S+)", combined):
        value = m.group(2).strip("`*.,;").lower()
        if value not in SAFE_SECRET_VALUES and not value.startswith("["):
            add("SECRET_PRESENT", f"possible secret value after {m.group(1)!r}; "
                "secrets/PII must never be recorded in a UAT report")
    if re.search(r"-----BEGIN [A-Z ]*PRIVATE KEY-----", combined):
        add("SECRET_PRESENT", "private key material present")

    # --- execution arithmetic: pass rate = Passed / Total in-scope ---
    summary = section(text, "6.1 Ringkasan Keseluruhan")
    metrics = metric_map(summary)
    metrics.setdefault("total scenario", metrics.get("total scenarios"))
    metrics.setdefault("not executed", metrics.get("tidak dieksekusi"))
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
        for table in tables(summary):
            for row in table[1:]:
                if len(row) >= 3 and row[0].strip("*").lower() == "pass rate":
                    rate_raw = row[2]
                    if mode != "A" and "%" not in row[1] and row[1] != f"{passed}/{total}":
                        add("PASS_FRACTION", "expected Passed/Total in Count")
        if total == 0 and rate_raw.strip().upper() != "N/A":
            add("ARITHMETIC_PASS_RATE", "0/0 must be N/A")
        if mode == "A" and "%" in rate_raw:
            add("MODE_A_HAS_RESULTS", "pre-execution has no pass rate")
        rate = re.search(r"(\d+(?:[.,]\d+)?)\s*%", rate_raw)
        if total and not rate and mode in ("B", "C"):
            add("ARITHMETIC_PASS_RATE", "primary percentage missing")
        if rate and total:
            expected = 100 * passed / total
            observed = float(rate.group(1).replace(",", "."))
            wrong = (observed != float(f"{expected:.1f}") if inline_root is not None
                     else abs(observed - expected) > 0.11)
            if wrong:
                add("ARITHMETIC_PASS_RATE",
                    f"pass rate {rate.group(1)}% != Passed/Total in-scope "
                    f"{passed}/{total} = {expected:.1f}% (denominator is Total, "
                    "never Executed)")

    if docx and (inline_root is not None or "6.4 Detail Hasil Testing" in text):
        counts = [total, passed, failed, blocked, not_exec]
        if inline_root is not None:
            findings.extend(inline_findings(text, inline_root, mode, counts))
        else:
            findings.extend(detail_findings(text, mode, counts))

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

    # --- claimed ID length vs actual token; bold label ---
    # Template copyright/branding is preserved exactly (v1.2.4): a
    # template owner in the copyright line is template identity, not a
    # defect, so there is deliberately no copyright-identity check.
    for code, msg in id_length_findings(text):
        add(code, msg)
    for code, msg in label_bold_findings_md(text):
        add(code, msg)
    for code, msg in account_column_order_findings(text, account_order):
        add(code, msg)
    for code, msg in log_sesi_findings(text):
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
    checked = re.findall(r"(?im)^\s*(?:-\s*)?\*{0,2}\[[xX]\]\s*\*{0,2}"
                         r"(APPROVED|CONDITIONAL|REJECTED)\b", decision_sec)
    if mode == "C" and len(checked) != 1:
        add("DECISION_COUNT",
            f"mode C needs exactly one final decision checked, found "
            f"{len(checked)}: {checked}")
    if mode == "B" and (checked or re.search(
            r"(?i)\[x\]\s*(approved|conditional|rejected)\b", text)):
        add("MODE_B_DECISION", "leave stakeholder checkboxes empty")
    if mode == "A" and (checked or re.search(
            r"(?i)\[x\]\s*(approved|conditional|rejected)\b", text)):
        add("MODE_A_HAS_RESULTS", "mode A (pre-execution) must not carry a "
            "final decision")
    if checked == ["CONDITIONAL"]:
        cond = block(text, "Syarat bila CONDITIONAL")
        rows = [r for rows_ in tables(cond) for r in rows_[1:]
                if any(c and c not in ("-", "—") for c in r)]
        ok = any(len(r) >= 3 and re.search(r"\d{2}-\d{2}-\d{4}", " ".join(r))
                 for r in rows)
        if inline_root is not None:
            # The original v2 uses three consecutive paragraphs per condition.
            cond = decision_sec.replace("**", "").partition(
                "Syarat bila CONDITIONAL")[2].partition("Persetujuan dengan Catatan")[0]
            ok = bool(re.search(
                r"(?m)^(?!Tidak diajukan|Tidak ada|[—-]$)\S.+\nPIC: \w[^\n]*\n"
                r"Target: \d{2}-\d{2}-\d{4}$", cond))
        if not ok:
            add("CONDITIONAL_WITHOUT_CONDITIONS",
                "CONDITIONAL requires at least one condition with PIC and "
                "deadline (DD-MM-YYYY)")

    # --- mode A must not report results ---
    if mode == "A" and any((passed, failed, blocked)):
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
                if row[st_i].strip().upper() in ("PASS", "FAIL", "BLOCKED") and \
                        row[ev_i].strip() in ("", "-", "—"):
                    add("MISSING_EVIDENCE",
                        f"scenario {sid} has no execution evidence")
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


ZWSP = "\u200b"
TOKEN_SEPARATORS = "@./-_:"


def _token_segments(token, any_zwsp=True):
    """Unbreakable segments of a token. A separator alone (@ . / - _ :)
    is NOT a render break opportunity -- renderers break such tokens
    mid-segment (validator r2: email/vault/hash split mid-token). A
    zero-width space is a chosen break point: after a separator where
    possible, or chunking a segment that cannot fit the existing
    column (input-only rule: column width must not change, so a chosen
    chunk break beats a random mid-token break)."""
    return [s for s in token.split(ZWSP) if s]


def _is_token_like(token):
    """Email / URL / vault-reference / ID / hash tokens that must not
    break mid-token in a table cell. Ordinary prose words, dates, and
    fractions are not tokens."""
    t = token.strip("()[]<>{}\"'`.,;")
    if len(t) < 8:
        return None
    if re.search(r"[^@\s]+@[^@\s]+\.[^@\s]+", t) or "@" in t:
        return t  # email / email-like username (Test Accounts, Kontak)
    if "://" in t or t.lower().startswith("www."):
        return t  # URL
    if t.lower().startswith("vault:") or (
            "/" in t and len(t) >= 10 and re.search(r"[A-Za-z]", t)
            and (t.count("/") >= 2 or re.search(r"[-_.0-9]", t))):
        return t  # vault reference / path-like reference (not dan/atau)
    if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{15,}", t) \
            and re.search(r"[A-Za-z]", t) and re.search(r"\d", t):
        return t  # ID / hash-like token
    if len(t) >= 20 and any(c in t for c in "@./_:") \
            and len(re.findall(r"[A-Za-z0-9]", t)) >= 16:
        return t  # long register token (hyphen-only prose is not a token)
    return None


def _style_font_sizes(zf):
    """({styleId: font_pt}, default_font_pt|None) from word/styles.xml:
    docDefaults + paragraph styles (one basedOn hop), so a run without
    its own w:sz is measured at its context font, not a guess."""
    try:
        root = ET.fromstring(zf.read("word/styles.xml"))
    except (KeyError, ET.ParseError):
        return {}, None

    def sz_of(parent):
        el = parent.find(".//w:sz", W_NS) if parent is not None else None
        if el is None:
            return None
        try:
            return int(el.get(f"{{{W_NS['w']}}}val", "0")) / 2.0 or None
        except ValueError:
            return None

    default = sz_of(root.find("./w:docDefaults/w:rPrDefault/w:rPr", W_NS))
    raw, based_on = {}, {}
    for style in root.findall("./w:style", W_NS):
        sid = style.get(f"{{{W_NS['w']}}}styleId", "")
        raw[sid] = sz_of(style.find("./w:rPr", W_NS))
        base = style.find("./w:basedOn", W_NS)
        if base is not None:
            based_on[sid] = base.get(f"{{{W_NS['w']}}}val", "")
    sizes = {}
    for sid, size in raw.items():
        if size is None and based_on.get(sid) in raw:
            size = raw[based_on[sid]]
        if size:
            sizes[sid] = size
    return sizes, default


def _para_text_and_fonts(p, style_sizes, default_font):
    """Paragraph text (runs concatenated, hyperlink runs included, so a
    token split across runs is still one token) + font size per char."""
    style_el = p.find("./w:pPr/w:pStyle", W_NS)
    style_id = style_el.get(f"{{{W_NS['w']}}}val", "") \
        if style_el is not None else ""
    mark_sz = p.find("./w:pPr/w:rPr/w:sz", W_NS)
    para_font = int(mark_sz.get(f"{{{W_NS['w']}}}val", "24")) / 2.0 \
        if mark_sz is not None else style_sizes.get(style_id, default_font)
    text, fonts = "", []
    for run in p.iterfind(".//w:r", W_NS):
        run_text = "".join(t.text or "" for t in run.iterfind(".//w:t", W_NS))
        sz = run.find("./w:rPr/w:sz", W_NS)
        font = int(sz.get(f"{{{W_NS['w']}}}val", "24")) / 2.0 \
            if sz is not None else para_font
        text += run_text
        fonts.extend([font or 12.0] * len(run_text))
    return text, fonts


def _cell_margins_pt(tbl, cell):
    """Left+right cell margins in pt (tcMar, else tblCellMar, else the
    long-standing 8pt allowance)."""
    for parent in (cell.find("./w:tcPr/w:tcMar", W_NS),
                   tbl.find("./w:tblPr/w:tblCellMar", W_NS)):
        if parent is None:
            continue
        total = 0.0
        for side in ("left", "right"):
            el = parent.find(f"./w:{side}", W_NS)
            if el is not None and el.get(f"{{{W_NS['w']}}}type") == "dxa":
                total += _twips(el.get(f"{{{W_NS['w']}}}w", "0")) / 20.0
        if total:
            return total
    return 8.0


def _width_exceptions(filled_text):
    """Documented table-width exceptions: [{line, reason_ok, columns}].
    An exception is only valid when it names the column(s) it covers
    (kolom <header> / kolom N / quoted header) AND states a reason
    (karena/agar/untuk/sebab/because/so that/...)."""
    out = []
    for line in filled_text.splitlines():
        if not re.search(r"(?i)(pengecualian|exception)[^\n]{0,60}"
                         r"(lebar tabel|table width)|(lebar tabel|table "
                         r"width)[^\n]{0,60}(pengecualian|exception)", line):
            continue
        columns = {int(n) - 1 for n in re.findall(
            r"(?i)\b(?:kolom|column)\s*(?:ke[-\s]?|#)?(\d+)\b", line)}
        quoted = {q.strip().lower() for q in
                  re.findall(r"[\"'`]([^\"'`]{2,60})[\"'`]", line)}
        reason_ok = bool(re.search(
            r"(?i)\b(karena|sebab|agar|supaya|untuk|because|reason|"
            r"alasan|so that|to keep|to fit)\b", line))
        out.append({"line": line.strip(), "reason_ok": reason_ok,
                    "columns": columns, "quoted": quoted})
    return out


GENERIC_HEADERS = {"no", "count", "status", "nama", "name", "role",
                   "tanggal", "date", "jumlah", "total"}


def _exception_named_columns(exceptions, headers):
    """Column indices a valid (reason-stating) exception names for one
    table, matched by header name or column number."""
    named = set()
    for exc in exceptions:
        if not exc["reason_ok"]:
            continue
        named |= {i for i in exc["columns"] if 0 <= i < len(headers)}
        low = exc["line"].lower()
        for i, header in enumerate(headers):
            h = header.strip().lower()
            if len(h) < 3:
                continue
            if h in exc["quoted"] or re.search(
                    r"(?i)\b(?:kolom|column)\s+(?:ke[-\s]?)?" + re.escape(h)
                    + r"\b", exc["line"]):
                named.add(i)
            elif h not in GENERIC_HEADERS and re.search(
                    r"\b" + re.escape(h) + r"\b", low):
                named.add(i)
    return named



def _docx_document_root(path):
    with zipfile.ZipFile(path) as zf:
        return ET.fromstring(zf.read("word/document.xml"))


def _root_has_toc_field(root):
    """True when the document carries a real TOC field: an instrText /
    fldSimple instruction starting with TOC, or an SDT whose
    docPartGallery is "Table of Contents" (the shape Google Docs /
    Word exports for the template TOC SDT). TOC-styled static entries
    alone do NOT count -- that is the stale static list defect."""
    for el in root.iterfind(".//w:instrText", W_NS):
        if re.match(r"\s*TOC\b", el.text or "", re.I):
            return True
    for el in root.iterfind(".//w:fldSimple", W_NS):
        if re.match(r"\s*TOC\b", el.get(f"{{{W_NS['w']}}}instr", ""), re.I):
            return True
    for el in root.iterfind(".//w:docPartGallery", W_NS):
        if "table of contents" in el.get(f"{{{W_NS['w']}}}val", "").lower():
            return True
    return False


def _root_has_daftar_isi(root):
    for para in root.iterfind(".//w:p", W_NS):
        text = "".join(t.text or "" for t in para.iterfind(".//w:t", W_NS))
        if re.match(r"\s*daftar isi\b", text, re.I):
            return True
    return False


def _docx_template_account_order(template):
    """Expected (first, second) of Referensi/Tujuan from the template
    Test Accounts header: Referensi Kredensial takes the Password
    column position. None when the template has no such table (the
    canonical Referensi-before-Tujuan order then applies)."""
    for signature, _width, _grid in _docx_tables(template):
        header = [c.strip().lower() for c in signature.split(" | ")]
        if _header_index(header, ["username"]) is None:
            continue
        pw_i = _header_index(header, ["password", "referensi"])
        tuj_i = _header_index(header, ["tujuan", "purpose"])
        if pw_i is not None and tuj_i is not None:
            return ("referensi", "tujuan") if pw_i < tuj_i \
                else ("tujuan", "referensi")
    return None


# --- Input-only format preservation (Samuel, 23 Dec 2026) -------------
# The agent only fills text. Format fingerprints ignore the text itself
# (and editor bookkeeping attributes) so a pure text fill compares
# equal, while any change to position/style/font/alignment/spacing/
# indent/numbering/table geometry changes the fingerprint.

_FORMAT_PARTS_EXEMPT_PREFIXES = ("docProps/",)
_FORMAT_PARTS_EXEMPT = {"word/document.xml", "[Content_Types].xml"}


def _canon(el):
    """Canonical XML of a format element (pPr/rPr/tblPr/tcPr/trPr/
    sectPr/sdtPr), ignoring rsid/paraId/textId bookkeeping attrs."""
    if el is None:
        return ""
    parts = []

    def walk(node):
        attrs = sorted(
            (k, v) for k, v in node.attrib.items()
            if not re.search(r"(rsid|paraId|textId)$", k))
        parts.append("<" + node.tag + "".join(
            f' {k}="{v}"' for k, v in attrs) + ">")
        for child in node:
            walk(child)
        parts.append("</" + node.tag + ">")

    walk(el)
    return "".join(parts)


def _para_fp(p):
    """Paragraph format fingerprint: pPr + consecutive-distinct run rPr
    sequence (splitting/merging runs with identical rPr is a pure text
    edit and stays equal; any font/bold/italic change differs)."""
    rprs = []
    for run in p.iterfind(".//w:r", W_NS):
        fp = _canon(run.find("./w:rPr", W_NS))
        if not rprs or rprs[-1] != fp:
            rprs.append(fp)
    return ("p", _canon(p.find("./w:pPr", W_NS)), tuple(rprs))


def _table_fp(tbl):
    return ("tbl", _canon(tbl.find("./w:tblPr", W_NS)),
            _canon(tbl.find("./w:tblGrid", W_NS)))


def _row_fp(tr):
    cells = []
    for tc in tr.findall("./w:tc", W_NS):
        paras = tuple(_para_fp(p) for p in tc.findall("./w:p", W_NS))
        cells.append((_canon(tc.find("./w:tcPr", W_NS)), paras))
    return (_canon(tr.find("./w:trPr", W_NS)), tuple(cells))


def _body_blocks(root):
    """Top-level body blocks in order, flattening SDT content controls
    (cover metadata, TOC) so their inner paragraphs/tables are checked
    in position. Section properties are compared separately."""
    body = root.find("w:body", W_NS)
    blocks = []

    def add(el):
        tag = el.tag.rsplit("}", 1)[-1]
        if tag == "p":
            blocks.append(("p", _para_fp(el), el))
        elif tag == "tbl":
            blocks.append(("tbl", _table_fp(el), el))
        elif tag == "sdt":
            content = el.find("./w:sdtContent", W_NS)
            if content is not None:
                for child in content:
                    add(child)

    if body is not None:
        for child in body:
            if child.tag.rsplit("}", 1)[-1] != "sectPr":
                add(child)
    return blocks


def _block_preview(el):
    text = "".join(t.text or "" for t in el.iterfind(".//w:t", W_NS))
    return re.sub(r"\s+", " ", text).strip()[:60] or "(empty)"


def _exceptions_count(path):
    """Documented added-block exceptions from a sidecar file: each
    '- ' bullet counts once, or N times with a leading 'Nx'."""
    if not path:
        return 0
    total = 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith(("- ", "* ")):
                continue
            m = re.match(r"[-*]\s*(\d+)\s*x\b", line)
            total += int(m.group(1)) if m else 1
    return total


def _twips(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _para_left_edge(p, style_inds=None):
    """Effective left edge (twips from text margin): direct ind left,
    else paragraph-style ind left, else 0."""
    ind = p.find("./w:pPr/w:ind", W_NS)
    if ind is not None and ind.get("{%s}left" % W_NS["w"]) is not None:
        return _twips(ind.get("{%s}left" % W_NS["w"]))
    style = p.find("./w:pPr/w:pStyle", W_NS)
    if style is not None and style_inds:
        return style_inds.get(style.get("{%s}val" % W_NS["w"]), 0.0)
    return 0.0


def _table_left_edge(tbl, text_width=None):
    """Effective left edge (twips from text margin) from tblInd/jc/tblW.
    jc=left/absent: tblInd (absent = 0). jc=center/right: positioned
    within the text width. A renderer that ignores tblInd shows the
    table at the margin -- the file value is what must align."""
    pr = tbl.find("./w:tblPr", W_NS)
    if pr is None:
        return 0.0
    ind = pr.find("./w:tblInd", W_NS)
    tbl_ind = _twips(ind.get("{%s}w" % W_NS["w"])) if ind is not None else 0.0
    jc = pr.find("./w:jc", W_NS)
    align = jc.get("{%s}val" % W_NS["w"]) if jc is not None else None
    width_el = pr.find("./w:tblW", W_NS)
    width = _twips(width_el.get("{%s}w" % W_NS["w"])) \
        if width_el is not None else 0.0
    if text_width and width and align == "center":
        return max(0.0, (text_width - width) / 2.0) + tbl_ind
    if text_width and width and align == "right":
        return max(0.0, text_width - width) + tbl_ind
    return tbl_ind


def _style_left_inds(zf):
    inds = {}
    if "word/styles.xml" not in zf.namelist():
        return inds
    root = ET.fromstring(zf.read("word/styles.xml"))
    for style in root.iterfind("./w:style", W_NS):
        ind = style.find("./w:pPr/w:ind", W_NS)
        if ind is not None and ind.get("{%s}left" % W_NS["w"]) is not None:
            inds[style.get("{%s}styleId" % W_NS["w"])] = _twips(
                ind.get("{%s}left" % W_NS["w"]))
    return inds


def _template_format_findings(path, template, format_exceptions=None):
    """INPUT-ONLY: format must be identical to the template. Only text
    may change; added rows clone an existing row; added paragraphs/
    tables clone the contextual existing format (same straight
    left edge as their template heading: ind/tblInd+jc) and need a documented
    sidecar exception (template has no container for the content)."""
    findings = []
    with zipfile.ZipFile(template) as tz, zipfile.ZipFile(path) as zf:
        t_names, f_names = set(tz.namelist()), set(zf.namelist())
        for name in sorted(t_names):
            if name in _FORMAT_PARTS_EXEMPT or name.endswith(".rels") or \
                    name.startswith(_FORMAT_PARTS_EXEMPT_PREFIXES):
                continue
            if name not in f_names:
                code = ("TEMPLATE_HEADER_FOOTER_MISSING"
                        if re.fullmatch(r"word/(header|footer)\d+\.xml", name)
                        else "TEMPLATE_MEDIA_MISSING"
                        if name.startswith("word/media/")
                        else "TEMPLATE_FORMAT_CHANGED")
                findings.append((code,
                                 f"template part {name} is missing from "
                                 "the filled copy; input-only rule: only "
                                 "text may change, every format part "
                                 "(styles/numbering/theme/fonts/settings/"
                                 "header/footer/media) stays exactly as "
                                 "in the original template"))
            elif tz.read(name) != zf.read(name):
                code = ("TEMPLATE_HEADER_FOOTER_CHANGED"
                        if re.fullmatch(r"word/(header|footer)\d+\.xml", name)
                        else "TEMPLATE_MEDIA_CHANGED"
                        if name.startswith("word/media/")
                        else "TEMPLATE_FORMAT_CHANGED")
                findings.append((code,
                                 f"template part {name} differs from the "
                                 "original template; input-only rule: "
                                 "only text may change -- do not resave "
                                 "through an editor that rewrites format "
                                 "parts, restore the template part "
                                 "byte-identical"))
        for name in sorted(f_names - t_names):
            if name.endswith(".rels") or \
                    name.startswith(_FORMAT_PARTS_EXEMPT_PREFIXES) or \
                    name.startswith("word/media/"):
                continue
            findings.append(("TEMPLATE_FORMAT_CHANGED",
                             f"part {name} was added during filling; "
                             "input-only rule: no new format parts"))
        t_root = ET.fromstring(tz.read("word/document.xml"))
        f_root = ET.fromstring(zf.read("word/document.xml"))
        style_inds = _style_left_inds(tz)

    # Section properties: margins, page size, header/footer refs,
    # columns -- identical, in order.
    t_sect = [_canon(e) for e in t_root.iterfind(".//w:sectPr", W_NS)]
    f_sect = [_canon(e) for e in f_root.iterfind(".//w:sectPr", W_NS)]
    if t_sect != f_sect:
        findings.append(("TEMPLATE_FORMAT_CHANGED",
                         "section properties (margins/page/columns/"
                         "header-footer references) differ from the "
                         "template; input-only rule: position, margins "
                         "and sections must not change"))

    # Meta notes about formatting never belong inside the report.
    for p in f_root.iterfind(".//w:p", W_NS):
        text = "".join(t.text or "" for t in p.iterfind(".//w:t", W_NS))
        if re.search(r"(?i)(catatan|pengecualian)\s+lebar\s+tabel|"
                     r"table\s+width\s+(note|exception)", text):
            findings.append(("FORMAT_META_NOTE_IN_DOCUMENT",
                             "formatting meta note inside the report "
                             f"({_block_preview(p)!r}); record added-block "
                             "exceptions in the sidecar exceptions file, "
                             "never as a note in the document, and never "
                             "widen a table column"))
            break

    buckets = {}

    def bucket(key, example):
        buckets.setdefault(key, []).append(example)

    try:
        inline.align_template(t_root, f_root)
    except ValueError:
        findings.append(("SCENARIO_STRUCTURE", "invalid continuation in 6.4"))
    t_blocks = _body_blocks(t_root)
    f_blocks = _body_blocks(f_root)
    t_para_fps = {_para_fp(p) for p in t_root.iterfind(".//w:p", W_NS)}
    t_tables = [el for kind, _fp, el in t_blocks if kind == "tbl"]
    t_table_rows = {id(tbl): [_row_fp(tr)
                              for tr in tbl.findall("./w:tr", W_NS)]
                    for tbl in t_tables}

    # Same indent is insufficient: a schedule and a scenario can have
    # different columns, borders and typography at the same left edge.
    def detail_grid(table):
        first = table.find("./w:tr/w:tc", W_NS)
        if first is None or _block_preview(first).strip().lower() != "scenario id":
            return None
        return _table_fp(table), tuple(_row_fp(r) for r in table.findall("./w:tr", W_NS))

    prototype = next((grid for grid in map(detail_grid, t_tables) if grid), None)
    if prototype:
        for kind, _, block in f_blocks:
            if kind == "tbl" and detail_grid(block) not in (None, prototype):
                findings.append(("SCENARIO_GRID", "clone the full first detail grid and rows"))
                break

    def check_matched_table(t_tbl, f_tbl):
        t_rows = t_table_rows[id(t_tbl)]
        f_rows = [_row_fp(tr) for tr in f_tbl.findall("./w:tr", W_NS)]
        # Template rows must survive in order (subsequence); every
        # other filled row must clone a template row of this table.
        ti = 0
        for fp in f_rows:
            if ti < len(t_rows) and fp == t_rows[ti]:
                ti += 1
            elif fp not in t_rows:
                bucket("row-not-clone", _block_preview(f_tbl))
                return
        if ti < len(t_rows):
            bucket("row-removed", _block_preview(t_tbl))

    # Left-edge alignment (Samuel, 23 Dec 2026: hasil tidak lurus).
    # An added block must clone the CONTEXTUAL format: its effective
    # left edge (paragraph ind / table tblInd+jc) must equal the left
    # edge of the nearest preceding template heading, so heading,
    # body, label, and table share one straight left edge exactly as
    # in the original template. Cloning any template format is not
    # enough -- e.g. a scenario-detail table cloned from a jadwal
    # table (tblInd 1134) sits 567 twips right of its heading (567),
    # and a register cloned from a full-width table (no tblInd) sits
    # 567 twips left of it. List/TOC paragraphs keep their template
    # hanging indent and are exempt.
    sect = t_root.find(".//w:sectPr", W_NS)
    text_width = None
    if sect is not None:
        pg_sz = sect.find("./w:pgSz", W_NS)
        pg_mar = sect.find("./w:pgMar", W_NS)
        if pg_sz is not None and pg_mar is not None:
            text_width = (
                _twips(pg_sz.get("{%s}w" % W_NS["w"]))
                - _twips(pg_mar.get("{%s}left" % W_NS["w"]))
                - _twips(pg_mar.get("{%s}right" % W_NS["w"])))

    # Front-matter headings carry no indent while their content sits
    # at the document body edge; fall back to the modal body-paragraph
    # left edge of the template in that case.
    body_lefts = [_para_left_edge(el, style_inds)
                  for kind, _fp, el in t_blocks
                  if kind == "p" and _block_preview(el) != "(empty)"
                  and el.find("./w:pPr/w:numPr", W_NS) is None
                  and not (el.find("./w:pPr/w:pStyle", W_NS) is not None
                           and (el.find("./w:pPr/w:pStyle", W_NS)
                                .get("{%s}val" % W_NS["w"]) or "")
                           .lower().startswith(("heading", "toc")))]
    modal_body_left = max(set(body_lefts), key=body_lefts.count) \
        if body_lefts else None

    def context_left_edge(t_index):
        for kind, _fp, el in reversed(t_blocks[:t_index]):
            if kind != "p":
                continue
            style = el.find("./w:pPr/w:pStyle", W_NS)
            if style is not None and (style.get("{%s}val" % W_NS["w"])
                                      or "").lower().startswith("heading"):
                edge = _para_left_edge(el, style_inds)
                return edge if edge > 0 else modal_body_left
        return modal_body_left

    def check_left_edge(kind, el, t_index):
        expected = context_left_edge(t_index)
        if expected is None:
            return
        if kind == "p":
            style = el.find("./w:pPr/w:pStyle", W_NS)
            style_val = (style.get("{%s}val" % W_NS["w"]) or "") \
                if style is not None else ""
            if el.find("./w:pPr/w:numPr", W_NS) is not None or \
                    style_val.lower().startswith(("toc", "heading")) or \
                    not _block_preview(el) or \
                    _block_preview(el) == "(empty)":
                return
            actual = _para_left_edge(el, style_inds)
        else:
            actual = _table_left_edge(el, text_width)
            # Full-width template pattern: history/approval/risk/bug
            # tables in the original sit at the margin (no tblInd,
            # width ~= text width) under indented headings. A wide
            # register cloning that pattern is straight with the
            # template; a narrow table at the margin is not.
            pr = el.find("./w:tblPr", W_NS)
            width_el = pr.find("./w:tblW", W_NS) if pr is not None else None
            width = _twips(width_el.get("{%s}w" % W_NS["w"])) \
                if width_el is not None else 0.0
            if actual == 0 and text_width and width >= 0.95 * text_width:
                return
        if abs(actual - expected) > 1.0:
            bucket("left-edge-misaligned",
                   f"{kind} {_block_preview(el)!r} left={actual:.0f}tw "
                   f"vs heading {expected:.0f}tw "
                   f"(deviasi {actual - expected:+.0f}tw)")

    def check_added_block(kind, fp, el, t_index=0):
        check_left_edge(kind, el, t_index)
        if kind == "p":
            if fp not in t_para_fps:
                bucket("added-para-not-clone", _block_preview(el))
            return
        for t_tbl in t_tables:
            if _table_fp(t_tbl) == fp:
                t_rows = t_table_rows[id(t_tbl)]
                bad = [tr for tr in el.findall("./w:tr", W_NS)
                       if _row_fp(tr) not in t_rows]
                if bad:
                    bucket("added-table-row-not-clone",
                           _block_preview(el))
                return
        bucket("added-table-not-clone", _block_preview(el))

    matcher = difflib.SequenceMatcher(
        a=[fp for _k, fp, _e in t_blocks],
        b=[fp for _k, fp, _e in f_blocks], autojunk=False)
    added = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            for (tk, _tf, t_el), (fk, _ff, f_el) in zip(
                    t_blocks[i1:i2], f_blocks[j1:j2]):
                if tk == "tbl":
                    check_matched_table(t_el, f_el)
        elif tag == "insert":
            for kind, fp, el in f_blocks[j1:j2]:
                added += 1
                check_added_block(kind, fp, el, i1)
        elif tag == "delete":
            for kind, _fp, el in t_blocks[i1:i2]:
                bucket("block-removed", f"{kind} {_block_preview(el)}")
        else:  # replace: format of existing block(s) changed
            for i in range(i1, i2):
                bucket("block-format-changed",
                       f"{t_blocks[i][0]} "
                       f"{_block_preview(t_blocks[i][2])}")
            added += max(0, (j2 - j1) - (i2 - i1))
            for kind, fp, el in f_blocks[j1 + (i2 - i1):j2]:
                check_left_edge(kind, el, i2)
    bucket_messages = {
        "block-format-changed":
            "existing block(s) changed format from template (position/"
            "style/font family/size/bold/italic/alignment/spacing/"
            "indent/numbering/table width-position); only fill text",
        "block-removed":
            "template block(s) removed or moved; existing paragraphs/"
            "tables stay in place, only their text is filled",
        "row-not-clone":
            "added/changed table row(s) do not clone an existing row "
            "of that table exactly; added rows only clone, text only",
        "row-removed":
            "table(s) lost template row(s); rows are never removed or "
            "reformatted",
        "added-para-not-clone":
            "added paragraph(s) do not clone an existing template "
            "paragraph format exactly; clone the nearest existing format",
        "added-table-not-clone":
            "added table(s) do not clone a template table exactly "
            "(tblPr + tblGrid); never a new width or position",
        "left-edge-misaligned":
            "added block(s) do not share the straight left edge of "
            "their template heading (paragraph ind / table tblInd+jc "
            "changed vs context); clone the contextual template "
            "format -- scenario detail clones the scenario table, a "
            "register clones a same-column table with the heading's "
            "tblInd -- never the widest/narrowest table or a label "
            "paragraph from another indent level",
        "added-table-row-not-clone":
            "added table(s) have row(s) that do not clone a row of the "
            "source template table exactly",
    }
    for key, examples in buckets.items():
        findings.append((
            "LEFT_EDGE_MISALIGNED" if key == "left-edge-misaligned"
            else "TEMPLATE_FORMAT_CHANGED",
            f"{len(examples)}x {bucket_messages[key]}. Examples: "
            + "; ".join(repr(e) for e in examples[:3])))
    documented = _exceptions_count(format_exceptions)
    if added > documented:
        findings.append((
            "TEMPLATE_FORMAT_CHANGED",
            f"{added} added paragraph/table block(s) vs {documented} "
            "documented exception(s); an added block is allowed only "
            "when the template has no container for the content, must "
            "clone the nearest existing format exactly, and must be "
            "recorded in the sidecar exceptions file "
            "(--format-exceptions), one '- ' bullet per block or "
            "'- Nx ...' for N cloned blocks"))
    return findings


def docx_package_findings(path, template=None, format_exceptions=None,
                          inherited_columns=(), template_defects=None):
    """Package-level .docx checks: missing TOC field, orphan media,
    table columns too
    narrow for email/URL/vault/ID/hash tokens, long hash tokens embedded
    in narrative, and (with template) per-column table-width drift vs
    the source template."""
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
                                 "referenced by no relationship; restore "
                                 "its image reference (template logo/media "
                                 "must stay exactly as in the original "
                                 "template) or, only for media added "
                                 "during filling, remove the part"))
        root = ET.fromstring(zf.read("word/document.xml"))
        style_sizes, default_font = _style_font_sizes(zf)
        if template:
            # Template identity preservation (Samuel, 23 Dec 2026): fill
            # a fresh copy of the ORIGINAL template in place; its logo,
            # media, header, and footer must survive exactly. Only
            # fields/content change; rebranding needs explicit input.
            with zipfile.ZipFile(template) as tz:
                t_names = tz.namelist()
                for name in t_names:
                    if name.startswith("word/media/"):
                        if name not in names:
                            findings.append((
                                "TEMPLATE_MEDIA_MISSING",
                                f"template media part {name} (logo/"
                                "branding) is missing from the filled "
                                "copy; copy the original template and "
                                "fill it in place, never remove or "
                                "replace template media"))
                        elif zf.read(name) != tz.read(name):
                            findings.append((
                                "TEMPLATE_MEDIA_CHANGED",
                                f"template media part {name} (logo/"
                                "branding) bytes differ from the "
                                "original template; template media must "
                                "stay exactly as in the original"))
                    if re.fullmatch(r"word/(header|footer)\d+\.xml", name) \
                            and name not in names:
                        findings.append((
                            "TEMPLATE_HEADER_FOOTER_MISSING",
                            f"template part {name} is missing from the "
                            "filled copy; header/footer (logo, "
                            "copyright) must stay exactly as in the "
                            "original template"))
                def _blips(z, part_names):
                    total = 0
                    for n in part_names:
                        if re.fullmatch(
                                r"word/(document|header\d+|footer\d+)\.xml",
                                n):
                            total += z.read(n).count(b"a:blip")
                    return total
                t_blips = _blips(tz, t_names)
                f_blips = _blips(zf, names)
                if f_blips < t_blips:
                    findings.append((
                        "TEMPLATE_LOGO_REFERENCE_MISSING",
                        f"filled copy has {f_blips} image reference(s) "
                        f"(a:blip) vs {t_blips} in the original "
                        "template; a template logo image (cover/header) "
                        "was removed -- restore it exactly"))
    body = root.find("w:body", W_NS)

    # TOC field: the template Daftar Isi is a TOC field inside an SDT.
    # Replacing it with a static list (no page numbers, never updated)
    # is a material defect (validator r3). Preserve the field/SDT and
    # update the field / page numbers after filling. Without a
    # template, a DAFTAR ISI with no TOC field at all is flagged
    # conservatively; with a template that itself has no TOC field, a
    # static list is template-faithful and not flagged.
    if not _root_has_toc_field(root):
        if template:
            if _root_has_toc_field(_docx_document_root(template)):
                findings.append((
                    "TOC_FIELD_MISSING",
                    "template has a TOC field/SDT but the filled document "
                    "has no TOC field -- the Daftar Isi was replaced by a "
                    "static list (no page numbers, goes stale, violates "
                    "the structure map); preserve the template TOC "
                    "field/SDT and update the field / page numbers after "
                    "filling, never substitute a static/manual list"))
        elif _root_has_daftar_isi(root):
            findings.append((
                "TOC_FIELD_MISSING",
                "document has a DAFTAR ISI but no TOC field; a static "
                "Daftar Isi list has no page numbers and goes stale -- "
                "preserve/insert a real TOC field (SDT) and update it "
                "after filling, never a static/manual list (checked "
                "conservatively without --template)"))

    # Table cells: an email/URL/vault/ID/hash token whose longest
    # unbreakable segment cannot fit the grid column at the context font
    # size risks a mid-token break. Keep inherited warnings separate
    # from an agent-introduced token in an unrelated cell.
    seen = set()
    for index, tbl in enumerate(root.iterfind(".//w:tbl", W_NS)):
        grid = [_twips(g.get(f"{{{W_NS['w']}}}w", "0"))
                for g in tbl.findall("./w:tblGrid/w:gridCol", W_NS)]
        if not grid:
            continue
        for number, row in enumerate(tbl.findall("./w:tr", W_NS)):
            col = 0
            for cell in row.findall("./w:tc", W_NS):
                span_el = cell.find("./w:tcPr/w:gridSpan", W_NS)
                span = int(span_el.get(f"{{{W_NS['w']}}}val", "1")) \
                    if span_el is not None else 1
                width_pt = sum(grid[col:col + span]) / 20.0
                col += span
                if width_pt <= 0:
                    continue
                usable_pt = width_pt - _cell_margins_pt(tbl, cell)
                for p in cell.iterfind(".//w:p", W_NS):
                    text, fonts = _para_text_and_fonts(
                        p, style_sizes, default_font)
                    for m in re.finditer(r"\S+", text):
                        token = _is_token_like(m.group())
                        if not token:
                            continue
                        font_pt = max(fonts[m.start():m.end()] or [12.0])
                        longest = max(
                            (len(s) for s in _token_segments(token)),
                            default=0)
                        if longest * 0.45 * font_pt <= usable_pt:
                            continue
                        inherited = number > 0 and (index, col - span) in inherited_columns
                        key = (inherited, token, round(width_pt), round(font_pt))
                        if key in seen:
                            continue
                        seen.add(key)
                        if inherited and template_defects is not None:
                            template_defects.append((
                                "NARROW_TOKEN_COLUMN",
                                f"fixed table {index+1}, data row {number}, column {col}, "
                                f"{width_pt:.0f}pt; inspect wrapping and use safe breaks"))
                            continue
                        findings.append((
                            "NARROW_TOKEN_COLUMN",
                            f"table {index+1}, row {number+1}, column {col} has an unbreakable "
                            f"segment of {longest} chars that cannot fit "
                            f"its {width_pt:.0f}pt column at "
                            f"{font_pt:.0f}pt and will break mid-token; "
                            "insert a zero-width space after a separator "
                            "(@ . / - _ :) so it breaks only there (hash: "
                            "zero-width-space chunks) — input-only rule: "
                            "never widen any column, never change table "
                            "width/position, and never shrink the font "
                            "below its context"))

    # Narrative paragraphs: a long hash/hex token (>=32) must sit alone
    # on its own full-width line. Embedded in a sentence (or in a narrow
    # indented paragraph) without a ZWSP break opportunity it splits
    # mid-token, e.g. the last character orphaned on the next line.
    sect = body.find("./w:sectPr", W_NS) if body is not None else None
    page_w, margin_l, margin_r = 11906, 1440, 1440  # A4 fallback, twips
    if sect is not None:
        pg_sz = sect.find("./w:pgSz", W_NS)
        pg_mar = sect.find("./w:pgMar", W_NS)
        if pg_sz is not None:
            page_w = _twips(pg_sz.get(f"{{{W_NS['w']}}}w", page_w))
        if pg_mar is not None:
            margin_l = _twips(pg_mar.get(f"{{{W_NS['w']}}}left", margin_l))
            margin_r = _twips(pg_mar.get(f"{{{W_NS['w']}}}right", margin_r))
    text_width_pt = (page_w - margin_l - margin_r) / 20.0
    in_table = {id(p) for tbl in root.iterfind(".//w:tbl", W_NS)
                for p in tbl.iterfind(".//w:p", W_NS)}
    for p in root.iterfind(".//w:p", W_NS):
        if id(p) in in_table:
            continue
        style_el = p.find("./w:pPr/w:pStyle", W_NS)
        style_id = style_el.get(f"{{{W_NS['w']}}}val", "") \
            if style_el is not None else ""
        if re.match(r"(?i)heading|toc|title", style_id):
            continue
        text, fonts = _para_text_and_fonts(p, style_sizes, default_font)
        ind = p.find("./w:pPr/w:ind", W_NS)
        indent_pt = 0.0
        if ind is not None:
            indent_pt = (_twips(ind.get(f"{{{W_NS['w']}}}left", "0"))
                         + _twips(ind.get(f"{{{W_NS['w']}}}right", "0"))) / 20.0
        available_pt = text_width_pt - indent_pt
        for m in re.finditer(r"(?:[0-9A-Fa-f]|\u200b){32,}", text):
            word = re.search(r"\S*$", text[:m.start()]).group() + m.group() \
                + re.match(r"\S*", text[m.end():]).group()
            if "://" in word:
                continue  # hash segment inside a URL, not a narrative hash
            token = m.group().strip(ZWSP)
            if len(token.replace(ZWSP, "")) < 32:
                continue
            font_pt = max(fonts[m.start():m.end()] or [12.0])
            segments = _token_segments(token, any_zwsp=True)
            longest = max((len(s) for s in segments), default=0)
            rest = (text[:m.start()] + text[m.end():]).replace(ZWSP, "")
            alone = not re.search(r"[A-Za-z0-9]", rest)
            has_break = len(segments) > 1
            if longest * 0.45 * font_pt > available_pt:
                findings.append((
                    "LONG_HASH_NARRATIVE",
                    f"hash/hex token {token[:24]!r}... ({longest} "
                    f"unbreakable chars) cannot fit its "
                    f"{available_pt:.0f}pt narrative line at "
                    f"{font_pt:.0f}pt and will break mid-token; put it "
                    "alone on its own full-width line (no indent, no "
                    "label/sentence around it), or add zero-width-space "
                    "chunk breaks — never shrink the font"))
            elif not alone and not has_break:
                findings.append((
                    "LONG_HASH_NARRATIVE",
                    f"hash/hex token {token[:24]!r}... "
                    f"({len(token)} chars) is embedded in narrative "
                    "text without a break opportunity and can split "
                    "mid-token on render; a long hash in narrative goes "
                    "alone on its own full-width line"))

    if template:
        # Table width/grid drift is NEVER excused (input-only rule):
        # widening a column to fit a token changes table width/
        # position. Remedy is a zero-width-space break opportunity.
        template_tables = {}
        for signature, width, grid in _docx_tables(template):
            template_tables.setdefault(signature, []).append((width, grid))
        for signature, width, grid in _docx_tables(path):
            candidates = template_tables.get(signature)
            if not candidates:
                continue
            t_width, t_grid = candidates.pop(0)
            if (width, grid) == (t_width, t_grid):
                continue
            headers = signature.split(" | ") if signature else []
            label = signature[:60] or "(no header)"
            changed = [i for i in range(min(len(grid), len(t_grid)))
                       if grid[i] != t_grid[i]]
            def col_name(i):
                return headers[i] if i < len(headers) and headers[i] \
                    else f"kolom {i + 1}"
            detail = ", ".join(
                f"{col_name(i)} {t_grid[i]}->{grid[i]}" for i in changed) \
                or f"tblW {t_width}->{width} / columns " \
                   f"{len(t_grid)}->{len(grid)}"
            findings.append((
                "TABLE_WIDTH_DRIFT",
                f"table {label!r} width/grid changed from template "
                f"(tblW {t_width}->{width}, {detail}); input-only "
                "rule: table width/position must not change and no "
                "exception excuses widening -- restore the template "
                "grid and use zero-width-space break opportunities "
                "for long tokens"))
        findings.extend(_template_format_findings(
            path, template, format_exceptions=format_exceptions))
    return findings


def _inherited_slots(source, actual, content, warnings):
    """Called only after strict package and expanded XML equality.

    Match the table by its original header AND position. Never downgrade
    extra Password headers, removed log fields, or actual credential data.
    """
    inline.align_template(source, actual)
    columns = set()
    account = ["Role", "Username", "Password", "Tujuan"]
    contact = ["Role", "Nama", "Email", "Phone"]
    revised = ["Role", "Username", "Referensi Kredensial", "Tujuan"]
    legacy = "Log Sesi UAT" not in [inline.text(p) for p in source.find(inline.W + "body")]
    inherited_password = 0

    def rows(table):
        return [[inline.text(c).strip() for c in row.findall("w:tc", W_NS)]
                for row in table.findall("w:tr", W_NS)]

    for index, (before, after) in enumerate(zip(
            source.iter(inline.W + "tbl"), actual.iter(inline.W + "tbl"))):
        original, filled = rows(before), rows(after)
        if not original or not filled:
            continue
        if original[0] in (contact, revised) and filled[0] != original[0]:
            content.append(("TABLE_HEADER_DRIFT", "preserve contact and account column names"))
        if legacy and original[0] == contact and filled[0] == contact:
            columns.add((index, 2))
        if original[0] not in (account, revised):
            continue
        # The third column is a reference, even if its label is retained.
        for row in filled[1:]:
            if len(row) < 3:
                continue
            value = row[2].replace("\u200b", "")
            if (not legacy or value not in ("", "-", "—", "N/A")) and not re.fullmatch(
                    r"(?i)(?:vault:(?://)?[^\s]+|test data\s+\S+)", value):
                content.append(("SECRET_PRESENT", "account cell must be a vault or Test Data reference"))
        if legacy and filled[0] in (account, ["Role", "Username", "Referensi", "Tujuan"],
                         ["Role", "Username", "Referensi Kredensial", "Tujuan"]):
            columns.update(((index, 1), (index, 2)))
        if legacy and filled[0] == account:
            inherited_password += 1
    no_log = not re.search(r"(?i)Log Sesi UAT", inline.text(source))
    for issue in content[:]:
        if issue[0] == "PASSWORD_PRESENT" and inherited_password:
            inherited_password -= 1
            warnings.append((issue[0], "original account header; references only"))
        elif issue[0] == "SESSION_LOG" and no_log:
            warnings.append((issue[0], "no original session-log slot; include log or reason in 10.3"))
        else:
            continue
        content.remove(issue)
    return columns


def check_docx(path, template=None, format_exceptions=None, inputs=None,
               template_defects=None):
    """Return blocking findings. Collect verified inherited warnings separately."""
    order = _docx_template_account_order(template) if template else None
    source = _docx_document_root(template) if template else None
    canonical = source is not None and inline.canonical(source)
    digest = hashlib.sha256(Path(template).read_bytes()).hexdigest() if template else None
    if (canonical and digest == inline.ORIGINAL
            and any(inline.text(p) == "Log Sesi UAT" for p in _docx_document_root(path).find(inline.W+"body"))):
        inline.original_slots(source)
    expanded = not canonical and format_exceptions and _exceptions_count(format_exceptions)
    strict = text_only_findings(path, template) if template and not expanded else []
    if (template and digest != inline.OFFICIAL and
            (inputs is not None or inline.revised(source) or digest in (inline.ORIGINAL, inline.FIXED))):
        strict.append(("MASTER_HASH", "compare with the official v1.2.11 master"))
    verified = canonical and not strict and not format_exceptions
    actual = _docx_document_root(path)
    if canonical and inline.revised(source):
        if len(actual.find(inline.W+"body")) < 190 or not any(
                inline.text(p) == "Log Sesi UAT" for p in actual.find(inline.W+"body")):
            strict.append(("SESSION_LOG", "the master requires a dedicated 6.5 log"))
    if inputs is not None:
        from fill_uat_slots import apply_values, serialize_body, slots
        if canonical and inline.revised(source):
            numbers = [key for key, _, _ in slots(source)
                       if key.startswith("32.") and key.endswith(".1")]
            values = inputs.get("values", {})
            if (not isinstance(values, dict) or len(numbers) != 41 or
                    any(not str(values.get(k, "")).isdigit() for k in numbers)):
                strict.append(("TOC_INPUT", "include every cached TOC digit and check the rendered PDF"))
        try:
            if not template or digest != inputs["sha256"]:
                raise ValueError
            replay = _docx_document_root(template)
            apply_values(replay, inputs)
            if inputs["sha256"] in (inline.ORIGINAL, inline.FIXED, inline.OFFICIAL):
                from lxml import etree
                with zipfile.ZipFile(template) as z, zipfile.ZipFile(path) as filled:
                    raw = z.read("word/document.xml")
                    tree = etree.fromstring(raw)
                    apply_values(tree, inputs)
                    if serialize_body(raw, tree, inputs["sha256"]) != filled.read("word/document.xml"):
                        strict.append(("XML_BYTE_DRIFT", "Word XML differs from exact source replay"))
            if [t.text or "" for t in replay.iter(inline.W + "t")] != [
                    t.text or "" for t in actual.iter(inline.W + "t")]:
                strict.append(("INPUT_MISMATCH", "compare every slot and scenario in source order"))
        except (ValueError, TypeError, KeyError, AttributeError):
            strict.append(("INPUT_INVALID", "check source hash and all required inputs"))
    if not template:
        canonical = any((t.text or "").endswith("· Tujuan User Acceptance Testing")
                        for t in actual.iter(inline.W + "t"))
    content = check(docx_to_markdown(path), docx=True, inline_root=actual if canonical else None,
                    account_order=order or ("referensi", "tujuan"))
    warnings = template_defects if template_defects is not None else []
    columns = _inherited_slots(source, actual, content, warnings) if verified else ()
    return strict + content + docx_package_findings(
        path, template=template, format_exceptions=format_exceptions,
        inherited_columns=columns, template_defects=warnings)


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    template = None
    format_exceptions = None
    inputs = None
    as_json = False
    paths = []
    i = 0
    while i < len(argv):
        if argv[i] == "--json":
            as_json = True
            i += 1
        elif argv[i] == "--input" and i + 1 < len(argv):
            try:
                with open(argv[i + 1], encoding="utf-8") as fh:
                    inputs = json.load(fh)
                    if not isinstance(inputs, dict):
                        raise ValueError
            except (OSError, ValueError):
                print("Cannot read input", file=sys.stderr)
                return 2
            i += 2
        elif argv[i] == "--template" and i + 1 < len(argv):
            template = argv[i + 1]
            i += 2
        elif argv[i].startswith("--template="):
            template = argv[i].split("=", 1)[1]
            i += 1
        elif argv[i] == "--format-exceptions" and i + 1 < len(argv):
            format_exceptions = argv[i + 1]
            i += 2
        elif argv[i].startswith("--format-exceptions="):
            format_exceptions = argv[i].split("=", 1)[1]
            i += 1
        elif argv[i].startswith("--"):
            print(__doc__)
            return 2
        else:
            paths.append(argv[i])
            i += 1
    if inputs is not None and (not template or format_exceptions or len(paths) != 1
                                 or not paths[0].lower().endswith(".docx")):
        print(__doc__)
        return 2
    if not paths or (template and not template.lower().endswith(".docx")):
        print(__doc__)
        return 2
    bad = 0
    reports = []
    for path in paths:
        warnings = []
        if path.lower().endswith(".docx"):
            findings = check_docx(path, template=template, inputs=inputs, template_defects=warnings,
                                  format_exceptions=format_exceptions)
        else:
            with open(path, encoding="utf-8") as fh:
                findings = check(fh.read())
        bad += bool(findings)
        if as_json:
            reports.append(dict(path=path, agent_findings=Counter(k for k, _ in findings),
                                template_defects=Counter(k for k, _ in warnings)))
            continue
        for code, msg in findings:
            print(f"{path}: {code}: {msg}")
        for code, msg in warnings:
            print(f"{path}: TEMPLATE_DEFECT: {code}: {msg}")
        if not findings:
            print(f"{path}: no blocking findings ({len(warnings)} template defects)")
    if as_json:
        print(json.dumps(reports, indent=2))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
