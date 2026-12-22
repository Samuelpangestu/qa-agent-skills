"""Reproduce the bounded v1.5.1 lab; output metadata only, never source values."""
import argparse
import ast
import json
from pathlib import Path
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[2]
TARGET = "working-tree"
OUTPUT = None
V151_SHA = "471e2c29935419257cbbd5030e445eb1007f127a"


def resolved_target():
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD" if TARGET == "working-tree" else f"{TARGET}^{{commit}}"],
        cwd=REPO, text=True).strip()


def source(path):
    if TARGET == "working-tree":
        return (REPO / path).read_text()
    return subprocess.check_output(["git", "show", f"{TARGET}:{path}"], cwd=REPO, text=True)


def main():
    target_sha = resolved_target()
    with tempfile.TemporaryDirectory(prefix="v151-lab-") as tmp:
        root = Path(tmp)
        for name in ["review.py", "severity_table.py"]:
            (root / name).write_text(source(f"scripts/{name}"))
        sys.path.insert(0, tmp)
        import review

        manifest = [
            ("test-r10-hardcoded-credentials.spec.ts", "R10-CRED", [13]),
            ("test-r10-hardcoded-url.spec.ts", "R10-URL", [8]),
            ("test-r11-empty-catch.spec.ts", "R11" if target_sha == V151_SHA else "R23", [11]),
            ("test-r15-first-action.spec.ts", "R15", [10]),
            ("test-r15-generic-locator.spec.ts", "R15", [13]),
            ("test-r17-vacuous-assertion.spec.ts", "R17", [6]),
            ("test-r22-non-english.spec.ts", "R22", [8, 12, 17]),
            ("test-r23-error-handling.spec.ts", "R23", [7]),
            ("test-r24-schema-validation.spec.ts", "R24", [3]),
            ("test-r25-test-data.spec.ts", "R25", [7, 8]),
            ("test-r26-sql-injection.ts", "R26", [4, 10]),
            ("test-r4-missing-execution-tag.spec.ts", "R4", [7]),
            ("test-r4-thread-sleep.java", "R4", [13]),
            ("test-r7-boilerplate-duplication.spec.ts", "R7", [None]),
            ("test-r9-missing-return-type.spec.ts", "R9", [7, 14]),
            ("test-r9-missing-step-Steps.java", "R9", [8, 12]),
        ]
        positives = []
        scans = []

        def scan(path, content):
            file = root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(content)
            findings = review.review_file(str(file))
            safe = [{"rule": f.rule_id, "severity": f.severity,
                     "location": f.location.replace(str(root) + "/", "")} for f in findings]
            scans.append({"file": path, "findings": safe})
            return findings

        def expect(path, rule, lines, findings, kind):
            for line in lines:
                hit = any(f.rule_id == rule and (line is None or f.location.endswith(f":{line}"))
                          for f in findings)
                positives.append({"file": path, "rule": rule, "line": line,
                                  "detected": hit, "kind": kind})

        for name, rule, lines in manifest:
            path = f"test/phase2/positive/{name}"
            expect(path, rule, lines, scan(path, source(path)), "existing-primary")
        for name, rule, line in [("test-r15-multiline-first-action.ts", "R15", 4),
                                 ("test-r23-trycatch-no-rethrow.ts", "R23", 4)]:
            path = f"test/phase3/fp-fn-audit-dec2026/positive/{name}"
            expect(path, rule, [line], scan(path, source(path)), "existing-primary")

        # Small parser inputs, no credentials and no consumer-side writes.
        examples = [
            ("basic-r27.ts", "R27", "test('test1', async () => {});\n", "basic"),
            ("basic-r28.ts", "R28", "expect(value).toBe(1);\n", "basic"),
            ("basic-r29.ts", "R29", "await page.reload();\nawait page.reload();\n", "basic"),
            ("challenge-r27-tagged.ts", "R27", "test('@e2e test1', async () => {});\n", "challenge"),
            ("challenge-r28-nested.ts", "R28", "expect(response.status()).toBe(200);\n", "challenge"),
            ("challenge-r23-multiline.ts", "R23", "try {\n  run();\n} catch (error) {\n}\n", "challenge"),
            ("challenge-r10-url-tld.ts", "R10-URL", 'const url = "https://service.invalid.dev/login";\n', "challenge"),
        ]
        for name, rule, content, kind in examples:
            path = f"synthetic/{name}"
            expect(path, rule, [None], scan(path, content), kind)

        negative_paths = subprocess.check_output(
            ["git", "ls-tree", "-r", "--name-only", "471e2c2", "test/phase2/negative"],
            cwd=REPO, text=True).splitlines()
        negative_paths += [f"tests/{name}.spec.ts" for name in
                           ["clean-batch-1", "clean-batch-2", "clean-batch-3", "clean-test-no-violations"]]
        negatives = []
        for path in negative_paths:
            findings = scan(path, source(path))
            negatives.append({"file": path, "finding_count": len(findings)})

        control = "synthetic/clean-r28-message.ts"
        findings = scan(control, "expect(value, 'Value should equal one').toBe(1);\n")
        negative_control = {"file": control, "expected": 0, "actual": len(findings),
                            "rules": [f.rule_id for f in findings]}
        inventory = {}
        for node in ast.parse(source("scripts/review.py")).body:
            if isinstance(node, ast.FunctionDef) and node.name.startswith("check_"):
                inventory[node.name] = sorted({kw.value.value for call in ast.walk(node)
                    if isinstance(call, ast.Call) for kw in call.keywords
                    if kw.arg == "rule_id" and isinstance(kw.value, ast.Constant)})
        regression = root / "test_r10_credentials.py"
        regression.write_text(source("test/phase3/test_r10_credentials.py"))
        run = subprocess.run([sys.executable, str(regression)], capture_output=True, text=True)
        result = {
            "target_sha": target_sha,
            "target": TARGET,
            "working_tree_detector_sha256": __import__('hashlib').sha256(source('scripts/review.py').encode()).hexdigest(),
            "mapping_correction": "Legacy empty-catch fixture R11 is expected as R23 on patched code; same file and line",
            "denominator_unit": "unique expected file/rule/line, deduplicated; None = one file-level obligation",
            "limits": ["bounded deterministic local lab, not complete semantic consumer lab",
                       "R24 positives establish detector syntax only; schema existence is not validated by local checker",
                       "R4 positive is syntax coverage, not proven contract severity"],
            "positive_detected": sum(p["detected"] for p in positives), "positive_expected": len(positives),
            "positive_manifest": positives, "negative_fixture_scans": negatives,
            "negative_control": negative_control, "detector_inventory": inventory,
            "scans": scans, "r10_regression": {"exit_code": run.returncode, "output": run.stderr},
        }
        output = Path(OUTPUT)
        output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps({"detected": result["positive_detected"], "expected": len(positives),
                          "negative_fixtures": len(negatives),
                          "negative_fixtures_with_findings": sum(x["finding_count"] > 0 for x in negatives),
                          "negative_control": negative_control, "r10_regression_exit": run.returncode}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--target', default='working-tree')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    TARGET, OUTPUT = args.target, args.output
    main()
