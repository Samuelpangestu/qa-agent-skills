"""Direct WordprocessingML operations shared by the UAT v2 creator and checker."""
import re
from datetime import datetime
from copy import deepcopy
from itertools import count

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PID = "{http://schemas.microsoft.com/office/word/2010/wordml}paraId"
ORIGINAL = "cf22433595c8e3f7865da3d032a2d66c14619a3d67d8f28cea5ebb045d2f233f"
FIXED = "9c1b62465afc3d646f64274b9f2683987e700036ecb451ea2b8ddf1706c11459"
OFFICIAL = "e9d17adf808df377d02e0eed9dc9449db2e139778b1be604f64801bc6f1ab4b9"
STUB = "[Struktur sama dengan Scenario #1]"
COLUMNS = ("id", "feature", "priority", "tester", "date", "duration", "status")
FIELDS = (*COLUMNS, "title", "given", "when", "then", "expected", "actual",
          "evidence", "video", "req", "ac", "sourceQuote", "steps")
MISSING = {"", "-", "—", "n/a", "tbd", "[needs confirmation]"}
STATUSES = ("PASS", "FAIL", "BLOCKED", "Not Executed")


def text(el):
    return "".join(t.text or "" for t in el.iter(W + "t"))


def bounds(root):
    body = list(root.find(W + "body"))
    labels = [text(e) for e in body]
    start = labels.index("Detail Hasil Testing") + 1
    stop = labels.index("Keputusan Penerimaan Bug", start)
    if labels[stop-2] == "Log Sesi UAT":
        stop -= 2
    return start, stop


def canonical(root):
    return any(t.text == STUB for t in root.iter(W + "t"))


def blocks(root):
    start, stop = bounds(root)
    detail = list(root.find(W + "body"))[start:stop]
    starts = [i for i, e in enumerate(detail) if re.match(r"Scenario #\d+:", text(e))]
    if not starts or starts[0] != 0:
        raise ValueError("missing first scenario")
    for i, end in zip(starts, starts[1:] + [len(detail)]):
        if end - i <= 23:
            raise ValueError("incomplete scenario")
        yield detail[i:end]


def expand(root, lengths):
    """Replace only the sample and continuation hint. Preserve section breaks."""
    body = root.find(W + "body")
    start, stop = bounds(root)
    source = list(body)[start:stop]
    if (len(source) not in (28, 30) or text(source[-2]) != STUB or
            text(source[8]) != "Langkah Test:" or text(source[23]) != "Notes/Comments:"
            or len(list(source[1].iter(W + "t"))) != 14 or
            any(list(e.iter(W + "sectPr")) for e in source)):
        raise ValueError("unsupported scenario template")
    used = {p.get(PID) for p in root.iter(W + "p")}
    ids = (f"{i:08X}" for i in count(0x50000000) if f"{i:08X}" not in used)
    result = []
    for n, length in enumerate(lengths):
        if length < 1:
            raise ValueError("each scenario needs test steps")
        order = [*range(9), *(min(9+i, 11) for i in range(length)), *range(12, 26)]
        group = []
        for j, idx in enumerate(order):
            node = deepcopy(source[idx])
            if n or (idx == 11 and j > 11):
                for p in node.iter(W + "p"):
                    if PID in p.attrib:
                        p.set(PID, next(ids))
            if n and 9 <= idx <= 11:
                # The source shares a single list instance across all steps.
                # Restart on clones only, retaining its indent, tab and run style.
                props = node.find(W + "pPr")
                props.remove(props.find(W + "numPr"))
                run = node.find(W + "r")
                content = run.find(W + "t")
                marker = deepcopy(content)
                marker.text = f"{j-8}."
                run.insert(list(run).index(content), marker)
                run.insert(list(run).index(content), run.makeelement(W + "tab", {}))
            group.append(node)
        result.append(group)
    if not result:
        raise ValueError("supply at least one scenario")
    body[start:stop] = [el for group in result for el in group]
    return result


def revised(root):
    body = root.find(W + "body")
    return len(body) > 219 and text(body[218]) == "Log Sesi UAT"


