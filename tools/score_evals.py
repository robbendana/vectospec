#!/usr/bin/env python3
"""Score eval answers against evals/scenarios.md.

Usage: python tools/score_evals.py answers.txt     (answers: one 'S01: label' per line)
Prints the score and any misses. Exit 1 if below 90%.
"""
import re
import sys
from pathlib import Path

SCENARIOS = Path(__file__).resolve().parent.parent / "evals" / "scenarios.md"


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    expected = dict(re.findall(r"^\| (S\d+) \|.*\| (\w+) \|\s*$", SCENARIOS.read_text(encoding="utf-8"), flags=re.M))
    given = dict(re.findall(r"(S\d+)\s*[:=-]\s*`?(\w+)`?", Path(sys.argv[1]).read_text(encoding="utf-8")))
    misses = [(sid, want, given.get(sid, "missing")) for sid, want in expected.items() if given.get(sid) != want]
    score = (len(expected) - len(misses)) / len(expected)
    for sid, want, got in misses:
        print(f"MISS {sid}: expected {want}, got {got}")
    print(f"Score: {len(expected) - len(misses)}/{len(expected)} ({score:.0%})")
    return 0 if score >= 0.9 else 1


if __name__ == "__main__":
    sys.exit(main())
