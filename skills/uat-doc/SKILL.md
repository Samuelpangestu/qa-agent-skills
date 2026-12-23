---
name: uat-doc
description: Generate User Acceptance Test (UAT) documentation (pre-execution plan, execution results, or final acceptance report) from the 03_UAT_REPORT v2 template, with acceptance-criteria traceability, reconciled metrics, and a stakeholder decision the agent only recommends.
version: 1.2.7
last_updated: 2026-12-23
status: awaiting Samuel revalidation
priority: P2
validated_by: Samuel (v1.1.0 only; v1.2.7 not yet validated)
validated_date: 2026-12-13
---

# UAT Document Generator

Create UAT documents from the canonical 03_UAT_REPORT v2 template
(`docs/LINKS.md`). UAT passes only when acceptance criteria are met — not
when the feature was merely "already tested".

> **Validation status:** v1.2.7 is **awaiting Samuel revalidation**. The
> earlier PASS belongs to v1.1.0; do not claim a new PASS for this version
> until Samuel revalidates it.

## Modes — declare exactly one

Every document declares `Mode: A`, `Mode: B`, or `Mode: C` near the top
(and in INFORMASI DOKUMEN). The mode controls what may be filled in:

| Mode | Purpose | Results / decision allowed |
|------|---------|----------------------------|
| **A — Pre-execution** | UAT plan before execution: scope, AC traceability, scenarios, entry criteria | No results (Passed = 0, scenarios `Not Executed`, pass rate `—`), no final decision checked |
| **B — Execution results** | Executed scenarios, log, bug summary, agent recommendation | Results yes; final decision **not** checked yet |
| **C — Final acceptance** | Mode B plus the stakeholder decision | Exactly **one** of APPROVED / CONDITIONAL / REJECTED checked |

Never backfill mode A with results, and never present a mode B
recommendation as a final decision.

## When to Use / When NOT to Use

Use for UAT plans, UAT execution reports, and UAT acceptance decisions.
Not for QATM scenarios (`qatm-content-generator`), Test Plans
(`test-plan-doc`), SIT Reports (`test-reporting`), monitoring & control
(`test-manager`), or test-code review (`ai-review-compliance`).

## Required Input

- Requirement document / user stories (source of truth) with acceptance criteria
- UAT scenarios, or enough requirement detail to derive them with `sourceQuote`
- For modes B/C: execution log, evidence links, defect list with status/severity
- Stakeholders: Business Owner, Product Manager, QA Lead (decision makers)
- Missing input is marked `[Needs confirmation]` and asked about — never fabricated

## Supplied Word template — fixed layout by default

Use this path whenever a Word original is supplied. It takes precedence
over the Markdown example and the optional expansion rules below. The
same source, same export engine and same fonts are required for both
renders. A document that matches in XML can still reflow.

1. Keep the source read-only. Run the commands below from the repository
   root, with Python 3, lxml, PyMuPDF and LibreOffice Writer available.
   Keep the inventory, input, register, images and output local. Never
   commit source documents, real user data or credentials.
2. Read the inventory alongside the source render. Map each slot to a
   business field, source value, capacity and role. IDs are zero-based
   body block, descendant run and text indices. A null text denotes
   an empty run. Count the SDTs too. Never reuse IDs across hashes.
   Inspect the parent paragraph, row and original XML properties before
   filling. Do not infer the role from an empty cell or its width.
3. Write values.json with the inventory SHA-256 and only the changes.
   For example, replace the illustrative key with a verified field ID.
   Preserve punctuation, spaces around runs and label/content boundaries.
   Never add whitespace to align text or force wrapping. Preserve original
   numbering and spacer paragraphs. Leave blank paragraphs adjacent to
   tables empty, even when a short note would fit. A line there can touch
   a border without moving it (TABLE_SPACER_FILLED). The helper copies the original,
   verifies its hash and writes only text in existing runs. It refuses
   unknown slots, line breaks, an existing destination or package drift.
4. When the template has one complete scenario and a continuation stub,
   fill them as specified below. Put excess data in REGISTER.md alongside
   the report. Keep the original number and order of paragraphs, tables,
   rows, columns, fields and page breaks. Do not enable expansion just
   to clear a finding. If a self-contained file is also required and the
   input cannot fit, report the exact slot and request a template decision.
5. Render both copies. Verify every cached TOC page against the rendered
   heading, including entries after chapter 6. Update only page-number
   text in the original field, regenerate from source to a fresh filename,
   then export again. Preserve all tabs, hyperlinks and field codes.
6. Run both checks. Inspect every page as a contact sheet and at reading
   size, especially the cover, list pages, row continuations, isolated
   letters, spacing, list restarts and last page. Save before/after
   screenshots of summary, detail and every defect. If text causes
   reflow, move overflow to a keyed entry, then rebuild and repeat from
   step 5. Never shorten a verbatim quote, change a fact or rewrite
   test input to fit. Do not move or shrink anything. Record inherited
   issues next to the reference page and propose template changes
   separately. A clean run alone does not establish visual acceptance.

