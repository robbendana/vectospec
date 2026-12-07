# Stage 3: Build

**Goal:** ship each release working, tested, secure, and reviewed. **Gate G3** per release.

## A. Setup (Release 0), once

1. **`AGENTS.md`:** copy `templates/AGENTS.md` to the project root; fill every `<...>` for standalone operation.
2. **Cross-agent pointers** pointing to `AGENTS.md` and `docs/STATUS.md`: `CLAUDE.md` (`@AGENTS.md` for Claude Code), `GEMINI.md` (Antigravity / Gemini CLI), plus `.github/copilot-instructions.md` (VS Code / Copilot) or `.junie/guidelines.md` (JetBrains) when used. Codex and T3 Code read `AGENTS.md` directly.
3. **git:** `.gitignore` covering `.env*` (`!.env.example`), databases, caches, build output, and dependencies; local baseline commit; **private remote** only after owner approval (protect private CI minute quotas).
4. **Toolchain:** document OS install steps; verify versions locally.
5. **Quality pipeline** (`docs/design.md` and `reference/quality-gates.md`):
   - `check`: format, lint (+ security rules), types/compile, unit + integration tests with coverage, secret scan, size check (`templates/scripts/`)
   - `e2e`: end-to-end + accessibility checks
   - `audit`: dependency audit + SAST
   - `build`
   - pre-commit hook for fast local checks, CI from `templates/ci/`, and passing sample unit + e2e tests
6. **Files:** `.env.example`, `CHANGELOG.md`, `SECURITY.md`, `docs/reports/`, and copies of `doctor.py`, `decide.py`, and `decision_points.json` in `tools/`. Set `decider: self` in STATUS.
7. **Verify:** `check`, `e2e`, `audit`, and `build` green locally; clean up temp test files, tick R0, commit locally, set `next: R1.1`.

## B. The loop

Run `playbooks/task.md` for approved cards. Expert groups one usable outcome and dependencies without a file-count cap; strict/standard limits apply to the union. Keep 400/60 line limits, each done check/record, and autonomy 1 stops unless batched.

**Task gate (before commit):** `check` and done check pass locally, new logic has tests, files fit size limits, no secrets exposed, temp scratch files removed, and focused `security-review.md` completed if sensitive. Log in STATUS and align plan + STATUS checkboxes. At 100% of release budget, apply the cut list, log it, and inform the owner.

## C. Release gate (all release cards ticked)

1. **Early review:** run static/delta code and security review; resolve findings before freezing.
2. **Final validation:** clean install, then `check`, `e2e`, `audit`, `build`; coverage meets target, no critical/high audit findings. Save full reports (including private owner-data/AI projects):
   - `qa.md` -> `docs/reports/R<n>-qa.md`
   - `security-review.md` (full) -> `R<n>-security.md`
   - `code-review.md` -> `R<n>-review.md`
3. **External review** by a different model or fresh sub-agent when first handling auth, money, personal/client data, or outside actions, in strict tier, or on the final pre-launch release.
4. **Triage:** source fixes require a fresh final gate and review closure. Reuse evidence only when relevant source, config, dependencies, and conditions are unchanged. Keep failed logs; link all three reports in one summary:
   - critical / high: fix tasks `R<n>.fix<k>`, re-run failed review
   - medium: fix, or log owner acceptance
   - low: `noticed`
5. **G3:** send acceptance steps for the owner's device plus a one-line quality/security result.
6. **When accepted:** update `CHANGELOG.md`, run `playbooks/retro.md` -> `docs/reports/R<n>-retro.md`, tag `release-<n>`, add a 3-line STATUS log note, and set `next:` to the next release or `stages/4-launch.md`.

## Severity policy

| Severity | Examples | Rule |
| --- | --- | --- |
| Critical | Data loss, account takeover, exposed secret, main feature broken | Fix now. Hard stop if blocked |
| High | Serious bug, realistic security hole | Blocks the release |
| Medium | Real issue, limited impact | Fix, or logged owner acceptance |
| Low | Minor or cosmetic | Noted |

Never lower a severity to pass a gate.
