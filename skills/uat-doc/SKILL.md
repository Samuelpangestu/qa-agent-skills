---
name: uat-doc
description: Generate User Acceptance Test (UAT) documentation (pre-execution plan, execution results, or final acceptance report) from the 03_UAT_REPORT v2 template, with acceptance-criteria traceability, reconciled metrics, and a stakeholder decision the agent only recommends.
version: 1.2.0
last_updated: 2026-12-23
status: awaiting Samuel revalidation
priority: P2
validated_by: Samuel (v1.1.0 only; v1.2.0 not yet validated)
validated_date: 2026-12-13
---

# UAT Document Generator

Create UAT documents from the canonical 03_UAT_REPORT v2 template
(`docs/LINKS.md`). UAT passes only when acceptance criteria are met — not
when the feature was merely "already tested".

> **Validation status:** v1.2.0 is **awaiting Samuel revalidation**. The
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
   6.4 Detail Hasil Testing, 6.5 Log Sesi UAT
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
and keep exactly one table of contents — update the template TOC field
after filling or remove it and keep a manual list, never both with stale
page numbers. Do not synthesise beyond the source data (for example a
video per scenario when only a session-recording folder was given, extra
test steps, or splitting one feedback item into new priorities/actions).

Preserve formatting by cloning the paragraph, run, list, or table-cell
formatting of the same context. New text must use the same font family and
font size as its context (cover, heading, body, bullet, caption/list, table
header, table cell, header, footer); never introduce a different size or
family, and use bold/italic only where the template context does. Added
rows and repeated scenario blocks clone the formatting of the equivalent
existing row/block. Added tables must have table width equal to the sum
of their grid columns so columns are not compressed on render; repeated
numbered blocks (for example test steps per scenario) restart numbering
per block instead of running across scenarios. Verify effective formatting
on a visual render, not only style definitions: a heading style can say
bold while every run overrides it with bold off, and template numbering
can render wrong chapter numbers — report or fix such deviations instead
of silently inheriting them.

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
  do not publish both versions.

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

### Entry / exit criteria
- Entry (5.1) is measurable: SIT result, open blockers = 0, scenarios
  approved, environment and test accounts ready, participants available.
- Exit (5.2) is measurable: all in-scope scenarios executed or recorded
  Not Executed with reason, pass-rate threshold stated with its
  denominator, no open Critical/High bug without a stakeholder decision,
  decision recorded by Business Owner + Product Manager + QA Lead.
- Unmet entry criteria in mode A are listed as blockers, not silently
  checked.

### Secrets and PII — never in the document
- The Test Accounts table (3.4) has **no Password column**. Record role,
  username (test account only), purpose, and a vault reference
  (e.g. `Vault: <path> (nilai tidak dicatat)`).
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
   ```

   The checker validates canonical headings/order, mode discipline,
   pass-rate denominator and arithmetic, bug statistics vs listed status
   (Reopened = Open), exactly one final decision in mode C, CONDITIONAL
   conditions with PIC + deadline, `sourceQuote`/evidence/traceability,
   password column and secret values, surviving template placeholders
   including SDT cover metadata, agent-decision wording, dissent
   contradictions, and Indonesian narrative. Checker OK is not enough:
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
- [ ] Pass rate = Passed / Total in-scope; all sums reconcile
- [ ] Bug stats reconcile; Reopened counted Open; Critical/High listed
- [ ] PASS scenarios have evidence; execution log complete (modes B/C)
- [ ] No Password column, no secret values, no unnecessary PII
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
