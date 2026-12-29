"""Build the local UAT 1.2.11 master once. Never distribute the private source."""
import hashlib
import sys
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile

from lxml import etree as et

from uat_inline import W, PID, STUB, text, ORIGINAL, OFFICIAL

SOURCE = ORIGINAL
DOCUMENT = "word/document.xml"

# Twips, within the existing text frame at each table's original left edge.
GRIDS = {
    28: (2115, 1035, 1580, 1450, 2715),
    58: (2460, 1220, 4350),
    63: (565, 1520, 1610, 1260, 1270, 2200),
    96: (2200, 2300),
    99: (2260, 4600),
    103: (1840, 1930, 2130, 1960),
    106: (1600, 4460, 1800),
    109: (1100, 2580, 2690, 1490),
    115: (540, 2590, 1510, 1190, 3180),
    230: (635, 1810, 1860, 2055, 1455),
    233: (635, 1810, 1860, 2055, 1455),
    239: (695, 1800, 1870, 1700, 2170),
    181: (2220, 1050, 1510),
    184: (2250, 740, 980, 900, 1100, 1270, 1010),
    187: (1500, 740, 980, 900, 1100, 1270, 1010),
    191: (1880, 3800),
    221: (1360, 1260, 1320, 1490, 3570),
    362: (1950, 1340, 2460, 2110),
}


def replace(element, value):
    run = element.find(W + "r")
    node = run.find(W + "t")
    if node is None:
        node = et.SubElement(run, W + "t")
    node.text = value


def bind(props):
    keep = props.find(W + "keepNext")
    if keep is None:
        keep = et.Element(W + "keepNext")
        props.insert(int(props.find(W + "pStyle") is not None), keep)
    keep.set(W + "val", "1")


