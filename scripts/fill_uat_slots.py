#!/usr/bin/env python3
"""Inventory and fill existing Word runs without rebuilding a UAT template.

Requires lxml. Never include an actual secret in a map or a value file.
  python3 scripts/fill_uat_slots.py template.docx > slots.json
  python3 scripts/fill_uat_slots.py template.docx values.json filled.docx

values.json contains the inventory sha256 and a "values" object mapping
slot IDs to replacement strings. Keep unused slots out of the object.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path
from zipfile import ZipFile

from check_uat_doc import W_NS, text_only_findings

W = "{" + W_NS["w"] + "}"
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
    return {"sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "slots": entries}


def fill(source, data, destination):
    from lxml import etree

    changes = data["values"]
    if not isinstance(changes, dict) or not changes:
        raise ValueError("supply a nonempty values object")
    if any(not isinstance(v, str) or any(c in v for c in "\r\n\t") for v in changes.values()):
        raise ValueError("use plain single-line text only")
    # Exclusive creation protects the template and previous outputs.
    with source.open("rb") as src, destination.open("xb") as dst:
        shutil.copyfileobj(src, dst)
    try:
        if hashlib.sha256(destination.read_bytes()).hexdigest() != data["sha256"]:
            raise ValueError("fresh copy differs from the inventoried source")
        with ZipFile(destination) as z:
            parts = [(item, z.read(item)) for item in z.infolist()]
            root = etree.fromstring(z.read(DOCUMENT))
        positions = {key: (run, node) for key, run, node in slots(root)}
        if changes.keys() - positions.keys():
            raise ValueError("unknown slot ID")
        for key, value in changes.items():
            run, node = positions[key]
            if node is None:
                node = etree.SubElement(run, W + "t")
            node.text = value
        with ZipFile(destination, "w") as z:
            for item, value in parts:
                if item.filename == DOCUMENT:
                    value = etree.tostring(root, encoding="UTF-8", xml_declaration=True,
                                           standalone=True)
                z.writestr(item, value)
        if text_only_findings(destination, source):
            raise ValueError("structural or identity drift")
    except Exception:
        destination.unlink()
        raise


def main(args):
    if len(args) == 1:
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
