"""Measure ignored-destructured-option detection on bounded fixtures; output numbers only."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import review  # noqa: E402

RULE = "code.unusedDeclaration"
BASE = Path("test/phase3/ignored-option")

POSITIVES = [
    ("positive/test-ignored-options-677.ts", {"otpProvider": 73, "otpAccount": 74, "otpSubject": 75}),
    ("positive/test-ignored-option-mixed.ts", {"subject": 14, "account": 15}),
    ("positive/test-ignored-option-parameter-destructure.ts", {"provider": 5, "subject": 5}),
]
NEGATIVES = [
    "negative/test-options-forwarded-clean.ts",
    "negative/test-legitimate-defaults.ts",
    "negative/test-underscore-and-used-binding.ts",
    "negative/test-plain-object-literal.ts",
]


def dead_options(path):
    findings = review.review_file(str(ROOT / BASE / path))
    return [
        {"name": f.title.split("'")[1], "line": int(f.location.rsplit(":", 1)[1]),
         "severity": f.severity}
        for f in findings if f.rule_id == RULE
    ]


def measure():
    positives = []
    for path, expected in POSITIVES:
        detected = dead_options(path)
        hits = [d for d in detected if expected.get(d["name"]) == d["line"]]
        missed = [{"name": name, "line": line} for name, line in expected.items()
                  if not any(d["name"] == name and d["line"] == line for d in detected)]
        positives.append({
            "file": path,
            "expected": len(expected),
            "detected": len(hits),
            "missed": missed,
            "unexpected": [d for d in detected if expected.get(d["name"]) != d["line"]],
        })
    negatives = [
        {"file": path, "findings": dead_options(path)}
        for path in NEGATIVES
    ]
    expected_total = sum(p["expected"] for p in positives)
    detected_total = sum(p["detected"] for p in positives)
    fp_total = sum(len(p["unexpected"]) for p in positives) + sum(len(n["findings"]) for n in negatives)
    return {
        "rule": RULE,
        "positives": positives,
        "negatives": negatives,
        "detected": detected_total,
        "expected": expected_total,
        "detection_rate": f"{detected_total}/{expected_total}",
        "false_positives": fp_total,
        "negative_files": len(NEGATIVES),
        "negative_files_flagged": sum(1 for n in negatives if n["findings"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Write JSON to this path")
    args = parser.parse_args()
    result = measure()
    text = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(text + "\n")
    else:
        print(text)


if __name__ == "__main__":
    main()
