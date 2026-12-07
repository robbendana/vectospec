# Code review

**Role:** Senior code reviewer · **Mode:** Delegate (fresh eyes) · **Use when:** Release gate
**Inputs:** `AGENTS.md`, `docs/design.md`, `docs/brief.md` (scope), the release diff (`git diff release-<n-1>..HEAD`)
**Output:** `docs/reports/R<n>-review.md` (`templates/reports/review.md`)

## Instructions

You're reviewing code you didn't write, for a future maintainer or an outside auditor. **Don't change code.**
1. **Correctness:** logic errors, unhandled cases, races, swallowed errors.
2. **Rules:** size limits, validation, money and date handling, derived values not stored, no secrets.
3. **Structure:** follows the layout in `design.md`; duplication, dead code, unclear names; could someone change one feature without touching five files?
4. **Tests:** present where required, meaningful, and would catch a real bug.
5. **Scope:** anything built outside `brief.md` or the release's cards is a finding.
6. **Traceability:** commits map to task IDs, decisions are logged, the README is accurate.

Findings: severity, category, file and line, fix. Put a verdict at the top.

**Expert tier:** Add up to three high-leverage simplifications, each flagged as Proposed, not required.
