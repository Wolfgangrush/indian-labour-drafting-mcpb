# Sample Cases — Reviewer Examples

## Example 1 — ID Act Section 10 reference (Karnataka)

> *"Draft an Industrial Disputes Act Section 10(1) Government Reference Order (and ensuing Labour Court Statement of Claim) before the Labour Court at Bengaluru (Karnataka) for illegal termination of workman [EMPLOYEE] by [EMPLOYER]. Termination dated [DATE], domestic enquiry vitiated, full back-wages claimed."*

Tool sequence: `get_agent_instructions()` → `list_case_types` → `create_case_folder("id-act-section-10-reference")` → `save_artifact(case_folder, "inputs/source-document.txt", ...)` → `get_case_type_format("id-act-section-10-reference")` → `list_states` → `get_state_exemplar("karnataka")` → `get_pleading_base()` → `get_agent_instructions("reader")` → `save_artifact(..., "case-facts.md", ...)` → `get_agent_instructions("format")` → `save_artifact(..., "format-shell.md", ...)` → `get_agent_instructions("drafter")` → `save_artifact(..., "draft-v1.md", ...)` + `save_draft_as_docx(..., "draft-v1.docx")` → `get_agent_instructions("verifier")` → `save_artifact(..., "verification-report.md", ...)` → `get_agent_instructions("refiner")` → `save_artifact(..., "draft-v2.md", ...)` + `save_draft_as_docx(..., "draft-v2.docx")` → `get_agent_instructions("overseer")` → `save_artifact(..., "opposing-notes.md", ...)` + `save_artifact(..., "final-draft.md", ...)` + `save_draft_as_docx(..., "final-draft.docx")`

## Example 2 — Gratuity claim (Maharashtra)

> *"Draft a gratuity application under Section 7 Payment of Gratuity Act 1972 for ₹[SUM-X] denied by [EMPLOYER]. Employee [E] completed 18 years of continuous service before resignation on [DATE]."*

Tool sequence: `get_agent_instructions()` → `list_case_types` → `create_case_folder("gratuity-claim-controlling-authority")` → `save_artifact(case_folder, "inputs/source-document.txt", ...)` → `get_case_type_format("gratuity-claim-controlling-authority")` → `list_states` → `get_state_exemplar("maharashtra")` → `get_pleading_base()` → `get_agent_instructions("reader")` → `save_artifact(..., "case-facts.md", ...)` → `get_agent_instructions("format")` → `save_artifact(..., "format-shell.md", ...)` → `get_agent_instructions("drafter")` → `save_artifact(..., "draft-v1.md", ...)` + `save_draft_as_docx(..., "draft-v1.docx")` → `get_agent_instructions("verifier")` → `save_artifact(..., "verification-report.md", ...)` → `get_agent_instructions("refiner")` → `save_artifact(..., "draft-v2.md", ...)` + `save_draft_as_docx(..., "draft-v2.docx")` → `get_agent_instructions("overseer")` → `save_artifact(..., "opposing-notes.md", ...)` + `save_artifact(..., "final-draft.md", ...)` + `save_draft_as_docx(..., "final-draft.docx")`

## Example 3 — POSH internal complaint (Delhi)

> *"Draft a POSH Internal Committee complaint under the Sexual Harassment of Women at Workplace Act 2013 for incident dated [DATE] involving [COMPLAINANT] and [RESPONDENT] at [WORKPLACE-X]. Confidentiality framework + Section 19 employer obligations engaged."*

Tool sequence: `get_agent_instructions()` → `list_case_types` → `create_case_folder("posh-internal-complaint")` → `save_artifact(case_folder, "inputs/source-document.txt", ...)` → `get_case_type_format("posh-internal-complaint")` → `list_states` → `get_state_exemplar("delhi")` → `get_pleading_base()` → `get_agent_instructions("reader")` → `save_artifact(..., "case-facts.md", ...)` → `get_agent_instructions("format")` → `save_artifact(..., "format-shell.md", ...)` → `get_agent_instructions("drafter")` → `save_artifact(..., "draft-v1.md", ...)` + `save_draft_as_docx(..., "draft-v1.docx")` → `get_agent_instructions("verifier")` → `save_artifact(..., "verification-report.md", ...)` → `get_agent_instructions("refiner")` → `save_artifact(..., "draft-v2.md", ...)` + `save_draft_as_docx(..., "draft-v2.docx")` → `get_agent_instructions("overseer")` → `save_artifact(..., "opposing-notes.md", ...)` + `save_artifact(..., "final-draft.md", ...)` + `save_draft_as_docx(..., "final-draft.docx")`

## Notes
- All placeholders. No real client data. `save_draft_as_docx` requires `pandoc`.

---

## Synthetic case folder for Anthropic reviewer

A fully-fictional, AAAK-pseudonymised case folder is bundled at:

`SAMPLE-CASES/synthetic-id-act-section-10-illegal-termination/`

It contains 3 source documents (.docx) plus a `case-facts-background.md` narrative.

**To exercise the pipeline end-to-end**, point `read_case_folder(path)` at this folder and follow the orchestration script returned by `get_agent_instructions()`. The Reader stage will extract facts, the Format stage will load the case-type SKILL.md template, and the remaining four agents (Drafter → Verifier → Refiner → Overseer) will produce `final-draft.docx`.

All identifiers in the bundled documents are structural placeholders (fictional drafting aids — there is no built-in pseudonymisation gateway or local-only re-substitution; case documents loaded are sent to the AI model, which sees real names, numbers, and figures). Reviewers seeking to test placeholder population in `draft-v2` may replace placeholders with their own fictional values before invoking the pipeline, and real-client users should remove or mask identifiers beforehand (e.g. manually via the separate `pseudonymisation-gateway` repository).

