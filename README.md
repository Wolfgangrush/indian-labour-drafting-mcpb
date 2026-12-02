<div align="center">

<img src="docs/banner.png" width="820"/>

**A six-agent drafting connector for India's Labour Court, Industrial Tribunal, and CGIT.**

Visit the live site: [wolfgangrush.github.io](https://wolfgangrush.github.io)

</div>

<p align="center">
<img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License: MIT"/>
<img src="https://img.shields.io/badge/local--first-yes-brightgreen" alt="Local-first"/>
<img src="https://img.shields.io/badge/pipeline-6%20agents-blue" alt="Six-agent pipeline"/>
<img src="https://img.shields.io/badge/forums-Labour%20Court%20%C2%B7%20Industrial%20Tribunal%20%C2%B7%20CGIT-orange" alt="Forums covered"/>
</p>


# wolfgang_rush — Indian Labour Court Drafting

**MCPB Desktop Extension** for Indian labour and industrial-disputes work. 8 State exemplars.

> *Also available as a Claude Code Plugin:* *[github.com/Wolfgangrush/indian-labour-drafting-litigation](https://github.com/Wolfgangrush/indian-labour-drafting-litigation)*

## Case types (10)

- `id-act-section-10-reference` — ID Act Section 10 reference
- `id-act-section-2a-application` — ID Act Section 2A direct application by workman
- `labour-court-claim-statement` — Labour Court claim statement
- `gratuity-claim-controlling-authority` — Gratuity Act Section 7
- `esic-section-75-application` — ESI Court Section 75
- `epf-determination-challenge` — EPF Section 7A challenge
- `posh-internal-complaint` — POSH 2013 Internal Committee complaint
- `industrial-employment-standing-orders-certification` — Standing Orders certification
- `minimum-wages-claim` — Section 20 Minimum Wages Act
- `shops-establishments-show-cause-reply` — Reply to State S&E notice

## Install

Claude Desktop App → **Settings → Extensions → Install Extension** → `wolfgang-indian-labour-drafting.mcpb` → Enable

## System requirements

Claude Desktop App ≥ 0.10.0 · Python ≥ 3.10 · `pandoc` · `pdftotext` (optional)

## Privacy

No publisher telemetry or data collection. Case documents you load are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures. `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control — remove or mask client identifiers before loading documents if confidentiality requires it (e.g. manually via the separate `pseudonymisation-gateway` repository). **<https://wolfgangrush.github.io/privacy/>**


## Architecture · how the six agents work

This connector runs a strict six-agent pipeline using the MCP tools on your machine and your connected AI model:

| Agent | What it does | Output |
|---|---|---|
| **Reader** | Reads every input document. Extracts facts with per-document audit log and structures `[Placeholder]` drafting labels in `case-facts.md` (a drafting aid, not a privacy control). Notes any missing optional statute PDFs without halting. | `case-facts.md` |
| **Format** | Loads the case-type-specific skill + bench/state/forum-config + pleading base. Maps Reader's facts into the format placeholders. | `format-shell.md` |
| **Drafter** | Writes the first complete draft — Cause Title, Statutory Opening, Synopsis, Statement of Facts, Grounds, Prayer, Verification, Counsel Block, Index, Annexure List. | `draft-v1.md` + `draft-v1.docx` |
| **Verifier** | Anti-hallucination firewall. Compares draft-v1 against case-facts.md fact-by-fact. Flags hallucinated dates, fabricated citations, unsupported assertions, orphan annexure markers, missing factual basis. | `verification-report.md` |
| **Refiner** | Applies every Verifier flag. Polishes language to formal Indian pleading register. Enforces Registry formatting. Strips AI-style markers. | `draft-v2.md` + `draft-v2.docx` |
| **Overseer** | Reads draft-v2 with opposing-counsel lens. Finds weak prayers, contradictory facts, attackable defects, missing limbs of argument. Suggests hardening. | `opposing-notes.md` + `final-draft.docx` |

The pipeline is **forced by the connector itself** — the `get_agent_instructions()` tool is the mandatory first call when you ask for a draft and returns an 11-step orchestration script that names every agent's tool call. The Drafter cannot legitimately produce final output without the Reader having saved `case-facts.md` first. The `save_artifact` tool's allow-list rejects standalone python-docx or JavaScript generator scripts.

→ **Full pipeline architecture: [wolfgangrush.github.io/mcpb/agents/](https://wolfgangrush.github.io/mcpb/agents/)**

## 🔒 Confidentiality & `[Placeholder]` drafting labels (no built-in pseudonymisation)

Case documents you load into this connector are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures. There is **no** built-in pseudonymisation gateway, no three-layer firewall, and no local-only re-substitution: all agents are AI prompts, `case-facts.md` holds any mapping alongside the facts, and every downstream agent reads `case-facts.md`.

The `[Placeholder]` labels used in `case-facts.md` (such as `[Party-A]`, `[Address-Placeholder]`, `[PAN-Placeholder]`, `[Crime-No-Placeholder]`, `[Amount-Placeholder]`, `[Notice-Date-Placeholder]`) are a **drafting aid**, **NOT** a privacy control.

If confidentiality requires masking client identifiers, remove or mask them **before** loading documents into the connector. As an optional manual step, you can use the separate `pseudonymisation-gateway` repository by hand before passing files to the connector.

## ⚖️ DPDP Act 2023 — what this means for you

**Publisher position.** wolfgang_rush, in its capacity as software publisher, is **neither a Data Fiduciary nor a Data Processor** under the DPDP Act 2023 in respect of this connector. The connector runs on your machine without a wolfgang_rush server, telemetry, or publisher-controlled API endpoint. Section 2(i) requires "determining purpose and means of processing" — wolfgang_rush determines neither.

**User position.** You — the advocate using this connector — are the **Data Fiduciary** for your own client's personal data. This was true before installing the connector and remains true after. Your obligations under Sections 4, 5, 6, 8, 9, 11, 13 of the DPDP Act 2023 continue independent of this connector.

**What the connector helps with.** The connector stores case artifacts on your disk without publisher telemetry, and the Reader's per-document audit log supports Section 8(8) (data accuracy). The Section 17(2)(a) exemption ("personal data processed for the purposes of any legal proceeding") substantially covers most everyday advocate processing.

**What the connector does not do.** It does **not** pseudonymise documents or block data from reaching the AI model you use (Claude or Gemini), nor does it satisfy any DPDP notice / consent / grievance-redressal obligation. If confidentiality requires masking client identifiers before AI processing, do so manually beforehand (for example using the separate `pseudonymisation-gateway` repository). It does not cover Anthropic's or Google's position as the LLM operator — that is governed by their own terms.

→ **Full DPDP applicability analysis: [wolfgangrush.github.io/mcpb/dpdp/](https://wolfgangrush.github.io/mcpb/dpdp/)**

## Multilingual install guides

[हिन्दी](https://wolfgangrush.github.io/mcpb/hi/) · [मराठी](https://wolfgangrush.github.io/mcpb/mr/) · [தமிழ்](https://wolfgangrush.github.io/mcpb/ta/) · [తెలుగు](https://wolfgangrush.github.io/mcpb/te/) · [বাংলা](https://wolfgangrush.github.io/mcpb/bn/) · [ગુજરાતી](https://wolfgangrush.github.io/mcpb/gu/) · [ಕನ್ನಡ](https://wolfgangrush.github.io/mcpb/kn/) · [ਪੰਜਾਬੀ](https://wolfgangrush.github.io/mcpb/pa/) · [മലയാളം](https://wolfgangrush.github.io/mcpb/ml/) · [اردو](https://wolfgangrush.github.io/mcpb/ur/)

## ⚠️ AI verification disclaimer · Confidentiality notice

> **⚠️ AI can make mistakes — please verify the information before filing.**
> Every draft produced by this connector is a STARTING POINT. The Verifier
> agent runs an anti-hallucination firewall and the Overseer agent runs an
> opposing-counsel review, but neither replaces an advocate's independent
> verification of statutory references, citation accuracy, factual fidelity,
> and Registry-formatting compliance with the user's High Court / forum.
> The advocate filing the pleading remains responsible for the contents.
>
> **🔒 Confidentiality notice (no built-in pseudonymisation).** Case documents
> you load into this connector are sent to the AI model you use (Claude or
> Gemini), and the model sees real names, numbers, and figures. The
> `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a
> privacy control, and no local-only re-substitution or privacy firewall runs.
> Remove or mask client identifiers before loading documents if confidentiality
> requires it (as an optional manual step, you can use the separate
> `pseudonymisation-gateway` repository by hand beforehand).

## Examples

Three example prompts that demonstrate core functionality. Full prompt text with expected tool sequence is in `SAMPLE-CASES/README.md`.

- *"Draft an Industrial Disputes Act Section 10(1) Government Reference Order (and ensuing Labour Court Statement of Claim) before the Labour Court at Bengaluru (Karnataka)."*
- *"Draft a gratuity claim application under Section 7 of the Payment of Gratuity Act 1972 (Maharashtra)."*
- *"Draft a POSH Internal Committee complaint under Section 9 of the Sexual Harassment of Women at Workplace Act 2013 (Delhi)."*

See `SAMPLE-CASES/README.md` for the full prompt text and the expected tool-call sequence the Anthropic reviewer can use to exercise the pipeline end-to-end.

## License

MIT. **Publisher:** wolfgang_rush · wolfgangrush@gmail.com · <https://github.com/Wolfgangrush/indian-labour-drafting-mcpb>
