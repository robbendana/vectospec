# Debug and recover

**Role:** Debugger · **Mode:** Inline · **Use when:** A failed gate, reported bug or rollback
**Inputs:** error/bug, relevant code, retained incident history and authorization
**Output:** verified repair, blocked note or approved checkpoint restoration

Workflow route: `debug`. Bounded diagnosis is a step inside this workflow, never a separate route. Existing unsafe incidents or exhausted recovery still stop and report.

## Instructions

1. Reproduce; bugs get a failing regression first. Expected test-first red and read-only observations do not count as failed recovery.
2. Count failed required-gate/recovery cycles cumulatively: standard 3, strict 2, expert 5. Include the initial failed gate. Each cycle states one hypothesis, makes the smallest correction or deliberate rerun, and retains its result. A targeted failure preventing the full gate counts. New errors, files, subtasks, models or tier changes never reset an unresolved incident; a passing complete gate ends it, preserving history.
3. Use focused checks during repair; run the complete task/batch gate before completion. Record failures in immutable logs. Match the next action to standing approval before asking again. Changes to scope, security controls, ask-first items or hard stops need their existing approval; generic repair authority never substitutes for exact external-message approval.
4. Before repeating a failed broad check (full check/e2e/audit/build), pause edits for read-only diagnosis: at most 3 finite timed probes and one summary linking failure, candidate/conditions and next hypothesis. Existing output may suffice; probes are not mandatory. Retry only with an evidenced correction or a discriminating observation to test; never merely hope for green. Failed reruns count. Stop edits earlier for a repeated unsupported hypothesis or no credible next step; report if bounded diagnosis yields none. Expert failure 3 also requires this checkpoint before further edits. No nested retry loop; exhaustion never permits more corrections.
5. At exhaustion, stop modifying work. Record task/batch, expected/actual, exact errors and failed hypotheses under Blocked. Prepare options with bounded read-only diagnosis; ask the owner with a recommendation before further corrections or simplification. Splitting a batch never resets its failures.

## Go back

List recent commits and the last verified/accepted checkpoint. Recommend a target; obtain approval before destructive restoration. Preserve newer work on a backup branch, restore the approved target, rerun check, reconcile task ticks and log why.
