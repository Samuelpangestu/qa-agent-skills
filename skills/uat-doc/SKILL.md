---
name: uat-doc
description: Generate User Acceptance Test (UAT) documentation (pre-execution plan, execution results, or final acceptance report) from the 03_UAT_REPORT v2 template, with acceptance-criteria traceability, reconciled metrics, and a stakeholder decision the agent only recommends.
version: 1.2.9
last_updated: 2026-12-23
status: awaiting Samuel revalidation
priority: P2
validated_by: Samuel (v1.1.0 only; v1.2.9 not yet validated)
validated_date: 2026-12-13
---

# UAT Document Generator

Create UAT documents from the canonical 03_UAT_REPORT v2 template
(`docs/LINKS.md`). UAT passes only when acceptance criteria are met — not
when the feature was merely "already tested".

> **Validation status:** v1.2.9 is **awaiting Samuel revalidation**. The
> earlier PASS belongs to v1.1.0; do not claim a new PASS for this version
> until Samuel revalidates it.

## Modes — declare exactly one

Every document declares `Mode: A`, `Mode: B`, or `Mode: C` near the top
(and in INFORMASI DOKUMEN). The mode controls what may be filled in:

| Mode | Purpose | Results / decision allowed |
|------|---------|----------------------------|
| **A — Pre-execution** | UAT plan before execution: scope, AC traceability, scenarios, entry criteria | No results (Passed = 0, scenarios `Not Executed`, 6.1 pass rate `N/A`), no final decision checked |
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

## Supplied Word v2 original

Use this workflow in preference to every Markdown or legacy expansion
example below. Deliver a self-contained DOCX. **All scenarios belong in
6.4**, in source order, with their full details. Never move overflow to
REGISTER.md, send just a link, truncate a quote, merge source steps,
discard a failed test, hide text or shrink the template to hit a page
target. The continuation instruction is a repeatable slot.

### Prepare the input

Work locally from the repository root with Python 3, lxml, PyMuPDF and
LibreOffice Writer. Keep the original read-only. Keep the inventory, data,
reports and evidence private. Use a fresh directory per variant and round.

```bash
python3 scripts/fill_uat_slots.py template.docx > slots.json
```

Read the entire inventory. Confirm the source hash against the original.
Stop on a missing v2 schema, changed template or unrecognised layout.
Create draft.json with the four keys below. Mode C also requires the documented decision.

- `sha256` is the inventory digest. `mode` is the letter A, B or C.
- `values` maps original body-block.run.text IDs to plain single-line
  strings. Include **every** ID in `required` and every applicable
  non-bracketed data slot. Inventory paths disambiguate repeated labels.
  Never copy in example results or use a placeholder as a value. Keep
  structural blanks empty. Do not edit `generated_blocks` or the purpose
  lead-in. The creator writes the visible body mode there.
- `scenarios` is the complete ordered list. Match the independent source
  ledger by ID, including excluded cases. Each item has exactly the
  inventory's `scenario_fields`. The following single item shows the
  shape with synthetic data. Supply all source steps, however many.

```json
{
  "id": "UAT-001", "title": "Filter prioritas", "feature": "Laporan",
  "priority": "High", "tester": "QA dummy", "date": "18-12-2026",
  "duration": "5 menit", "status": "FAIL",
  "given": "Laporan memuat dua prioritas.", "when": "Pilih High.",
  "then": "Hanya temuan High tampil.",
  "steps": ["Buka laporan.", "Pilih High.", "Periksa seluruh baris."],
  "expected": "Hanya temuan High tampil.", "actual": "Low tetap tampil. BUG-01.",
  "evidence": "EV01 https://example.test/ev/01.png", "video": "tidak direkam",
  "req": "R01", "ac": "AC01", "sourceQuote": "Filter menyaring prioritas."
}
```

### Map the rest of the document

