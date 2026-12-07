# Build a task

**Role:** Builder · **Mode:** Inline · **Use when:** Every task card in the build loop
**Inputs:** The task card in `docs/plan.md`, the relevant parts of `spec.md` and `design.md`, `AGENTS.md`
**Output:** A commit that passes the task gate, a ticked STATUS entry, and a log line

## Instructions

1. **Plan** (print it, 3-5 lines): files, approach, the tests that will prove it, a security note (does it touch auth, secrets, user data, uploads, payments, external actions or AI tools?), and the done check. Standard: over 5 files proposes a split. Expert: group related cards/dependencies around one approved usable outcome; file count alone never forces splitting. Unrelated outcomes or new scope require separate planning/approval.
2. **Dependency?** Before adding one: is it needed (could a few lines do it?), healthy (popular, maintained, permissive license, no known vulnerabilities), and the profile's choice? Log the decision. It's ask-first per autonomy.
3. **Tests, then code.** Test normal cases, edge cases (empty, zero, maximum, date boundaries, rounding) and invalid input. Use fakes for outside services and AI. For a finished flow, add or extend its end-to-end test.
4. **Code:** stay inside the card. Files 400 lines max, functions 60 max, organized by feature. Validate inputs. Friendly errors. No secrets.
5. **Task gate:** focused checks during work; complete configured `check` and the done check before completion. Sensitive tasks require focused `security-review.md` before commit. Related approved same-release cards may share one final batch gate: every done check/review must pass on that candidate before any card is ticked. Strict/standard file-count limits apply to the union; expert keeps per-file/function limits without a count cap. Autonomy 1 still stops per task unless the owner approves batching stops.
6. **Pass:** tick each card in plan and STATUS. Log `date · id · task · gate: pass · attempts: n · check: result`, with numeric full-gate attempts and a shared evidence link for batches; one commit lists every ID. Evidence identifies candidate/diff, commands/results, failed attempts, review disposition and unchecked items. Link narrative rather than copy it. Give one consolidated outcome checkpoint or genuine decision request; routine progress is informational. Reuse recorded owner/device acceptance only when its affected behavior and conditions are unchanged. **Fail:** `debug.md`.
7. If a file is over the size limit: split it by responsibility **without changing behavior** (tests first), in the same task.

**Strict tier:** One file at a time. Re-read the card before committing. Never touch files not listed in your plan.

**Expert tier:** You may improve UX details or test design within the card's scope. Log anything non-obvious as a decision.
