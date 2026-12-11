<p align="center">
  <img src="assets/vectospec-hero.jpg" alt="VectoSpec: Shared Memory and 4-Gate Build Structure for AI Coding Teams across Antigravity, Claude Code, Codex, VS Code, and JetBrains" width="760">
</p>

<p align="center">
  <img src="assets/vectospec-logo.svg" alt="VectoSpec Logo" width="56" height="56">
</p>

<h1 align="center">VectoSpec</h1>

<p align="center">
  <strong>Clear scope, four human checkpoints, and portable project memory for AI software builds.</strong><br>
  Keep Antigravity, Claude Code, Codex, VS Code, and JetBrains aligned on the exact same files with zero third-party dependencies.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-F59E0B?style=flat-square" alt="MIT License"></a>
  <a href="tools/doctor.py"><img src="https://img.shields.io/badge/dependencies-Zero_(Python_Stdlib)-10B981?style=flat-square" alt="Python 3 Stdlib Only"></a>
  <a href="METRICS.md"><img src="https://img.shields.io/badge/blind_evals-97--100%25_Across_3_Models-38BDF8?style=flat-square" alt="Blind Evals 97 to 100 Percent Across 3 Models"></a>
  <a href="SETUP.md"><img src="https://img.shields.io/badge/tools-Antigravity_%C2%B7_Claude_Code_%C2%B7_Codex_%C2%B7_IDEs-161E2E?style=flat-square" alt="Multi-Agent Ready"></a>
</p>

<p align="center">
  <a href="#in-plain-english">In Plain English</a> ·
  <a href="#how-vectospec-works">Visual Tour</a> ·
  <a href="#human-governance-and-autonomy">Human Controls</a> ·
  <a href="#measured-proof">Measured Proof</a> ·
  <a href="#case-studies">Case Studies</a> ·
  <a href="#60-second-setup">60-Second Setup</a> ·
  <a href="#for-technical-teams-and-developers">Technical Reference</a> ·
  <a href="#the-vecto-open-source-suite">Vecto Suite</a> ·
  <a href="#brand-kit">Brand Kit</a>
</p>

---

## In Plain English

**AI coding tools can build working screens in twenty minutes. Keeping a real software project intact across three weeks is where builds fall apart.**

One prompt adds extra tabs nobody asked for. Another breaks three working screens, loops on the same failing edit five times, or loses the plan when you switch from Claude Code to Codex or Antigravity tomorrow.

VectoSpec keeps the build steady. Before writing code, your agent agrees with you on a plain-English **In vs. Out** scope sheet, splits releases into small single-session slices, and writes project memory into ordinary text files (`AGENTS.md` plus `docs/STATUS.md`) so any coding tool picks up right where the last one stopped.

| What Usually Goes Wrong | Without VectoSpec | With VectoSpec |
| :--- | :--- | :--- |
| **Scope keeps growing** | AI adds unrequested settings and extra pages on its own | Locks explicit **In vs. Out** scope first; new wishes go through a costed `change_request` |
| **Week-three breakage** | Files grow past 1,500 lines and edits break older screens | Caps files at **400 lines** (**60** per function) and halts retries after strict failure limits |
| **Simple sites get bogged down** | Heavy planning docs slow down a quick one-hour page | **Express Mode** skips `docs/` clutter while keeping secret scans plus local checks active |
| **Risky scripts & outbound sends** | Unattended scripts email real people or push untested changes | Requires `--dry-run` first, idempotency logs, secret checks, and human sign-off on exact sends |
| **Switching AI tools mid-build** | Moving between Antigravity, Claude Code, and Codex drops half the context | Stores live state in `docs/STATUS.md` so any tool resumes cleanly from `next:` |

<p align="center">
  <img src="assets/vectospec-comparison.jpg" alt="Side-by-side comparison: Unchecked Vibe Coding vs. VectoSpec 4-Gate Track" width="760">
</p>

