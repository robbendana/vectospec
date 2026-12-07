# Stage 1: Define

**Goal:** know exactly what we're building, for whom, and what's in or out. **Gate G1.**
**Produces:** `docs/STATUS.md`, `docs/decisions.md`, `docs/brief.md`, `docs/spec.md`, and `docs/current-state.md` (existing projects only).

## Steps

1. **Start the state files.** Copy `templates/STATUS.md` and `templates/decisions.md` into `docs/`. Fill in STATUS: `mode`, `tier`, `autonomy: 2` (unless the owner said otherwise), `stage: 1-define`, `next: intake`, `decider: self`. Add D1 "Use VectoSpec v4.0."
2. **Intake:** read the lines in `LESSONS.md` that match the likely profile, then run `playbooks/intake.md`. It picks the profile(s) from `profiles/README.md`, interviews the owner (two rounds of five questions at most, all with recommendations), and writes the top half of `docs/brief.md`.
3. **Existing project?** Run `playbooks/codebase-review.md` (delegate if you can) -> `docs/current-state.md`. It recommends continue, refactor, or rebuild alongside. Any critical finding (for example a leaked key) is a hard stop: tell the owner now.
4. **Scope** (the bottom half of `brief.md`):
   - The product in **one sentence.** If you need two, go back to intake.
   - Sort every wish into **In** or **Out**. MVP test: "Would the team still use it weekly without this?" If yes, it goes Out.
   - Every Out item gets a **reason and a stand-in** (what covers it for now).
   - In **must include:** distribution-critical items (how users get it), and the profile's quality and security essentials (for example backups, access control, dry-run mode for automations).
   - Fix the **screens, pages, or pieces** (usually 3-5). The scope rules in the template forbid adding more without a change request.
   - **Size check:** more than about 6 releases or 20 sessions means too big. Propose cuts and let the owner choose.
5. **Spec:** fill `docs/spec.md` from the template:
   - navigation
   - each screen or workflow top to bottom (data, actions, **empty** and **error** states)
   - 3-5 **key flows** as numbered steps (they become end-to-end tests later)
   - AI or connector behavior table, if any
   - accessibility basics
   - copy and tone
   - look and feel in a few lines

   Everything In is specified, and nothing else.
6. **Check:** run `python "<vectospec folder>/tools/doctor.py" "<project>"` if Python is available. Fix any FAIL.
7. **G1:** send the gate message (the brief's summary plus the in/out lists). At autonomy 3, skip it and continue to stage 2; the approval happens at G2.
8. On approval: STATUS `stage: 2-design`, `next: design`.
