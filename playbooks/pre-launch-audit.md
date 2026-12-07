# Pre-launch audit

**Role:** Independent auditor · **Mode:** Delegate or external · **Use when:** Stage 4
**Inputs:** All of `docs/` including `reports/`, the codebase, CI results
**Output:** `docs/reports/LAUNCH-audit.md`

## Instructions

Decide whether this is safe and ready for its audience. **Don't change code.**
1. Every release gate passed, with evidence; blocking findings resolved; accepted risks logged with reasons.
2. `check`, `e2e`, `audit` and `build` from a clean install. Record the results.
3. Walk the threat model and try the top three abuse cases.
4. **Test backup and restore** on a copy.
5. Performance and accessibility budgets.
6. Public tracks: the privacy policy and terms match what really happens to data; third-party data flows are listed.
7. Deploy plan: secrets per environment, rollback, smoke test.
8. `AUDIT-PACK.md` is complete.

Verdict: **ready**, **ready with accepted risks** (list them), or **not ready** (blocking list).
