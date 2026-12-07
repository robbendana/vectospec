# Plan: <project>

## Summary for the owner

> Voice-friendly, about 150-250 words. This is what the owner approves at G2.

- **What it is:**
- **What's in and what waits:**
- **How quality and security are handled:**
- **How it reaches people:**
- **The releases:**
- **What's needed from you:**

## Releases

| Release | After it, you can... | Budget (sessions) |
| --- | --- | --- |
| R0 Setup | Nothing new yet. The project is ready to build | 0.5-1 |
| R1 <slice> | | |

**Card format:** `- [ ] **R<n>.<k> <name>.** What: ... **Files:** ... **Tests:** ... **Security:** ... (if sensitive) **Done check:** <command or observable result>`

---

## R0 Setup (budget <n>)
- [ ] **R0.1 git and remote.** What: `.gitignore`, baseline commit, private remote (the owner creates the account). **Done check:** `git log` shows the baseline, and the remote is set.
- [ ] **R0.2 Toolchain.** What: install and verify <runtimes>. **Done check:** version commands print the expected versions.
- [ ] **R0.3 Quality pipeline.** What: `check`, `e2e`, `audit`, `build`, pre-commit hook, CI, size check, one sample unit test and one sample e2e test. **Done check:** all green locally and in CI.
- [ ] **R0.4 Project rules and files.** What: `AGENTS.md` (no `<...>` left), pointer files, `.env.example`, `CHANGELOG.md`, `SECURITY.md`, `docs/reports/`, `tools/doctor.py`, `tools/decide.py` and `tools/decision_points.json` copied from the system. **Done check:** `python tools/doctor.py .` has no FAIL.
- [ ] **R0.5 Blocking questions.** What: answer <Q#s>. **Done check:** answers dated in decisions.md.

## R1 <Thin end-to-end slice> (budget <n>)
**Goal:** after R1 you can <...>. **Why first:** it passes through every risky part: <risks from design.md>.
- [ ] **R1.1 Probe <riskiest integration>.** What: a small script confirming <...>, with results logged in decisions. **Done check:** findings recorded. _Never cut._
- [ ] **R1.2 ...**
- [ ] **R1.n First e2e test** of the slice flow in CI. **Done check:** green in CI.

**Acceptance test** (also the release's e2e test): 1) ... 2) ... 3) ...
**Cut list:** (1) ... (2) ... Never cut: probes, security fixes, tests of money, data or auth.

## R2 <...>
> Same structure.

## After the final release
Stage 4 (launch), then the two-week rule.
