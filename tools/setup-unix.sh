#!/usr/bin/env bash
# VectoSpec macOS / Linux Setup: verifies local tools and optionally registers VectoSpec skills/rules.
# Usage:
#   bash ./tools/setup-unix.sh [--claude] [--codex] [--antigravity]
set -euo pipefail

VECTOSPEC_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENTRY_FILE="$VECTOSPEC_ROOT/START-HERE.md"
RULE_LINE="When I ask to build, rebuild, plan, continue, or ship a project, read $ENTRY_FILE and follow VectoSpec. In any folder that has docs/STATUS.md, read that project's AGENTS.md and docs/STATUS.md first and resume."

add_rule_line() {
  local target="$1"
  mkdir -p "$(dirname "$target")"
  if [[ ! -f "$target" ]] || ! grep -Fq "START-HERE.md" "$target"; then
    printf "\n%s\n" "$RULE_LINE" >> "$target"
    echo "OK      Added VectoSpec rule to $target"
  else
    echo "OK      VectoSpec reference already present in $target"
  fi
}

copy_skill() {
  local dest="$1"
  mkdir -p "$dest"
  rsync -a --exclude='.git' --exclude='__pycache__' "$VECTOSPEC_ROOT/" "$dest/"
  echo "OK      Installed VectoSpec skill to $dest"
}

for arg in "$@"; do
  case "$arg" in
    --claude)
      copy_skill "$HOME/.claude/skills/vectospec"
      add_rule_line "$HOME/.claude/CLAUDE.md"
      ;;
    --codex)
      add_rule_line "$HOME/.codex/AGENTS.md"
      ;;
    --antigravity)
      copy_skill "$HOME/.agents/skills/vectospec"
      ;;
    *)
      echo "Unknown flag: $arg (supported: --claude, --codex, --antigravity)" >&2
      exit 2
      ;;
  esac
done

echo "--- Local Toolchain Check ---"
for cmd in git python3 node; do
  if command -v "$cmd" >/dev/null 2>&1; then
    printf "OK      %-10s %s\n" "$cmd" "$("$cmd" --version | head -n 1)"
  else
    printf "MISSING %-10s (install before running local gates)\n" "$cmd"
  fi
done
echo "VectoSpec is ready at $VECTOSPEC_ROOT"
