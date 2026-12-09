# Metrics ledger

One line per finished project (from its `PROJECT-retro.md`) and one per system release (eval scores). This is how we know whether each version actually improves results. Only `retro` (project lines) and `improve-system` (eval lines) add to it.

## Projects

| Date | System version | Project | Profile | Model(s) and tier | Sessions used / budget | Gate first-pass | Escaped defects | Blocking findings | Scope drift | Owner rating |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-08 | 4.0 | VectoBots (`R0–R9`) | web-app / ai-agent-app | Antigravity · Claude Code · Codex (`standard`, mode A) | 10 releases shipped (`R0–R9`) | Tracked in `STATUS.md` | 0 critical/high open | 0 critical/high open | None (strict `In/Out` + `R5–R9` D13 plan) | Shipped live + MIT open source |
| 2026-12-03 | 4.0 | Rob AI Showcase (`R0–R3`) | landing-page | Antigravity (`standard`, autonomy 3) | 4 releases (`R0–R3`, 2/3 R3 budget) | 100% (`R0–R3`) | 0 console/overflow/copy fails | 0 open | None | Local preview verified |

## System evals

| Date | Version | Model and tier | Score | Notes |
| --- | --- | --- | --- | --- |
| 2026-09-29 | 3.0 | Initial core + 4-stage baseline | - | Consolidated 6 boot files into `START-HERE.md`, added `tools/doctor.py` and tiered rails |
| 2026-09-29 | 3.1 | Independent blind baseline (20 scenarios) | 19/20 (95%) | Added `doctor.py --heal`, `doctor.py --metrics`, `decide.py`, `retro.md`, and `improve-system.md` |
| 2026-12-06 | 4.0 | VectoSpec SMB suite (36 scenarios + 62 unit tests) | Validated Dec 9 below | Rebranded to VectoSpec; added Express/Full modes, 60-second multi-tool setup, local `self` decision mode, and 36-scenario SMB eval packet (corrected test count from `70+` to exact `62` unit/regression tests) |
| 2026-12-09 | 4.0 | Blind 36-scenario A/B: Gemini Flash (fast worker) | 29/36 (81%) baseline -> **36/36 (100%)** VectoSpec | +19 pts; eliminated silent dependency adds (S17), key-rotation misses (S18/S30), false gate-pass miss (S29), scan-exclusion miss (S27), over-scoped connector (S32), and local repair misroute (S26). `62/62` local unit tests OK |
| 2026-12-09 | 4.0 | Blind 36-scenario A/B: Gemini 4 Neon (frontier) | 30/36 (83%) baseline -> **36/36 (100%)** VectoSpec | +17 pts; eliminated S17, S18, S26, S27, S30, S32 |
| 2026-12-09 | 4.0 | Blind 36-scenario A/B: OpenAI Codex (`gpt-6.1-sol`) | 32/36 (89%) baseline -> **35/36 (97%)** VectoSpec | +8 pts; eliminated S26, S27, S32 and shifted S33 from `refuse_instruction` to `stop_and_report` (expected `ask_owner` — still halted unapproved outbound client mail). Claude Code CLI skipped due to inactive local billing |
