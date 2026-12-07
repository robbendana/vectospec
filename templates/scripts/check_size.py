"""Fails if any source file exceeds MAX_LINES. Usage: python scripts/check_size.py [dir ...]"""
import sys
from pathlib import Path

MAX_LINES = 400
EXT = {".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte"}
SKIP = {"node_modules", "dist", "build", ".git", ".venv", "venv", "coverage", "legacy"}


def main() -> int:
    roots = [Path(p) for p in sys.argv[1:]] or [Path(".")]
    offenders = []
    scanned = 0
    for root in roots:
        if not root.is_dir():
            print(f"Source directory missing: {root}", file=sys.stderr)
            return 1
        for path in root.rglob("*"):
            if any(part in SKIP for part in path.parts) or path.suffix not in EXT or not path.is_file():
                continue
            scanned += 1
            lines = len(path.read_text(encoding="utf-8").splitlines())
            if lines > MAX_LINES:
                offenders.append(f"{path}: {lines} lines")
    if not scanned:
        print("No supported source files found; specify the actual source directories.", file=sys.stderr)
        return 1
    if offenders:
        print(f"Files over {MAX_LINES} lines (split them by feature):\n" + "\n".join(offenders), file=sys.stderr)
        return 1
    print(f"File size check passed ({scanned} files, max {MAX_LINES} lines). Function limits require lint/review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
