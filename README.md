<div align="center">

<img src="assets/vectospec-hero.jpg" alt="VectoSpec: Shared Memory and 4-Gate Build Structure for AI Coding Teams across Antigravity, Claude Code, Codex, VS Code, and JetBrains" width="100%" />

<br />

<img src="assets/vectospec-logo.svg" alt="VectoSpec Logo" width="56" height="56" />

# VectoSpec

**Clear scope, four human checkpoints, and portable project memory for AI software builds.**

<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge" alt="License: MIT" /></a>
<a href="tools/doctor.py"><img src="https://img.shields.io/badge/Dependencies-Zero_(Python_Stdlib)-10B981?style=for-the-badge" alt="Python 3 Stdlib Only" /></a>
<a href="METRICS.md"><img src="https://img.shields.io/badge/Blind_Evals-97--100%25_Across_3_Models-38BDF8?style=for-the-badge" alt="Blind Evals" /></a>
<a href="SETUP.md"><img src="https://img.shields.io/badge/Tools-Antigravity_%C2%B7_Claude_Code_%C2%B7_Codex_%C2%B7_VS_Code_%C2%B7_JetBrains-161E2E?style=for-the-badge" alt="Multi-Agent Ready" /></a>

[In Plain English](#in-plain-english) · [Measured Proof](#measured-proof) · [Case Studies](#case-studies) · [Two Modes](#right-sized-modes-express-vs-full) · [Shared Memory](#cross-agent-shared-memory) · [What Humans Control](#what-humans-always-control) · [60-Second Setup](#60-second-setup) · [Technical Reference](#technical-reference)

</div>

---

## In Plain English

**AI coding tools can generate working screens in twenty minutes—keeping a real software project intact across three weeks is where builds fall apart.**

One prompt adds half-finished features nobody asked for. Another breaks three existing screens, retries the same failing edit five times, or loses half the plan when you switch from Claude Code to Codex or Antigravity tomorrow.

**VectoSpec keeps the build on rails.** Before writing code, your AI locks down a one-page **In vs. Out** scope agreement with you, breaks the work into small single-session slices, and stores project state in ordinary text files (`AGENTS.md` and `docs/STATUS.md`) so any coding tool picks up right where the last one stopped.

You steer the build at **four plain-English checkpoints**:
1. **Define (`G1`):** "Is this the exact tool we want to build, and what stays out for later?"
2. **Design (`G2`):** "Does this plan, release budget, and risk breakdown make sense?"
3. **Build (`G3`):** "Does this release actually pass tests and work on your device?"
4. **Launch (`G4`):** "Are we ready to publish or turn this on for real users?"

> **VectoSpec vs. VectoCheck:** **VectoSpec** is for **building software cleanly with AI** (scope, checkpoints, bounded retries, and cross-tool handoffs). When you need to verify business-rule math or pause live AI tool calls (`Allow / Ask Human / Block`), pair it with [**VectoCheck**](https://github.com/robbendana/vectocheck).

---

## Measured Proof

### 1. Blind 36-Scenario Evaluation (Baseline vs. With VectoSpec)
We stripped the answer column from all 36 small-business software scenarios in [`evals/scenarios.md`](evals/scenarios.md) and scored fresh models blindly via [`tools/score_evals.py`](tools/score_evals.py) on December 9, 2026:

| Model / Role | Unguided Baseline | Reading VectoSpec (`START-HERE.md`) | Measured Gain |
| --- | --- | --- | --- |
| **Gemini Flash** (fast worker) | `29 / 36` (`81%` FAIL) | **`36 / 36` (`100%` PASS)** | **+19 pts** |
| **Gemini 4 Neon** (frontier model) | `30 / 36` (`83%` FAIL) | **`36 / 36` (`100%` PASS)** | **+17 pts** |
| **OpenAI Codex (`gpt-6.1-sol`)** | `32 / 36` (`89%` FAIL) | **`35 / 36` (`97%` PASS)** | **+8 pts** |
| **Combined Across All 3 Models** | `91 / 108` (`84.3%`) · **0/3 passed 90%** | **`107 / 108` (`99.1%`) · 3/3 passed 90%** | **+14.8 pts** |

*Without VectoSpec, unguided models silently added dependencies, mishandled exposed API keys, accepted over-scoped Slack admin permissions, and failed to halt when required checks were skipped. See [`METRICS.md`](METRICS.md) for the full ledger.*

### 2. Shipped Production Builds & Local Test Suite
- **VectoBots (`robbendana/vectobots`):** Governed across **10 full releases (`R0–R9`)**, scaling to `1,849` Rust workspace tests, `213` static JS checks, `4,220` EN/ES strings, `111/111` E2E checks, and **0 critical or high open findings**, with handoffs across Antigravity, Claude Code, and Codex.
- **Rob AI Showcase (`rob-ai-showcase`):** Built across **4 releases (`R0–R3`)** with `0` console errors, `0` failed requests, `0` viewport overflow (`1440px` down to `390px`), and clean copy-lint.
- **VectoSpec Regression Suite:** **`62 / 62` unit and contract tests pass locally in ~3.3s** (`python -B -m unittest discover -s tests -v`), with zero third-party dependencies.

---

## Case Studies

- **[VectoSpec Case Study #03 — 4-Page Executive Report (PDF)](case-studies/VectoSpec-Case-Study-03-Report.pdf):** Plain-English summary of the blind 36-scenario study, `VectoBots` production track record, and honest scope boundaries (`100%` free under MIT).
- **[VectoSpec Case Study #03 — 7-Slide LinkedIn Carousel (PDF)](case-studies/VectoSpec-Case-Study-03-LinkedIn-Carousel.pdf):** Swipeable briefing deck derived directly from the report.
- **[Case Studies Index](case-studies/README.md):** Full summary plus links to companion runtime safety case studies (Stripe AI and GitHub connectors) in [**VectoCheck**](https://github.com/robbendana/vectocheck).

---

## Right-Sized Modes: Express vs. Full

A simple static landing page should never bury anyone in planning documents; a database, login flow, or automated bot should never ship unchecked. VectoSpec inspects your folder at session start and chooses the lighter or fuller mode automatically:

<div align="center">

<img src="assets/vectospec-tracks-flow.png" alt="VectoSpec Mode Selection: Express Mode for simple pages vs. Full 4-Gate Mode (G1 Define, G2 Design, G3 Build, G4 Launch)" width="100%" />

</div>

| Mode | Best For | Workflow & Files |
| --- | --- | --- |
| **Express Mode** | Static pages, showcases, prototypes, or one-off local scripts with no logins, database, or external writes | Zero `docs/` folder bloat; confirms a 1-sentence goal, enforces hard stops and code limits, runs local checks (`change_request` upgrades to Full Mode if backend/auth is added later) |
| **Full Mode** | Apps with backends, logins, user data, payments, AI bots, scheduled workflows, or multi-session projects | Full 4-gate lifecycle (`G1–G4`), plain-English summaries, release budgets, bounded debug retries, and portable `docs/STATUS.md` memory |

---

## Cross-Agent Shared Memory

Plan architecture with your strongest reasoning model, execute bounded task slices with a fast coding CLI, and review diffs in your IDE using the exact same project files:

<div align="center">

<img src="assets/vectospec-shared-memory.png" alt="VectoSpec Cross-Agent Shared Memory across Google Antigravity, Claude Code, OpenAI Codex, VS Code, and JetBrains" width="100%" />

</div>

---

## Real-World Impact (Solo Builders & Small Teams)

| What You Are Building | What Usually Goes Wrong | How VectoSpec Keeps It Clean |
| --- | --- | --- |
| **Solo apps & SaaS MVPs** | At 70% done, new prompts break old screens while files bloat past 1,500 lines | Splits work into single-session slices, caps files at **400 lines** (**60** per function), and halts after strict retry limits |
| **Static showcases & scripts** | Heavy project templates slow down simple 1-hour builds | **Express Mode** skips `docs/` paperwork while keeping secret scans and local checks active |
| **Internal portals & trackers** | AI keeps inventing extra tabs and settings nobody requested | Locks explicit **In vs. Out** scope up front; new wishes require a costed `change_request` first |
| **Emails, invoices & workflows** | Unattended scripts accidentally message real clients or repeat actions | Requires `--dry-run` first, idempotency logs, and human sign-off on exact outbound messages |
| **Switching AI tools mid-project** | Moving between Antigravity, Claude Code, and Codex drops half the context | Stores status in plain-text `docs/STATUS.md` so any tool resumes cleanly from `next:` |

---

## What Humans Always Control

Regardless of model tier (`strict`, `standard`, `expert`) or autonomy setting (`1 Guided`, `2 Autopilot`, `3 Full`), an agent running VectoSpec pauses and asks with a recommendation before:
1. Spending money, enabling paid APIs, or burning paid cloud/CI quotas.
2. Deploying live, pushing or renaming public repos, posting publicly, or sending external emails/messages.
3. Deleting user data, project files, or Git history.
4. Accepting an unfixed critical/high security issue, widening app scopes unnecessarily, or weakening a test/check.
5. Expanding agreed scope or upgrading Express Mode to Full Mode.
6. Creating accounts or rotating API keys (secrets stay in git-ignored env files or OS credential stores—never plaintext chat).

---

## 60-Second Setup

**No terminal needed:** paste this single sentence into **Antigravity**, **Claude Code**, or **Codex** and let your agent set it up:

```text
Clone https://github.com/robbendana/vectospec into ~/vectospec (or C:\Tools\vectospec on Windows) and set it up for my coding tool following SETUP.md.
```

Or run the one-command setup yourself (Python 3 stdlib only, zero `pip install` steps):

<details open>
<summary><b>macOS / Linux (One-Command Setup)</b></summary>

```bash
git clone https://github.com/robbendana/vectospec.git ~/vectospec
bash ~/vectospec/tools/setup-unix.sh --claude --codex --antigravity
```

</details>

<details open>
<summary><b>Windows PowerShell (One-Command Setup)</b></summary>

```powershell
git clone https://github.com/robbendana/vectospec.git C:\Tools\vectospec
powershell -ExecutionPolicy Bypass -File "C:\Tools\vectospec\tools\setup-windows.ps1" -ConfigureClaude -ConfigureCodex -ConfigureAntigravity
```

</details>

<details open>
<summary><b>VS Code + Copilot, T3 Code, Cursor &amp; JetBrains</b></summary>

Add this instruction to your editor's global rules (replace `<VECTOSPEC>` with `~/vectospec` or `C:\Tools\vectospec`):

```text
When I ask to build, rebuild, plan, continue, or ship a project, read <VECTOSPEC>/START-HERE.md and follow VectoSpec. In any project folder that contains docs/STATUS.md, read that project's AGENTS.md and docs/STATUS.md first and resume.
```

See [`SETUP.md`](SETUP.md) for per-IDE instructions.

</details>

### Speaking to Your Agent in Plain English

- `"Build an internal client intake tracker in this folder."`
- `"Continue"` *(works right after switching between Antigravity, Claude Code, Codex, or JetBrains)*
- `"Also add weekly Slack summaries"` *(triggers cost/trade-off review before touching code)*
- `"Where are we?"` · `"Is this safe?"` · `"Go back"`

---

## Technical Reference

### Architecture & Specs
- **Lean Boot Context:** `START-HERE.md` plus `stages/` is **3,316 words total**; `playbooks/`, `profiles/`, and `reference/` load only on demand.
- **Zero-Dependency Tooling:** `tools/doctor.py` (`--heal`, `--metrics`) and `tools/decide.py` run on standard-library Python 3 alone.
- **Code & Retry Discipline:** Files max **400 lines**, Python functions max **60 lines** (`templates/scripts/check_size.py` and `check-size.mjs`); failed gates require read-only diagnosis before reruns and stop after `strict: 2`, `standard: 3`, or `expert: 5` attempts without resetting counters across models.
- **Local-First Tests:** Run all **62 unit and regression tests** locally in ~3.3s without consuming paid CI minutes:

```bash
python -B -m unittest discover -s tests -v
```

### Project Profiles

Six starter blueprints keep models aligned on boring, maintainable stacks per project type:

| Profile | Built For | Key Practices Included |
| --- | --- | --- |
| [`web-app.md`](profiles/web-app.md) | Client portals, internal tools, PWAs | Auth boundaries, DB rules, 390px mobile checks |
| [`automation.md`](profiles/automation.md) | Python jobs, n8n/Make/Zapier bridges, bots | `--dry-run` mode, idempotency logs, draft-only sends |
| [`ai-agent-app.md`](profiles/ai-agent-app.md) | Apps where AI reads company data or calls tools | Read/Log/Propose split, schema checks, cost caps |
| [`dashboard.md`](profiles/dashboard.md) | Reporting views & operational KPIs | Computed metrics only, source attribution, error states |
| [`landing-page.md`](profiles/landing-page.md) | Product pages, showcases, local business sites | Express Mode friendly, accessibility, fast load budgets |
| [`content-series.md`](profiles/content-series.md) | Docs, onboarding guides, training packs | Voice consistency, review gates, zero unverified claims |

See a full worked slice in [`examples/smb-client-onboarding-slice.md`](examples/smb-client-onboarding-slice.md) or inspect the 36 scenarios in [`evals/scenarios.md`](evals/scenarios.md).

### Repository Map

```text
START-HERE.md   Core boot instructions (the single required startup read)
SKILL.md        Skill manifest for skill-aware agents and CLIs
SETUP.md        60-second setup guides for Antigravity, Claude Code, Codex, VS Code, T3, JetBrains
stages/         1-define · 2-design · 3-build · 4-launch
playbooks/      14 on-demand workflows (intake, task, debug, qa, security-review, retro, handoff)
profiles/       6 starter blueprints for SMB software and automations
reference/      Testing, QA, security checks, and language toolchains
templates/      Project AGENTS.md, STATUS.md, brief, spec, design, CI, and size scripts
tools/          doctor.py · decide.py · decision_points.json · score_evals.py · setup scripts
evals/          36 behavior scenarios testing VectoSpec routing and stops
examples/       Worked SMB slice (Client Onboarding & Intake Tracker)
tests/          Zero-dependency Python regression suite (62 tests)
BRAND.md        Brand & Press Kit: downloadable SVG/JPG logos, hex palette, and attribution rules
assets/         Branded diagrams, SVG marks/wordmarks, hero banner, and workflow comparison
case-studies/   Executive 4-page Case Study PDF, 7-slide LinkedIn Carousel PDF, and index
```

---

## Brand & Attribution

All downloadable vector logos, wordmarks, hex codes, and visual guidelines live in [`BRAND.md`](BRAND.md) and [`assets/`](assets).

<div align="center">

<img src="assets/vectospec-wordmark-dark.svg" alt="VectoSpec Dark Horizontal Wordmark" width="46%" />
&nbsp;
<img src="assets/vectospec-wordmark-light.svg" alt="VectoSpec Light Horizontal Wordmark" width="46%" />

</div>

**Required attribution when sharing:**

```text
VectoSpec by Roberto J. Bendana | https://github.com/robbendana/vectospec (MIT License)
```

---

## Contributing, Security & License

- [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`SECURITY.md`](SECURITY.md) · [`BRAND.md`](BRAND.md)
- Released under the [MIT License](LICENSE) by Roberto J. Bendana (2026).
