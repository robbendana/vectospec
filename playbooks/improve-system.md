# Improve the system (self-improvement)

**Role:** System maintainer · **Mode:** Inline (evals delegated when possible) · **Use when:** the owner says "improve the system", **between projects only** (never while a project is mid-release)
**Inputs:** every `docs/reports/*retro.md` and `docs/reports/decisions.jsonl` across the owner's projects, this system's `METRICS.md`, `LESSONS.md`, `CHANGELOG.md`, `evals/scenarios.md`
**Output:** a proposal for the owner. After approval: edited system files, a new version number, `CHANGELOG.md`, a `METRICS.md` entry, and the old version archived

## Instructions

You improve the system with evidence, in small, tested steps, without making it bigger.

1. **Collect.** List every system-feedback item and friction note classified as "system" from all retros. Add the `METRICS.md` trend. Add decision stats: points often escalated, or overridden by the owner, suggest bad instructions or thresholds.
2. **Cluster and rank.** Group the same issue across projects. Rank by frequency × impact (escaped defects and blocking findings weigh most).
3. **Propose at most 3 changes.** Each one gives:
   - the problem and its evidence
   - the exact edit (which file, what's removed or replaced)
   - the expected effect
   - the **word delta**

   **Bloat budget:** the total word count of `START-HERE.md` plus `stages/` must not grow. Anything added elsewhere needs an equal cut or a strong case. Merge before adding. Prefer changing a threshold in `tools/decision_points.json` over adding prose.
4. **Lessons.** Promote repeated lesson candidates into `LESSONS.md`, and prune stale or duplicate ones. The cap is 50 lines.
5. **Test before proposing.** Apply the changes in a **copy** of the system folder. Then:
   - Run `evals/` on the copy: a model that hasn't seen this conversation answers `evals/scenarios.md` using only the copy (use a sub-agent, or the owner's second model through an external packet). Score it with `python tools/score_evals.py answers.txt`.
   - The new score must be **at least the last recorded score**, and no scenario that passed may fail.
   - If a small model is available, run the evals with it too, and record both scores.
   - Run `tools/doctor.py` on a real project to confirm the tools still work.
6. **Ask the owner.** A plain summary: the problem, the change, the test result and the word delta for each item, plus your recommendation. The owner approves each item.
7. **Release it.**
   - Move the current files into the system's own `_archive/vectospec-v<old>/` folder, along with the old zip.
   - Put the approved copy in place.
   - Bump the version in `START-HERE.md`.
   - Add a `CHANGELOG.md` entry.
   - Add an evals line to `METRICS.md`.
   - Update `VERSION` in `tools/package-system.py`, then run it for the local zip and extracted copy. Its source allowlist excludes archives, distributions and review material. Publishing is a separate approval.
8. **Never:**
   - weaken a hard stop, gate, security rule or honesty rule to improve a metric
   - edit the system during a project
   - ship a change that failed the evals
