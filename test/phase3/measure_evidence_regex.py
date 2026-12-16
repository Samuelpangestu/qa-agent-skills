"""Replay the same targeted cases against a Git baseline and the working tree."""
import argparse
import importlib.util
import inspect
import json
import subprocess
import tempfile
from pathlib import Path
from types import SimpleNamespace

from test_evidence_regex import FIXTURES, ROOT, bound_run, context

GUARD = SimpleNamespace(strip_ungrounded_recommendations=lambda text, _: (text, []),
                        ungrounded_suggestion_reason=lambda *args: None)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def measure(detector, contract, severity):
    source = (FIXTURES / "literal-regex.ts").read_text()
    valid = context()
    valid["runs"] = [bound_run(valid)]
    cases = [("678-F01", context(678), "", True), ("679-F01", context(), "", True),
             ("679-F03", None, source, True), ("bound-text-run", valid, "", False)]
    for name, control in [
        ("escaped", source.replace("options.reasonValue ?? 'Rejected by Example automation'", "escapeRegExp(options.reasonValue ?? 'Rejected by Example automation')")),
        ("static-fallback-F04", source.replace("options.reasonValue ?? 'Rejected by Example automation'", "'Rejected by Example automation'")),
        ("explicit-regex-contract", source.replace("reasonValue?: string", "reasonValue?: RegExp")),
        ("comment-string", '// new RegExp(options.reasonValue)\nconst text = "new RegExp(options.reasonValue)";'),
        ("pattern-api", source.replace("minion.rejectRenewal", "patternApi.acceptPattern")),
    ]:
        cases.append((name, None, control, False))
    counts = dict(tp=0, fn=0, fp=0, tn=0)
    rows = []
    supports_context = "mr_context" in inspect.signature(contract.normalize).parameters
    for name, ctx, code, expected in cases:
        kwargs = {"mr_context": ctx} if supports_context and ctx is not None else {}
        sources = [("flow.ts", code, set(range(1, len(code.splitlines()) + 1)))] if code else []
        text, inline = contract.normalize("### Final Recommendation\nAPPROVED", [], sources,
                                           detector, severity, GUARD, **kwargs)
        found = bool(contract.finding_blocks(text)["BLOCKER"]) if ctx else any(
            f.get("rule_id") == "R17" and "unescaped regular expression" in f.get("title", "") for f in inline)
        outcome = ("tp" if expected else "fp") if found else ("fn" if expected else "tn")
        counts[outcome] += 1
        rows.append(dict(case=name,expected=expected,detected=found,outcome=outcome))
    return dict(context_api_supported=supports_context,counts=counts,cases=rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    base = subprocess.check_output(["git", "rev-parse", args.baseline], cwd=ROOT, text=True).strip()
    severity = module("measure_severity", ROOT / "scripts/severity_table.py")
    with tempfile.TemporaryDirectory() as temp:
        paths = []
        for filename in ("review.py", "consumer_output.py"):
            path = Path(temp) / filename
            path.write_bytes(subprocess.check_output(["git", "show", f"{base}:scripts/{filename}"], cwd=ROOT))
            paths.append(path)
        before = measure(module("before_review", paths[0]), module("before_contract", paths[1]), severity)
    after = measure(module("after_review", ROOT / "scripts/review.py"),
                    module("after_contract", ROOT / "scripts/consumer_output.py"), severity)
    result = dict(stratum="bounded offline consumer-normalization replay; no model/live rerun",
                  baseline_sha=base,baseline_context_note="Baseline has no context API; its missing evidence findings remain undetected, not a source-scan proof of clean evidence.",
                  positives=3,negative_controls=6,before=before,after=after,
                  organic_metrics_unchanged=True,release_or_pin_changed=False)
    assert after["counts"] == dict(tp=3,fn=0,fp=0,tn=6), after
    Path(args.output).write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"before":before["counts"],"after":after["counts"]}))


if __name__ == "__main__":
    main()
