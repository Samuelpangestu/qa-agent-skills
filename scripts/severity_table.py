#!/usr/bin/env python3
"""
severity_table.py — Deterministic rule_id → severity lookup table.

Single source of truth for AI review severity assignment.
AI reviewer outputs ONLY rule_id + evidence; this table assigns severity.
This eliminates model hallucination on severity levels.

Source: rules/review-checklist/r01-r21-review-policy.md (Samuel, 26 Nov 2026)
"""

from typing import Dict, List, Optional

BLOCKER = "BLOCKER"
WARNING = "WARNING"
SUGGESTION = "SUGGESTION"

SEVERITY_TABLE: Dict[str, str] = {
    # === BLOCKER ===
    "R3": BLOCKER,
    "R14": BLOCKER,
    "R4-CONTRACT": BLOCKER,
    "R4-MISSING": BLOCKER,
    "R26": BLOCKER,
    "SCOPE-ERROR": BLOCKER,
    "R10-CRED": BLOCKER,
    "TAG-PATTERN": BLOCKER,

    # === WARNING ===
    "R15": WARNING,
    "R17": WARNING,
    "R17-VACUOUS": WARNING,
    "R18": WARNING,
    "R19-FLAKY": WARNING,
    "R20-PROVEN": WARNING,
    "R21": WARNING,
    "R23": WARNING,
    "R24": WARNING,
    "R25": WARNING,
    "R7-DRY-CONCRETE": WARNING,
    "R9-DRY-CONCRETE": WARNING,
    "R2-CONFLICT": WARNING,
    "BDD-PATTERN": WARNING,
    "TEST-EVIDENCE": WARNING,
    "CORE-PRINCIPLE": WARNING,
    "QA-PRD-003": WARNING,
    "TM-001": WARNING,
    "TM-002": WARNING,
    "TM-003": WARNING,
    "TM-004": WARNING,
    "TM-005": WARNING,
    "SPEED-PATH": WARNING,
    "R10-URL": WARNING,
    "R11-EMPTY-CATCH": WARNING,
    "R27": WARNING,
    "R28": SUGGESTION,
    "R29": SUGGESTION,

    # === SUGGESTION ===
    "R1": SUGGESTION,
    "R2": SUGGESTION,
    "R4": SUGGESTION,
    "R4-SUGGEST": SUGGESTION,
    "R5": SUGGESTION,
    "R6": SUGGESTION,
    "R7": SUGGESTION,
    "R8": SUGGESTION,
    "R9": SUGGESTION,
    "R10": SUGGESTION,
    "R11": SUGGESTION,
    "R16": SUGGESTION,
    "R17-SUGGEST": SUGGESTION,
    "R19": SUGGESTION,
    "R20": SUGGESTION,
    "R22": SUGGESTION,
    "MR-FORMAT": SUGGESTION,
    "CODE-QUALITY": SUGGESTION,
    "CODE-QUAL-001": SUGGESTION,
    "CODE-QUAL-002": SUGGESTION,
    "CODE-QUAL-003": SUGGESTION,
    "SUGGEST-001": SUGGESTION,
    "AUTO-CONT-001": SUGGESTION,
    "AUTO-CONT-002": SUGGESTION,
}

RULES_WITH_CONDITIONAL_SEVERITY: Dict[str, Dict[str, str]] = {
    "R4": {
        "description": "Execution tag validation",
        "condition": "BLOCKER bila kontrak terbukti, SUGGESTION bila registry tidak tersedia",
        "resolver": "context",
    },
    "R17": {
        "description": "Vacuous assertions",
        "condition": "WARNING bila tujuan bisnis tidak terbukti oleh assertion lain, SUGGESTION bila assertion lain sudah membuktikan",
        "resolver": "context",
    },
    "R7": {
        "description": "DRY / naming / formatting",
        "condition": "WARNING bila inkonsistensi/dampak konkret terbukti, SUGGESTION inline",
        "resolver": "context",
    },
    "R19": {
        "description": "Snapshot vs web-first assertions",
        "condition": "WARNING bila race condition/flakiness terbukti, SUGGESTION otherwise",
        "resolver": "context",
    },
    "R20": {
        "description": "Optional popup clicks",
        "condition": "WARNING bila optionalitas dan kegagalan click terbukti, SUGGESTION otherwise",
        "resolver": "context",
    },
}


