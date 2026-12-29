"""Content checks for the fixed Word master. Never write layout or sign-offs."""
from collections import defaultdict
from datetime import datetime
import re

import uat_inline as inline

CHECKS = (122, 126, 130, 134, 138, 143, 152, 156, 160, 164, 168, 175)
APPENDIX = (333, 334, 335, 339, 340, 344, 345, 349, 350, 354)
PLACEHOLDER = re.compile(
    r"(?i)^(?:feedback detail|detail feedback|issue description|feature request detail|"
    r"high/medium/low|critical/high|needs confirmation|tbd)$")


def prepare_fields(data, values, slots):
    """Derive facts from the ledger. Never synthesize feedback, roles or decisions."""
    if not isinstance(data.get("scope", {}), dict) or not isinstance(data.get("bugs", []), list):
        raise ValueError("scope must be an object and bugs must be an array")
    groups = defaultdict(list)
    for row in data["scenarios"]:
        groups[row["feature"]].append(row)
    for i, feature in enumerate(list(groups) + [None] * (3-len(groups)), 1):
        start = 6*i
        values[f"63.{start}.0"] = str(i)
        if not feature:
            for j in range(1, 6):
                values[f"63.{start+j}.0"] = "—"
            continue
        rows = groups[feature]
        values[f"63.{start+1}.0"] = feature
        values[f"63.{start+5}.0"] = ", ".join(r["id"] for r in rows)
        priorities = {r["priority"] for r in rows}
        values[f"63.{start+4}.0"] = rows[0]["priority"] if len(priorities) == 1 else "Lihat 6.4"
        if "scope" in data:
            details = data["scope"].get(feature)
            if not isinstance(details, list) or len(details) != 2 or not all(map(inline.plain, details)):
                raise ValueError("scope must map every feature to [subfeature, role]")
            values[f"63.{start+2}.0"], values[f"63.{start+3}.0"] = details
        elif i > 3:
            raise ValueError("provide scope for all features when extending table 63")

    if "scope" in data and set(data["scope"]) != set(groups):
        raise ValueError("scope must cover exactly the supplied features")
    if "bugs" in data:
        bugs = data["bugs"]
        for i in range(max(4, len(bugs))):
            cells = bugs[i] if i < len(bugs) else ["—"] * 5
            if not isinstance(cells, list) or len(cells) != 5:
                raise ValueError("supply five fields per bug")
            for j, cell in enumerate(cells):
                values[f"221.{5+i*5+j}.0"] = cell
    for k, v in slots.items():
        if k.startswith("32.") and k.endswith(".1"):
            values.setdefault(k, v)
    for n in CHECKS:
        key = f"{n}.0.0"
        mark = values.get(key, slots[key]).strip()
        if mark in ("X", "x", "[X]", "[x]", "[ ]"):
            values[key] = ("[ ]" if mark == "[ ]" else "[x]") + " "
    for n in APPENDIX:
        key = f"{n}.0.0"
        values[key] = slots[key].rstrip() + " "
        if f"{n}.1.0" in values:
            values[f"{n}.1.0"] = values[f"{n}.1.0"].strip()


def rows(table):
    return [[inline.text(c).strip() for c in tr.findall(inline.W + "tc")]
            for tr in table.findall(inline.W + "tr")][1:]


def valid_date(value):
    try:
        return datetime.strptime(value, "%d-%m-%Y").strftime("%d-%m-%Y") == value
    except ValueError:
        return False


def check_scope(scope, scenarios):
    expected = defaultdict(list)
    for s in scenarios:
        expected[s["feature"]].append(s["id"])
    actual = {}
    for row in scope:
        if len(row) != 6:
            return False
        if row[1:] == ["—"] * 5:
            continue
        if row[1] in actual or not all(inline.plain(x) for x in row[1:]):
            return False
        actual[row[1]] = [s.strip() for s in row[5].split(",")]
    return actual == expected


