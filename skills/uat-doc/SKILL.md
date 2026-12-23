---
name: uat-doc
description: Generate User Acceptance Test (UAT) documentation (pre-execution plan, execution results, or final acceptance report) from the 03_UAT_REPORT v2 template, with acceptance-criteria traceability, reconciled metrics, and a stakeholder decision the agent only recommends.
version: 1.2.4
last_updated: 2026-12-23
status: awaiting Samuel revalidation
priority: P2
validated_by: Samuel (v1.1.0 only; v1.2.4 not yet validated)
validated_date: 2026-12-13
---

# UAT Document Generator

Create UAT documents from the canonical 03_UAT_REPORT v2 template
(`docs/LINKS.md`). UAT passes only when acceptance criteria are met — not
when the feature was merely "already tested".

> **Validation status:** v1.2.4 is **awaiting Samuel revalidation**. The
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

## Canonical Structure (template 03_UAT_REPORT v2, 1:1)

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

Preserve formatting by cloning the paragraph, run, list, or table-cell
formatting of the same context. New text must use the same font family and
font size as its context (cover, heading, body, bullet, caption/list, table
header, table cell, header, footer); never introduce a different size or
family, and use bold/italic only where the template context does. In a
labelled paragraph (`Kondisi 1: ...`, `Catatan: ...`) bold the label only;
the content after the colon stays regular in its context font — never bold
the whole paragraph. Added
rows and repeated scenario blocks clone the formatting of the equivalent
existing row/block. Added tables must have table width equal to the sum
of their grid columns so columns are not compressed on render; repeated
numbered blocks (for example test steps per scenario) restart numbering
per block instead of running across scenarios. Verify effective formatting
on a visual render, not only style definitions: a heading style can say
bold while every run overrides it with bold off, and template numbering
can render wrong chapter numbers — report or fix such deviations instead
of silently inheriting them.

**Template identity is preserved exactly.** Copy the original template
and fill that copy in place: the template logo (cover and header),
branding, colours, header, footer, copyright line, and END OF REPORT
identity stay exactly as in the original template — same media parts,
same image references, same position and size. Only template
fields/placeholders and document content change. Never remove, replace,
or rebrand the template logo/media/copyright/header/footer unless the
input explicitly orders rebranding. The input/dummy identity applies to
the filled fields and content, not to template branding. With
`--template`, the checker fails (`TEMPLATE_MEDIA_MISSING`,
`TEMPLATE_MEDIA_CHANGED`, `TEMPLATE_LOGO_REFERENCE_MISSING`,
`TEMPLATE_HEADER_FOOTER_MISSING`) when a template media part, logo
image reference, or header/footer part is lost or altered. An orphan
media part added during filling must not survive; template media is
never orphan cleanup.

Table widths follow the template (structure map): do not widen or narrow
an existing table's `tblW`/grid columns to make content fit. The only
exception is an explicit documented one (see token rules below) — the
checker comparing against `--template` flags any other drift, per column.

Tokens must not break mid-token on render — email/username (3.4 Test
Accounts, 10.6 Informasi Kontak), vault references, URLs, and ID/hash
register tokens alike. A separator alone is **not** a break opportunity:
renderers split `akun.uji@example.invalid` or a vault path mid-segment
when the column is narrow. Apply the remedies **in this order**:

1. **Break opportunity after a separator.** Insert a zero-width space
   (U+200B) immediately after a separator character (`@ . / - _ :`) so
   the token can only break there — never mid-segment, and never shrink
   the font below its context to make a token fit.
2. **Widen only the token column, minimally.** If break opportunities
   are not enough (or would harm copy/search of the token), widen
   **only that one token column**, by the smallest amount that makes
   the token fit whole or break at a separator. Every other column
   stays exactly at template width. **Never widen all columns** (or the
   whole table proportionally) to fix one token column — that is a
   defect even with a documented exception.
3. **Long hash in narrative: its own full-width line.** A hash/hex
   token of 32+ characters in narrative text goes alone on its own
   full-width paragraph line — no label or sentence around it, no
   indent — so it cannot split mid-token (last character orphaned).
   Inside a table it follows rules 1–2 like any token.
