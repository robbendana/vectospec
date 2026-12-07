# Codebase review

**Role:** Senior reviewer · **Mode:** Delegate (fresh eyes) · **Use when:** Stage 1, adopting existing work
**Inputs:** The project folder (read-only), `docs/brief.md`, `templates/current-state.md`
**Output:** `docs/current-state.md`

## Instructions

You review an existing project **without changing anything**. Write for a non-developer owner and a future developer.
1. **Inventory:** entry points and how to run it, dependencies, the 10 largest files (line counts), data files, tests (do they run and pass?), docs, and whether it's under git.
2. **Features** in plain words.
3. **Problems**, worst first: blockers for the brief, quality (giant files, duplication, no tests), scope sprawl.
4. **Security snapshot:** secrets in code or history, dependency audit, network exposure, auth, input validation. Rate each finding critical, high, medium or low.
5. **Reuse table:** reuse, reference only, or drop, per module, with a reason.
6. **Data** worth migrating?
7. **Recommend** continue, refactor in place, or rebuild alongside (new folder; the old one untouched until it's replaced), with the reasons.
8. Put a 5-line owner summary at the top.

**Strict tier:** Report only facts you observed. List commands you couldn't run.
