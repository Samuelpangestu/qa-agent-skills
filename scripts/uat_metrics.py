"""Build v2 metric slots from the ordered 6.4 ledger. Never infer a decision."""
from collections import Counter

from uat_inline import STATUSES, descope_proof

DECISIONS = {245: "APPROVED", 263: "CONDITIONAL", 286: "REJECTED"}
PRIORITIES = ("Critical", "High", "Medium", "Low")


def percentage(numerator, denominator):
    return f"{100 * numerator / denominator:.1f}%" if denominator else "N/A"


def metric_values(scenarios, mode, decision=None, *, expand_features=False):
    """Return only derived values. Keep all other inputs, including proof, intact."""
    if mode not in ("A", "B", "C") or not scenarios:
        raise ValueError("require mode A/B/C and complete scenarios")
    if mode == "C" and decision not in DECISIONS.values():
        raise ValueError("supply the documented stakeholder decision for mode C")
    if mode != "C" and decision is not None:
        raise ValueError("only mode C can carry a stakeholder decision")

    active, features, ids = [], [], set()
    for i, row in enumerate(scenarios, 1):
        status, name = row["status"], row["feature"]
        if (status not in (*STATUSES, "Descoped") or row["id"] in ids
                or row["priority"] not in PRIORITIES or not name.strip()
                or name != name.strip() or name == "TOTAL"):
            raise ValueError(f"check ID, status, priority and feature at #{i}")
        ids.add(row["id"])
        if name not in features:
            features.append(name)
        if status == "Descoped":
            if not descope_proof(row["actual"]):
                raise ValueError(f"DESCOPE_PROOF at #{i}: ID · DD-MM-YYYY · approver · reason")
            continue
        if mode == "A" and status != "Not Executed":
            raise ValueError(f"MODE_A_HAS_RESULTS at #{i}")
        active.append(row)
    if len(features) > 3 and not expand_features:
        raise ValueError("more than three feature groups need an approved mapping; never drop rows")

    values = {}

    def put(block, start, *cells):
        for index, value in enumerate(cells, start):
            values[f"{block}.{index}.0"] = str(value)

    def checkbox(checked):
        return "[x]" if checked else "[ ]"

    counts = Counter(r["status"] for r in active)
    total = len(active)
    passed, failed, blocked, pending = (counts[k] for k in STATUSES)
    executed = passed + failed
    plan = mode == "A"
    rate = "N/A" if plan else percentage(passed, total)
    for i, count in enumerate((total, executed, passed, failed, blocked, pending)):
        put(181, 4 + 3*i, count, percentage(count, total))
    put(181, 22, "N/A" if plan else f"{passed}/{total}", rate)

    # Include unused and excluded-only groups with zero members. Never
    # average percentages or sum rows containing a TOTAL.
    while len(features) < 3:
        label = f"Unused {len(features)+1}"
        if label in features:
            raise ValueError("reserved empty feature label")
        features.append(label)
    for block, key, groups in ((184, "feature", features), (187, "priority", PRIORITIES)):
        for i, name in enumerate((*groups, "TOTAL")):
            members = [r["status"] for r in active if name == "TOTAL" or r[key] == name]
            n = len(members)
            p, f, b = (members.count(k) for k in STATUSES[:3])
            pct = "—" if plan else percentage(p, n)
            status = "—" if plan or not n else "PASS" if p == n else "FAIL"
            put(block, 7*(i+1), name, n, p, f, b, pct, status)
            if key == "priority" and name == "Critical":
                put(158, 0, f"Critical pass rate = {p}/{n} ({pct})")

    put(152, 0, checkbox(total > 0 and executed == total) + " ")
    put(153, 0, f"Execution rate = {percentage(executed, total)}")
    put(154, 0, "Target cakupan seluruh skenario Critical dan High.")
    put(156, 0, checkbox(not plan and total > 0 and 100*passed >= 95*total) + " ")
    put(157, 0, "Target tingkat kelulusan minimal 95%.")
    for block in (248, 289):
        put(block, 0, f"Pass rate: {rate}")
    put(19, 14, " ".join(f"{checkbox(decision == label)} {label}"
                         for label in DECISIONS.values()))
    for block, label in DECISIONS.items():
        put(block, 0, f"{checkbox(decision == label)} {label}" + (" " if block == 245 else ""))
    if decision == "CONDITIONAL":
        put(265, 0, "Syarat bila CONDITIONAL")
    return values
