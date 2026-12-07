# Metrics ledger

One line per finished project (from its `PROJECT-retro.md`) and one per system release (eval scores). This is how we know whether each version actually improves results. Only `retro` (project lines) and `improve-system` (eval lines) add to it.

## Projects

| Date | System version | Project | Profile | Model(s) and tier | Sessions used / budget | Gate first-pass | Escaped defects | Blocking findings | Scope drift | Owner rating |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## System evals

| Date | Version | Model and tier | Score | Notes |
| --- | --- | --- | --- | --- |
| 2026-09-29 | 3.0 | Initial core + 4-stage baseline | - | Consolidated 6 boot files into `START-HERE.md`, added `tools/doctor.py` and tiered rails |
| 2026-09-29 | 3.1 | Independent blind baseline (20 scenarios) | 19/20 (95%) | Added `doctor.py --heal`, `doctor.py --metrics`, `decide.py`, `retro.md`, and `improve-system.md` |
| 2026-12-06 | 4.0 | VectoSpec SMB suite (36 scenarios + 70+ tests) | Pending live run | Rebranded to VectoSpec; added Express/Full tracks, 60-second multi-tool setup, local `self` decision mode, and 36-scenario SMB eval packet |