def extend_tables(root, features, bugs):
    """Clone only the last data row, before TOTAL in the feature summary."""
    body = root.find(W + "body")
    for index, extra, offset in ((63, features-3, 0), (184, features-3, 1), (221, bugs-4, 0)):
        if extra <= 0:
            continue
        table = body[index]
        model = table.findall(W + "tr")[-1-offset]
        pos = list(table).index(model) + 1
        for n in range(extra):
            row = deepcopy(model)
            for i, p in enumerate(row.iter(W + "p")):
                if PID in p.attrib:
                    p.set(PID, f"{0x60000000 + (index << 16) + n*16+i:08X}")
            table.insert(pos+n, row)


def original_slots(root):
    """Resolve the continuation in the original. Keep its own grid and spacing.

    Clone the last section-6 heading and matching TOC row. Bind a fresh
    bookmark so the TOC link cannot jump back to 6.4. Use the existing
    adjacent blank runs for log text and recommendation.
    """
    body = root.find(W + "body")
    if (len(body) != 370 or text(body[218]) != STUB or text(body[189]) != "Detail Hasil Testing"
            or not text(body[216]).startswith("Scenario #2:") or text(body[219]) or text(body[244])):
        raise ValueError("unrecognised continuation in Word original")
    heading = deepcopy(body[189])
    heading.set(PID, "70000001")
    anchor = "_UAT_session_log"
    start = heading.find(W + "bookmarkStart")
    old = start.get(W + "name")
    start.set(W + "name", anchor)
    start.set(W + "id", "44")
    heading.find(W + "bookmarkEnd").set(W + "id", "44")
    next(heading.iter(W + "t")).text = "Log Sesi UAT"
    entries = [(parent, r) for parent in body[32].iter() for r in parent
               if r.tag == W + "p" and any(a.get(W+"anchor") == old for a in r.iter(W+"hyperlink"))]
    if len(entries) != 1:
        raise ValueError("missing contextual TOC reference for 6.4")
    parent, row = entries[0]
    clone = deepcopy(row)
    clone.set(PID, "70000002")
    next(clone.iter(W + "hyperlink")).set(W + "anchor", anchor)
    next(clone.iter(W + "t")).text = "6.5. Log Sesi UAT"
    parent.insert(list(parent).index(row)+1, clone)
    body[216] = deepcopy(body[218])
    body[218] = heading
    for n, label in ((219, "[Log sesi]"), (244, "[Rekomendasi QA]")):
        run = body[n].find(W+"r")
        t = run.makeelement(W+"t", {})
        t.text = label
        run.append(t)
    list(body[109].iter(W+"t"))[2].text = "Referensi Kredensial"


def align_template(source, actual):
    if canonical(source):
        if not revised(source) and any(text(p) == "Log Sesi UAT" for p in actual.find(W+"body")):
            original_slots(source)
        groups = list(blocks(actual))
        if revised(source):
            features = {list(g[1].iter(W + "t"))[3].text for g in groups
                        if len(list(g[1].iter(W + "t"))) == 14}
            _, stop = bounds(actual)
            body = actual.find(W + "body")
            if len(body) <= stop+3 or text(body[stop]) != "Log Sesi UAT" or body[stop+3].tag != W + "tbl":
                raise ValueError("missing session or bug register")
            table = body[stop+3]
            extend_tables(source, len(features), len(table.findall(W + "tr"))-1)
        expand(source, [len(group)-23 for group in groups])


def plain(value):
    return (isinstance(value, str) and value.strip().lower() not in MISSING
            and not re.search(r"[\r\n\t]", value))


def evidence_text(value):
    """Give long evidence URLs legal line breaks without splitting the scheme."""
    def wrap(match):
        return re.sub(r"(?<=[^/]/)(?!/)", "\u200b", match[0])
    return re.sub(r"https?://\S{40,}", wrap, value)


def session_text(value):
    """Keep each date intact in a multi-session paragraph."""
    if " | " not in value:
        return value
    return re.sub(r"(?<!\d)\d{2}-\d{2}-\d{4}(?= · )",
                  lambda m: m[0].replace("-", "-\u2060"), value)


