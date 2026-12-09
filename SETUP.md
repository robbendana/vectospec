# 60-Second Setup Guide

Plug VectoSpec into your AI coding tools once. After that, ask to build, plan, continue, or ship a project in plain English, and your agent picks Express Mode or Full Mode automatically.

### Zero-Terminal Setup (Recommended)

Paste this single sentence into **Antigravity**, **Claude Code**, or **Codex**:

```text
Clone https://github.com/robbendana/vectospec into ~/vectospec (or C:\Tools\vectospec on Windows) and set it up for my coding tool following SETUP.md.
```

### Or Clone It Yourself First

```bash
# macOS / Linux
git clone https://github.com/robbendana/vectospec.git ~/vectospec

# Windows (PowerShell)
git clone https://github.com/robbendana/vectospec.git C:\Tools\vectospec
```

Python 3.10+ (standard library only, zero `pip install` packages) lets agents run `tools/doctor.py` and `tools/decide.py` locally.

---

## 1. Claude Code (60 seconds)

Install VectoSpec as a global skill so `SKILL.md` loads whenever you start or resume a build, and add the resume rule to your user `CLAUDE.md`.

**macOS / Linux:**

```bash
mkdir -p ~/.claude/skills/vectospec
cp -R ~/vectospec/* ~/.claude/skills/vectospec/
printf '\nWhen I ask to build, rebuild, plan, continue, or ship a project, read ~/.claude/skills/vectospec/START-HERE.md and follow VectoSpec. In any folder with docs/STATUS.md, read AGENTS.md and docs/STATUS.md first and resume.\n' >> ~/.claude/CLAUDE.md
```

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy Bypass -File "C:\Tools\vectospec\tools\setup-windows.ps1" -ConfigureClaude
```

---

## 2. OpenAI Codex (60 seconds)

Point your global Codex `AGENTS.md` at VectoSpec. Every project initialized at Release 0 also receives its own standalone `AGENTS.md`, so teammates using Codex pick up right from `docs/STATUS.md`.

**macOS / Linux:**

```bash
mkdir -p ~/.codex
printf '\nWhen I ask to build, rebuild, plan, continue, or ship a project, read ~/vectospec/START-HERE.md and follow VectoSpec. In any folder with docs/STATUS.md, read AGENTS.md and docs/STATUS.md first and resume.\n' >> ~/.codex/AGENTS.md
```

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy Bypass -File "C:\Tools\vectospec\tools\setup-windows.ps1" -ConfigureCodex
```

---

## 3. Google Antigravity (60 seconds)

Copy VectoSpec into your Antigravity skills folder so `SKILL.md` is discovered automatically across workspaces.

**macOS / Linux:**

```bash
mkdir -p ~/.agents/skills/vectospec
cp -R ~/vectospec/* ~/.agents/skills/vectospec/
```

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy Bypass -File "C:\Tools\vectospec\tools\setup-windows.ps1" -ConfigureAntigravity
```

You can also paste the universal instruction below into your Antigravity Global Rules for always-on enforcement.

---

## 4. VS Code, GitHub Copilot, T3 Code, and JetBrains

Every coding environment can use the same universal instruction. Replace `<VECTOSPEC_PATH>` with `~/vectospec` or `C:\Tools\vectospec`:

```text
When I ask to build, rebuild, plan, continue, or ship a project, read <VECTOSPEC_PATH>/START-HERE.md and follow VectoSpec. In any project folder that contains docs/STATUS.md, read that project's AGENTS.md and docs/STATUS.md first and resume.
```

| Tool | Where to place the instruction | Project-level file generated at R0 |
| --- | --- | --- |
| **VS Code + GitHub Copilot** | User Settings -> Copilot Chat Custom Instructions, or workspace `.github/copilot-instructions.md` | `.github/copilot-instructions.md` |
| **T3 Code** | Global agent instructions; automatically reads repo `AGENTS.md` | `AGENTS.md` |
| **JetBrains AI / Junie** | AI Assistant Prompt Library, or project `.junie/guidelines.md` | `.junie/guidelines.md` |
| **Cursor** | Settings -> Rules -> User Rules | `AGENTS.md` |
| **Gemini CLI** | `~/.gemini/GEMINI.md` | `GEMINI.md` |

---

## One-Command Local Setup Scripts

To check your local toolchain (`git`, `python`, `node`, `gitleaks`) and configure multiple agents at once:

```bash
# macOS / Linux
bash ~/vectospec/tools/setup-unix.sh --claude --codex --antigravity
```

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy Bypass -File "C:\Tools\vectospec\tools\setup-windows.ps1" -ConfigureClaude -ConfigureCodex -ConfigureAntigravity
```

---

## Verify It Worked (30 seconds)

Open an empty test folder in your AI tool and say:

> `"Build me an internal client onboarding tracker in this folder."`

A configured agent states its track, mode, and tier in one line, then asks intake questions with recommendations instead of writing unapproved code right away. Delete the empty test folder once confirmed.