4. **Documented exception must name column + reason and achieve its
   goal.** Any column widened under rule 2 needs a note in the
   document/structure map: `pengecualian lebar tabel: kolom <nama>
   diperlebar karena <alasan>` (table width exception: column <name>
   widened because <reason>). The checker suppresses drift **only for
   the named column**; any other changed column is still flagged. The
   exception is valid only if it actually achieves its goal — after
   widening, re-render and re-run the checker: if the token still
   breaks mid-token, the exception has failed, widen further (that
   column only) or return to rule 1. If a register still cannot fit,
   split the register or use a documented landscape exception instead
   of compressing columns or fonts.

Ordinary (non-token) words must not break mid-word in a narrow column
either: let text wrap at spaces, and if a single word still cannot fit,
widen only that column minimally (documented exception as above) —
never abbreviate the content to make it fit and never shrink the font.
This is an authoring/render-check rule; the checker does not flag it
mechanically (generic word-length checks false-positive on headers).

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
- Every PASS scenario links evidence (screenshot/log/video) in the **Skenario UAT** block, 6.4, and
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
   # filled .docx copy: also compare table widths against the template
   python3 scripts/check_uat_doc.py --template <template.docx> <filled.docx>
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
   media/logo/header/footer preservation (`TEMPLATE_MEDIA_MISSING`,
   `TEMPLATE_MEDIA_CHANGED`, `TEMPLATE_LOGO_REFERENCE_MISSING`,
   `TEMPLATE_HEADER_FOOTER_MISSING` — the original template logo,
   branding, copyright, header, and footer must survive exactly), table columns too narrow for email/URL/vault/ID/hash tokens
   (only a zero-width space after a separator counts as a break), long
   hash tokens embedded in narrative instead of on their own full-width
   line, and (with `--template`) per-column table-width drift beyond a
   documented exception naming that column with its reason, and a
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
- [ ] New text clones its context formatting: same font family and size,
      bold/italic, alignment, numbering/bullets, and table-cell format
- [ ] Every AC traced to `sourceQuote` and scenario(s); every scenario
      has AC ID + verbatim `sourceQuote`
- [ ] Pass rate = Passed / Total in-scope; all sums reconcile; narrative
      executed (= Passed + Failed) / total / passed / failed / blocked
      claims match the metric table; Count carries no duplicated
      percentage; claimed ID lengths equal the actual tokens
- [ ] Template identity preserved exactly: original logo (cover +
      header), branding, colours, header, footer, copyright, and END OF
      REPORT unchanged; only fields/content filled; no orphan media part
      added during filling; checker run with `--template` so lost or
      changed template media/logo/header/footer fails; email/URL/vault/ID/hash tokens do not break mid-token
      (zero-width space after a separator, or only the token column
      widened minimally — never all columns, never a shrunk font);
      long narrative hashes sit alone on their own full-width line;
      every width exception names its column + reason
      (`pengecualian lebar tabel: kolom <nama> karena <alasan>`) and
      verifiably achieves its goal on re-render
- [ ] Labelled paragraphs bold the label only, content regular; no
      synthesised feedback category/PIC/owner — `[Needs confirmation]`
      where the input is silent
- [ ] Bug stats reconcile; Reopened counted Open; Critical/High listed
- [ ] PASS scenarios have evidence; execution log complete (modes B/C)
- [ ] Template TOC field/SDT preserved and updated (field/page
      numbers current); Daftar Isi is not a static list
- [ ] No Password column, no secret values, no unnecessary PII;
      Referensi Kredensial sits in the template Password column
      position (canonical: before Tujuan), other columns keep template
      order, Tujuan written in full from the input, never abbreviated;
      ordinary words do not break mid-word in narrow columns (wrap at
      spaces or widen only that column — never abbreviate, never
      shrink the font)
- [ ] Log Sesi UAT is per session (Tanggal/Sesi/Tester/Skenario
      ringkas); per-scenario rows are labelled Log Eksekusi Skenario
- [ ] Recommendation (agent) separate from decision
      (Business Owner + Product Manager + QA Lead); exactly one decision
      in mode C; CONDITIONAL has PIC + deadline conditions; dissent recorded
- [ ] Entry/exit criteria measurable and honestly checked
- [ ] Narrative Bahasa Indonesia, technical terms English, DD-MM-YYYY
- [ ] `scripts/check_uat_doc.py` passes with no findings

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