```json
{"sha256":"<inventory sha256>","values":{"9.1.0":"<project name>"}}
```

```bash
python3 scripts/fill_uat_slots.py template.docx > slots.json
python3 scripts/fill_uat_slots.py template.docx values.json filled.docx
python3 scripts/check_uat_doc.py --template template.docx --register REGISTER.md filled.docx
soffice --headless --convert-to pdf template.docx filled.docx
python3 scripts/check_uat_render.py template.pdf filled.pdf > render.json
```

The render checker targets the A4 Writer v2 layout. It compares page
count, the logo area, header/footer bands, table borders, heading and
label positions, font faces and sizes. Position tolerance is 2 pt.
It also reports blank pages, body overflow, orphan headings and gaps.
Exit 1 requires review, including when the same issue appears under
`template_findings`. Exit 2 means the render could not be verified.
Check declared Word fonts separately from export substitutions. If a
preview ignores tblInd or changes numbering, keep the source formatting,
supply the verified PDF, and identify the affected renderer.

### Slot map for the original Word layout

| Source location | Data to place in the existing slot |
|---|---|
| Cover SDT, history and author | Project, module, submodule, ID, version, period and report date. Put Mode: A/B/C in the history change cell. Identify dummy inputs. |
| Approvals and cover status | Only supplied names/roles. Leave all decisions, dates and signatures pending in A/B. No inferred sign-off. |
| TOC and lists | Refresh cached numbers only. Preserve title-only list pages with hard breaks. If there are no entry slots, include the indexes in the register. |
| 1, 2 | Purpose and participants, feature and role, business flows, scope exclusions and AC keys. Map grouped keys to every REQ/AC in the register. |
| 3, 4 | Dates, environment, devices, accounts, risks and mitigation. Replace Password in place with Referensi Kredensial, or Referensi with the full meaning in the existing Note when the heading wraps. Keep the full purpose. |
| 5 | Check only evidenced entry/exit criteria. Report blockers, unmet thresholds and unapproved conditions. |
| 6.1–6.3 | Passed/Total in Count and one-decimal percentage in Persentase. Use N/A for zero denominator and — for mode A. Record `Critical pass rate = x/y (z%)` in REGISTER.md and reconcile against the existing Critical row in 6.3. |
| 6.4 | First row in register order fills the seven detail rows and every existing label and step. Include REQ, AC in Notes and evidence ID in Evidence. Fill Scenario #2 with its title and continuation with ID, status and REGISTER.md. For one scenario, explicitly mark continuation unused and cite REGISTER.md. |
| 7, 8 | Open and reopened defects, decision status and justification. Record Reopened explicitly in justification if needed, count it once as Open. Keep stakeholder feedback, usability and feature requests distinct. |
| 9 | Summary, agent recommendation and conditions with PIC/date. Keep stakeholder decision separate. Put dissent and provenance in the register when no slots exist. |
| 10 | Cite REGISTER.md in 10.1 and reference reports, evidence, sign-off, PRD and contacts in their own slots. Use keyed references to full values for narrow cells. Preserve END OF REPORT and copyright. |

### REGISTER.md contract for the continuation slot

Include the document ID, the same `Mode: A`, `Mode: B` or `Mode: C` on its
own line, then this exact Markdown table header and separator. One row per
active scenario, in execution order. Use the full verbatim quote.

```text
| REQ | AC | sourceQuote | ID Skenario | Feature | Prioritas | Status | Evidence |
|---|---|---|---|---|---|---|---|
```

Use the exact heading `## Log Sesi UAT` for the per-session log or pending
reason. For an empty approved scope, keep the header only, mark the first
detail N/A and record 0/0 (N/A). Follow with one detail per row, in the same
order. For example, the following dummy entry has a matching EV-01
in the table and the Word evidence slot.

```text
### 1. UAT-001 · Masuk
Prasyarat — Akun uji aktif.
1. Buka portal.
2. Masuk dengan akun uji.
Hasil yang diharapkan — Dasbor tampil.
Hasil aktual atau alasan — Dasbor tampil.
PASS · Penguji dummy · [EV-01](https://example.test/EV-01)
```

Use PASS, FAIL, BLOCKED or Not Executed exactly. For Not Executed, give
the actual reason and use `Not Executed · Belum ada bukti.` with — in
the evidence column. Never manufacture an evidence link. Include
approved descope ID, reason, date, approver and reference, waivers,
bug totals by severity, conditions, provenance and any referenced values
after the details under level-two headings. A waiver never changes the
denominator. Check the register against the independent input ledger.

## Canonical Structure (template 03_UAT_REPORT v2, 1:1)

