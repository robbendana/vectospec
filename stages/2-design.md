# Stage 2: Design

**Goal:** decide how it's built, tested, secured, and distributed, and cut the work into usable releases. **Gate G2.**
**Produces:** `docs/design.md`, `docs/distribution.md`, `docs/plan.md`.

## Steps

1. **Design** (`templates/design.md`). Start from the profile's stack and the relevant `LESSONS.md` lines, and deviate only with a logged reason.
   - **Architecture:** a clean diagram, where each part runs, the data model (mark computed values; money, date, and time-zone rules), integrations (what each reads or changes, least-privilege scopes, what needs approval, cost), folder layout by feature, and the local commands `start`, `check`, `e2e`, `audit`, `build`.
   - **Testing:**
     - what gets unit, integration, and end-to-end tests (always runnable locally so CI minutes stay protected)
     - a coverage target (default 80% of core logic)
     - fakes for outside services and AI
     - an eval set for AI features
   - **QA checklist:** devices, phone width, themes, accessibility, a performance budget.
   - **Threat model:**
     - assets, entry points, and trust boundaries
     - 5-10 realistic threats, each with its control and how it's verified
     - for AI and automation features: prompt injection, excessive agency, connected-app over-permissioning, data sent to providers, unsafe output handling, runaway cost
   - **Controls and privacy:** auth, validation, secrets, dependencies, logging, backups, web headers, rate limits; what personal or client data goes where.
   - **Risks:** the 2-3 most likely to go wrong. These become **probe tasks** in Release 1.

   Tool choices come from `reference/quality-gates.md` and the profile.
2. **Distribution:** run `playbooks/distribution.md` -> `docs/distribution.md`. Its depth matches the track (personal, private-group, public-free, public-paid). It produces a list of distribution tasks.
3. **Plan** (`templates/plan.md`):
   - **R0 Setup:** git (local first; remote only when approved), toolchain, the local quality pipeline (`check`, `e2e`, `audit`, `build`, pre-commit hook, CI config, sample tests), `AGENTS.md` + tool pointer files, blocking questions. No features.
   - **R1 Thin end-to-end slice:** a probe of the riskiest integration first, then one tiny real feature through every risky part, and the first end-to-end test.
   - **Then:** daily-use features -> smart and automatic features -> admin -> **outside actions last, safe version first** (a draft or dry-run before sending).
   - Distribution tasks go where they're needed.
   - **3-6 releases.** Each has: a goal ("after this you can..."), task cards, a budget in sessions (estimate plus 25%), a cut list (never cut probes, security fixes, or tests of money, data, or auth), and an acceptance test (3-6 steps on a real device, also automated as that release's end-to-end test).
   - **Task card rule:** each task fits one session and states **what**, **files**, **tests**, a **security note** if sensitive, and a **done check** (a runnable command wherever possible). Strict tier: 3 files or fewer.
   - **Coverage check:** every In item, every threat control, and every distribution task appears in some card, and nothing Out does.
   - Write the **plain-English summary** at the top of `plan.md`: what it is, what's in and out, how quality and security are handled, how it reaches people, the releases, and what's needed from the owner. Voice-friendly.
   - Copy every task ID into the STATUS checklist.
4. **Check:** run the doctor again and fix any FAIL.
5. **G2:** send the gate message pointing to the plan summary. At autonomy 3 this is the combined G1+G2 approval.
6. On approval: STATUS `stage: 3-build`, `next: R0.1`.