def revise(body):
    for i, widths in GRIDS.items():
        table = body[i]
        table.find(f"{W}tblPr/{W}tblW").set(W + "w", str(sum(widths)))
        for grid in table.iter(W + "tblGrid"):
            cols = grid.findall(W + "gridCol")
            if len(cols) != len(widths):
                raise ValueError("unexpected grid")
            for col, width in zip(cols, widths):
                col.set(W + "w", str(width))
        for row in table.findall(W + "tr"):
            row.find(f"{W}trPr/{W}cantSplit").set(W + "val", "1")
    for i, p in enumerate(body):
        if i < 38 or i >= 364 or p.tag != W + "p":
            continue
        props = p.find(W + "pPr")
        if not text(p).strip() and i not in (219, 244):
            spacing = props.find(W + "spacing")
            if spacing is None:
                spacing = et.Element(W + "spacing")
                props.insert(0, spacing)
            spacing.set(W + "line", "68" if 190 <= i < 218 else "125" if i >= 220 else "192")
            if 240 <= i < 270:
                spacing.set(W + "line", "52")
            spacing.set(W + "lineRule", "exact")
        if (props.find(W + "pStyle") is not None or i in
                (102, 105, 190, 193, 198, 203, 206, 209, 213, 226, 229, 232)):
            bind(props)
        if i in (179, 189, 220, 238, 302):
            props.insert(2, et.Element(W + "pageBreakBefore", {W + "val": "1"}))
    # Keep labels with the section or list they introduce, including spacer runs.
    linked = {82, 83, 142, 143, 144, 147, 148, 149, 150, 151, 173, 174, 175, 176,
              263, 264, 265, 266, 267, 268, 269, 272, 273, 274, 297, 298, 299,
              302, 303, 304, 305, 306, 312, 318, 326, 331, 332, 337, 338,
              342, 343, 347, 348, 352, 353, 356, 364, 365, 366, 367}
    for i in linked:
        bind(body[i].find(W + "pPr"))
    for i, line in ((70, 550), (81, 365)):
        body[i].find(f"{W}pPr/{W}spacing").set(W + "line", str(line))
    for i in range(104, 179):
        if not text(body[i]).strip():
            body[i].find(f"{W}pPr/{W}spacing").set(W + "line", "15" if 116 <= i <= 137 else "65")
    body[146].find(f"{W}pPr/{W}spacing").set(W + "line", "450")
    body[112].find(f"{W}pPr/{W}spacing").set(W + "line", "430")
    for table in body.findall(W + "tbl"):
        header = table.find(W + "tr")
        props = header.find(W + "trPr")
        repeat = props.find(W + "tblHeader")
        if repeat is None:
            repeat = et.SubElement(props, W + "tblHeader")
        repeat.set(W + "val", "1")
        for p in header.iter(W + "pPr"):
            bind(p)
    # Use short prompts in empty cells. Values are supplied in full at fill time.
    for i in (63, 227, 230, 233, 236, 239, 295):
        for node in body[i].iter(W + "t"):
            if node.text.startswith("[Sub-feature"):
                node.text = "[Subfitur]"
            if node.text in ("High/Medium/Low", "Critical/High"):
                node.text = "[Level]"
            if node.text in ("[Detail feedback]", "[Deskripsi issue]", "[Detail request]", "[Action plan]"):
                node.text = "[Isi]"
    for node in body[63].iter(W + "t"):
        if node.text == "Tracebility":
            node.text = "Traceability"
    for n in (184, 187):
        for node in body[n].iter(W + "t"):
            if node.text == "PASS/FAIL":
                node.text = "[Status]"
    for row in body[191].findall(W + "tr")[:-1]:
        for props in row.iter(W + "pPr"):
            props.insert(0, et.Element(W + "keepNext", {W + "val": "1"}))
    for node in body[191].iter(W + "t"):
        if node.text.startswith("PASS /"):
            node.text = "[Status]"
    for node in body[109].iter(W + "t"):
        node.text = node.text.replace("Password", "Referensi Kredensial")
    # Replace example bug conclusions with data slots.
    for row in body[221].findall(W + "tr")[1:]:
        for cell, label in zip(row.findall(W + "tc"),
                               ("ID", "Severity", "Status", "Keputusan", "Justifikasi")):
            next(cell.iter(W + "t")).text = f"[{label}]"
    replace(body[244], "[Rekomendasi QA]")
    replace(body[291], "[Alasan penolakan atau tidak berlaku]")

    # Move the continuation hint up, reserving 218/219 for one session section.
    replace(body[216], STUB)
    heading = deepcopy(body[189])
    heading.find(W + "pPr").remove(heading.find(f"{W}pPr/{W}pageBreakBefore"))
    heading.set(PID, body[218].get(PID))
    replace(heading, "Log Sesi UAT")
    anchor = "_UATSessionLog"
    heading.find(W + "bookmarkStart").set(W + "name", anchor)
    for kind in ("bookmarkStart", "bookmarkEnd"):
        heading.find(W + kind).set(W + "id", "650")
    body[218] = heading
    replace(body[219], "[Tanggal · Sesi · Tester · ID skenario]")
    previous = next(p for p in body[32].iter(W + "p") if text(p).startswith("6.4."))
    toc = deepcopy(previous)
    toc.set(PID, "60000650")
    toc.find(W + "hyperlink").set(W + "anchor", anchor)
    title, page = toc.iter(W + "t")
    title.text, page.text = "6.5. Log Sesi UAT", "15"
    empty = list(toc.iter(W + "r"))[-1]
    empty.getparent().remove(empty)
    previous.addnext(toc)
    # Cached page numbers of the unfilled Writer export. Filled copies
    # always refresh from their own PDF. Preserve the live field and links.
    pages = (3, 5, 6, 7, 7, 7, 7, 8, 8, 8, 9, 9, 9, 9, 10, 10, 10, 11, 11, 12,
             13, 13, 13, 13, 14, 14, 15, 15, 15, 15, 16, 16, 16, 18, 18, 18, 19, 19, 19, 19, 19)
    links = list(body[32].iter(W + "hyperlink"))
    if len(links) != len(pages):
        raise ValueError("unexpected TOC")
    for link, page in zip(links, pages):
        list(link.iter(W + "t"))[-1].text = str(page)
    # Reuse two empty runs for the new TOC entry, preserving both paragraphs.
    for i in (215, 217):
        body[i].remove(body[i].find(W + "r"))


def build(source, destination):
    if hashlib.sha256(source.read_bytes()).hexdigest() != SOURCE:
        raise ValueError("expected the unmodified UAT v2 master")
    with ZipFile(source) as original:
        root = et.fromstring(original.read(DOCUMENT))
        revise(root.find(W + "body"))
        xml = et.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
        with destination.open("xb") as stream, ZipFile(stream, "w") as out:
            for item in original.infolist():
                payload = xml if item.filename == DOCUMENT else original.read(item)
                if item.filename == "word/numbering.xml":
                    # List 3 already has a literal chapter 2. %1 inserts a spurious 1.
                    if payload.count(b'2%1.%2.') != 1:
                        raise ValueError("unexpected section numbering")
                    payload = payload.replace(b'2%1.%2.', b'2.%2.')
                out.writestr(item, payload)
    if hashlib.sha256(destination.read_bytes()).hexdigest() != OFFICIAL:
        destination.unlink()
        raise ValueError("master build differs from the approved layout digest")
    destination.chmod(0o444)


if __name__ == "__main__":
    build(*map(Path, sys.argv[1:]))