def signoff_findings(mode, decision, approval, author, clauses):
    issues = []
    if mode != "C":
        if (any(any(r[2:4]) for r in author + approval)
                or any(r[4] not in ("[ ] Approved [ ] Rejected", "Menunggu", "—")
                       for r in approval)):
            issues.append(("PREMATURE_SIGNOFF", "keep approval table pending in A/B"))
    elif (not decision or len(approval) != 3 or
          [r[0] for r in approval] != ["Business Owner", "Product Manager", "QA Lead"] or
          any(not inline.plain(r[1]) or not valid_date(r[2]) or r[4] != decision
              or not re.fullmatch(r"Ref \S+", r[3]) for r in approval)):
        issues.append(("SIGNOFF_PROOF", "match all three named, dated decision references to C"))
    roles = ("Business Owner", "Product Manager", "QA Lead", "Business Owner", "Product Manager")
    for n, expected in zip((254, 255, 256, 278, 280), roles):
        # Keep the decision in one place. Do not repeat approval claims
        # in the unselected branches or sign on behalf of stakeholders.
        pending = ("Menunggu", "Tidak berlaku") if mode != "C" else ("Lihat halaman 2", "Tidak berlaku")
        role, _, state = clauses[n].partition(":")
        if role != expected or state.strip() not in pending:
            issues.append(("SIGNOFF_CONFLICT", f"check approval wording at {n}"))
    return issues


