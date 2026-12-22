"""Bounded Markdown test-plan structure scanner; never certifies execution."""
import argparse
import hashlib
import json
import re
from pathlib import Path

REQUIREMENTS = {
    "methodology": ("Testing Methodology", r"\b(compare|inspect|verify|check|validate)\b"),
    "workflow": ("Workflow Documentation", r"(?m)^\s*1[.)]\s+.+"),
    "scope": ("Scope", r"\b(test case|TC-|coverage|covers)"),
    "evidence": ("Test Evidence", r"\b(evidence|record)\b"),
    "criteria": ("Success Criteria", r"\d"),
    "checklist": ("Checklist Update", r"\bTC-[A-Za-z0-9-]+\b"),
}


def substantive(gap, text):
    """Conservative checks for the approved template, not arbitrary prose semantics."""
    required = {
        "methodology": [r"\b(output|plan|result|document|structure)\b"],
        "workflow": [r"(?m)^\s*2[.)]\s+.+", r"\b(record|checklist|document)\b"],
        "scope": [r"\b(excluded|exclusions|out.of.scope)\b"],
        "evidence": [r"\b(UNVERIFIED|VERIFIED|NOT RUN|verification)\b", r"[A-Z]+-[A-Z0-9-]+"],
        "criteria": [r"\b(target|zero|detect|identify)\b", r"\b(control|false alarm|false positive)"],
        "checklist": [r"\b(outcome|NOT RUN|PASS|FAIL|recorded|authored)\b"],
    }
    return all(re.search(pattern, text, re.I) for pattern in required[gap])


def scan(path):
    path = Path(path)
    data = path.read_bytes()
    lines = data.decode("utf-8").splitlines()
    sections = {}
    current = None
    fenced = False
    for number, line in enumerate(lines, 1):
        if re.match(r"^\s*(```|~~~)", line):
            fenced = not fenced
            continue
        if fenced:
            continue
        heading = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if heading:
            current = heading[1].casefold()
            sections.setdefault(current, []).append((number, []))
        elif current:
            sections[current][-1][1].append((number, line))
    outcomes = []
    for gap, (heading, pattern) in REQUIREMENTS.items():
        candidates = sections.get(heading.casefold(), [])
        valid = None
        for start, body in candidates:
            content = "\n".join(line for _, line in body).strip()
            meaningful = re.sub(r"(?im)^\s*(?:TBD|TODO|N/A|placeholder|to be completed)[.!]?\s*$", "", content).strip()
            if meaningful and re.search(pattern, meaningful, re.I) and substantive(gap, meaningful):
                valid = start
                break
        anchor = valid or (candidates[0][0] if candidates else 1)
        outcomes.append({"gap": gap, "outcome": "PRESENT" if valid else "GAP",
                         "source_anchor": f"{path}:{anchor}",
                         "reason": "Required content present" if valid else f"Missing substantive {heading}; absent sections anchored at document start"})
    return {"path": str(path), "sha256": hashlib.sha256(data).hexdigest(),
            "structure": outcomes, "gaps": [r["gap"] for r in outcomes if r["outcome"] == "GAP"],
            "execution_verification": "UNVERIFIED",
            "execution_reason": "Document structure does not verify referenced original execution"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args()
    results = [scan(path) for path in args.paths]
    print(json.dumps(results, indent=2))
    return int(any(row["gaps"] for row in results))


if __name__ == "__main__":
    raise SystemExit(main())