| Location | Required content and checks |
|---|---|
| Cover, information, history and approval | Populate SDTs, project, module, submodule, ID, dates, version, mode and source-backed participants. Mark dummy tests visibly. Keep final decisions, signature and approval dates pending in A/B. |
| TOC and lists | Preserve the field, tabs, links, all titles and hard breaks. Refresh only cached page digits after rendering, including every entry after chapter 6. |
| 1–2 | Purpose, participants, scope, features, roles, business flows and exclusions. Link each AC to the REQ, verbatim quote and test ID in 6.4. |
| 3–4 | Period, staging environment, devices, test accounts and actual risks. Use Referensi in the original Password position where permitted. Use non-secret Test Data references. Keep Tujuan intact. |
| 5 | Entry and exit criteria from evidence. Preserve unchecked pending items. State the separate `Critical pass rate = x/y (z%)` in the execution criterion using one decimal, — for A or N/A for 0/0. |
| 6.1–6.3 | Reconcile executed, all statuses, feature, priority and totals from active details. Count is Passed/Total for pass rate. Percent goes in Persentase. Use one decimal. Keep Blocked and Not Executed in scope. |
| 6.4 | Use the complete scenario array. PASS, FAIL and BLOCKED require evidence ID and URL. Record actual result or reason. Use Not Executed with a reason in A. Supply explicit factual pending text for unavailable execution fields. For approved Descoped only, record approval reference · DD-MM-YYYY · approver · reason in actual. Keep its block and exclude only that ID from active totals. |
| 7–8 | Map actual bugs, severity, status, disposition and justification. Count Reopened as open. Waivers retain status and scope. Use the corresponding stakeholder, usability and request rows for sourced feedback. |
| 9 | Reconcile narrative and recommendation with the details. Keep the stakeholder decision separate. Record conditions, PIC, due date, dissent and re-test plan when applicable. |
| 10 | Point 10.1 to the complete 6.4. Include reports, evidence and Log Sesi UAT in 10.3 when no dedicated 6.5 exists. Record sign-off, PRD and contacts in their slots. Preserve END OF REPORT and copyright. |

### Calculate from 6.4 before filling Word

Use `scripts/fill_uat_slots.py --prepare` below. It calls the executable
reference in `scripts/uat_metrics.py`. Give it a source-backed draft with
`sha256`, `mode`, `values` and all `scenarios`. Only mode C adds a fifth
key, `"decision": "REJECTED"` for example, from the documented final
decision. A recommendation never supplies this key. The original v2
inventory has 965 slots, including 196 required replacements. In a full
map, 921 are supplied by `values` and 44 belong to the generated purpose
and scenario blocks. Do not copy 965 entries blindly. Empty structural
runs, titles, field instructions and the generated range are protected.
Keep the prepared JSON as the exact input to fill and check. The normal
creator and checker never repair metrics implicitly.

1. **DESCOPE_PROOF and SCENARIO_TOTAL.** Keep one block per unique source
   ID. In `actual` of a `Descoped` record use four fields separated by
   space, middle dot, space. Example from a synthetic approval record
   `DS-02 · 10-12-2026 · Owner dummy · Deferred to release 2`.
   Require a real calendar date and a documented reference, approver and
   reason. Without proof stop and obtain it. A waiver alone never excludes
   a scenario. A reopened bug still counts as Open. Never infer a change
   of execution status from a bug's disposition.
2. Count only the active IDs after documented exclusions. Let P, F, B, U
   count `PASS`, `FAIL`, `BLOCKED` and `Not Executed` respectively.
   `T = P + F + B + U` and `E = P + F`. Blocked and pending stay in T.
   Use `f"{100 * numerator / denominator:.1f}%"` for positive denominators.
   Round only the final quotient. Preserve the trailing zero. For zero
   denominator use `N/A`. For mode A use the overrides below.
3. **ARITHMETIC_PASS_RATE.** Table 181 (6.1) has Count slots
   `4,7,10,13,16,19` for `T,E,P,F,B,U` and the next slot for each
   count's share of T. PASS RATE uses `181.22.0` for `P/T` alone and
   `181.23.0` for its percentage. For 2 of 3 write `2/3` and `66.7%`.
   For 1 of 3 use `1/3` and `33.3%`. For no active IDs use `0/0` and
   `N/A`. Never use E as the denominator.
