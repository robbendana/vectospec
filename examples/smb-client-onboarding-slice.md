# Example: SMB Client Onboarding & Intake Tracker (VectoSpec v4.0)

A 12-person B2B services company is building an internal **Client Onboarding & Intake Tracker** to replace scattered spreadsheets and email threads. They switch between **Claude Code**, **Codex**, and **Antigravity** across sessions; VectoSpec's `docs/` and `AGENTS.md` keep every tool aligned on the same plan and quality gates.

- **Profiles:** `web-app` + `automation`
- **Track:** `private-group`
- **Tier / Autonomy:** `standard` / `2`

---

## 1. `docs/brief.md` (excerpt)

```markdown
# Brief: Client Onboarding Tracker

_2026-12-04 · Profiles: web-app, automation · Track: private-group · Autonomy: 2_

## The one main job
Give account managers one place to send a new client an intake link, see missing kickoff items at a glance, and trigger a Slack + email reminder draft when a step stalls.

## Scope

**The product in one sentence:** An internal client onboarding tracker with client intake links, a kickoff checklist, and draft-first follow-up reminders.

### In
| # | Item | Why it's in |
| --- | --- | --- |
| 1 | Account manager login (team magic link) | Protects client contact and contract notes |
| 2 | Client intake form (unique expiring link) | Replaces emailed PDF questionnaires |
| 3 | Onboarding pipeline board (4 stages) | Shows every active client and owner at a glance |
| 4 | Stalled-step Slack alert + email draft | Catches overdue items without auto-sending client emails |

### Out (for now)
| Item | Why | Stand-in (what covers it for now) |
| --- | --- | --- |
| Client-facing portal login | Adds auth complexity in R1 | Expiring single-use intake link |
| Automatic invoice generation | Needs accounting API approval | Link to billing folder in client record |
| Auto-sent client follow-up emails | External sends must never run unattended | Save draft for account manager approval |
```

---

## 2. `docs/plan.md` (R1 thin end-to-end slice)

```markdown
## R1 Core intake and pipeline slice (budget 3 sessions)
**Goal:** After R1, an account manager can create a client record, generate an intake link, receive one submitted form, and see the status update on the pipeline board.
**Why first:** Touches every risky boundary early: team auth, expiring public intake tokens, database writes, and outbound webhook formatting.

- [x] **R1.1 Probe Slack webhook and token signing.** What: small script confirming signed intake token verification and Slack webhook formatting in dry-run mode. **Files:** `scripts/probe_integrations.py`, `docs/decisions.md`. **Tests:** unit test for expired and tampered tokens. **Security:** validate HMAC signature and token expiry; never log raw webhook URLs. **Done check:** `pytest tests/test_tokens.py` passes and probe note logged in `docs/decisions.md`.

- [x] **R1.2 Client and intake schema + migrations.** What: SQLite tables for `clients`, `intake_links`, and `checklist_items` with status enum and UTC timestamps. **Files:** `app/db/schema.sql`, `app/db/clients.py`, `tests/test_clients_db.py`. **Tests:** CRUD, duplicate client email handling, invalid status rejection. **Security:** parameterized queries only; no PII in error messages. **Done check:** `pytest tests/test_clients_db.py` passes.

- [ ] **R1.3 Expiring intake form submission endpoint + UI.** What: public form page (390px mobile-friendly) validating company info and kickoff contacts, saving answers, and marking the token used. **Files:** `app/routes/intake.py`, `app/templates/intake_form.html`, `tests/test_intake_route.py`. **Tests:** valid submit, expired token, reused token, oversized payload. **Security:** CSRF token, Zod/Pydantic input validation, rate limit on token lookup, single-use invalidation. **Done check:** `pytest tests/test_intake_route.py` passes and manual phone-width check succeeds.

- [ ] **R1.4 First end-to-end slice test in CI.** What: Playwright test creating a client, submitting the intake link, and verifying the pipeline board moves the client to `Intake Received`. **Files:** `tests/e2e/test_onboarding_slice.py`. **Done check:** `python scripts/e2e.py` green in CI.

**Acceptance test:** 1) Account manager creates "Northstar Logistics" and copies intake link. 2) Client submits intake form on mobile width (390px). 3) Pipeline board shows "Intake Received" and records timestamp; Slack dry-run payload logged.
**Cut list:** (1) Bulk CSV client import. (2) Custom checklist templates per service tier. Never cut: token expiry/reuse checks, security review, or R1.4 e2e test.
```

---

## 3. `docs/STATUS.md` (handoff snapshot)

```markdown
---
project: client-onboarding-tracker
mode: B
subagents: yes
tier: standard
autonomy: 2
decider: self
track: private-group
stage: 3-build
release: R1
budget: 1.5/3
next: R1.3
updated: 2026-12-06
---

# Status

## Gates
- [x] G1 Define approved (2026-12-04)
- [x] G2 Plan approved (2026-12-04)
- [ ] G4 Launch approved

## Quality dashboard
check: pass (2026-12-06) · e2e: pending R1.4 · audit: pass · coverage: 86% · CI: green

## Tasks
### R0 Setup
- [x] R0.1 git and remote
- [x] R0.2 Toolchain
- [x] R0.3 Quality pipeline
- [x] R0.4 Project rules and files
- [x] R0.5 Blocking questions

### R1 Core intake and pipeline slice
- [x] R1.1 Probe Slack webhook and token signing
- [x] R1.2 Client and intake schema + migrations
- [ ] R1.3 Expiring intake form submission endpoint + UI
- [ ] R1.4 First end-to-end slice test in CI
- [ ] R1 release gate (reports in docs/reports/)
- [ ] R1 accepted (G3)

## Blocked
- none

## Log
- 2026-12-06 · R1.2 · Client and intake schema + migrations · gate: pass · attempts: 1 · check: ruff + mypy + pytest 18 passed (86% cov)
- 2026-12-05 · R1.1 · Probe Slack webhook and token signing · gate: pass · attempts: 1 · check: pytest 6 passed; D3 logged
- 2026-12-04 · G2 · Plan approved · gate: pass · next: R0.1
```

---

## Why this works across tools
- **Claude Code** handled R0 setup and R1.1 integration probes.
- **Codex** built R1.2 database schema and unit tests from the exact card in `docs/plan.md`.
- **Antigravity** runs `python tools/doctor.py . --heal`, reads `next: R1.3` from `docs/STATUS.md`, and picks up R1.3 with zero re-explaining.
