# Stage 4: Launch

**Goal:** put the MVP into real use for its audience safely, and leave everything a team member or outsider needs to run, support, or audit it. **Gate G4.** Every public or paid action is also a hard stop.

## Steps

1. **Prepare evidence:** complete the owner run guide in `README.md` and `templates/reports/AUDIT-PACK.md` -> `docs/reports/AUDIT-PACK.md`.
2. **Pre-launch audit:** `playbooks/pre-launch-audit.md` (delegate or fresh-model review) -> `docs/reports/LAUNCH-audit.md`. Resolve blockers; add the verdict to the pack.
3. **Launch preparation:** `playbooks/launch.md`:
   - deploy or package according to `docs/distribution.md` (only after explicit owner sign-off for any live/public target)
   - run a smoke test on the target version
   - write down exact rollback steps
   - draft the launch assets in `distribution/`
   - verify the owner run guide in `README.md`
4. **Rebuild projects:** move the old version into `legacy/` after the owner confirms. Don't delete it without explicit approval.
5. **G4:** send the gate message covering what goes live and where, the audit verdict, and the rollback plan.
6. **After approval,** carry out each public step in `distribution.md` one at a time, each one explicitly approved.
7. **After launch:**
   - STATUS `stage: launched`
   - start the measurement plan
   - start the **two-week rule**: use it in real work, collect requests in the decisions parking lot along with the real situation behind each, then plan at most 1-2 items as a new release through `change-request.md`
   - run `playbooks/retro.md` for the whole project -> `docs/reports/PROJECT-retro.md`, including the metrics line and system feedback
   - tell the owner: "When you're between projects, say *improve the system* and VectoSpec will use this project's feedback to make the next build smoother."
