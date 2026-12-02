# Privacy Policy

This connector follows the canonical wolfgang_rush privacy policy.

**Full text:** <https://wolfgangrush.github.io/privacy/>

## Summary

- **Data collected:** none
- **Server operated by Publisher:** none
- **Telemetry / analytics:** none
- **Third-party sharing:** none
- **Data retention:** none

The connector code runs locally on the user's machine and the Publisher (wolfgang_rush) never receives any user data. However, case documents you load into this connector are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.

## Claude memory · chat history · uploaded files

This connector does **not** read, query, or extract data from Claude memory, chat history, conversation summaries, or user-uploaded files. It operates **only** on files the user explicitly places in the case-folder argument passed to its tools (`read_case_folder(path)` and equivalents).

## No built-in pseudonymisation

This connector does **not** run a pseudonymisation gateway, privacy firewall, or local-only re-substitution. Case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures. Any `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control, and every agent in the pipeline can read `case-facts.md`. If confidentiality requires it, remove or mask client identifiers before loading documents (for example by hand using the separate `pseudonymisation-gateway` repository as an optional manual step).

## Contact

wolfgangrush@gmail.com