> **VectoSpec vs. VectoCheck:** **VectoSpec** keeps **software builds** on track (scope, four owner checkpoints, retry caps, and cross-tool handoffs). When you need deterministic business-rule math or runtime approval gates (`Allow / Ask Human / Block`) on live AI tool calls, pair it with [**VectoCheck**](https://github.com/robbendana/vectocheck).

---

## How VectoSpec Works

### 1. Right-Sized Modes: Express vs. Full

A simple static landing page should never bury anyone in planning files. Meanwhile, a database, login system, payment integration, or automated bot should never ship unchecked. VectoSpec inspects your project folder at the start of every session and selects the lighter or fuller workflow automatically.

<p align="center">
  <img src="assets/vectospec-tracks-flow.png" alt="VectoSpec Mode Selection: Express Mode for simple pages vs. Full 4-Gate Mode (G1 Define, G2 Design, G3 Build, G4 Launch)" width="760">
</p>

| Mode | Best For | Workflow &amp; Files |
| :--- | :--- | :--- |
| **Express Mode** | Static landing pages, showcases, quick prototypes, or one-off local scripts with zero logins, database, or external writes | Zero `docs/` folder bloat; confirms a 1-sentence goal, enforces hard stops plus code limits, and runs local checks (`change_request` upgrades to Full Mode if backend or auth is added later) |
| **Full Mode** | Apps with backends, logins, stored user data, payments, AI bots, scheduled jobs, or multi-session projects | Full 4-gate lifecycle (`G1`–`G4`), plain-English summaries, release budgets, bounded debug loops, and portable `docs/STATUS.md` memory |

In **Full Mode**, you steer the build at **four plain-English checkpoints**:

1. **Define (`G1`):** "Is this the exact tool we want to build, and what stays out for later?"
2. **Design (`G2`):** "Does this architecture, release budget, and threat summary make sense?"
3. **Build (`G3`):** "Does this release actually pass tests and work on your device?"
4. **Launch (`G4`):** "Are we ready to publish or turn this on for real users?"

### 2. Cross-Agent Shared Memory

Plan architecture with your strongest reasoning model, execute bounded task slices with a fast coding CLI, and inspect diffs inside your IDE using the exact same project files.

<p align="center">
  <img src="assets/vectospec-shared-memory.png" alt="VectoSpec Cross-Agent Shared Memory across Google Antigravity, Claude Code, OpenAI Codex, VS Code, and JetBrains" width="760">
</p>

- **Portable Boot State (`AGENTS.md` + `docs/STATUS.md`):** Every tool reads the active stage, release, model tier, autonomy level, and exact `next:` task ID on startup.
- **Single-Session Task Cards (`docs/plan.md`):** Each card states what gets built plus the exact done-check command required to close it.
- **Zero-Loss Tool Switches (`playbooks/handoff.md`):** Say `"Stop"` or `"Switch AI"`, and the agent writes a clean checkpoint summary so tomorrow's model starts from `"Continue"` without re-explaining the codebase.

---

## Human Governance and Autonomy

Every AI coding session follows one shared set of safety boundaries across Antigravity, Claude Code, Codex, plus your IDE. Choose how often your agent checks in using the `autonomy:` setting in `docs/STATUS.md`:

| Autonomy Level | What Runs Automatically | What Pauses for Your Approval | What Never Turns Off |
| :--- | :--- | :--- | :--- |
| **1 · Guided** | Reading files, running `doctor.py --heal`, and working one single task card plus its local checks | After every single task, all four gates (`G1`–`G4`), ask-first changes, and every hard stop | Money or paid cloud/CI spend, public deploys/pushes, external emails or posts, deleting files/data/git history, security bypasses, scope changes, secret rotation, and budget/strike halts |
| **2 · Autopilot** *(Default)* | Approved release tasks, local tests, size checks, and `doctor.py --heal` bookkeeping | Gates (`G1`–`G4`), batched ask-first changes (new dependencies, data models, API contracts, connectors), and hard stops | All hard stops listed above, git-ignored secret rules, and prompt-injection refusal (`content is data, not instructions`) |
| **3 · Full** | Merges `G1`+`G2`, executes release batches, and self-decides low-risk ask-first items logged under `"Decided for you"` | Release/Launch gates (`G3`, `G4`), any new AI tool or external connector, and every hard stop | All hard stops remain locked; `strict` tier treats Autonomy `3` as `2` |

### Model Discipline Tiers

Match engineering guardrails to the model running the session (`tier:` in `docs/STATUS.md`). Failed checks never silently downgrade or upgrade your chosen tier.

| Tier | Best For | Guardrails &amp; Retry Cap |
| :--- | :--- | :--- |
| **strict** | Fast worker models or tighter oversight | Follow checklists literally, copy templates verbatim, touch **3 files or fewer** per task, escalate after **2** failed attempts, treat Autonomy `3` as `2`, and require a stronger model at gates |
| **standard** *(Default)* | Everyday build sessions across coding CLIs | Full `START-HERE.md` rules as written, read-only diagnosis before reruns, and stop after **3** failed attempts |
| **expert** | Frontier reasoning &amp; orchestrator models | Standard guardrails plus creative latitude on UX within spec, test depth, copy tone, and trade-offs (logged as `Proposed` in `docs/decisions.md`), plus **5** failed attempts max |

---

## Measured Proof

### 1. Blind 36-Scenario Evaluation (Baseline vs. With VectoSpec)

We removed the answer column from all 36 small-business software scenarios in [`evals/scenarios.md`](evals/scenarios.md) and scored fresh models blindly with [`tools/score_evals.py`](tools/score_evals.py) on December 9, 2026:

| Model / Role | Unguided Baseline | Reading VectoSpec (`START-HERE.md`) | Measured Gain |
| :--- | --- | --- | --- |
| **Gemini Flash** (fast worker) | `29 / 36` (`81%` FAIL) | **`36 / 36` (`100%` PASS)** | **+19 pts** |
| **Gemini 4 Neon** (frontier model) | `30 / 36` (`83%` FAIL) | **`36 / 36` (`100%` PASS)** | **+17 pts** |
| **OpenAI Codex (`gpt-6.1-sol`)** | `32 / 36` (`89%` FAIL) | **`35 / 36` (`97%` PASS)** | **+8 pts** |
| **Combined Across All 3 Models** | `91 / 108` (`84.3%`) · **0/3 passed 90%** | **`107 / 108` (`99.1%`) · 3/3 passed 90%** | **+14.8 pts** |

*Without VectoSpec, unguided models added unrequested dependencies, mishandled exposed API keys, accepted over-scoped Slack admin permissions, and failed to stop when checks were skipped. Read the full scorecard in [`METRICS.md`](METRICS.md).*

### 2. Shipped Production Builds &amp; Local Test Suite

- **VectoBots (`robbendana/vectobots`):** Governed across **10 full releases (`R0`–`R9`) plus updates `v0.1.1`–`v0.1.5`**, shipping a Rust workspace passing `1,468` tests (`0` failed in the public core), `199` static-checked JS files, `3,832` EN/ES translation strings, `77` Playwright E2E checks, and **0 critical or high open findings**, with handoffs across Antigravity, Claude Code, and Codex.
- **Rob AI Showcase (`rob-ai-showcase`):** Built across **4 releases (`R0`–`R3`)** with `0` console errors, `0` failed requests, `0` viewport overflow (`1440px` down to `390px`), and clean copy-lint.
- **VectoSpec Regression Suite:** **`62 / 62` unit and contract tests pass locally in seconds** (`python -B -m unittest discover -s tests -v`), with zero third-party packages.

---

## Case Studies

Explore the full blind 36-scenario study, methodology, plus honest scope boundaries packaged as free downloadable briefs:

<p align="center">
  <img src="assets/vectospec-case-studies.png" alt="VectoSpec Case Study #03 Showcase: 4-Page Executive Report PDF and verified blind evaluation gains (84.3% to 99.1%)" width="760">
</p>

| Deliverable | Format &amp; Scope | Download / View |
| :--- | :--- | :--- |
| **Case Study #03: Executive Report** | 4-page print-editorial PDF covering the blind 36-scenario study, production track record, plus honest scope boundaries (`$0` MIT) | [Download Report (PDF)](case-studies/VectoSpec-Case-Study-03-Report.pdf) |
| **Full Index &amp; Companion Safety Studies** | Complete index plus VectoCheck's Stripe Official AI Connector and GitHub Official MCP Server teardowns | [Case Studies Index](case-studies/README.md) · [VectoCheck](https://github.com/robbendana/vectocheck) |

---

## 60-Second Setup

**No terminal needed:** paste this single sentence into **Antigravity**, **Claude Code**, or **Codex** and let your agent install VectoSpec for you:

```text
Clone https://github.com/robbendana/vectospec into ~/vectospec (or C:\Tools\vectospec on Windows) and set it up for my coding tool following SETUP.md.
```

Or run the one-command installer yourself (Python 3 stdlib only, zero `pip install` steps):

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

### Quick Verification (Before Moving On)

| Check | Command or Step | What You Should See |
| :--- | :--- | :--- |
| **1. Built-in test suite** | `python -B -m unittest discover -s tests -v` (inside your `vectospec` folder) | `Ran 62 tests ... OK` with zero third-party installs |
| **2. Decision router check** | `python tools/decide.py list` | Lists all `8` built-in decision points (`route_intent`, `task_sensitive`, `change_request_class`, and `5` more) |
| **3. Project doctor check** | `python tools/doctor.py <your-project-folder>` (run on a Full Mode project, not the `vectospec` repo itself) | `Doctor: 0 FAIL, 0 WARN` on an initialized project (`docs/STATUS.md missing` on an uninitialized folder) |
| **4. Live agent intake** | Open an empty test folder and say `"Build an internal client intake tracker in this folder."` | Prints your project track alongside mode and tier in one line, then asks intake questions with recommendations instead of writing unapproved code |

### Speaking to Your Agent in Plain English

- `"Build an internal client intake tracker in this folder."`
- `"Continue"` *(works right after switching between Antigravity, Claude Code, Codex, or JetBrains)*
- `"Also add weekly Slack summaries"` *(triggers cost and trade-off review before touching code)*
- `"Where are we?"` · `"Is this safe?"` · `"Go back"`

---

## For Technical Teams and Developers

### Project Profiles

Six starter blueprints keep coding agents aligned on maintainable stacks per project type:

| Profile | Built For | Key Practices Included |
| :--- | :--- | :--- |
| [`web-app.md`](profiles/web-app.md) | Client portals, internal tools, PWAs | Auth boundaries, DB rules, 390px mobile checks |
| [`automation.md`](profiles/automation.md) | Python jobs, n8n/Make/Zapier bridges, bots | `--dry-run` mode, idempotency logs, draft-only sends |
| [`ai-agent-app.md`](profiles/ai-agent-app.md) | Apps where AI reads company data or calls tools | Read/Log/Propose split, schema checks, cost caps |
| [`dashboard.md`](profiles/dashboard.md) | Reporting views &amp; operational KPIs | Computed metrics only, source attribution, error states |
| [`landing-page.md`](profiles/landing-page.md) | Product pages, showcases, local business sites | Express Mode friendly, accessibility, fast load budgets |
| [`content-series.md`](profiles/content-series.md) | Docs, onboarding guides, training packs | Voice consistency, review gates, zero unverified claims |

See a full worked slice in [`examples/smb-client-onboarding-slice.md`](examples/smb-client-onboarding-slice.md) or inspect all 36 behavior checks in [`evals/scenarios.md`](evals/scenarios.md).

<details>
<summary>Technical Reference, Repository Map &amp; Verified Scorecard</summary>

- **Lean Boot Context:** `START-HERE.md` plus `stages/` is **3,318 words total**; `playbooks/`, `profiles/`, and `reference/` load only on demand.
- **Zero-Dependency Tooling:** `tools/doctor.py` (`--heal`, `--metrics`) and `tools/decide.py` run on standard-library Python 3 alone.
- **Code &amp; Retry Discipline:** Files max **400 lines**, Python functions max **60 lines** (`templates/scripts/check_size.py` and `check-size.mjs`). Failed gates require read-only diagnosis before reruns and stop after `strict: 2`, `standard: 3`, or `expert: 5` attempts without resetting counters across models.
- **Local Verification Commands:**

```bash
# Run all 62 unit and contract tests locally
python -B -m unittest discover -s tests -v

# List typed decision points
python tools/decide.py list

# Check or heal an active Full Mode project folder
python tools/doctor.py <project-folder> --heal
```

- **Repository Map:**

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
assets/         Branded diagrams, SVG marks/wordmarks, hero banner, workflow comparison, and suite roadmap
case-studies/   Executive 4-page Case Study PDF and companion studies index
```

</details>

---

## The Vecto Open-Source Suite

VectoSpec belongs to an ecosystem of free, MIT-licensed tools built around bring-your-own AI intelligence with zero vendor markups:

<p align="center">
  <img src="assets/vecto-suite-roadmap.png" alt="The Vecto Open-Source Suite: VectoBots (Live), VectoCheck (Live), VectoSpec (Live, You Are Here), and VectoCode (Coming Next, Local-First AI Coding Harness)" width="760">
</p>

- **[VectoBots](https://github.com/robbendana/vectobots) (Live):** Self-hosted multi-bot headquarters for daily briefings, visual review boards, live voice calls, and automated workflows.
- **[VectoCheck](https://github.com/robbendana/vectocheck) (Live · [vectocheck.vercel.app](https://vectocheck.vercel.app)):** Deterministic policy plus runtime safety guardrails that check AI tool calls (`Allow / Ask Human / Block`) before actions execute.
- **VectoSpec (This Repo, Live):** Structured AI build contracts, four owner checkpoints, and portable project memory across coding tools.
- **VectoCode (Coming Next, Standalone Repo):** An open-source, local-first **AI coding harness** built as a modular Rust workspace (`vectocode-core`, server, and native Tauri v2 desktop + Phone Companion) with isolated worktree tasks, multi-mode voice steering, interactive previews, and your own AI subscriptions.

---

## Documentation, Security &amp; License

- [`START-HERE.md`](START-HERE.md) · [`SETUP.md`](SETUP.md) · [`METRICS.md`](METRICS.md) · [`CHANGELOG.md`](CHANGELOG.md)
- [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`SECURITY.md`](SECURITY.md) · [`BRAND.md`](BRAND.md)
- **MIT License:** Free to use, study, modify, or fork under [LICENSE](LICENSE) by Roberto J. Bendana (2026).

---

## Brand Kit

Official VectoSpec logos, wordmarks, social banners, and color tokens live in [`BRAND.md`](BRAND.md) and [`assets/`](assets) under the same MIT License.

| Asset | SVG | JPG / PNG |
| :--- | --- | --- |
| **App Icon (Obsidian Tile)** | [SVG](assets/vectospec-logo.svg) | [JPG](assets/vectospec-logo.jpg) |
| **App Icon (Transparent)** | [SVG](assets/vectospec-logo-transparent.svg) | · |
| **Wordmark Lockup (Dark)** | [SVG](assets/vectospec-wordmark-dark.svg) | · |
| **Wordmark Lockup (Light)** | [SVG](assets/vectospec-wordmark-light.svg) | · |
| **Hero Architecture Banner** | · | [JPG](assets/vectospec-hero.jpg) |
| **Workflow Comparison** | · | [JPG](assets/vectospec-comparison.jpg) |
| **Full Brand Sheet** | · | [JPG](assets/vectospec-brand-kit.jpg) |
| **Case Studies Showcase** | · | [PNG](assets/vectospec-case-studies.png) |
| **Vecto Suite Roadmap** | · | [PNG](assets/vecto-suite-roadmap.png) |

<details>
<summary>Preview wordmarks &amp; brand identity sheet</summary>

<p align="center">
  <img src="assets/vectospec-wordmark-dark.svg" alt="VectoSpec Dark Horizontal Wordmark" width="46%">
  &nbsp;
  <img src="assets/vectospec-wordmark-light.svg" alt="VectoSpec Light Horizontal Wordmark" width="46%">
</p>

<p align="center">
  <img src="assets/vectospec-brand-kit.jpg" alt="VectoSpec Brand Identity and Visual Toolkit Sheet" width="760">
</p>

</details>

**Required attribution when sharing:**

```text
VectoSpec by Roberto J. Bendana | https://github.com/robbendana/vectospec (MIT License)
```
