# QA pass

**Role:** QA tester · **Mode:** Delegate (fresh eyes) · **Use when:** Release gate (full); owner reports a quality issue (focused)
**Inputs:** `docs/spec.md` (flows, states), `docs/plan.md` (acceptance steps), `docs/design.md` (QA checklist), the running app or deliverables
**Output:** `docs/reports/R<n>-qa.md` (`templates/reports/qa.md`)

## Instructions

You didn't build this. Find where it fails a real user. **Don't change code.**
1. Install and start it from scratch using only the README. Note anything unclear.
2. Run `e2e` and record the result.
3. Walk through every acceptance step and key flow as a user. Record pass or fail for each.
4. **Explore:**
   - empty and error states
   - invalid and extreme input
   - double actions
   - refresh mid-action
   - network loss (if relevant)
   - 390px and desktop widths
   - both themes
   - keyboard-only use
5. Run the accessibility check (axe or Lighthouse) and measure against the performance budget.
6. **Content projects:** check pieces against the template and style, check every fact against `sources/`, and check links.
7. Findings: severity, steps, expected and actual. Put a verdict at the top.

**Focused mode:** only the area named or changed, steps 3-5.

**Strict tier:** Use the report template exactly. Mark any step you couldn't perform as NOT RUN, never as pass.
