# Quality gates reference: testing, QA and security

Load this when setting up the pipeline (stage 3, part A), running a release gate, or preparing launch. The rules themselves are in `START-HERE.md` and `stages/3-build.md`; this file holds the detail.

## The three pillars

| Pillar | Question | How |
| --- | --- | --- |
| **Testing** | Does the code do what it should? | Format, lint, types or compile, unit, integration and end-to-end tests, coverage |
| **QA** | Does it work for a real person on a real device? | Scripted acceptance tests, exploratory pass, accessibility, performance, owner acceptance |
| **Security** | Can it be misused, leak data, or be broken into? | Threat model, secret scan, dependency audit, SAST, review checklist, pre-launch audit |

## Gate checklists

**Task gate (every task, before commit):**
- [ ] `check` passes (format, lint including security rules, types, unit and integration tests, secret scan, size check)
- [ ] the done check passes
- [ ] new logic has tests
- [ ] a focused security review if the task is sensitive

**Release gate (every release, before G3):**
- [ ] a clean install, then `check`, `e2e`, `audit` and `build` all green
- [ ] coverage at or above the target
- [ ] no critical or high findings from the dependency audit or SAST
- [ ] QA, full security and code-review reports saved, including private owner-data/AI releases
- [ ] blocking findings fixed and re-checked
- [ ] an external review if required (stage 3, part C, step 3)

**Launch gate (before G4):**
- [ ] all release gates green
- [ ] the pre-launch audit's verdict is ready, or ready with accepted risks
- [ ] backup and restore tested
- [ ] performance and accessibility budgets met
- [ ] privacy and legal basics in place (public tracks)
- [ ] the audit pack is complete
- [ ] a deploy smoke test and rollback steps exist

## Evidence (what makes it auditable)

- Task gates: each card logs its actual result and numeric full-gate attempts. Bounded related batches share candidate/command/review evidence, full `check`, and every done check; no early completion. Expert outcome batches have no file-count cap; per-file/function and other-tier limits remain. Reuse owner/device acceptance only for unchanged affected behavior/conditions.
- Release and launch gates: reports in `docs/reports/`, including the commands run and a summary of their output.
- CI runs `check`, `audit`, `e2e` and `build` on every push. Python projects supply `scripts/e2e.py` and `scripts/build.py` for their actual deliverables.
- Traceability: task IDs in commits -> task cards -> the brief's scope -> decisions. An auditor can trace any line of code back to a requirement.

## Default toolchains

Run a tool in CI when it can't run on the owner's operating system (for example Semgrep on Windows), and note that in `design.md`.

| Check | JavaScript / TypeScript | Python | Static sites | Content |
| --- | --- | --- | --- | --- |
| Format | Prettier | Ruff format | Prettier | n/a |
| Lint (+ security) | ESLint + typescript-eslint + eslint-plugin-security | Ruff (includes the `S` security rules) | html-validate | Vale, cspell |
| Types and compile | `tsc --noEmit` | mypy or pyright | n/a | n/a |
| Unit and integration | Vitest (or Node's test runner) + coverage | pytest + pytest-cov | n/a | n/a |
| End-to-end and accessibility | Playwright + @axe-core/playwright | Playwright for Python (if there's a UI) | Playwright + axe, Lighthouse CI | Link check (lychee) |
| Secret scan | gitleaks | gitleaks | gitleaks | gitleaks |
| Dependency audit | `npm audit --audit-level=high` + OSV-Scanner | pip-audit + OSV-Scanner | OSV-Scanner | n/a |
| SAST | Semgrep | Semgrep + bandit | Semgrep (if JS) | n/a |
| File size check | `templates/scripts/check-size.mjs` | `templates/scripts/check_size.py` | the same | n/a |
| Pre-commit hook | lefthook or husky | pre-commit | lefthook | n/a |
| CI | `templates/ci/node-check.yml` | `templates/ci/python-check.yml` | adapt node | n/a |

Size scripts check file length only. Enforce the 60-line function limit with language-aware lint rules at R0, and confirm it in code review.