Use the following inline block rules for Markdown and explicitly expanded documents. The fixed Word slot map above governs supplied originals.

Headings must match the merged qa-document-templates template exactly
(text, case, level, order). Per-field detail lives in
[`docs/templates/03_UAT_REPORT-FIELDS.md`](../../docs/templates/03_UAT_REPORT-FIELDS.md),
which mirrors this list 1:1. Filled dummy example:
[`examples/uat-contoh.md`](../../examples/uat-contoh.md).

Front matter (H2): `INFORMASI DOKUMEN`, `HISTORY PERUBAHAN`,
`DIBUAT OLEH`, `PERSETUJUAN UAT`, `DAFTAR ISI`, `DAFTAR GAMBAR`,
`DAFTAR TABEL`.

1. **1. Pendahuluan** — 1.1 Tujuan Dokumen, 1.2 Tujuan UAT,
   1.3 Partisipan UAT
2. **2. SCOPE UAT** — 2.1 Yang Termasuk (In Scope),
   2.2 Yang Tidak Termasuk (Out of Scope); then the bold-labelled
   **Traceability Acceptance Criteria** block/table
   (AC ID ↔ requirement ↔ `sourceQuote` ↔ scenario IDs)
3. **3. DETAIL PELAKSANAAN** — 3.1 Periode Pelaksanaan, 3.2 Environment,
   3.3 Device & Browser, 3.4 Test Accounts; then the bold-labelled
   **Skenario UAT** block/table
4. **4. RISIKO UAT** — 4.1 Risk Assessment
   (risk, probability, impact, mitigation)
5. **5. UAT Criteria** — 5.1 Entry Criteria, 5.2 Exit Criteria
6. **6. HASIL TESTING** — 6.1 Ringkasan Keseluruhan,
   6.2 Hasil per Feature, 6.3 Hasil per Prioritas,
   6.4 Detail Hasil Testing, 6.5 Log Sesi UAT (per session;
   per-scenario rows go in a **Log Eksekusi Skenario** block)
7. **7. Keputusan Penerimaan Bug** — no template subheadings; bug
   statistics, severity distribution, and Critical/High + open bugs are
   bold-labelled blocks/tables directly under this H2
8. **8. FEEDBACK & ISSUES** — 8.1 Feedback Stakeholder,
   8.2 Usability Issues, 8.3 Feature Enhancement Requests
9. **9. KESIMPULAN & KEPUTUSAN** — conclusion narrative, then
   9.1 Keputusan Akhir (bold-labelled **Rekomendasi Agent**,
   **Keputusan Final**, **Syarat bila CONDITIONAL**, and
   **Dissent / Perbedaan Pendapat** blocks), 9.2 Rekomendasi Pasca UAT
10. **10. Lampiran** — 10.1 Referensi Test Scenarios, 10.2 Bug Reports,
    10.3 Test Evidence, 10.4 Approval Document, 10.5 Referensi PRD,
    10.6 Informasi Kontak

When Samuel's source template is supplied as a Google Doc / `.docx`,
make a **fresh literal copy** of that template file first — never reuse a
previously filled or edited copy — verify the fresh copy's hash equals the
source template's hash, then fill that fresh copy in place; never create
the document from scratch. Preserve the source copy's actual heading
text, order, tables, and styles (source headings are unnumbered; the
markdown template adds numbering plus Informasi Dokumen, History
Perubahan, and Log Sesi enhancements). The checker accepts the filled
`.docx` copy directly and normalises source headings to canonical.

Before filling, build a **structure map** of the actual template: every
chapter, subchapter, bullet/numbered point, checkbox, and table —
**including cover metadata tables and TOC/list fields hidden inside
SDT/content controls, headers, and footers**, which paragraph-only
extraction misses — with
(1) the purpose of that part, (2) the exact fields/points to fill,
(3) which source data belongs there, and (4) the existing paragraph style,
font family, font size, bold/italic, alignment, numbering/bullet, and table
cell formatting. Fill point by point from that map. Every template point
must end in an explicit state — filled, checked, deliberately unchecked
with reason, or stated not yet available; no template placeholder may
survive and content must not be swapped between chapters (feedback is not
a defect, a recommendation is not the final decision, entry criteria are
not exit criteria).

Handle template fields deliberately: fill cover metadata inside SDTs,
and keep exactly one table of contents. **Preserve the template TOC
field/SDT** (structure map: DAFTAR ISI is a TOC field inside an SDT, not
plain text) and **update the field / page numbers after filling** so the
Daftar Isi stays current. Never replace the TOC field with a
static/manual list — a static Daftar Isi without page numbers goes
stale the moment content moves and violates the structure map
(validator r3, material). If the filling tool cannot update fields,
keep the field/SDT intact anyway and update it in Word/LibreOffice
before delivering; deleting the field to fake a finished list is a
defect. The checker flags `TOC_FIELD_MISSING` when the template had a
TOC field/SDT and the filled copy has none (and, without `--template`,
conservatively when a `.docx` has DAFTAR ISI but no TOC field). Do not synthesise beyond the source data (for example a
video per scenario when only a session-recording folder was given, extra
test steps, or splitting one feedback item into new priorities/actions).

