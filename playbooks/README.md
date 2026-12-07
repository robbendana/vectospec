# Playbooks

The agent picks these automatically (see the routing table in `../START-HERE.md`). The owner never needs to open them.

Each playbook's **Instructions** section is a standalone prompt. It can be followed inline, handed verbatim to a sub-agent (delegate), or given to a different model (external). The tier notes adjust it: strict tightens it for smaller models, expert opens room for stronger ones.

| Playbook | Mode | Use when |
| --- | --- | --- |
| [Intake interview](intake.md) | Inline | Stage 1 |
| [Codebase review](codebase-review.md) | Delegate (fresh eyes) | Stage 1, adopting existing work |
| [Build a task](task.md) | Inline | Every task card in the build loop |
| [Debug and recover](debug.md) | Inline | A gate fails, the owner reports a bug, or the owner says "go back" |
| [QA pass](qa.md) | Delegate (fresh eyes) | Release gate (full); owner reports a quality issue (focused) |
| [Security review](security-review.md) | Delegate (fresh eyes) | Focused: sensitive tasks. Full: release gate |
| [Code review](code-review.md) | Delegate (fresh eyes) | Release gate |
| [Change request](change-request.md) | Inline | The owner or you want something that isn't in the plan |
| [Distribution strategy](distribution.md) | Inline | Stage 2, or the audience or pricing changes |
| [Pre-launch audit](pre-launch-audit.md) | Delegate or external | Stage 4 |
| [Launch](launch.md) | Inline (hard stop at every public or paid step) | Stage 4, plus distribution cards earlier on |
| [Retro (self-report)](retro.md) | Inline | Release accepted; project launched |
| [Improve the system](improve-system.md) | Inline (evals delegated) | Owner says "improve the system", between projects only |
| [Handoff and status](handoff.md) | Inline | A session is ending, context is filling up, the owner says stop or switch, or asks "where are we?" |

**Adding one** (between projects only): same format, then add it to this table and to the routing table in `START-HERE.md`, and note it in `CHANGELOG.md`. Keep the set small. Merge before you add.