def inspect_report(root, mode, records, bugs, recommendation):
    """Use actual body nodes, never draft values, for the acceptance checks."""
    body = list(root.find(inline.W + "body"))
    start, stop = inline.bounds(root)
    # Restore template block indices after the variable-length 6.4.
    blocks = body[:start] + [None] * (218-start) + body[stop:]
    if len(blocks) < 369 or start != 190:
        return [("SCENARIO_STRUCTURE", "unexpected Word body")]
    fields = {i: inline.text(p).strip() for i, p in enumerate(blocks) if p is not None}
    problems = []

    def add(code, reason):
        problems.append((code, reason))

    scenarios = [dict(zip(inline.COLUMNS, [t.text for t in group[1].iter(inline.W+"t")][1::2]))
                 for group in inline.blocks(root)]
    if not check_scope(rows(blocks[63]), scenarios):
        add("SCOPE_TRACE", "map every feature to the exact ordered IDs including exclusions")
    count = 0 if fields[219].startswith("Belum dilaksanakan") else len(fields[219].split(" | "))
    total_sessions = rows(blocks[96])[-1][-1]
    if not (total_sessions == f"{count} sesi" or
            (count == 0 and re.fullmatch(r"Rencana: \d+ sesi", total_sessions))):
        add("SESSION_COUNT", "reconcile 3.1 with actual sessions in 6.5, label plans separately")
    for n in (227, 230, 233, 236, 239, 295):
        for j, row in enumerate(rows(blocks[n]), 1):
            if any(not v or PLACEHOLDER.fullmatch(v) for v in row[1:]):
                add("SAMPLE_CONTENT", f"resolve example text or options in table {n}, row {j}")
    for n in CHECKS:
        if not re.match(r"^\[[x ]\] \S", fields[n]):
            add("CHECKBOX_SPACING", f"separate marker from label at {n}")
    for n in APPENDIX:
        if not re.search(r": \S", fields[n]):
            add("LABEL_SPACING", f"separate label and value at {n}")

    selected = [name for n, name in ((245, "APPROVED"), (263, "CONDITIONAL"), (286, "REJECTED"))
                if fields[n].startswith("[x] " + name)]
    decision = selected[0] if len(selected) == 1 else None
    cover = re.findall(r"\[x\] (APPROVED|CONDITIONAL|REJECTED)", fields[19])
    if cover != selected or len(selected) != int(mode == "C"):
        add("DECISION_CONFLICT", "cover and 9.1 must match the mode")
    problems.extend(signoff_findings(mode, decision, rows(blocks[28]), rows(blocks[25]), fields))

    if mode != "C" and (fields[168].startswith(("[x]", "X")) or
                        re.search(r"(?i)approval obtained|disetujui|approved", fields[251]) or
                        any(re.search(r"https?://", fields[i]) for i in (349, 350))):
        add("PREMATURE_SIGNOFF", "no claims of approval or signed evidence in A/B")
    active = len(records)
    passed = sum(r["status"] == "PASS" for r in records)
    open_bugs = [r for r in bugs.values() if r[2].lower() not in ("resolved", "closed")]
    critical = sum(r[1].lower() == "critical" for r in open_bugs)
    if not re.fullmatch(rf"Critical bugs: {critical}(?: open)?", fields[290]):
        add("CRITICAL_BUG_COUNT", "count open Critical bugs from unique rows in 7")
    if critical and (fields[160].startswith("[x]") or re.search(r"(?i)zero critical", fields[249])):
        add("BUG_NARRATIVE", "cannot assert zero blockers with an open Critical issue")
    if (not active or passed != active) and (
            re.search(r"(?i)all business flows validated|semua alur (?:berhasil|lulus)", fields[250])
            or fields[358].startswith(("X", "[x]"))):
        add("RESULT_CLAIM", "do not claim all flows or criteria validated")
    if mode == "A" and (bugs or any(fields[i].startswith(("X", "[x]"))
                                    for i in (160, 164, 168, 175, 357, 358))
                        or any(re.search(r"https?://", inline.text(g[-6])+inline.text(g[-5]))
                               for g in inline.blocks(root))):
        add("MODE_A_HAS_RESULTS", "no completed execution, approval or evidence in A")
    problems.extend(timeline_findings(blocks, records, fields[219], mode))
    problems.extend(narrative_findings(fields, decision, recommendation, records, bugs, mode))
    if rows(blocks[99])[-1][-1] not in ("[x] Ya [ ] Tidak", "[ ] Ya [x] Tidak"):
        add("VPN_CHOICE", "state the test network requirement in 3.2")
    members = {r[0]: r[1] for r in rows(blocks[58])}
    if any(r[0] in members and members[r[0]] != r[1] for r in rows(blocks[28])):
        add("PARTICIPANT_CONFLICT", "reconcile named signers and participants by role")
    if mode != "A" and (fields[160].startswith("[x]") != (not critical)):
        add("BLOCKER_MARK", "match the zero Critical mark to open issues")
    if len(scenarios) >= 30:
        flows = {tuple(inline.text(p) for p in g[4:7]) for g in inline.blocks(root)}
        if len(flows) <= len({s["feature"] for s in scenarios}):
            add("REPEATED_FLOW", "review repeated flows in the large retest against each source case")
    choices = {recommendation, decision}
    if choices & {"APPROVED", "CONDITIONAL"}:
        if (not active or passed * 100 < active * 95 or critical or
                any(r["status"] in ("BLOCKED", "Not Executed") or
                    (r["priority"] == "Critical" and r["status"] != "PASS") for r in records)):
            add("EXIT_CRITERIA", "release recommendation conflicts with 95% or mandatory criteria")
    for n in (267, 272):
        if "CONDITIONAL" not in choices or (n == 272 and fields[n] in ("Tidak berlaku", "—")):
            if any(fields[i] not in ("Tidak berlaku", "—") for i in range(n, n+3)):
                add("INACTIVE_CONDITION", f"clear inactive condition, PIC and deadline at {n}")
    if "CONDITIONAL" in choices:
        for n in (267, 272):
            if n == 272 and fields[n] in ("Tidak berlaku", "—"):
                continue
            refs = {r["id"] for r in records} | bugs.keys()
            if (not any(re.search(r"(?<![\w-])"+re.escape(key)+r"(?![\w-])", fields[n]) for key in refs)
                    or not fields[n+1].startswith("PIC: ") or not inline.plain(fields[n+1][5:])
                    or not fields[n+2].startswith("Target: ") or not valid_date(fields[n+2][8:])):
                add("CONDITION_TRACE", f"link condition {n} to a bug or case and supply PIC and date")
    if "REJECTED" in choices:
        if not any(len(r) == 5 and all(map(inline.plain, r[1:])) and valid_date(r[3])
                   for r in rows(blocks[295])):
            add("RETEST_ACTION", "rejection requires an action, PIC, date and priority")
    return problems


