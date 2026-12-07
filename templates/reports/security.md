# Security report: <Release N or focused scope> (<date>)

**Verdict:** <PASS / BLOCKED by N findings> · **Reviewer:** <sub-agent / fresh-eyes / external model name>

## Automated scans

| Scan | Command | Result |
| --- | --- | --- |
| Secrets | `gitleaks ...` | |
| Dependencies | `<audit cmd>` | |
| SAST | `semgrep ...` | |

## Threat model verification

| Threat | Control present | Control works | Notes |
| --- | --- | --- | --- |

## Checklist
- Access and exposure: <...>
- Input validation: <...>
- Secrets: <...>
- Data handling and privacy: <...>
- Dependencies and licenses: <...>
- Web (headers, XSS, CSRF): <...>
- AI (injection, agency, data to provider, output handling, cost): <...>
- Operations (errors, rate limits, defaults): <...>

## Findings

| # | Severity | Where (file:line) | How it could be exploited | Fix |
| --- | --- | --- | --- | --- |

## Accepted risks (owner-approved)

| Finding | Reason | Decision ID |
| --- | --- | --- |
