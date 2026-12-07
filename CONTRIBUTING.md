# Contributing to VectoSpec

Contributions are welcome. Keep changes focused and well-tested so both non-technical builders and AI agents can read them easily.

## Proposing rule or playbook changes

- Open an issue or pull request explaining the problem you saw in a real build and how your change prevents it.
- Keep `START-HERE.md` compact. Agents load it at the start of every session under a tight word budget, so put detailed procedures in `playbooks/`, `stages/`, or `profiles/` rather than expanding the core file.
- Write in plain English with short, direct sentences. Avoid jargon and filler.

## Running checks before you submit

Run the unit test suite locally from the repository root (`-B` skips writing `.pyc` cache files):

```bash
python -B -m unittest discover -s tests -v
```

Check the JavaScript size guard syntax if you touch templates:

```bash
node --check templates/scripts/check-size.mjs
```

If you change routing rules or playbooks, also run through the scenarios in `evals/scenarios.md` and verify your answers with `tools/score_evals.py`.

## Code and file limits

- Python and script files stay under 400 lines; Python functions stay under 60 lines.
- Use Python's standard library only for VectoSpec tools. Do not add third-party package dependencies.
- Never commit `.env` files, API keys, credentials, or private project logs.
