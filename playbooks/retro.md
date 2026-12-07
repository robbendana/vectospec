# Retro (self-report)

**Role:** Builder, reporting honestly · **Mode:** Inline · **Use when:** a release is accepted (`R<n>-retro.md`); the project launches (`PROJECT-retro.md`)
**Inputs:** output of `python tools/doctor.py . --metrics`, `docs/STATUS.md` (log, friction, blocked), this release's reports, `docs/decisions.md`
**Output:** `docs/reports/R<n>-retro.md` or `docs/reports/PROJECT-retro.md` (`templates/reports/retro.md`)

## Instructions

Measure how well the system produced what it was meant to produce. Use numbers from files, not memory. Never round in your own favor.

1. **Scorecard:** paste the doctor `--metrics` output. Then add, from the reports and STATUS:
   - **Escaped defects:** problems the owner found at acceptance that the gates missed. This is the most important number.
   - **Blocking findings** from the QA, security and code-review reports.
   - **Scope drift:** anything built outside `brief.md` (from the code review).
   - **Sessions used vs budget,** and what was cut.
   - **Owner rating:** ask "From 1 to 5, how well did this release do what you wanted?" and record the answer and any comment. At autonomy 3, or if the owner doesn't answer, write "not given".
2. **What worked:** at most 3 bullets, each with evidence.
3. **What hurt:** up to 3 evidence links, not copied narratives. Separate failed gates, expected red and recovery; elapsed overlaps/gaps, unknown budget and owner-reported interruptions stay explicit. Doctor rates describe valid passing events, not unique tasks or speed.
4. **Friction review:** copy each friction note from STATUS, and classify it as system (an instruction in VectoSpec), project (this project's docs), or model (this model's own mistake).
5. **Heal the project:** for each project-level problem, add a fix to this project's docs now, or create a task card. Then clear the handled friction notes.
6. **System feedback:** 3 items at most, for the system itself. Each needs:
   - **observation**
   - **evidence** (where and how often)
   - **the system file** it concerns
   - **proposed change**, stated as a replacement or deletion wherever possible
   - **expected effect**
   - **words added or removed**

   Only include an item if the same issue appeared twice or more, or caused a blocking problem.
7. **Lessons:** if something would help any future project (for example "Semgrep won't run on Windows, so run it in CI"), write it under "Lesson candidates". The improve-system playbook decides what enters `LESSONS.md`.
8. **Project retro only:** also write one line for the system's `METRICS.md` ledger (the format is in that file) under "Metrics line".

Keep it to about one page. The owner hears only the five-line summary at the top.

**Strict tier:** fill the template exactly. Leave any section empty rather than guess.
**Expert tier:** also note one thing the system did well that shouldn't be lost when it's simplified.
