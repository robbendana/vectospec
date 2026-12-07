# Security

## How security is handled in this project
- Threat model and controls: `docs/design.md` (security section)
- Every change passes automatic checks (secret scanning, lint security rules, tests) before it's saved.
- Every release gets a dependency audit, static analysis and a written security review (`docs/reports/`).
- Anything that sends, posts, buys or deletes outside the app requires the owner's approval.

## Secrets
Stored only in `<.env.local>` (never committed). See `.env.example` for the list.

## Reporting a problem
<Owner's preferred contact, or "Open a private issue in the repository".> Please don't disclose publicly until it's fixed.
