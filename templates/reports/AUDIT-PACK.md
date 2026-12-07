# Audit pack: <project> (<date>)

For an external auditor or new developer. Everything needed to understand, rebuild, test and assess this project.

| Item | Where |
| --- | --- |
| What it does | `docs/plan.md` (summary), `docs/brief.md` |
| Scope and decisions | `docs/brief.md` (scope), `docs/decisions.md` |
| Architecture and data flows | `docs/design.md` |
| Threat model, controls, privacy | `docs/design.md` |
| Test strategy and latest results | `docs/design.md`, CI run <link>, `docs/reports/` |
| Security reports and resolutions | `docs/reports/*-security.md`, `docs/reports/LAUNCH-audit.md` |
| Accepted risks | <list with decision IDs> |
| Dependencies / SBOM | <file or command> |
| Build and run from scratch | `README.md` |
| Change history | `CHANGELOG.md`, git tags, commits by task ID |
| Distribution and deployment | `docs/distribution.md` |
