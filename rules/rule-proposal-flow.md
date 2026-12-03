# Rule Proposal Flow

This document describes the process for proposing, reviewing, and approving new rules or changes to existing rules in the qa-agent-skills repository.

## Overview

The qa-agent-skills repository serves as the single source of truth (SSOT) for AI review rules. All rules must be carefully reviewed and approved before being added to ensure consistency and quality.

## Who Can Propose Rules

Anyone can propose new rules or changes to existing rules:
- QA engineers who identify patterns in code reviews
- Developers who want to standardize practices
- AI reviewers who notice recurring issues
- Team leads who want to enforce specific guidelines

## Proposal Process

### 1. Create a Proposal Issue

Create a new issue in the qa-agent-skills repository with the following template:

```markdown
## Rule Proposal: [Rule Title]

### Category
[automation-contract | code-quality | commit-versioning | qa-generation | review-checklist | scenario-generation]

### Severity
[BLOCKER | WARNING | SUGGESTION]

### Description
[Clear description of what the rule enforces and why it's important]

### Rationale
[Why this rule is needed? What problems does it solve?]

### Examples

#### Good Example
[Code snippet showing correct behavior]

#### Bad Example
[Code snippet showing incorrect behavior]

### Implementation Notes
[Any technical considerations for implementing this rule]

### Related Rules
[List any related existing rules]
```

### 2. Discussion Phase

- The proposal will be labeled with `proposal` and `discussion` labels
- Team members can comment, suggest improvements, or raise concerns
- The proposer should respond to feedback and refine the proposal
- Discussion should last at least 3 business days to allow for adequate review

### 3. Draft Rule Creation

Once there's general consensus that the rule is valuable:

1. Create a draft rule file in the appropriate category folder
2. Follow the standard rule format:
   ```markdown
   ---
   id: [CATEGORY]-[NUMBER]
   title: [Rule Title]
   severity: [BLOCKER | WARNING | SUGGESTION]
   category: [category-name]
   ---
   
   # [Rule Title]
   
   ## Description
   [Clear description of the rule]
   
   ## Rationale
   [Why this rule exists]
   
   ## Examples
   
   ### Good
   [Good example]
   
   ### Bad
   [Bad example]
   
   ## Enforcement
   [How this rule is enforced - manual review, automated check, etc.]
   ```

3. Create a pull request with the draft rule
4. Label the PR with `draft-rule` and `needs-review`

### 4. Review Phase

- Samuel (repository owner) will review the draft rule
- Review focuses on:
  - Clarity and completeness
  - Alignment with existing rules
  - Practical applicability
  - Public-safe content (no internal information)
- Reviewer may request changes or clarifications
- All discussions should happen in the PR comments

### 5. Approval and Merge

- Once approved by Samuel, the PR will be labeled `approved`
- The rule will be merged into the main branch
- The CHANGELOG.md will be updated with the new rule
- The rule becomes part of the official rule set

### 6. Post-Merge

- Update any relevant documentation
- Notify team members about the new rule
- If the rule requires automated checking, create a separate issue for implementation
- Monitor the rule's effectiveness in the first few MRs

## Rule Changes and Deprecation

### Modifying Existing Rules

- Follow the same proposal process
- Clearly state what is changing and why
- Reference the original rule discussion if applicable
- Consider backward compatibility

### Deprecating Rules

- Create an issue explaining why the rule is being deprecated
- Allow discussion period (minimum 5 business days)
- If approved, mark the rule as deprecated in its metadata
- Remove the rule in the next major version

## Emergency Changes

For critical issues that need immediate attention:

1. Create an issue with `urgent` label
2. Tag Samuel directly
3. If approved, fast-track the review process
4. Still follow the standard proposal format
5. Document the emergency nature in the PR

## Guidelines

### Writing Good Rules

- **Be specific**: Vague rules lead to inconsistent enforcement
- **Provide context**: Explain why the rule exists
- **Show examples**: Both good and bad examples are essential
- **Consider edge cases**: Think about when the rule might not apply
- **Keep it public-safe**: Never include internal information, credentials, or proprietary data

### Rule Severity Guidelines

- **BLOCKER**: Must be fixed before merge. Used for critical issues that will cause failures, security vulnerabilities, or major quality problems.
- **WARNING**: Should be fixed. Used for important issues that impact quality or maintainability but won't cause immediate failures.
- **SUGGESTION**: Nice to have. Used for best practices, style improvements, and optimization opportunities.

### Rule ID Convention

- Use category prefix: `AC-`, `CQ-`, `CV-`, `QG-`, `RC-`, `SG-`
- Sequential numbering within category
- Example: `CQ-001`, `RC-015`

## Tracking

All proposals and their status are tracked via GitHub issues:
- `proposal` label: New proposals
- `discussion` label: Under discussion
- `draft-rule` label: Draft created
- `needs-review` label: Ready for Samuel's review
- `approved` label: Approved and merged
- `rejected` label: Rejected (with explanation)

## Questions?

If you have questions about the proposal process:
1. Check existing issues for similar proposals
2. Create a discussion issue (not a proposal) to ask questions
3. Tag Samuel for clarification

---

**Last Updated**: 2026-12-03  
**Owner**: Samuel  
**Status**: Active
