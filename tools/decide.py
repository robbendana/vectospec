#!/usr/bin/env python3
"""VectoSpec decision policy: zero-dependency typed decisions and JSONL audit log.

Usage (run from the project folder; Python standard library only):
  python tools/decide.py list                                     # show decision points
  python tools/decide.py ask <point> --state "<short situation>"  # print the typed question and criteria
  python tools/decide.py log <point> --state "..." --answer <label|score|prob> --confidence <0-1>
                                                                  # record the answer ('self') and print the action

Decisions are appended to docs/reports/decisions.jsonl (without private state text) for retro and improvement loops.
Decisions may route, classify, and escalate. They never skip a gate or loosen a hard stop.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
POINTS_FILE = HERE / "decision_points.json"
LOG_FILE = Path("docs/reports/decisions.jsonl")


def load_points() -> dict:
    return json.loads(POINTS_FILE.read_text(encoding="utf-8"))["points"]


def project_settings() -> dict[str, str]:
    status = Path("docs/STATUS.md")
    if status.exists():
        match = re.match(r"---\n(.*?)\n---", status.read_text(encoding="utf-8-sig").replace("\r\n", "\n"), flags=re.S)
        if match:
            pairs = (line.split(":", 1) for line in match.group(1).splitlines() if ":" in line)
            return {key.strip(): value.strip() for key, value in pairs}
    return {}


def bounded_number(value, low: float, high: float) -> float:
    if isinstance(value, bool):
        raise ValueError("boolean is not a numeric answer")
    number = float(value)
    if not math.isfinite(number) or not low <= number <= high:
        raise ValueError("numeric answer is outside its allowed range")
    return number


def validate_answer(point: dict, answer, confidence, probabilities) -> None:
    kind = point["type"]
    if kind == "choice":
        if not isinstance(answer, str) or answer not in point["criteria"]:
            raise ValueError("unknown choice label")
    elif kind == "noul":
        bounded_number(answer, 0, 1)
    elif kind == "score":
        number = bounded_number(answer, 0, len(point["criteria"]) - 1)
        if not number.is_integer():
            raise ValueError("score must be an integer")
    else:
        raise ValueError("unknown decision type")
    if confidence is not None:
        bounded_number(confidence, 0, 1)
    if probabilities is not None:
        if kind != "choice" or not isinstance(probabilities, dict) or set(probabilities) != set(point["criteria"]):
            raise ValueError("probabilities must cover every choice label")
        total = sum(bounded_number(value, 0, 1) for value in probabilities.values())
        if not math.isclose(total, 1, abs_tol=0.01):
            raise ValueError("probabilities must sum to one")


def apply_policy(point: dict, answer, confidence: float | None) -> str:
    """Deterministic policy: fail closed to ask_owner on invalid or low-confidence input."""
    policy, kind = point.get("policy", {}), point["type"]
    try:
        validate_answer(point, answer, confidence, None)
    except (ValueError, TypeError, OverflowError):
        return "ask_owner"
    if policy.get("only_when"):
        settings = project_settings()
        if policy["only_when"] != "autonomy 3" or settings.get("autonomy") != "3" or settings.get("tier") not in {"standard", "expert"}:
            return "ask_owner"
    if "min_confidence" in policy and (confidence is None or float(confidence) < policy["min_confidence"]):
        action = policy.get("below", "ask_owner")
        return "ask_owner" if action == "choose_higher_of_top_two" else action
    if kind == "noul":
        prob = float(answer)
        return policy["yes"] if prob >= policy["yes_at_or_above"] else policy["no"]
    if kind == "score":
        return policy["then"] if int(float(answer)) >= policy["at_or_above"] else policy["else"]
    label = str(answer)
    return policy.get("on_label", {}).get(label, f"proceed:{label}")


def higher_of_top_two(point: dict, probabilities: dict) -> str:
    top_two = sorted(probabilities, key=lambda label: float(probabilities[label]), reverse=True)[:2]
    order = point.get("order", list(point["criteria"]))
    return max(top_two, key=order.index)


def log(entry: dict) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False, allow_nan=False) + "\n")


def finish(name: str, point: dict, state: str, decider: str, answer, confidence, probabilities) -> None:
    invalid = False
    try:
        validate_answer(point, answer, confidence, probabilities)
    except (ValueError, TypeError, OverflowError):
        answer, confidence, action, invalid = None, None, "ask_owner", True
    if not invalid:
        action = apply_policy(point, answer, confidence)
        if name == "finding_severity" and confidence is not None and float(confidence) < point["policy"]["min_confidence"] and probabilities:
            answer = max((answer, higher_of_top_two(point, probabilities)), key=point["order"].index)
            action = "severity_raised_for_safety"
    log({"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "point": name, "decider": decider,
         "answer": answer, "confidence": confidence, "action": action, "invalid_response": invalid})
    print(json.dumps({"point": name, "decider": decider, "answer": answer, "confidence": confidence, "action": action}, allow_nan=False))


def cmd_ask(args, points) -> int:
    point = points[args.point]
    print("SELF_DECIDE: answer this yourself, then run: decide.py log", args.point,
          '--state "..." --answer <value> --confidence <0-1>')
    print(json.dumps({"type": point["type"], "instructions": point["instructions"],
                      "options": point.get("criteria")}, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    ask = sub.add_parser("ask")
    ask.add_argument("point")
    ask.add_argument("--state", required=True)
    rec = sub.add_parser("log")
    rec.add_argument("point")
    rec.add_argument("--state", required=True)
    rec.add_argument("--answer", required=True)
    rec.add_argument("--confidence", type=float)
    args = parser.parse_args()
    points = load_points()

    if args.cmd == "list":
        for name, point in points.items():
            print(f"{name:22} {point['type']:6} {point['instructions'][:90]}")
        return 0
    if getattr(args, "point", None) not in points:
        print(f"Unknown decision point. Options: {', '.join(points)}", file=sys.stderr)
        return 2
    if args.cmd == "ask":
        return cmd_ask(args, points)
    point = points[args.point]
    try:
        answer = float(args.answer) if point["type"] in {"noul", "score"} else args.answer
        validate_answer(point, answer, args.confidence, None)
    except (ValueError, TypeError, OverflowError):
        print("Invalid answer or confidence. Use a listed label, bounded probability, or integer score.", file=sys.stderr)
        return 2
    finish(args.point, point, args.state, "self", answer, args.confidence, None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
