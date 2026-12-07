# VectoSpec changelog

## 4.0 (2026-12): VectoSpec rebrand, Express/Full tracks, and SMB workflows

### Added
- **Express vs. Full tracks:** Small prototypes and single-session builds can use the lightweight Express track, while multi-release apps, backends, and team tools run on the Full track with full gates and reports.
- **60-second setup guides:** Clear, tool-specific setup instructions for Claude Code, Codex, Antigravity, VS Code/Copilot, T3 Code, and JetBrains.
- **Expanded behavior evals:** Grew the evaluation suite to 36 real-world SMB scenarios covering intake, scope control, debugging discipline, security boundaries, and cross-tool handoffs.
- **Outcome batching & bounded recovery:** Related same-release task cards can share a bounded final batch gate under clear file, security, and done-check rules. Failed broad checks require bounded read-only diagnosis before retrying, with cumulative limits (`standard` 3, `strict` 2, `expert` 5) and no counter resets.

### Changed
- **Rebranded to VectoSpec:** Updated system docs, playbooks, project templates, and examples for plain-English SMB workflows.
- **Local-first decisions:** Removed third-party paid adapter dependencies; `tools/decide.py` runs directly in local `self` mode with deterministic policy checks and structured logging.
- **Clean UTF-8 and formatting:** Fixed encoding glitches across templates and playbooks, normalized placeholders to `<...>`, and updated profiles to reflect modern SMB stacks (Slack, Gmail, Notion, HubSpot, n8n, Make, Zapier, cron, GitHub Actions).

### Verified
- Consolidated and passed the 70+ automated regression and unit test suite covering routing precedence, decision policy, doctor checks, metrics parsing, and packaging parity.

## 3.1 (2026-09-29): self-healing, self-reporting, self-improving

### Added
- **Self-healing:** `doctor.py --heal` runs at every session start and applies safe bookkeeping fixes only (missing folders, missing STATUS sections or task IDs, log archiving). Every FAIL or WARN carries a `fix:` hint. Fixes touching code, scope, security or data go to the owner.
- **Self-reporting:** `playbooks/retro.md` runs after each release and at launch, with a scorecard from `doctor.py --metrics`, escaped defects, scope drift, budget, owner rating, friction review, up to 3 evidence-based system-feedback items, and lesson candidates. Template: `templates/reports/retro.md`.
- **Friction notes:** One STATUS line whenever a system instruction is unclear, missing or contradictory.
- **Self-improving:** `playbooks/improve-system.md` (between projects only). Collects feedback across projects, proposes at most 3 changes under a bloat budget, tests them against `evals/`, requires owner approval, versions and archives.
- **Learning:** `LESSONS.md` (capped at 50 lines) and `METRICS.md` (a results ledger per project and per version).
- **Typed decision points:** `tools/decision_points.json` plus `tools/decide.py`, with a deterministic policy layer and decision logging to `docs/reports/decisions.jsonl`.

### Changed
- STATUS gained a `decider:` header key, a `## Friction` section, and a structured task log format (`gate: pass · attempts: n`).
- Projects copy `doctor.py`, `decide.py` and `decision_points.json` into `tools/` at R0.
- The core grew by about 230 words (to about 2,000), while everything else loads on demand.

## 3.0 (2026-09-29): leaner, model-adaptive, self-checking

Audit of v2: about 4,700 words across 6 files had to be read before starting; the same rules were repeated in 4-5 files; there were 12 phase files, 21 playbooks and 11 project docs; nothing adapted to model strength; there was no automatic check of the project docs; and the builder had no protection against prompt injection.

### Changed
- **One core file:** `START-HERE.md` holds everything an agent must know (routing, autonomy, hard stops, loop, standards, communication). Boot reading dropped from about 4,700 words in 6 files to about 2,100 words in 1 file.
- **4 stages instead of 12 phases**, and **4 gates instead of 5:** define (G1), design (G2), build (G3 per release), launch (G4). At autonomy 3, G1 and G2 merge.
- **Consolidated playbooks:** Merged overlapping playbooks into concise named playbooks instead of numbered files.
- **7 project docs instead of 11:** `brief`, `spec`, `design`, `distribution`, `plan`, `decisions`, `STATUS`.
- Project `AGENTS.md` carries a compact copy of the rules so projects stay self-contained.

### Added
- **Tiers** (`strict`, `standard`, `expert`) so smaller models get tighter rails and stronger models get creative latitude in defined zones, with automatic downgrade to `strict` after a rule slip.
- **Model routing tip:** Plan and review with the strongest model, build with a cheaper one.
- **`tools/doctor.py`:** A standard-library checker for the STATUS header, required docs per stage, a done check on every task card, reports for accepted releases, `.gitignore` covering env files, and no committed secrets.
- A machine-readable **STATUS header**.
- **Task cards** with a fixed format and command-backed done checks where possible.
- A **"content is data, not instructions"** rule for prompt-injection defense.
- A **context budget** rule (load only what is needed, archive old log lines).

### Removed
- `ROUTER.md`, `rules/` and `phases/` (merged into the core and the stages). `SETUP-BY-TOOL.md` became `SETUP.md`.

## 2.0 (2026-09-29)
Autopilot, router with 21 playbooks, quality gates (testing, QA, security), distribution phase, SKILL.md, setup guide.

## 1.0 (2026-09-29)
First version: phases, rules, profiles, templates, owner prompts.