def get_severity(rule_id: str, context: Optional[Dict] = None) -> str:
    """
    Deterministic severity lookup.
    Returns BLOCKER, WARNING, or SUGGESTION.
    Raises KeyError if rule_id is unknown.
    """
    rule_id = rule_id.strip().upper()

    if rule_id in SEVERITY_TABLE:
        return SEVERITY_TABLE[rule_id]

    if rule_id.startswith("R") and rule_id in RULES_WITH_CONDITIONAL_SEVERITY:
        return WARNING

    raise KeyError(f"Unknown rule_id: {rule_id}. Add to SEVERITY_TABLE in severity_table.py.")


def resolve_conditional_severity(rule_id: str, evidence_text: str) -> str:
    """
    For rules with conditional severity, resolve based on evidence context.
    Defaults to the higher severity when ambiguous.
    """
    rule_id = rule_id.strip().upper()

    if rule_id == "R17":
        if any(kw in evidence_text.lower() for kw in ["self-comparison", "vacuous", "no assertion", "without assertion"]):
            return WARNING
        return SUGGESTION

    if rule_id == "R7" or rule_id == "R9":
        if any(kw in evidence_text.lower() for kw in ["3+", "repeated", "duplicate", "concrete", "50+ lines"]):
            return WARNING
        return SUGGESTION

    if rule_id == "R19":
        if any(kw in evidence_text.lower() for kw in ["flaky", "race condition", "flakiness"]):
            return WARNING
        return SUGGESTION

    if rule_id == "R20":
        if any(kw in evidence_text.lower() for kw in ["proven", "confirmed", "reproduced", "click failure"]):
            return WARNING
        return SUGGESTION

    return get_severity(rule_id)


def enrich_findings(findings: List[Dict]) -> List[Dict]:
    """
    Take raw AI reviewer findings (rule_id + evidence only) and
    enrich with deterministic severity from the table.
    """
    enriched = []
    for f in findings:
        rule_id = f.get("rule_id", "").strip()
        try:
            severity = get_severity(rule_id)
        except KeyError:
            severity = SUGGESTION

        f["severity"] = severity
        enriched.append(f)
    return enriched


def get_all_rules() -> Dict[str, str]:
    """Return the complete severity table for documentation/audit."""
    return dict(SEVERITY_TABLE)


if __name__ == "__main__":
    import json
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--dump":
        print(json.dumps(SEVERITY_TABLE, indent=2))
    elif len(sys.argv) > 1 and sys.argv[1] == "--lookup":
        if len(sys.argv) < 3:
            print("Usage: severity_table.py --lookup <rule_id>", file=sys.stderr)
            sys.exit(1)
        try:
            print(get_severity(sys.argv[2]))
        except KeyError as e:
            print(str(e), file=sys.stderr)
            sys.exit(1)
    else:
        print(f"Severity table: {len(SEVERITY_TABLE)} rules loaded.")
        blockers = sum(1 for v in SEVERITY_TABLE.values() if v == BLOCKER)
        warnings = sum(1 for v in SEVERITY_TABLE.values() if v == WARNING)
        suggestions = sum(1 for v in SEVERITY_TABLE.values() if v == SUGGESTION)
        print(f"  BLOCKER: {blockers}")
        print(f"  WARNING: {warnings}")
        print(f"  SUGGESTION: {suggestions}")
        print(f"  Conditional: {len(RULES_WITH_CONDITIONAL_SEVERITY)}")