4. **GROUP_TOTAL.** Independently filter active IDs by exact `feature`
   for 6.2 and by `priority` for 6.3. Keep the first source order of
   features and all four priority rows. An excluded-only group is empty.
   Each seven-cell row is `name | T | P | F | B | P/T percent | status`.
   U is included in T. The three feature rows and TOTAL begin at runs
   `7,14,21,28` of block 184. Critical, High, Medium, Low and TOTAL
   begin at `7,14,21,28,35` of block 187. Recompute both TOTAL rows over
   all active IDs. Never average rates. For more than three features
   obtain an approved mapping before filling. Do not drop a group.
5. **CRITICAL_RATE and NARRATIVE_METRIC_MISMATCH.** Slot `158.0.0`
   requires the literal text `Critical pass rate = 1/1 (100.0%)` for
   one successful Critical case. With no Critical cases use
   `Critical pass rate = 0/0 (N/A)` in B/C. Slot `153.0.0` is
   `Execution rate = 66.7%` for E=2, T=3. Reconcile prose at 242, 244,
   248, 289 and every other claim against the same ledger. Keep the 95%
   exit threshold separate from the measured rate.
6. **MODE_A_HAS_RESULTS and DECISION_COUNT.** A has only Not Executed
   active details with a reason. Use `N/A` in both 6.1 pass-rate cells,
   `—` for group rates and statuses, and `Critical pass rate = 0/1 (—)`
   for one untested Critical case. Execution rate is `0.0%` for T>0.
   Do not copy result claims, execution evidence or checked approvals.
   B permits results and a recommendation. A/B keep all three `[ ]`
   choices empty. C requires exactly one `[x]` in 9.1 at `245.0.0`,
   `263.0.0` or `286.0.0`, matching the cover. For example write
   `[x] REJECTED`, not a bare label or a yes/no string. For CONDITIONAL
   include `Syarat bila CONDITIONAL` at 265, then the actual condition,
   `PIC: Owner` and `Target: 30-12-2026` at 267–269. Never infer sign-off.

Reference 6.2/6.3 rows for Critical Login passing, High History failing
and Medium Refund passing in mode B. Use the same figures for the
corresponding priority and feature rows.

```text
Login   | 1 | 1 | 0 | 0 | 100.0% | PASS
History | 1 | 0 | 1 | 0 | 0.0%   | FAIL
Refund  | 1 | 1 | 0 | 0 | 100.0% | PASS
Low     | 0 | 0 | 0 | 0 | N/A    | —
TOTAL   | 3 | 2 | 1 | 0 | 66.7%  | FAIL
```

If the second case is approved for descope and the third fails, keep
all three in 6.4. The active result is `1/2`, `50.0%`, execution `2/2`,
`100.0%`, Critical `1/1`, `100.0%`. High becomes an empty group.

### Check template constraints separately

In strict v2 mode supply the untouched template. Format and package
drift stay blocking. Only a verified copy qualifies for inherited
warnings. Inspect `template_defects` separately from `agent_findings`.

- `PASSWORD_PRESENT` can describe the unchanged original account heading.
  Prefer `Referensi` when label edits are allowed. Put only `vault:path`
  or `Test Data 1` references in that position. Never put a secret there.
  Additional Password headings and secret values remain blocking.
- `NARROW_TOKEN_COLUMN` is advisory only in the fixed username,
  credential reference and contact email slots. Inspect wrapping and
  apply safe breaks. A change to the grid or font remains blocking.
- `SESSION_LOG` is advisory when there was no original session log slot.
  Prefer a sourced `Log Sesi UAT · date · session · tester · IDs` or
  pending reason in 10.3 without erasing recordings. Never invent a log.

### Control page drift without moving the template

Render the original and draft with one Writer version, fonts, profile
and export filter. Count PDF pages, not cached metadata. Record both
the measured baseline and any different external target. Compare the
first displaced heading and its preceding rows, starting at the cover.
On the three-case fixture inspect 3.4 before 6.1, then 6.4, 7 and 10.6.