def timeline_findings(blocks, records, log, mode):
    """Read dates from Word rows. A list of matching IDs alone is insufficient."""
    problems = []
    history = rows(blocks[22])
    if not history or any(len(row) != 4 or not valid_date(row[1]) for row in history):
        problems.append(("HISTORY_DATE", "use a real DD-MM-YYYY in each history date cell"))
    dates = rows(blocks[96])
    if len(dates) < 2 or not dates[0] or not dates[1]:
        return problems + [("UAT_PERIOD", "missing schedule rows")]
    start, finish = dates[0][-1], dates[1][-1]
    cover = [inline.text(c).strip() for c in blocks[19].iter(inline.W+"tc")]
    if not valid_date(start) or not valid_date(finish):
        return problems + [("UAT_PERIOD", "missing start or end date in 3.1")]

    def day(value):
        return datetime.strptime(value, "%d-%m-%Y")

    if (day(start) > day(finish) or not any(start in t and finish in t for t in cover)):
        problems.append(("UAT_PERIOD", "cover and 3.1 must show the same complete period"))
    sessions = defaultdict(set)
    for entry in log.split(" | "):
        parts = entry.split(" · ")
        if len(parts) != 4:
            continue
        date, _, tester, ids = parts
        date = date.replace("-\u2060", "-")
        if not valid_date(date) or not day(start) <= day(date) <= day(finish):
            problems.append(("SESSION_PERIOD", "session outside the period in 3.1"))
        for key in ids.split(","):
            sessions[key.strip()].add((date, tester))
    for r in records:
        if r["status"] == "Not Executed":
            if mode == "A" and any(not r[key].startswith(("Rencana", "Belum"))
                                   for key in ("date", "duration")):
                problems.append(("PLAN_AS_ACTUAL", "label planned dates and durations in 6.4"))
        elif (r["date"], r["tester"]) not in sessions[r["id"]]:
            problems.append(("SESSION_DETAIL", "match ID, test date and tester in 6.4 and 6.5"))
    return problems


def narrative_findings(fields, decision, recommendation, records, bugs, mode):
    """Check inactive branches and free-text claims separately from 6.1."""
    problems = []
    passed = sum(r["status"] == "PASS" for r in records)
    total = len(records)
    for n in (248, 249, 250, 251, 284, 289, 291):
        for a, b in re.findall(r"(?i)\b(?:pass\s*rate|tingkat kelulusan)\s*[:=]?\s*(\d+)\s*/\s*(\d+)", fields[n]):
            if mode == "A" or not total or (int(a), int(b)) != (passed, total):
                problems.append(("PASS_FRACTION", f"reconcile {n} with 6.4, including pending IDs"))
    released = decision in ("APPROVED", "CONDITIONAL")
    if (fields[168].startswith("[x]") != released or
            (not released and re.search(r"(?i)approval obtained|disetujui|approved", fields[251]))):
        problems.append(("APPROVAL_CLAIM", "reconcile the exit mark and section 9 with page 2"))
    closed = sum(row[1].lower() == "low" and row[2].lower() in ("resolved", "closed")
                 for row in bugs.values())
    claim = re.search(r"(?i)\b(\d+) bugs? low (?:tertutup|closed)", fields[177])
    if claim and (int(claim[1]) != closed or mode == "A"):
        problems.append(("LOW_BUG_COUNT", "compare the Low closure claim with actual issues"))
    for n in (267, 272):
        if ("CONDITIONAL" not in (decision, recommendation) or fields[n] in ("Tidak berlaku", "—")):
            if fields[n+3] not in ("Tidak berlaku", "—"):
                problems.append(("CONDITION_TAIL", f"clear the inactive release obligation at {n+3}"))
    return problems
