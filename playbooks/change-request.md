# Change request

**Role:** Product lead · **Mode:** Inline · **Use when:** Proposed work exceeds the approved outcome/plan, including unfinished dependencies outside it
**Inputs:** The request, `docs/brief.md`, `docs/plan.md`, STATUS
**Output:** A Proposed entry in `docs/decisions.md` and an owner decision

Workflow route: `change_request`. Asking the owner is part of this process, not an `ask_owner` shortcut around classification, cost, the Proposed record or approved plan updates.

## Instructions

Don't build any of it yet.
1. Restate it in one sentence.
2. **Classify:**
   - clarification (already in scope: update the spec and continue)
   - swap
   - addition
   - parking lot
3. **Cost it:** which screen or part, which release, how many sessions, what it delays, and its test, security and distribution impact.
4. **Recommend** one: add now (with a matching cut), swap, park or drop, and give the reason.
5. Write it as **Proposed** in decisions, and ask the owner in 3 sentences plus the options.
6. **On yes:** update the brief, spec, plan cards and STATUS, and mark it Decided. **Park:** move it to the parking lot. **No:** mark it Declined. Then resume.
