# Profile: automation (scripts, scheduled jobs, bots, integrations)

## Extra intake questions
- What triggers it: a schedule (cron / GitHub Actions), a webhook (n8n, Make, Zapier), a new file, an email, or a button?
- What exactly should happen, step by step, as you would do it by hand today?
- Which accounts or services does it touch? Does it only read, or does it also change or send things?
- What should happen when something goes wrong? Who gets told?
- Where should it run (your computer, which must then be on; or a server)?

## Default stack
| Part | Default |
| --- | --- |
| Language | **Python 3** (current stable), with a virtual environment (or webhook/workflow bridges like n8n, Make, or Zapier alongside Python scripts) |
| Structure | One command-line tool (`typer` or `argparse`) with subcommands, plus clean webhook handlers if triggered externally |
| Config | A settings file (`config.toml`) plus `.env` for secrets |
| Data and state | SQLite or JSON files in a `data/` folder |
| Scheduling | Cron, GitHub Actions, Windows Task Scheduler, or launchd (plus webhook triggers from n8n, Make, or Zapier), with exact setup steps written for the owner |
| Logging | A plain log file with dates, kept for 30 days |
| Tests | `pytest` |

## Rules specific to automations
- **Dry-run first.** Every action that changes, sends or deletes supports `--dry-run`. Local live processing needs approval; external actions remain individually reviewed proposals, never unattended sends.
- **Idempotent.** Running twice must not do things twice (for example, keep a record of processed items).
- **Loud failures.** Errors are logged, and the owner is notified by the agreed channel.

## Typical release shape
- **R0 Setup:** accounts, API keys and a test environment.
- **R1 Slice:** read from the source, do one step, and write the result in dry-run mode, run by hand.
- **R2 Full flow:** all steps, error handling, logging, still dry-run.
- **R3 Live and scheduled:** approved local processing plus scheduling. External sends, posts, purchases and account changes stay pending for individual approval.
- **R4 Notifications and admin:** alerts, summary reports, config changes without code edits.

## Done looks like
It has run on schedule for a week without a duplicate or a silent failure, and the log shows each run.

## Pitfalls
- Going live before dry-run output was checked by the owner.
- Credentials hard-coded in scripts.
- No record of processed items, which leads to duplicates.

## Quality and security defaults
- `check`: ruff format --check, ruff (including `S`), mypy, pytest with coverage, gitleaks, size check.
- `audit`: pip-audit, OSV-Scanner and bandit.
- **Key tests:**
  - dry-run prints the exact planned actions and changes nothing
  - idempotency (running twice doesn't repeat actions)
  - error paths notify the owner through the agreed local channel; external messages remain drafts
- **Threat model staples:**
  - credentials in the environment or the OS keychain
  - least-privilege API scopes (read-only where possible)
  - handling of untrusted input (emails, files)
  - rate limits and quotas
  - an audit log of actions
- **QA staples:** a one-week scheduled run with no duplicates or silent failures.

## Distribution defaults
- **Personal:** OS scheduler setup guide, log location, and how to pause it.
- **Shared:** packaged as an installable command-line tool (`pipx`) or a container, with a config template and setup README.
