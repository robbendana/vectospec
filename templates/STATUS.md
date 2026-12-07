---
project: <name>
mode: <A | B | C>
subagents: <yes | no>
tier: <strict | standard | expert>
autonomy: 2
decider: self
track: <personal | private-group | public-free | public-paid>
stage: 1-define
release: <R# | none>
budget: <sessions used>/<budget>
next: intake
updated: YYYY-MM-DD
---

# Status

> The header above is read by agents and `tools/doctor.py`. Keep the key names exactly as they are. `next:` is always one specific step or task ID.

## Gates
- [ ] G1 Define approved
- [ ] G2 Plan approved
- [ ] G4 Launch approved
(G3 is per release, below.)

## Quality dashboard
check: <result, date> · e2e: <...> · audit: <...> · coverage: <...> · CI: <...>
Open findings: critical 0 · high 0 · medium 0 · low 0

## Tasks
> Filled in at stage 2 from docs/plan.md, using the same IDs.

### R0 Setup
- [ ] R0.1 ...

### R1 <name>
- [ ] R1.1 ...
- [ ] R1 release gate (reports in docs/reports/)
- [ ] R1 accepted (G3)

## Blocked
- none

## Decided for you (autonomy 3, not yet reported)
-

## Noticed (for later)
-

## Friction
One line each time a system instruction was unclear, missing or contradictory (reviewed in the retro).
-

## Log
Newest first. Tasks: `date · <id> · task · gate: pass · attempts: <n> · check: <real result>`. Other steps: `date · step · playbook · result`. `doctor --heal` archives lines beyond 30.
-
