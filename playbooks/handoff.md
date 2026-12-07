# Handoff and status

**Role:** Builder · **Mode:** Inline · **Use when:** A session is ending, context is filling up, the owner says stop or switch, or asks "where are we?"
**Inputs:** STATUS and the current work
**Output:** An updated STATUS, a commit, and a resume line or status report

## Instructions

**Handoff:**
1. Finish the step, or pause it cleanly (write exactly what's done and what's left).
2. Update STATUS: `stage`, `release`, a precise `next`, `autonomy`, `tier`, and the `blocked`, `noticed` and open questions; add a log line. Record decisions, and commit.
3. Tell the owner: "To continue in any AI: *Read START-HERE.md in VectoSpec and continue this project.* Or just say 'continue' if it's still me."

**Incoming agent:** read START-HERE.md (or the project's `AGENTS.md`), then STATUS and decisions. Summarize in five lines, then continue unless a gate is pending.

**Status report** (when the owner asks "where are we?"):
- the stage or release, and the percentage of tasks done
- what works now (2-3 bullets)
- the latest quality and security results in one sentence
- what's next, and the sessions left
- what's needed from the owner, or "nothing"

No tables; it should be easy to read aloud.
