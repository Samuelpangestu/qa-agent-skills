"""Measure review coverage from an explicit, offline, pinned JSON inventory."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError("timestamps must be ISO 8601 strings with a timezone")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamps require a timezone")
    return parsed


def sha(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("SHA must be a full lowercase 40-character commit SHA")
    return value


def ratio(numerator, denominator):
    return {"numerator": numerator, "denominator": denominator,
            "percent": 100 * numerator / denominator if denominator else None}


def unique(rows, key):
    found = {}
    for row in rows:
        identity = row[key]
        if identity in found and row != found[identity]:
            raise ValueError(f"conflicting duplicate {key}: {identity}")
        found[identity] = row
    return list(found.values())


def finding_counts(findings):
    counts = dict(tp=0, fp=0, pending=0, excluded_suggestion_or_non_rule=0)
    for finding in unique(findings, "issue_key"):
        if finding["adjudication"] not in {"TP", "FP", "PENDING"}:
            raise ValueError("adjudication must be TP, FP or PENDING")
        if finding["kind"] not in {"rule_violation", "suggestion", "non_rule"}:
            raise ValueError("invalid finding kind")
        if finding["severity"] not in {"BLOCKER", "WARNING", "SUGGESTION"}:
            raise ValueError("invalid finding severity")
        if finding["kind"] != "rule_violation":
            counts["excluded_suggestion_or_non_rule"] += 1
            continue
        if not re.fullmatch(r"(?:R\d+(?:-[A-Z0-9]+)*|SCOPE-ERROR|TEST-EVIDENCE|CODE-QUAL-00[123]|SUGGEST-001)", finding.get("rule_id", "")):
            raise ValueError("rule violations require an explicit rule_id")
        verdict = finding["adjudication"]
        if verdict != "PENDING" and not finding.get("evidence"):
            raise ValueError("adjudicated violations require evidence references")
        if verdict == "TP" and finding.get("expected_severity") not in {"BLOCKER", "WARNING", "SUGGESTION"}:
            raise ValueError("TP requires an expected rule severity")
        counts[verdict.lower()] += 1
    return counts


def quality(counts):
    result = dict(counts)
    result["adjudicated_precision"] = ratio(counts["tp"], counts["tp"] + counts["fp"])
    result["precision_complete"] = counts["pending"] == 0
    return result


def measure(data):
    """Return per-project and combined numerators, denominators and SHA ledger.

    Completeness flags are collector attestations, not a network verification.
    No review text or source code is needed or emitted.
    """
    snapshot = timestamp(data["snapshot_at"])
    target = data["target_rules_ref"]
    if not isinstance(target, str) or not target:
        raise ValueError("target_rules_ref is required")
    projects = data["projects"]
    if sorted(str(p["project_id"]) for p in projects) != ["281", "501"]:
        raise ValueError("provide projects 281 and 501 exactly once, including empty inventories")
    output = {"snapshot_at": data["snapshot_at"], "target_rules_ref": target,
              "projects": {}, "combined": {}}
    for project in sorted(projects, key=lambda p: str(p["project_id"])):
        pin = timestamp(project["pin_at"])
        if pin > snapshot:
            raise ValueError("pin_at cannot be after snapshot_at")
        discovery = project["discovery"]
        if (timestamp(discovery["updated_after"]) != pin
                or discovery["updated_after_complete"] is not True
                or discovery["all_open_at_pin_complete"] is not True):
            raise ValueError("complete updated_after=pin and all-open-at-pin inventories required")
        counts = dict(eligible=0, reviewed=0, available=0, updated_after=0,
                      open_at_pin=0, overlap=0, excluded=0)
        summary_counts = finding_counts([])
        inline_counts = finding_counts([])
        ledger = []
        for mr in sorted(unique(project["mrs"], "iid"), key=lambda m: m["iid"]):
            if type(mr["iid"]) is not int or mr["iid"] < 1:
                raise ValueError("iid must be a positive integer")
            updated = timestamp(mr["updated_at"])
            if updated > snapshot:
                raise ValueError("MR updated_at cannot be after snapshot_at")
            if type(mr["open_at_pin"]) is not bool or type(mr["eligible"]) is not bool:
                raise ValueError("open_at_pin and eligible must be explicit booleans")
            recent = updated > pin
            open_at_pin = mr["open_at_pin"]
            if not (recent or open_at_pin):
                continue
            if not mr["eligible"]:
                if not mr.get("exclusion_reason"):
                    raise ValueError("excluded MRs require exclusion_reason")
                counts["excluded"] += 1
                continue
            head = sha(mr["head_sha"])
            counts["eligible"] += 1
            counts["updated_after"] += int(recent)
            counts["open_at_pin"] += int(open_at_pin)
            counts["overlap"] += int(recent and open_at_pin)
            summaries = unique(mr["summaries"], "note_id")
            for note in summaries + mr["inline"]:
                if type(note["note_id"]) is not int or note["note_id"] < 1:
                    raise ValueError("note_id must be a positive integer")
                timestamp(note["created_at"])
                sha(note["reviewed_sha"])
                if not isinstance(note["rules_ref"], str) or not note["rules_ref"]:
                    raise ValueError("notes require an explicit rules_ref")
                finding_counts(note["findings"])
            summaries = [n for n in summaries if timestamp(n["created_at"]) <= snapshot]
            latest = max(summaries, key=lambda n: (timestamp(n["created_at"]), n["note_id"]),
                         default=None)
            reasons = []
            if latest is None:
                reasons.append("missing_summary")
            else:
                if timestamp(latest["created_at"]) < pin:
                    reasons.append("pre_pin_summary")
                if latest["reviewed_sha"] != head:
                    reasons.append("stale_sha")
                if latest["rules_ref"] != target:
                    reasons.append("wrong_rules_ref")
                if latest["availability"] not in {"AVAILABLE", "UNAVAILABLE"}:
                    raise ValueError("availability must be AVAILABLE or UNAVAILABLE")
            covered = not reasons
            available = covered and latest["availability"] == "AVAILABLE"
            counts["reviewed"] += int(covered)
            counts["available"] += int(available)
            if available:
                for key, value in finding_counts(latest["findings"]).items():
                    summary_counts[key] += value
            inline_ledger = []
            current_findings = []
            for note in sorted(unique(mr["inline"], "note_id"), key=lambda n: n["note_id"]):
                if timestamp(note["created_at"]) > snapshot:
                    continue
                if type(note["resolved"]) is not bool:
                    raise ValueError("inline resolved must be an explicit boolean")
                # Position SHA is the source of truth for historical inline findings.
                position_sha = sha(note["position_head_sha"])
                if position_sha != note["reviewed_sha"]:
                    raise ValueError("inline reviewed_sha must equal position_head_sha")
                current = position_sha == head
                eligible_inline = (current and timestamp(note["created_at"]) >= pin
                                   and note["rules_ref"] == target)
                if eligible_inline:
                    current_findings.extend(note["findings"])
                inline_ledger.append({"note_id": note["note_id"], "reviewed_sha": position_sha,
                                      "created_at": note["created_at"], "rules_ref": note["rules_ref"],
                                      "current_sha": current, "resolved": note["resolved"],
                                      "included_in_current_metrics": eligible_inline,
                                      "findings": quality(finding_counts(note["findings"]))})
            for key, value in finding_counts(current_findings).items():
                inline_counts[key] += value
            ledger.append({"iid": mr["iid"], "head_sha": head,
                           "cohort": {"updated_after": recent, "open_at_pin": open_at_pin},
                           "latest_summary_note_id": latest["note_id"] if latest else None,
                           "latest_summary_reviewed_sha": latest["reviewed_sha"] if latest else None,
                           "latest_summary_created_at": latest["created_at"] if latest else None,
                           "latest_summary_rules_ref": latest["rules_ref"] if latest else None,
                           "reviewed": covered, "available": available,
                           "coverage_gaps": reasons, "inline": inline_ledger})
        output["projects"][str(project["project_id"])] = {
            "pin_at": project["pin_at"], "counts": counts,
            "coverage": ratio(counts["reviewed"], counts["eligible"]),
            "availability": ratio(counts["available"], counts["eligible"]),
            "latest_summary_findings": quality(summary_counts),
            "current_inline_findings": quality(inline_counts), "ledger": ledger}
    results = list(output["projects"].values())
    combined_counts = {key: sum(p["counts"][key] for p in results) for key in counts}
    output["combined"] = {"counts": combined_counts,
                          "coverage": ratio(combined_counts["reviewed"], combined_counts["eligible"]),
                          "availability": ratio(combined_counts["available"], combined_counts["eligible"])}
    for channel in ("latest_summary_findings", "current_inline_findings"):
        output["combined"][channel] = quality({
            key: sum(p[channel][key] for p in results) for key in summary_counts})
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path, help="offline JSON inventory (see method document)")
    args = parser.parse_args()
    try:
        result = measure(json.loads(args.inventory.read_text(encoding="utf-8")))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(2, f"invalid inventory: {error}\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
