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
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest == inline.ORIGINAL:
        inline.original_slots(root)
    entries = []
    for key, run, node in slots(root):
        entries.append({"id": key, "path": root.getroottree().getpath(run),
                        "text": node.text if node is not None else None})
    result = {"sha256": digest, "slots": entries}
    if inline.canonical(root):
        result.update(required=sorted(required(root)), scenario_fields=inline.FIELDS,
                      generated_blocks=list(range(*inline.bounds(root))))
    return result


def required(root):
    generated = range(*inline.bounds(root))
    return {key for key, _, node in slots(root)
            if int(key.split(".")[0]) not in generated and node is not None
            and re.search(r"\[(?![ xX]\])[^\]]+\]", node.text or "")}


def data_blank(block, run):
    """Only evidence cells and scope traces can occupy originally blank runs."""
    return ((block == 25 and run in (6, 7)) or
            (block == 28 and run in (7, 8, 12, 13, 17, 18)) or
            (block == 63 and run >= 11 and run % 6 == 5))


def apply_values(root, data):
    changes = data["values"]
    if not isinstance(changes, dict) or not changes:
        raise ValueError("supply a nonempty values object")
    if data.get("sha256") == inline.ORIGINAL and "219.0.0" in changes:
        inline.original_slots(root)
    if any(not isinstance(v, str) or any(c in v for c in "\r\n\t") for v in changes.values()):
        raise ValueError("use plain single-line text only")
    if inline.canonical(root) and inline.revised(root):
        if "scope" in data or "bugs" in data:
            from uat_contract import prepare_fields
            fields = {k: node.text if node is not None else None for k, _, node in slots(root)}
            expected = changes.copy()
            prepare_fields(data, expected, fields)
            if any(changes.get(k) != value for k, value in expected.items()
                   if k.startswith(("63.", "221."))):
                raise ValueError("table differs from supplied scope or bugs")
        if data.get("mode") == "C" and not data.get("decision"):
            raise ValueError("mode C needs a documented decision")
        inline.extend_tables(root, len({s["feature"] for s in data["scenarios"]}),
                             len(data.get("bugs", [])))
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
        if inline.revised(root):
            # Column names are fixed. The only authorized rename in
            # the original has already been bound by original_slots.
            headers = {id(r) for table in root.find(W+"body") if table.tag == W+"tbl"
                       for tr in table.findall(W+"tr")[:1] for r in tr.iter(W+"r")}
            for key, (run, node) in positions.items():
                if id(run) in headers and key in changes and changes[key] != ((node.text or "") if node is not None else ""):
                    raise ValueError("immutable table header: " + key)
            # A structural blank may never become an extra narrative or value.
            for key, (_, node) in positions.items():
                block, run, _ = map(int, key.split("."))
                old = node.text if node is not None else None
                if (not (old or "").strip() and changes.get(key, "").strip()
                        and not data_blank(block, run)):
                    raise ValueError("structural blank is not an input field: " + key)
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
        node.text = inline.session_text(value) if key == "219.0.0" else value


def serialize_body(raw, tree, digest):
    """Retain lexical XML conventions outside authorized slots on known masters."""
    from lxml import etree

    xml = etree.tostring(tree, encoding="UTF-8")
    if digest not in (inline.ORIGINAL, inline.FIXED, inline.OFFICIAL):
        return etree.tostring(tree, encoding="UTF-8", xml_declaration=True, standalone=True)
    prefix = raw[:raw.index(b"<w:document")]
    def restore(content):
        if digest == inline.ORIGINAL:
            content = content.replace(b'"Heading 1,1,Heading 2,2,Heading 3,3,"</w:instrText>',
                                      b'&quot;Heading 1,1,Heading 2,2,Heading 3,3,&quot;</w:instrText>')
        return prefix + content
    if restore(etree.tostring(etree.fromstring(raw), encoding="UTF-8")) != raw:
        raise ValueError("unrecognized XML serialization, preserve original bytes")
    return restore(xml)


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
        if canonical and data["sha256"] != inline.OFFICIAL:
            raise ValueError("use a fresh copy of the official v1.2.11 master")
        apply_values(root, data)
        with ZipFile(destination, "w") as z:
            for item, value in parts:
                if item.filename == DOCUMENT:
                    value = serialize_body(value, root, data["sha256"])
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


def wrap_reference(value, limit=23):
    """Only insert a soft break after an existing separator. Never shorten a path."""
    segments = []
    while len(value) > limit:
        cuts = [m.end() for m in re.finditer(r"[/@._:-]", value[:limit])]
        if not cuts:
            break  # the width checker still rejects an oversized segment
        segments.append(value[:cuts[-1]])
        value = value[cuts[-1]:]
    return "\u200b".join([*segments, value])


def prepare(source, data):
    """Resolve metrics explicitly, before fill. Never silently repair checker inputs."""
    from uat_metrics import metric_values

    manifest = inventory(source)
    if manifest["sha256"] != inline.OFFICIAL or len(manifest["slots"]) != 965:
        raise ValueError("expected the official 965-slot v1.2.11 master")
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
    revised = slots_by_id.get("218.0.0") == "Log Sesi UAT"
    updates = metric_values(data["scenarios"], data["mode"], data.get("decision"),
                            expand_features=revised)
    values = {**data["values"], **updates}
    if revised:
        from uat_contract import prepare_fields
        from lxml import etree

        with ZipFile(source) as package:
            root = etree.fromstring(package.read(DOCUMENT))
        inline.extend_tables(root, len({s["feature"] for s in data["scenarios"]}),
                             len(data.get("bugs", [])))
        slots_by_id = {key: node.text if node is not None else None
                       for key, _, node in slots(root)}
        manifest["required"] = required(root)
        prepare_fields(data, values, slots_by_id)
        # Every entry after 6.4 shifted in the field cache. Never import
        # stale headings from an earlier inventory.
        for key, title in slots_by_id.items():
            if (key.startswith("32.") and key.endswith(".0")) or key in ("109.2.0", "218.0.0"):
                if values.get(key, title or "") != (title or ""):
                    raise ValueError("stale heading or header at " + key)
                values[key] = title or ""
        for key, value in list(values.items()):
            block, run, _ = map(int, key.split("."))
            if block == 109 and run >= 4 and run % 4 in (1, 2):
                limit = 18
            elif block == 362 and run >= 4 and run % 4 == 2:
                limit = 16
            elif key == "334.1.0" and re.fullmatch(r"[A-Za-z0-9_-]{32,}", value):
                values[key] = "\u200b".join(value[j:j+8] for j in range(0, len(value), 8))
                continue
            else:
                continue
            if not any(c.isspace() for c in value):
                clean = value.replace("\u200b", "")
                if len(clean) > limit:
                    # A proportional renderer may wrap earlier than the
                    # length estimate. Mark every legal break, never cut IDs.
                    values[key] = re.sub(r"(?<=[/@._:-])(?=.)", "\u200b", clean)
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