**INPUT-ONLY — the agent only fills text (Samuel, 23 Dec 2026).**
The agent only replaces/fills text in existing placeholders, paragraphs,
and cells. It must **never change position, margins, sections, page
breaks, styles, font family/size, bold/italic, alignment, spacing,
indent, numbering, table width/position, or header/footer/logo**.
Concretely:

- Existing paragraphs/tables stay in place, in order, with their exact
  paragraph/run/table/cell format. Fill their text only. A labelled
  paragraph (`Kondisi 1: ...`) keeps the template's own label/content
  run formatting — never bold the whole paragraph, never restyle it.

### Only when the user explicitly permits expanding the document

This path changes structure. Keep the fixed layout above for text-only requests.

- **Added rows only clone an existing row** of the same table with
  format persis (row/cell/paragraph/run properties identical), text
  only, when data exceeds the template rows.
- **A new paragraph/table is allowed only when the template has no
  container** for that content (e.g. traceability register, evidence
  register, log, bug statistics, repeated scenario blocks beyond the
  template's scenario pattern). It must **clone the nearest existing
  format exactly** — same paragraph properties and run font/bold/
  italic/alignment/spacing/indent/numbering, or the source table's
  exact table properties and grid — and be **recorded as an exception
  in a sidecar exceptions file** (`FORMAT-EXCEPTIONS.md`, one `- `
  bullet per added block or `- Nx ...` for N cloned blocks, naming
  the content, why the template has no container, and the cloned
  source). Exceptions are **never written as meta notes inside the
  report** — a "catatan/pengecualian lebar tabel" paragraph in the
  document is a defect (`FORMAT_META_NOTE_IN_DOCUMENT`).
- Never resave through an editor/tool that rewrites format parts
  (styles, numbering, theme, fonts, settings, header/footer, media):
  those parts, and the section properties, must remain byte-/XML-
  identical to the template. Edit the document content only; if a
  tool rewrote a format part, restore the template part identical
  before delivering. Repeated numbered blocks (test steps per
  scenario) restart per block without touching numbering definitions:
  if the template numbering cannot restart on its own, type the step
  numbers as text in a cloned body paragraph and record the exception
  — never edit numbering.xml.
- **LEFT EDGE MUST BE STRAIGHT (Samuel, 23 Dec 2026: "tidak lurus").**
  Heading, body, label, and table in a section share one straight
  left edge exactly as in the original template (in Samuel's template
  ind/tblInd 567 twips from the text margin). An added block clones
  the **contextual** format, never merely any template format: a
  repeated scenario-detail table clones the template scenario table
  (tblInd 567), never a jadwal Item/Detail table (tblInd 1134); a
  register clones a same-column template table whose tblInd equals
  the heading indent, or -- for a genuinely wide register -- the
  template full-width pattern (no tblInd, width ~= text width, as
  history/approval/risk/bug tables in the original), never a narrow
  table at the margin or one indent level deeper; a label paragraph clones a label at the
  body indent, never a Note paragraph one indent level deeper.
  Effective left edge = paragraph ind left, or table tblInd with jc
  (center/right computed from tblW). The checker fails
  (`LEFT_EDGE_MISALIGNED`, with twips deviation) when an added
  paragraph/table left edge differs from its template heading edge;
  list/TOC hanging indents are exempt. Verify on a render that
  respects tblInd (Word/Google Docs/LibreOffice): a preview that
  ignores tblInd shows tables at the margin while headings keep
  their indent -- that is a renderer difference, not licence to
  move the file format; report it as such.
- Verify effective formatting on a visual render, not only style
  definitions, and report inherited template defects (cover table
  overflow, narrow template tables) instead of silently fixing them:
  fixing template format is a template change, not filling.

**Template identity is preserved exactly.** Copy the original template
and fill that copy in place: the template logo (cover and header),
branding, colours, header, footer, copyright line, and END OF REPORT
identity stay exactly as in the original template — same media parts,
same image references, same position and size. Only template
fields/placeholders and document content change. Never remove, replace,
or rebrand the template logo/media/copyright/header/footer unless the
input explicitly orders rebranding. The input/dummy identity applies to
the filled fields and content, not to template branding. With
`--template`, the checker fails (`TEMPLATE_FORMAT_CHANGED`,
`TEMPLATE_HEADER_FOOTER_CHANGED`, `TEMPLATE_MEDIA_MISSING`,
`TEMPLATE_MEDIA_CHANGED`, `TEMPLATE_LOGO_REFERENCE_MISSING`,
`TEMPLATE_HEADER_FOOTER_MISSING`, `TABLE_WIDTH_DRIFT`) when any format
part, section property, existing block/row format, or table width/grid
differs from the template, when an added block does not clone an
existing format exactly, or when added blocks exceed the documented
sidecar exceptions (`--format-exceptions`). An orphan media part added
during filling must not survive; template media is never orphan
cleanup.

Tokens must not break mid-token on render — email/username (3.4 Test
Accounts, 10.6 Informasi Kontak), vault references, URLs, and ID/hash
register tokens alike — **without changing any format**: a separator
alone is **not** a break opportunity, so insert a zero-width space
(U+200B) immediately after a separator character (`@ . / - _ :`) so
the token can only break there; a segment that still cannot fit the
existing column (long hash, long email local part) gets zero-width-
space chunk breaks (at most every 8 chars, smaller -- e.g. every 4 -- when the aligned contextual column is narrower, and after separators in an ID prefix such as `EV-001:`) inside its existing cell/paragraph
— a chosen break point, since the column width must not change.
**Never widen any column** (widening to fit a token is a defect, no
exception excuses it), never shrink the font, never abbreviate the
content. A long hash in narrative goes alone on its own line cloned
from the nearest body paragraph, recorded as an exception if the
template has no such paragraph. Ordinary (non-token) words wrap at
spaces inside the existing column width; if a single word still
cannot fit, that is an inherited template-width defect to report —
never a reason to change the width, abbreviate, or shrink the font.

Do not rename, translate, reorder, or drop headings (drift), and do not
add new H2/H3 headings. Content without a template heading (AC
traceability, scenarios, bug statistics, agent recommendation,
CONDITIONAL conditions, dissent, provenance) goes in bold-labelled
blocks/tables under an existing canonical heading, never in a new
heading that shifts the template structure.

### Expanded Word v2 filling sequence and render review

1. Inventory the untouched package before writing. Save the input hash,
   body index, parent, cell/point, source key and XML properties of every
   slot (including SDTs, breaks and empty runs). Use a separate working
   copy per variant. Change only the intended `w:t` in its original run.
   In an empty run add only `w:t`. Preserve tabs, fields and blank spacers.
   Keep decision, date and signature slots empty until stakeholder input.
   Mark all synthetic input dummy and use only example.test for emails.
2. In chapter 2 put one REQ/AC, verbatim sourceQuote and UAT ID together
   per trace row. In 3.4 use short non-secret IDs, environment and Test
   Data/vault references without values. For a narrow template, join the
   quote and expected result by ID to 6.4, with the verbatim quote also
   in the 3.4 block. Use a compact register with headers
   `No | ID Skenario | AC | Status | Evidence` (one row per in-scope ID).
   Fill status from the execution log. PASS, FAIL and BLOCKED each require
   the same evidence reference in the register and 6.4. Not Executed
   requires a reason. Missing evidence blocks delivery.
3. Select by role before comparing grids. Copy a data row from that
   table before its total, never duplicate a header or total. For a
   register with no slot, prefer the 8.1 five-column pattern for a short
   index. Keep long descriptions, full links and hashes in keyed body
   lines in the appropriate section. Never squeeze a multi-field record
   into a narrow ID column. If no grid fits, use keyed paragraphs and
   report the unsupported layout for review. Do not crop or omit data.
4. Snapshot the entire first scenario before editing. Assemble blocks
   in ascending input order, insert once before chapter 7 or advance a
   cursor after every insert. Repeated insert-after on a fixed anchor
   reverses the output. Reuse the second title and continuation slot.
   Each title precedes its own seven-row detail table (same grid, row
   styles and order as #1), Business Flow, Given, When, Then, Langkah Test,
   steps starting at 1, Expected Result, Actual Result, Evidence and
   Notes/Comments. Preserve the original intervening blank paragraphs
   in each clone. Regenerate unique paragraph IDs for clones. Place the
   session log after the last complete block. Check the first, second,
   last and every page transition against the execution ledger.
5. Use Total in-scope for overall, feature, priority and separate Critical
   rates. Report 0/0 as N/A. Keep Blocked and Not Executed in scope.
   Exclude a descope only with a recorded ID, reason, approver, date and
   approval reference. A waiver changes neither status nor denominator.
   Count Reopened as Open. In mode A leave result rates unassessed.
6. Export the original and filled copy locally with identical renderer
   and fonts. Refresh cached TOC page numbers without round-tripping
   formatting. Re-export until all entries match. Check all pages side
   by side, including the cover, approval, lists, register continuations,
   numbered steps, section boundaries and appendix. Run both checkers.
   Expanded reports will trigger page and border count findings. Review each change against the logged clones. Never present them as identical to the fixed original. The PDF gate uses PyMuPDF (`pip install pymupdf`) on A4 v2 Writer
   exports. It ignores repeating header/footer bands, measures chapter 6
   number/label and table edges and widths within 2 pt, and flags blank
   pages, body overflow and stranded headings. Exit 2 means unverified.
   A clean XML result alone is insufficient. If a preview drops indents,
   supply the verified PDF alongside the DOCX and flag the renderer risk.
   Record inherited findings and unresolved reflow by page, never change
   the template or waive findings silently. Compare like-for-like inputs
   before attributing a change in page count to the skill.

## Hard Rules

### Recommendation vs decision
- The agent **only recommends** (**Rekomendasi Agent** block in 9.1), with the metrics behind the
  recommendation. The agent never decides, approves, or signs off.
- The final decision (**Keputusan Final** block in 9.1) belongs to **Business Owner + Product Manager
  + QA Lead** together, recorded in PERSETUJUAN UAT with name and date.
- Mode C checks **exactly one** of APPROVED / CONDITIONAL / REJECTED.
  Two checked, or none, is a defect.
- CONDITIONAL requires at least one condition in the **Syarat bila CONDITIONAL** block in 9.1, each with PIC and
  deadline (DD-MM-YYYY). CONDITIONAL without conditions is invalid.
- Dissent is recorded verbatim in the **Dissent / Perbedaan Pendapat** block in 9.1 (who, what, why). If dissent
  exists, never claim unanimous approval anywhere in the document.

### Metrics — denominator is Total in-scope
- **Pass Rate = Passed / Total in-scope scenarios.** Never Passed /
  Executed; Blocked and Not Executed scenarios stay in the denominator.
- Always reconcile: `Passed + Failed + Blocked + Not Executed = Total`,
  per feature and overall, before writing any percentage.
- Bug statistics reconcile too: `Resolved + Open = Total Bug`, per
  severity and overall. **Reopened counts as Open**, never as Resolved.
- Every number in narrative text must trace to its table. If a number
  cannot be reconciled, fix the table or mark `[Needs confirmation]` —
  do not publish both versions. **Executed = Passed + Failed**: Blocked
  and Not Executed scenarios were not executed, so with 1 of 12 BLOCKED
  the narrative says "11 dari 12 skenario dieksekusi", never "12 skenario
  dieksekusi"; execution rate = Executed / Total. The checker reconciles
  narrative executed/total/passed/failed/blocked claims (Indonesian +
  English) against the 6.1 metric table.
- In a Metric | Count | Persentase table, Count is the fraction/count only
  (e.g. `10/12`); the percentage lives in the Persentase column alone —
  never duplicate it inside Count (`10/12 = 83,3%`).
- A claimed ID length ("44 karakter", "44-character ID") must equal the
  actual token length in the document; count the token, do not copy the
  claim from input prose. The checker flags mismatches on the same line.

### Traceability, evidence, provenance
- Every acceptance criterion is specific, measurable, and traceable:
  AC ID → requirement → verbatim `sourceQuote` → scenario IDs (**Traceability Acceptance Criteria** block under section 2).
- Every scenario (**Skenario UAT** block under 3.4) carries its AC ID and a verbatim `sourceQuote`
  from the requirement document. No quote, no scenario — ask instead of
  inventing requirements, UI elements, limits, roles, or business rules.
- Every PASS, FAIL and BLOCKED scenario links evidence (screenshot/log/video) in the **Skenario UAT** block, 6.4, and
  the session log (6.5): scenario, date, tester, status, evidence.
  PASS without evidence is not PASS.
- Lampiran 10.4 Approval Document records provenance: source documents + versions the
  quotes and numbers came from, and where sign-off evidence lives.
- **Log Sesi UAT (6.5) is per session**: one row per session —
  `Tanggal | Sesi | Tester | Skenario` (scenario range/summary) plus
  status/evidence summary. A log with one row per scenario is labelled
  **Log Eksekusi Skenario**, never Log Sesi UAT; a per-scenario table
  under the Log Sesi UAT label without a Sesi column is a defect
  (checker: `LOG_SESI_PER_SCENARIO`).

### Entry / exit criteria
- Entry (5.1) is measurable: SIT result, open blockers = 0, scenarios
  approved, environment and test accounts ready, participants available.
- Exit (5.2) is measurable: all in-scope scenarios executed or recorded
  Not Executed with reason, pass-rate threshold stated with its
  denominator, no open Critical/High bug without a stakeholder decision,
  decision recorded by Business Owner + Product Manager + QA Lead.
- Unmet entry criteria in mode A are listed as blockers, not silently
  checked.

### No synthesised categories, PICs, or owners
- never synthesise a feedback category, PIC, or owner that is not in the
  input. If section 8 feedback, a regression follow-up, or a condition has
  no category/PIC/owner in the source data, write `[Needs confirmation]`
  (or leave the template cell empty where the template does), and ask.
- Do not borrow a PIC/owner from another section (sign-off table,
  participant list, bug assignee) without explicit provenance in the
  input; a plausible name is still fabrication. This cannot be detected
  generically by the checker without false positives, so it is a hard
  authoring rule, verified in review against the input.

### Secrets and PII — never in the document
- The Test Accounts table (3.4) has **no Password column**. Record role,
  username (test account only), purpose, and a vault reference
  (e.g. `Vault: <path> (nilai tidak dicatat)`).
- **Referensi Kredensial occupies the exact position of the template
  Password column**; every other column keeps its template order.
  Canonical: `Role | Username | Referensi Kredensial | Tujuan`
  (template: `Role | Username | Password | Tujuan`) — Referensi before
  Tujuan, never swapped. Write the Tujuan/purpose content **in full
  from the input, never abbreviated** or shortened to fit the column
  (validator r3: purpose shrunk to a label).
- Never write password, token, API key, OTP, or other secret values, and
  never personal data beyond stakeholder names/roles needed for sign-off.
- If source material contains a secret, reference where it is stored;
  do not copy the value into the report, example, or fixture.

### Language
- Skill and field guidance: English-primary. The UAT document itself:
  narrative in **Bahasa Indonesia**, technical terms in English
  (Critical/High/Medium/Low, PASS/FAIL/BLOCKED, APPROVED/CONDITIONAL/
  REJECTED), canonical Indonesian headings unchanged, dates DD-MM-YYYY.

## Workflow

For a supplied Word template, run the fixed-layout workflow above. The following inline rules apply to Markdown or approved expansion.

1. Confirm mode (A/B/C), source documents, and stakeholders.
2. Read the template via `docs/LINKS.md` and the per-field guide
   `docs/templates/03_UAT_REPORT-FIELDS.md`. For a supplied `.docx`,
   make a fresh literal copy, verify its hash equals the source, and
   build the structure map (purpose, fields, source data, and existing
   font/style per chapter/subchapter/point/table) before filling.
3. Build AC traceability (block under section 2) first; derive scenarios
   (block under 3.4) only from
   quoted requirements.
4. Fill sections in canonical order, point by point from the structure
   map, cloning existing formatting so font family/size, bold/italic,
   alignment, numbering/bullets, and table format stay aligned; keep mode
   discipline (no results in A, no decision before C).
5. Reconcile all arithmetic (execution, per-feature, bug statistics)
   against the scenario and bug tables.
6. Write the agent recommendation separately from the stakeholder
   decision (both blocks in 9.1); record dissent there if any.
7. Run the checker and fix every finding before delivering:

   ```bash
   python3 scripts/check_uat_doc.py <uat-report.md|.docx>
   python3 scripts/check_uat_render.py template.pdf filled.pdf
   # Only for explicitly approved expansion
   python3 scripts/check_uat_doc.py --template <template.docx> \
       --format-exceptions FORMAT-EXCEPTIONS.md <filled.docx>
   ```

   The checker validates canonical headings/order, mode discipline,
   pass-rate denominator and arithmetic, narrative executed/total/passed/
   failed/blocked claims vs the metric table, Count/Persentase duplication,
   claimed ID lengths, whole-paragraph bold labels,
   bug statistics vs listed status
   (Reopened = Open), exactly one final decision in mode C, CONDITIONAL
   conditions with PIC + deadline, `sourceQuote`/evidence/traceability,
   password column and secret values, Test Accounts Referensi/Tujuan
   order vs the template Password position, Log Sesi UAT blocks whose
   rows are per scenario without a Sesi column, surviving template
   placeholders
   including SDT cover metadata, agent-decision wording, dissent
   contradictions, and Indonesian narrative; for `.docx` also orphan
   media parts added during filling and (with `--template`) template
   input-only format preservation (`TEMPLATE_FORMAT_CHANGED`,
   `TEMPLATE_HEADER_FOOTER_CHANGED`, `TEMPLATE_MEDIA_MISSING`,
   `TEMPLATE_MEDIA_CHANGED`, `TEMPLATE_LOGO_REFERENCE_MISSING`,
   `TEMPLATE_HEADER_FOOTER_MISSING`, `TABLE_WIDTH_DRIFT`,
   `FORMAT_META_NOTE_IN_DOCUMENT`, `LEFT_EDGE_MISALIGNED` — format parts, sections, existing
   block/row format, and table width/position identical to template;
   added rows/blocks clone existing format exactly and added blocks
   are documented in the sidecar exceptions file), table columns too
   narrow for email/URL/vault/ID/hash tokens (only a zero-width space
   after a separator counts as a break; widening is never the remedy),
   long hash tokens embedded in narrative, and a
   missing TOC field (`TOC_FIELD_MISSING`: template TOC field/SDT
   replaced by a static Daftar Isi, or DAFTAR ISI with no TOC field
   when no template is given).
   Checker OK is not enough:
   also render the filled copy visually and check TOC, numbering,
   table widths, and effective bold/font sizes.
8. Report: document path, mode, AC/scenario counts, Passed/Failed/
   Blocked/Not Executed of Total with pass rate, bug totals by severity,
   recommendation, stakeholder decision (mode C), checker result,
   blockers / `[Needs confirmation]` items.

## Verification Checklist

- [ ] Mode declared; content respects mode A/B/C discipline
- [ ] Canonical headings exact and in order (front matter + 1–10)
- [ ] Fresh template copy hash matched the source before filling; every
      chapter/subchapter/point/table filled for its stated purpose, with
      no surviving template placeholder and no content swapped between
      chapters
- [ ] INPUT-ONLY: only text filled into existing placeholders/
      paragraphs/cells; position, margins, sections, page breaks,
      styles, font family/size, bold/italic, alignment, spacing,
      indent, numbering, table width/position, header/footer/logo
      unchanged; heading/body/label/table left edge straight and
      identical to the template heading edge (added blocks clone the
      contextual format: scenario detail clones the scenario table,
      registers clone same-column tables with the heading tblInd,
      labels clone body-indent labels; checker
      `LEFT_EDGE_MISALIGNED` clean); added rows clone an existing row exactly; added
      paragraphs/tables only where the template has no container,
      clone the nearest existing format exactly, and are recorded in
      the sidecar FORMAT-EXCEPTIONS.md (never a meta note in the
      report)
- [ ] Every AC traced to `sourceQuote` and scenario(s); every scenario
      has AC ID + verbatim `sourceQuote`
- [ ] Pass rate = Passed / Total in-scope; all sums reconcile; narrative
      executed (= Passed + Failed) / total / passed / failed / blocked
      claims match the metric table; Count carries no duplicated
      percentage; claimed ID lengths equal the actual tokens
- [ ] Template identity preserved exactly: original logo (cover +
      header), branding, colours, header, footer, copyright, and END OF
      REPORT unchanged; only fields/content filled; no orphan media part
      added during filling; checker run with `--template` +
      `--format-exceptions` so any format change fails;
      email/URL/vault/ID/hash tokens do not break mid-token
      (zero-width space after a separator / hash chunks — never widen
      any column, never a shrunk font, never abbreviated content)
- [ ] Labelled paragraphs bold the label only, content regular; no
      synthesised feedback category/PIC/owner — `[Needs confirmation]`
      where the input is silent
- [ ] Bug stats reconcile; Reopened counted Open; Critical/High listed
- [ ] PASS, FAIL and BLOCKED scenarios have evidence; execution log complete (modes B/C)
- [ ] Template TOC field/SDT preserved and updated (field/page
      numbers current); Daftar Isi is not a static list
- [ ] No Password column, no secret values, no unnecessary PII;
      Referensi Kredensial sits in the template Password column
      position (canonical: before Tujuan), other columns keep template
      order, Tujuan written in full from the input, never abbreviated;
      ordinary words wrap at spaces inside the existing column width
      (never widen, never abbreviate, never shrink the font)
- [ ] Log Sesi UAT is per session (Tanggal/Sesi/Tester/Skenario
      ringkas); per-scenario rows are labelled Log Eksekusi Skenario
- [ ] Recommendation (agent) separate from decision
      (Business Owner + Product Manager + QA Lead); exactly one decision
      in mode C; CONDITIONAL has PIC + deadline conditions; dissent recorded
- [ ] Entry/exit criteria measurable and honestly checked
- [ ] Narrative Bahasa Indonesia, technical terms English, DD-MM-YYYY
- [ ] `scripts/check_uat_doc.py` passes with no findings
- [ ] Original and filled renders compared from cover to copyright. Report every finding and inherited defect separately, with page numbers.

## Limitations

- This skill guides document generation; it is not an automatic QA
  Platform worker and does not execute UAT.
- It does not authorize acceptance decisions or sign-off — those belong
  to Business Owner, Product Manager, and QA Lead.
- Dummy examples/fixtures prove structure and checker behaviour only;
  they are not organic UAT evidence and not a validation PASS.

## References

- Template 03_UAT_REPORT v2 (Samuelpangestu/qa-document-templates), via
  [`docs/LINKS.md`](../../docs/LINKS.md)
- Per-field guide: [`docs/templates/03_UAT_REPORT-FIELDS.md`](../../docs/templates/03_UAT_REPORT-FIELDS.md)
- Dummy example: [`examples/uat-contoh.md`](../../examples/uat-contoh.md)
- Checker + fixtures: `scripts/check_uat_doc.py`,
  `test/phase2/uat-doc/` (manifest-pinned expected findings)
- ISTQB CTFL — acceptance testing; `sourceQuote` verbatim rule adapted
  from the `generate-uat` skill (no fabrication)
