# Product Knowledge Skill — Test Cases

## Test 1: Template Completeness

**Objective:** Verify that the SKILL.md contains all required sections and templates.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Check for presence of:
   - Metadata (name, description, version, author)
   - Core principles (5 principles)
   - Mandatory workflow (4 steps)
   - Information collection checklist (8 categories)
   - Templates (3 templates: Product Overview, Feature Documentation, Integration Documentation)
   - Writing rules (naming, minimum content, evidence, security, fact vs inference)
   - Update guidelines
   - Final checklist
   - Limitations section
   - References
   - Usage examples (4 scenarios)

**Expected Result:**
All sections present and properly formatted.

**Status:** [ ] PASS [ ] FAIL

---

## Test 2: Confluence Guide Reference

**Objective:** Verify that the skill correctly references the official Confluence documentation guide.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate the reference to the Confluence guide
3. Verify the URL: `https://digitalperuri.atlassian.net/wiki/spaces/TEST/pages/1315209328/MULAI+DI+SINI+Panduan+Dokumentasi+QA`
4. Check that the skill instructs to verify the guide before making changes

**Expected Result:**
- Correct URL present
- Clear instruction to verify guide before proceeding
- Warning about not guessing locations

**Status:** [ ] PASS [ ] FAIL

---

## Test 3: Security and Privacy Rules

**Objective:** Verify that the skill has clear security guidelines.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate the "Keamanan dan Privasi" section
3. Check for:
   - List of prohibited items (passwords, tokens, OTP, service account keys, customer data)
   - Safe alternatives (references, sanitized summaries, dummy data)
   - Compliance with organizational classification

**Expected Result:**
Clear "DO NOT" list with safe alternatives provided.

**Status:** [ ] PASS [ ] FAIL

---

## Test 4: Fact vs Inference Distinction

**Objective:** Verify that the skill clearly distinguishes between facts, plans, and inferences.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate the "Membedakan Fakta dan Inferensi" section
3. Check for examples of:
   - Facts (with evidence)
   - Plans (not yet happened)
   - Inferences (conclusions from data)
   - Prohibited actions (making up status, dates, KPIs)

**Expected Result:**
Clear examples with ✅ and ❌ markers showing what is allowed and what is not.

**Status:** [ ] PASS [ ] FAIL

---

## Test 5: Template Usability

**Objective:** Verify that the templates are practical and can be used directly.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Review the three templates:
   - Product Overview
   - Feature Documentation
   - Integration Documentation
3. Check that each template has:
   - Clear structure
   - Placeholder fields marked with `[...]`
   - Required metadata (Status, Owner, Last Updated)
   - Logical section ordering

**Expected Result:**
Templates are ready to use with minimal customization needed.

**Status:** [ ] PASS [ ] FAIL

---

## Test 6: Workflow Clarity

**Objective:** Verify that the mandatory workflow is clear and actionable.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate "Alur Wajib Sebelum Membuat Halaman"
3. Check that the 4 steps are:
   - Step 1: Search for existing documents
   - Step 2: Choose folder based on content type
   - Step 3: Check parent and subfolders
   - Step 4: Ask for guidance if ambiguous
4. Verify each step has clear instructions and examples

**Expected Result:**
Workflow is clear, sequential, and provides guidance for edge cases.

**Status:** [ ] PASS [ ] FAIL

---

## Test 7: Folder Classification

**Objective:** Verify that the skill correctly classifies content into Confluence folders.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate "Peta Penempatan Folder"
3. Check that all 5 main folders are listed:
   - Standards & Templates
   - Products & Projects
   - Test Results & Reviews
   - Releases, Incidents & Support
   - Team Knowledge & Improvement
4. Verify each folder has clear description and examples

**Expected Result:**
Clear mapping of content types to folders with examples.

**Status:** [ ] PASS [ ] FAIL

---

## Test 8: Update Guidelines

**Objective:** Verify that the skill provides clear guidance for updating existing documents.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate "Memperbarui Dokumen yang Ada"
3. Check for three phases:
   - Before updating (read latest, preserve relevant info, explain changes)
   - During updating (single source, change history, respect others)
   - After updating (report URL, location, changes, unverified parts)

**Expected Result:**
Clear three-phase approach with specific actions for each phase.

**Status:** [ ] PASS [ ] FAIL

---

## Test 9: Limitations Transparency

**Objective:** Verify that the skill clearly states its limitations.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate "Keterbatasan Skill Ini"
3. Check for:
   - List of things the skill does NOT do
   - List of things the skill REQUIRES
   - Clear boundaries of responsibility

**Expected Result:**
Transparent about limitations and requirements.

**Status:** [ ] PASS [ ] FAIL

---

## Test 10: Usage Scenarios

**Objective:** Verify that the usage scenarios are realistic and helpful.

**Steps:**
1. Read `/skills/product-knowledge/SKILL.md`
2. Locate "Contoh Penggunaan"
3. Check for 4 scenarios:
   - Creating new product documentation
   - Updating existing documentation
   - Searching for product knowledge
   - Handling inaccessible guide
4. Verify each scenario has:
   - User request
   - Agent actions (numbered steps)
   - Clear outcome

**Expected Result:**
Scenarios are realistic and demonstrate proper skill usage.

**Status:** [ ] PASS [ ] FAIL

---

## Test Execution Summary

| Test | Description | Status |
|------|-------------|--------|
| 1 | Template Completeness | [ ] |
| 2 | Confluence Guide Reference | [ ] |
| 3 | Security and Privacy Rules | [ ] |
| 4 | Fact vs Inference Distinction | [ ] |
| 5 | Template Usability | [ ] |
| 6 | Workflow Clarity | [ ] |
| 7 | Folder Classification | [ ] |
| 8 | Update Guidelines | [ ] |
| 9 | Limitations Transparency | [ ] |
| 10 | Usage Scenarios | [ ] |

**Total:** [ ]/10 PASS

**Tester:** [Name]  
**Date:** YYYY-MM-DD  
**Notes:** [Any observations or issues found]
