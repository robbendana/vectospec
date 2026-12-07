<div align="center">

<img src="assets/vectospec-hero.jpg" alt="VectoSpec: Guardrails and Shared Memory for AI Coding Teams across Antigravity, Claude Code, Codex, VS Code, and JetBrains" width="100%" />

<br />

<img src="assets/vectospec-logo.svg" alt="VectoSpec Logo" width="56" height="56" />

# VectoSpec

**Simple guardrails that keep AI coding tools on budget, on scope, and ready to launch.**

<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge" alt="License: MIT" /></a>
<a href="tools/doctor.py"><img src="https://img.shields.io/badge/Dependencies-Zero_(Python_Stdlib)-10B981?style=for-the-badge" alt="Python 3 Stdlib Only" /></a>
<a href="evals/scenarios.md"><img src="https://img.shields.io/badge/Behavior_Evals-36_Scenarios-38BDF8?style=for-the-badge" alt="Behavior Evals" /></a>
<a href="SETUP.md"><img src="https://img.shields.io/badge/Tools-Antigravity_%C2%B7_Claude_Code_%C2%B7_Codex_%C2%B7_VS_Code_%C2%B7_JetBrains-161E2E?style=for-the-badge" alt="Multi-Agent Ready" /></a>

[In Plain English](#in-plain-english) · [Real-World Impact](#real-world-impact-vibecoders--teams) · [How It Works](#how-vectospec-works) · [Hard Stops](#what-humans-always-control) · [60-Second Setup](#60-second-setup) · [Technical Reference](#technical-reference)

</div>

---

## In Plain English

**Whether you are a solo builder vibe-coding your first app or running a small company team, you do not need to read code to hit the same wall with AI builders.**

AI coding tools can build a working screen in twenty minutes today. Keeping a real project intact across three weeks is where builders get burned. One prompt adds features nobody asked for. Another breaks three working screens, or saves a secret key in the wrong spot. Then you switch AI tools tomorrow, and half the plan vanishes inside yesterday's chat window.

**VectoSpec puts clear rails underneath the AI tools you already use.** Before writing code, the AI interviews you in plain English and locks down a one-page **In vs. Out** scope agreement. As work moves forward, all progress lives in ordinary text files inside your project folder, so switching between **Antigravity**, **Claude Code**, **Codex**, **VS Code**, or **JetBrains** feels effortless.

Instead of babysitting every line of code, you approve work at **four clear checkpoints**:
1. **Define:** "Is this the exact tool we want to build, and what stays out for later?"
2. **Design:** "Does this plan, budget, and safety model make sense?"
3. **Build:** "Does this release work on a real phone or laptop after automated tests?"
4. **Launch:** "Are we ready to turn this on for real users or clients?"

<div align="center">

<img src="assets/vectospec-comparison.jpg" alt="Comparison between Unchecked Vibe Coding and the VectoSpec 4-Gate Track" width="100%" />

</div>

---

## Real-World Impact (Vibecoders & Teams)

| What You Are Building | What Usually Goes Wrong | How VectoSpec Protects You |
| --- | --- | --- |
| **Solo vibe-coded apps & SaaS MVPs** | At 70% done, each new prompt breaks two older features while single files bloat past 1,500 lines and logins feel risky | Splits work into small tested slices while capping files at 400 lines and running security checks before launch |
| **Weekend prototypes & landing pages** | Heavy frameworks slow you down, while raw prompting skips checks and leaks keys | **Express Track** skips multi-file paperwork while keeping safety hard stops and local verification |
| **Internal client portals & trackers** | AI keeps adding extra tabs and half-finished settings nobody requested | Locks an explicit **In** and **Out** list up front; every new idea is costed before code changes |
| **Client emails, invoices & CRM automations** | A scheduled script accidentally emails real clients or fires duplicate entries | Enforces `--dry-run` testing plus duplicate guards, keeping external sends as drafts until a human signs off |
| **Multi-tool or multi-person builds** | Switching from Claude Code to Codex or Antigravity breaks conventions and loses progress | Stores project status in plain text (`docs/STATUS.md`), letting any AI resume from `next:` |
| **Passwords, API keys & customer data** | `.env` secrets get committed to Git or exposed by hidden prompt injections | Fails closed if `.env` files are unignored; treats uploaded CSVs and emails strictly as data |

---

## How VectoSpec Works

### 1. Express Track vs. Full Track

A simple company landing page should never bury anyone in planning documents. A customer database or billing automation should never ship without a safety review. VectoSpec checks what you asked for at the start of every session and picks the lighter or fuller path automatically:

```mermaid
flowchart TD
    Start["New Request or Existing Folder"] --> Check{"Needs backend, logins, data, or bots?"}
    Check -->|"No: landing page or simple script"| Express["Express Track: 1-line goal + safety checks"]
    Check -->|"Yes: real app, bot, or automation"| G1["1. Define · Gate G1"]
    G1 --> G2["2. Design & Safety · Gate G2"]
    G2 --> G3["3. Build & Test Locally · Gate G3"]
    G3 --> G4["4. Audit & Launch · Gate G4"]
```

| Track | Best For | What You Get |
| --- | --- | --- |
| **Express Track** | Static pages, showcases, prototypes, or one-off local scripts with no logins or database | Zero `docs/` folder overhead while keeping hard safety stops, secret protection, and local verification |
| **Full Track** | Client portals, internal apps, databases, logins, AI bots, or scheduled business workflows | The full 4-gate build flow with plain-English summaries, release budgets, and `docs/STATUS.md` memory |

### 2. Cross-Agent Shared Memory

Plan architecture with your strongest reasoning model, run long implementation loops in a high-allowance terminal CLI, and review pull requests in your desktop IDE using the exact same project files:

```mermaid
flowchart LR
    subgraph Tools ["Your Team's AI Tools"]
        T1["Antigravity · Claude Code"]
        T2["Codex · VS Code · JetBrains"]
    end
    Tools --> State["Shared Files: AGENTS.md + docs/STATUS.md"]
    State --> Doc["doctor.py --heal (Health & Secrets)"]
    State --> Dec["decide.py (Policy & Audit Log)"]
```

---

## What Humans Always Control

Regardless of model tier or autonomy setting (`1 Guided`, `2 Autopilot`, `3 Full`), an agent running VectoSpec pauses and asks with a clear recommendation before:
1. Spending money, enabling paid APIs, or burning paid cloud quotas.
2. Sending external emails or client messages, posting publicly, renaming public repos, or deploying live.
3. Deleting user data, files, or Git history.
4. Accepting an unfixed critical or high security issue, or widening connected-app permissions beyond need.
5. Expanding agreed scope or upgrading Express Track to Full Track.
6. Creating accounts or rotating API keys (secrets are never pasted into chat).

---

## 60-Second Setup

**No terminal needed:** paste this single sentence into **Antigravity**, **Claude Code**, or **Codex** and let your agent set it up:

```text
Clone https://github.com/robbendana/vectospec into ~/vectospec (or C:\Tools\vectospec on Windows) and set it up for my coding tool following SETUP.md.
```

Or run the one-line setup yourself below (zero `pip install` steps required).

<details open>
<summary><b>macOS / Linux (One-Command Setup)</b></summary>

```bash
git clone https://github.com/robbendana/vectospec.git ~/vectospec
bash ~/vectospec/tools/setup-unix.sh --claude --codex --antigravity
```

</details>

<details>
<summary><b>Windows PowerShell (One-Command Setup)</b></summary>

```powershell
git clone https://github.com/robbendana/vectospec.git C:\Tools\vectospec
powershell -ExecutionPolicy Bypass -File "C:\Tools\vectospec\tools\setup-windows.ps1" -ConfigureClaude -ConfigureCodex -ConfigureAntigravity
```

</details>

<details>
<summary><b>VS Code + Copilot, T3 Code, Cursor, plus JetBrains</b></summary>

Add this single instruction to your editor's global rules (replace `<VECTOSPEC>` with `~/vectospec` or `C:\Tools\vectospec`):

```text
When I ask to build, rebuild, plan, continue, or ship a project, read <VECTOSPEC>/START-HERE.md and follow VectoSpec. In any project folder that contains docs/STATUS.md, read that project's AGENTS.md and docs/STATUS.md first and resume.
```

See [SETUP.md](SETUP.md) for copy-paste setup instructions per IDE.

</details>

### Speaking to your agent in plain English

Once plugged in, open any project folder and talk normally:
- `"Build an internal client intake tracker in this folder."`
- `"Continue"` (works right after switching between Antigravity, Claude Code, Codex, or JetBrains).
- `"Also add weekly Slack summaries"` (costs the change and checks trade-offs before editing code).
- `"Where are we?"` · `"Is this safe?"` · `"Go back"`.

---

## Technical Reference

### Architecture & Engineering Specs

- **Lean Boot Context:** `START-HERE.md` plus `stages/` sits at **3,316 words total**, keeping startup token usage low while loading `playbooks/`, `profiles/`, and `reference/` on demand.
- **Zero-Dependency Tooling:** `tools/doctor.py` (`--heal`, `--metrics`) and `tools/decide.py` run purely on Python 3 standard library. No third-party packages or external routing APIs required.
- **Enforced Code Hygiene:** Files stay under **400 lines** (`templates/scripts/check_size.py` and `check-size.mjs`); Python functions stay under **60 lines**.
- **Bounded Failure Recovery:** Failed gates require read-only diagnosis before reruns and stop after strict attempt caps (`strict: 2`, `standard: 3`, `expert: 5`) without resetting counters across models or renamed tasks.
- **Local-First CI & Tests:** All **62 unit and regression tests** run locally in under 3 seconds (`-B` skips `.pyc` cache writes), and [.github/workflows/ci.yml](.github/workflows/ci.yml) avoids automatic runs on private repos so paid Actions minutes are preserved.

```bash
python -B -m unittest discover -s tests -v
```

### Project Profiles

Six starter blueprints keep different AI models aligned on one boring, maintainable stack per project type:

| Profile | Built For | Key Guardrails Included |
| --- | --- | --- |
| [`web-app.md`](profiles/web-app.md) | Client portals, internal tools, PWAs | Auth boundaries, database rules, mobile width checks |
| [`automation.md`](profiles/automation.md) | Python jobs, n8n/Make/Zapier bridges, bots | Mandatory `--dry-run` mode, idempotency logs, draft-only sends |
| [`ai-agent-app.md`](profiles/ai-agent-app.md) | Apps where AI reads company data or calls tools | Read/Log/Propose tool split, schema validation, cost caps |
| [`dashboard.md`](profiles/dashboard.md) | Reporting views and operational KPIs | Computed metrics only, source attribution, empty/error states |
| [`landing-page.md`](profiles/landing-page.md) | Product pages, showcases, small business sites | Express Track friendly, accessibility, fast load budgets |
| [`content-series.md`](profiles/content-series.md) | Docs, onboarding guides, training packs | Voice consistency, review gates, zero unverified claims |

Walk through a concrete multi-agent SMB example in [examples/smb-client-onboarding-slice.md](examples/smb-client-onboarding-slice.md), or inspect the **36 behavior eval scenarios** in [evals/scenarios.md](evals/scenarios.md).

### Repository Map

```text
START-HERE.md   Core agent instructions (the single required boot read)
SKILL.md        Skill manifest for skill-aware agents and CLIs
SETUP.md        60-second setup guides for Antigravity, Claude Code, Codex, VS Code, T3, JetBrains
stages/         1-define · 2-design · 3-build · 4-launch
playbooks/      14 on-demand workflows (intake, task, debug, qa, security-review, retro, handoff)
profiles/       6 stack and safety blueprints for real SMB deliverables
reference/      Testing, QA, security gates, and language toolchains
templates/      Standalone project AGENTS.md, STATUS.md, brief, spec, design, CI, size scripts
tools/          doctor.py · decide.py · decision_points.json · score_evals.py · setup scripts
evals/          36 behavior scenarios testing VectoSpec routing and safety stops
examples/       Sample SMB slice (Client Onboarding & Intake Tracker)
tests/          Zero-dependency Python regression suite (62 tests)
BRAND.md        Brand & Press Kit: downloadable logos, hex palette, and attribution rules
assets/         Downloadable SVG/JPG logos, wordmarks, hero banner, and comparison graphics
```

---

## Brand & Press Kit (Share With Attribution)

Sharing **VectoSpec** in an article, video, slide deck, or team showcase? Below is the official brand card along with standalone vector and high-res files ready to download directly. See [BRAND.md](BRAND.md) for full hex codes and layout rules.

<div align="center">

<img src="assets/vectospec-brand-kit.jpg" alt="VectoSpec Brand Identity Visual Card: logo lockups, color palette, and gate UI tokens" width="100%" />

<br />

<img src="assets/vectospec-wordmark-dark.svg" alt="VectoSpec Dark Horizontal Wordmark" width="48%" />
&nbsp;
<img src="assets/vectospec-wordmark-light.svg" alt="VectoSpec Light Horizontal Wordmark" width="48%" />

</div>

| File | Format | Best Use | Download |
| --- | --- | --- | --- |
| App Icon (Obsidian Tile) | Vector SVG | Avatars, favicons, project cards | [`assets/vectospec-logo.svg`](assets/vectospec-logo.svg) |
| App Icon (Transparent) | Vector SVG | Slide overlays, light or dark backgrounds | [`assets/vectospec-logo-transparent.svg`](assets/vectospec-logo-transparent.svg) |
| Wordmark Lockup (Dark) | Vector SVG | Dark presentations, headers, banners | [`assets/vectospec-wordmark-dark.svg`](assets/vectospec-wordmark-dark.svg) |
| Wordmark Lockup (Light) | Vector SVG | Light blogs, Notion pages, white slides | [`assets/vectospec-wordmark-light.svg`](assets/vectospec-wordmark-light.svg) |
| High-Res Square Icon | JPG | Social cards, thumbnails | [`assets/vectospec-logo.jpg`](assets/vectospec-logo.jpg) |
| Hero Architecture Banner | JPG (16:9) | Launch posts, article headers | [`assets/vectospec-hero.jpg`](assets/vectospec-hero.jpg) |
| Workflow Comparison | JPG (16:9) | Before/after decks | [`assets/vectospec-comparison.jpg`](assets/vectospec-comparison.jpg) |
| Brand Reference Sheet | JPG (16:9) | Palette and UI token reference | [`assets/vectospec-brand-kit.jpg`](assets/vectospec-brand-kit.jpg) |

**Required attribution when sharing:**

```text
VectoSpec by Roberto J. Bendana | https://github.com/robbendana/vectospec (MIT License)
```

---

## Contributing, Security & License

- [CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [BRAND.md](BRAND.md)
- Released under the [MIT License](LICENSE) by Roberto J. Bendana (2026).
