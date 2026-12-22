#!/usr/bin/env python3
"""Contract test for skills/product-knowledge/SKILL.md (Phase 2).

Validates the skill's metadata, principles, workflow, placement map, diagram
requirements, templates, minimum content, checklist, references, and changelog.
Negative cases mutate a copy of the skill text to prove each check can fail.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[3] / "skills" / "product-knowledge" / "SKILL.md"
EXPECTED_DATE = "2026-12-13"


def read_skill() -> str:
    return SKILL.read_text(encoding="utf-8")


def validate(text: str) -> list[str]:
    """Return a list of contract violations (empty means compliant)."""
    failures: list[str] = []

    def require(condition: bool, message: str) -> None:
        if not condition:
            failures.append(message)

    # Metadata
    require(re.search(r"^name:\s*product-knowledge\s*$", text, re.M) is not None,
            "missing name: product-knowledge")
    require(re.search(r"^version:\s*1\.1\.1\s*$", text, re.M) is not None,
            "version is not 1.1.1")
    require(re.search(r"^last_updated:\s*2026-12-13\s*$", text, re.M) is not None,
            "last_updated is not 2026-12-13")
    require(re.search(r"^status:\s*PASS\s*$", text, re.M) is not None,
            "status is not PASS")
    require(re.search(r"^priority:\s*P2\s*$", text, re.M) is not None,
            "priority is not P2")
    require(re.search(r"^validated_by:\s*Samuel\s*$", text, re.M) is not None,
            "validated_by is not Samuel")
    require(re.search(r"^validated_date:\s*2026-12-13\s*$", text, re.M) is not None,
            "validated_date is not 2026-12-13")

    # Future date check (independent of the exact date above)
    match = re.search(r"^last_updated:\s*(\d{4}-\d{2}-\d{2})\s*$", text, re.M)
    require(match is not None, "last_updated missing or malformed")
    if match:
        require(match.group(1) <= EXPECTED_DATE,
                f"last_updated {match.group(1)} is in the future")

    # Core principles: 6 numbered items, including visuals
    principles = re.findall(r"^(\d)\.\s\*\*(.+?)\*\*", text, re.M)
    require(len(principles) >= 6, "fewer than 6 core principles")
    require(any("Visuals required" in name for _, name in principles),
            "core principle 6 (Visuals required) missing")

    # Workflow: 8 steps including diagram creation
    workflow = re.search(r"## Workflow\n(.*?)(?=\n## )", text, re.S)
    require(workflow is not None, "Workflow section missing")
    if workflow:
        body = workflow.group(1)
        require(len(re.findall(r"^\d+\.\s\*\*", body, re.M)) >= 8,
                "workflow has fewer than 8 steps")
        require("Create Diagrams/Visuals" in body,
                "workflow does not include Create Diagrams/Visuals")

    # Placement map: five folders
    for folder in (
        "Standards & Templates",
        "Products & Projects",
        "Test Results & Reviews",
        "Releases, Incidents & Support",
        "Team Knowledge & Improvement",
    ):
        require(folder in text, f"placement map missing folder: {folder}")

    # Information collection: nine categories
    for category in (
        "Identity and Purpose",
        "Business Context",
        "Features and Capabilities",
        "Architecture and Technical",
        "Main Flows",
        "Data and State",
        "Risks and Mitigations",
        "QA Scope",
        "Sources and Evidence",
    ):
        require(f"### {category}" in text, f"information checklist missing: {category}")

    # Required diagrams: mapping, tools, and matrices
    require("## Required Diagrams & Visuals" in text, "Required Diagrams section missing")
    require("Archify" in text and "Mermaid" in text, "diagram tools not documented")
    require("Capability matrix" in text, "capability matrix not documented")
    require("Endpoint matrix" in text, "endpoint matrix not documented")

    # Templates: required diagram placeholders
    require("## Architecture Diagram" in text, "Template 1 missing Architecture Diagram")
    require("## User Journey Diagram" in text, "Template 1 missing User Journey Diagram")
    require("## Workflow Diagram" in text, "Template 2 missing Workflow Diagram")
    require("## Dataflow Diagram" in text, "Template 3 missing Dataflow Diagram")
    require("## Sequence Diagram" in text, "Template 3 missing Sequence Diagram")

    # Minimum content: 7 original fields + diagram requirement
    require("8. **Diagram/visual/matrix**" in text,
            "minimum content missing diagram/visual/matrix item")

    # Pre-completion checklist includes visuals
    require("Visuals/diagrams included" in text,
            "pre-completion checklist missing visuals item")

    # No fabricated example metric
    require("78%" not in text, "fabricated 78% metric still present")
    require("verify before use" in text, "example metric is not marked as verify-before-use")

    # References
    require("1315209328" in text, "Confluence SOP page ID missing")
    require("TEST-3452" in text, "Jira epic TEST-3452 missing")

    # Usage examples: four scenarios
    require(len(re.findall(r"^### Scenario \d:", text, re.M)) >= 4,
            "fewer than 4 usage scenarios")

    # Changelog entry
    require("v1.1.1" in text and EXPECTED_DATE in text,
            "changelog entry for v1.1.1 missing")

    return failures


class ProductKnowledgeSkillContractTests(unittest.TestCase):
    def test_current_skill_has_no_failures(self) -> None:
        failures = validate(read_skill())
        self.assertEqual(failures, [], "Contract violations:\n" + "\n".join(failures))

    def test_negative_future_date_is_detected(self) -> None:
        text = read_skill().replace("last_updated: 2026-12-13", "last_updated: 2027-01-01")
        failures = validate(text)
        self.assertTrue(any("future" in f for f in failures),
                        "future date was not detected")

    def test_negative_invalid_validation_is_detected(self) -> None:
        text = read_skill().replace("validated_by: Samuel", "validated_by: Unapproved")
        failures = validate(text)
        self.assertTrue(any("validated_by" in f for f in failures),
                        "invalid validator was not detected")

    def test_negative_missing_diagram_placeholder_is_detected(self) -> None:
        text = read_skill().replace("## Architecture Diagram", "## Architecture Notes")
        failures = validate(text)
        self.assertTrue(any("Architecture Diagram" in f for f in failures),
                        "missing Architecture Diagram placeholder was not detected")

    def test_negative_fabricated_metric_is_detected(self) -> None:
        text = read_skill().replace(
            "- Test Coverage: [percentage or description] (example — verify before use)",
            "- Test Coverage: 78% (unit + integration)",
        )
        failures = validate(text)
        self.assertTrue(any("78%" in f for f in failures),
                        "fabricated 78% metric was not detected")


if __name__ == "__main__":
    unittest.main(verbosity=2)