- Check 3.4 for account references wrapping across a page. Use a supplied
  compact reference when available. Preserve full purposes and IDs. Use
  U+200B only after separators. Inspect the rendered result again since
  extra wraps can cost a line. Never widen or resize columns.
- Keep each original step once. Omit redundant typed step numbers when
  the source uses list markers. Avoid duplicating status in a generated
  caption or repeating full evidence URLs in prose. Preserve exact quotes,
  original titles, evidence, every action and all scenario blocks.
- Re-export after each content correction. Check whether the first shift
  moved and recount all pages. Stop if the next change would remove facts
  or alter format. Keep the best complete render, refresh the TOC, rerun
  both checks and report unresolved PAGE_COUNT and other render findings.
  A clean DOCX checker cannot override the visual comparison.

### Generate and verify

```bash
python3 scripts/fill_uat_slots.py --prepare template.docx draft.json INPUT.json
python3 scripts/fill_uat_slots.py template.docx INPUT.json FILLED.docx
python3 scripts/check_uat_doc.py --template template.docx --input INPUT.json --json FILLED.docx > findings.json
mkdir -p preview
soffice -env:UserInstallation="file://$PWD/preview/profile" --headless \
  --convert-to pdf --outdir preview template.docx FILLED.docx
python3 scripts/check_uat_render.py preview/template.pdf preview/FILLED.pdf INPUT.json > render.json
```

1. The creator verifies a fresh copy before editing WordprocessingML
   directly. Only word/document.xml may differ. Never use an office
   editor or python-docx to save a copy. Compare uncompressed bytes of
   **every other ZIP member**, including relationships, properties,
   styles, fonts, numbering, settings, images, headers and footers.
2. Snapshot the pristine first scenario including its contextual seven-row
   table, native steps, labels and spacers. Replace the continuation hint
   with complete clones before chapter 7. Generate unique paragraph IDs,
   repeat the step pattern to source length and restart at 1. Only on
   additional blocks the shared list reference becomes a literal number
   and tab in the same styled step run. Verify both rendered positions.
   No format exception can bypass this structure or the package check.
3. Compare source and output by ID and order, through the last case.
   Review every generated value against the source. Use the checker
   with both inputs even when the creator succeeds. Fix the creator or
   input and regenerate from the original on any defect.
4. Read each heading page in the exported PDF. Update the corresponding
   cached numeric TOC slot in INPUT.json and regenerate into a new path.
   Repeat until all entries match. Render source and output with the
   same engine, flags and fonts. Save page images and a numbered contact
   sheet. Inspect **every** page at readable scale, especially table
   boundaries, split words, wrapping, headers, logos, page counters,
   whitespace, heading orphans, step restarts and all label/table edges.
   Compare the first, middle and last blocks to the original at 2 pt
   tolerance. Record inherited defects separately.
5. Exit 1 means blocking findings and exit 2 means unverified. Keep template warnings even on exit 0. Keep both the
   fixed-layout comparison and repeated-block measurements. If full
   details exceed the original page count, report actual versus target
   and the first shift. Never waive PAGE_COUNT or label the result
   identical. Request a decision on pagination when input-only fixes
   cannot resolve the conflict. Leave final validation to Samuel.

## Canonical Structure (template 03_UAT_REPORT v2, 1:1)

Use the following inline block rules for Markdown and explicitly expanded documents. The Word v2 slot map above governs supplied originals.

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
preserve the field/SDT and refresh cached values via XML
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

These legacy rules are for other templates. The v2 continuation slot always repeats in the DOCX and requires no exception.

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
- For Markdown, the Test Accounts table (3.4) has **no Password column**. For a locked Word heading follow the template constraints above. Record role,
  username (test account only), purpose, and a vault reference
  (e.g. `vault:test/qa`).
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

For a supplied Word template, run the self-contained workflow above. The following inline rules apply to Markdown or approved expansion.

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
      added during filling. Run the checker with `--template` and
      `--input` for the supplied v2 original.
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
- [ ] No new Password column, no secret values, no unnecessary PII;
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
