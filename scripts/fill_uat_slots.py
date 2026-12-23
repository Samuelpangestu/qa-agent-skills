#!/usr/bin/env python3
"""Inventory and fill existing Word runs without rebuilding a UAT template.

Requires lxml. Never include an actual secret in a map or a value file.
  python3 scripts/fill_uat_slots.py template.docx > slots.json
  python3 scripts/fill_uat_slots.py --prepare template.docx draft.json values.json
  python3 scripts/fill_uat_slots.py template.docx values.json filled.docx

values.json contains the inventory sha256 and a "values" object mapping
slot IDs to replacement strings. For v2 also supply mode and all scenarios.
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from zipfile import ZipFile

import uat_inline as inline

W = inline.W
DOCUMENT = "word/document.xml"


def slots(root):
    """Address runs within each body block, including SDTs and cells."""
    for i, block in enumerate(root.find(W + "body")):
        for j, run in enumerate(block.iter(W + "r")):
            # Do not turn a field instruction, break or drawing into text.
            if run.find(W + "t") is None and any(c.tag != W + "rPr" for c in run):
                continue
            for k, node in enumerate(run.findall(W + "t") or [None]):
                yield f"{i}.{j}.{k}", run, node


def inventory(source):
    from lxml import etree

    with ZipFile(source) as package:
        root = etree.fromstring(package.read(DOCUMENT))
    entries = []
    for key, run, node in slots(root):
        entries.append({"id": key, "path": root.getroottree().getpath(run),
                        "text": node.text if node is not None else None})
    result = {"sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "slots": entries}
    if inline.canonical(root):
        result.update(required=sorted(required(root)), scenario_fields=inline.FIELDS,
                      generated_blocks=list(range(*inline.bounds(root))))
    return result


def required(root):
    generated = range(*inline.bounds(root))
    return {key for key, _, node in slots(root)
            if int(key.split(".")[0]) not in generated and node is not None
            and re.search(r"\[(?![ xX]\])[^\]]+\]", node.text or "")}


def apply_values(root, data):
    changes = data["values"]
    if not isinstance(changes, dict) or not changes:
        raise ValueError("supply a nonempty values object")
    if any(not isinstance(v, str) or any(c in v for c in "\r\n\t") for v in changes.values()):
        raise ValueError("use plain single-line text only")
    positions = {key: (run, node) for key, run, node in slots(root)}
    if changes.keys() - positions.keys():
        raise ValueError("unknown slot ID")
    if not inline.canonical(root) and ("scenarios" in data or "mode" in data):
        raise ValueError("scenario input requires the original v2 template")
    if inline.canonical(root):
        missing = [k for k in required(root) if not changes.get(k, "").strip()
                   or changes[k].strip().lower() == "[needs confirmation]"]
        if missing:
            raise ValueError("missing values for slots " + ", ".join(sorted(missing)))
        generated = range(*inline.bounds(root))
        if any(int(key.split(".")[0]) in generated for key in changes):
            raise ValueError("use scenarios for all of 6.4")
        mode = data.get("mode")
        if mode not in ("A", "B", "C"):
            raise ValueError("mode must be A, B or C")
        if "decision" in data:
            from uat_metrics import DECISIONS

            decision = data["decision"]
            if mode != "C" or decision not in DECISIONS.values():
                raise ValueError("only mode C takes an explicit stakeholder decision")
            expected = f"[x] {decision}"
            selected = next(i for i, name in DECISIONS.items() if name == decision)
            if (changes.get(f"{selected}.0.0", "").strip() != expected or
                    expected not in changes.get("19.14.0", "")):
                raise ValueError("decision differs from the cover or section 9.1")
        for key, (_, node) in positions.items():
            if node is not None and node.text == "User Acceptance Testing bertujuan untuk:":
                if key in changes:
                    raise ValueError("mode paragraph is generated")
                node.text = f"Mode: {mode} · Tujuan User Acceptance Testing"
                break
        else:
            raise ValueError("missing mode paragraph")
        inline.populate(root, data.get("scenarios"))
    for key, value in changes.items():
        run, node = positions[key]
        if node is None:
            node = run.makeelement(W + "t", {})
            run.append(node)
        node.text = value


def fill(source, data, destination):
    from lxml import etree
    from check_uat_doc import check_docx, text_only_findings

    # Exclusive creation protects the template and previous outputs.
    with source.open("rb") as src, destination.open("xb") as dst:
        shutil.copyfileobj(src, dst)
    try:
        if hashlib.sha256(destination.read_bytes()).hexdigest() != data["sha256"]:
            raise ValueError("fresh copy differs from the inventoried source")
        with ZipFile(destination) as z:
            parts = [(item, z.read(item)) for item in z.infolist()]
            root = etree.fromstring(z.read(DOCUMENT))
        canonical = inline.canonical(root)
        apply_values(root, data)
        with ZipFile(destination, "w") as z:
            for item, value in parts:
                if item.filename == DOCUMENT:
                    value = etree.tostring(root, encoding="UTF-8", xml_declaration=True,
                                           standalone=True)
                z.writestr(item, value)
        warnings = []
        issues = (check_docx(destination, template=source, template_defects=warnings) if canonical
                  else text_only_findings(destination, source))
        for code, message in warnings:
            print(f"TEMPLATE_DEFECT: {code}: {message}", file=sys.stderr)
        if issues:
            raise ValueError("structural or identity drift or invalid data: " +
                             ", ".join(sorted({k for k, _ in issues})))
    except Exception:
        destination.unlink()
        raise


def prepare(source, data):
    """Resolve metrics explicitly, before fill. Never silently repair checker inputs."""
    from uat_metrics import metric_values

    manifest = inventory(source)
    if data["sha256"] != manifest["sha256"] or "scenario_fields" not in manifest:
        raise ValueError("expected a matching v2 source inventory")
    slots_by_id = {entry["id"]: entry["text"] for entry in manifest["slots"]}
    anchors = {"19.14.0": "[ ] APPROVED [ ] CONDITIONAL [ ] REJECTED",
               "153.0.0": "Execution rate = 100%", "158.0.0": "All critical scenarios PASS",
               "181.0.0": "Metric", "184.0.0": "Feature", "187.0.0": "Prioritas",
               "245.0.0": "[ ] APPROVED ", "263.0.0": "[ ] CONDITIONAL",
               "286.0.0": "[ ] REJECTED"}
    if any(slots_by_id.get(k) != v for k, v in anchors.items()):
        raise ValueError("unsupported v2 slot layout")
    updates = metric_values(data["scenarios"], data["mode"], data.get("decision"))
    values = {**data["values"], **updates}
    missing = set(manifest["required"]) - values.keys()
    if missing or values.keys() - slots_by_id.keys():
        raise ValueError("missing required slots or unknown slot IDs")
    return {**data, "values": values}


def main(args):
    if len(args) == 4 and args[0] == "--prepare":
        data = prepare(Path(args[1]), json.loads(Path(args[2]).read_text(encoding="utf-8")))
        with Path(args[3]).open("x", encoding="utf-8") as out:
            json.dump(data, out, ensure_ascii=False, indent=2)
    elif len(args) == 1:
        print(json.dumps(inventory(Path(args[0])), ensure_ascii=False, indent=2))
    elif len(args) == 3:
        fill(Path(args[0]), json.loads(Path(args[1]).read_text(encoding="utf-8")),
             Path(args[2]))
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
