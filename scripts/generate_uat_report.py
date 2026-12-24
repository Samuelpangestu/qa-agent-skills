#!/usr/bin/env python3
"""Generate from a read-only 965-slot master. Keep both audit reports on disk.

python3 scripts/generate_uat_report.py template.docx draft.json NEW_DIRECTORY
Exit 1 means findings requiring review, 2 means incomplete validation.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


import check_uat_render as render
from check_uat_doc import check_docx
from fill_uat_slots import fill, inventory, prepare

MASTER = "9c1b62465afc3d646f64274b9f2683987e700036ecb451ea2b8ddf1706c11459"


def write_json(path, data):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)


def export(profile, directory, *documents):
    subprocess.run(["soffice", "-env:UserInstallation=" + profile.as_uri(), "--headless",
                    "--convert-to", "pdf:writer_pdf_Export", "--outdir", directory, *documents],
                   check=True, timeout=240)
    if any(not (directory / doc.with_suffix(".pdf").name).is_file() for doc in documents):
        raise ValueError("Writer did not export all documents")


def generate(master, draft, out):
    import pymupdf

    manifest = inventory(master)
    if manifest["sha256"] != MASTER or len(manifest["slots"]) != 965:
        raise ValueError("expected a fresh copy of the fixed 965-slot Word master")
    data = prepare(master, json.loads(draft.read_text(encoding="utf-8")))
    out.mkdir(parents=True, exist_ok=False)
    write_json(out / "inventory.json", manifest)
    with TemporaryDirectory(dir=out) as tmp:
        work = Path(tmp).resolve()
        profile = work / "profile"
        preview = work / "preview.docx"
        fill(master, data, preview)
        export(profile, work, preview)
        with pymupdf.open(work / "preview.pdf") as pdf:
            updates = render.toc_updates(list(map(render.measure, pdf)), data["values"])
        if len(updates) != 41:
            raise ValueError("incomplete TOC field cache")
        data["values"].update(updates)
        write_json(out / "input.json", data)
        doc = out / "output.docx"
        fill(master, data, doc)
        warnings = []
        issues = check_docx(doc, template=master, inputs=data, template_defects=warnings)
        write_json(out / "check.json", dict(agent_findings=Counter(c for c, _ in issues),
                                            template_defects=Counter(c for c, _ in warnings)))
        if master.stem.casefold() == doc.stem:
            raise ValueError("master PDF would collide with output.pdf")
        export(profile, out, master, doc)
        pdf_path = out / "output.pdf"
        with pymupdf.open(pdf_path) as pdf:
            pages = out / "pages"
            pages.mkdir()
            for n, page in enumerate(pdf, 1):
                page.get_pixmap(dpi=120).save(pages / f"{n:03}.png")
        with (out / "render.json").open("x", encoding="utf-8") as report:
            status = subprocess.run([sys.executable, Path(render.__file__),
                                     out / master.with_suffix(".pdf").name,
                                     pdf_path, out / "input.json"], stdout=report).returncode
    if status not in (0, 1):
        return 2
    return int(bool(status or issues or warnings))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("master", "draft", "out"):
        parser.add_argument(arg, type=Path)
    try:
        sys.exit(generate(**vars(parser.parse_args())))
    except (OSError, ValueError, TypeError, KeyError, ImportError, AttributeError,
            IndexError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"Generation incomplete: {exc}", file=sys.stderr)
        sys.exit(2)