def populate(root, scenarios):
    if not isinstance(scenarios, list):
        raise ValueError("supply scenarios in source order")
    for i, row in enumerate(scenarios, 1):
        if (not isinstance(row, dict) or set(row) != set(FIELDS)
                or not isinstance(row["steps"], list)
                or not all(plain(s) for s in row["steps"])
                or not all(plain(row[k]) for k in FIELDS if k != "steps")):
            raise ValueError(f"invalid scenario fields at #{i}")
    groups = expand(root, [len(row["steps"]) for row in scenarios])
    for i, (group, row) in enumerate(zip(groups, scenarios), 1):
        cells = list(group[1].iter(W + "t"))
        for node, key in zip(cells[1::2], COLUMNS):
            node.text = row[key]
        values = {0: f"Scenario #{i}: {row['title']}", 4: "Given " + row["given"],
                  5: "When " + row["when"], 6: "Then " + row["then"],
                  -12: row["expected"], -9: row["actual"],
                  -6: "Screenshot: " + evidence_text(row["evidence"]),
                  -5: "Video: " + evidence_text(row["video"]),
                  -2: f"{row['req']} · {row['ac']} · sourceQuote “{row['sourceQuote']}”"}
        for j, value in values.items():
            next(group[j].iter(W + "t")).text = value
        for step, value in zip(group[9:-14], row["steps"]):
            list(step.iter(W + "t"))[-1].text = value


def descope_proof(value):
    parts = value.split(" · ")
    if (len(parts) != 4 or not all(plain(v) for v in parts)
            or not re.fullmatch(r"\S+", parts[0])
            or not re.fullmatch(r"\d{2}-\d{2}-\d{4}", parts[1])):
        return False
    try:
        datetime.strptime(parts[1], "%d-%m-%Y")
    except ValueError:
        return False
    return True


def inspect(root, mode):
    """Read all blocks independently of the JSON and reconcile via the caller."""
    records, issues, seen = [], [], set()
    for n, group in enumerate(blocks(root), 1):
        labels = [text(e).strip() for e in group]
        cells = [t.text or "" for t in group[1].iter(W + "t")]
        if len(cells) != 14:
            raise ValueError("missing detail rows")
        row = dict(zip(COLUMNS, cells[1::2]))
        if (not labels[0].startswith(f"Scenario #{n}: ") or
                cells[::2] != ["Scenario ID", "Feature", "Prioritas", "Tested By",
                               "Tanggal Test", "Durasi", "Status"] or
                [labels[j] for j in (3, 8, -13, -10, -7, -3)] !=
                ["Business Flow:", "Langkah Test:", "Expected Result:",
                 "Actual Result:", "Evidence:", "Notes/Comments:"]):
            issues.append(("SCENARIO_ORDER", f"check labels at #{n}"))
        for j, step in enumerate(group[9:-14], 1):
            parts = [t.text or "" for t in step.iter(W + "t")]
            if not parts or not plain(parts[-1]) or (n > 1 and parts[:-1] != [f"{j}."]):
                issues.append(("SCENARIO_ORDER", f"check step {j} at #{n}"))
        if (not all(plain(v) for v in row.values()) or row["id"] in seen or
                row["priority"] not in ("Critical", "High", "Medium", "Low") or
                row["status"] not in (*STATUSES, "Descoped") or
                (mode == "A" and row["status"] in STATUSES[:3]) or
                not plain(labels[-12]) or not plain(labels[-9]) or
                not re.fullmatch(r"Scenario #\d+: \S.*", labels[0]) or
                not all(v.startswith(p) and plain(v[len(p):]) for v, p in zip(
                    labels[4:7], ("Given ", "When ", "Then ")))):
            issues.append(("SCENARIO_DETAIL", f"check ID, flow and results at #{n}"))
        seen.add(row["id"])
        trace = re.fullmatch(r"(.+?) · (.+?) · sourceQuote “(.+)”", labels[-2])
        if not trace or not all(plain(s) for s in trace.groups()):
            issues.append(("MISSING_SOURCE_QUOTE", f"check REQ, AC and source at #{n}"))
        if (not re.match(r"^Screenshot: \S", labels[-6]) or
                not re.match(r"^Video: \S", labels[-5]) or
                (row["status"] in STATUSES[:3] and not re.search(
                    r"https?://\S+", labels[-6] + " " + labels[-5]))):
            issues.append(("MISSING_EVIDENCE", f"check evidence at #{n}"))
        if row["status"] == "Descoped":
            if not descope_proof(labels[-9]):
                issues.append(("DESCOPE_PROOF", f"need ID, date, approver and reason at #{n}"))
        else:
            records.append(row)
    return issues, records
