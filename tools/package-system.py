"""Package active VectoSpec sources only. Usage: python tools/package-system.py.

Creates a clean local vectospec-v4.0.zip and extracted copy for chat-only or skill uploads.
"""
from pathlib import Path
import shutil
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent.parent
VERSION = "4.0"
ROOT_FILES = (
    "START-HERE.md",
    "README.md",
    "SETUP.md",
    "SKILL.md",
    "BRAND.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "LESSONS.md",
    "METRICS.md",
)
SOURCE_DIRS = ("stages", "playbooks", "profiles", "reference", "templates", "tools", "evals", "examples")
EXTENSIONS = {".md", ".py", ".json", ".ps1", ".sh", ".mjs", ".yml", ".yaml"}


def source_paths() -> list[Path]:
    paths = [ROOT / name for name in ROOT_FILES if (ROOT / name).exists()]
    for name in SOURCE_DIRS:
        folder = ROOT / name
        if not folder.exists():
            continue
        paths.extend(path for path in folder.rglob("*")
                     if path.is_file() and path.suffix in EXTENSIONS
                     and "__pycache__" not in path.parts)
    return sorted(paths)


def main() -> None:
    output = ROOT / f"vectospec-v{VERSION}"
    archive = ROOT / f"vectospec-v{VERSION}.zip"
    if output.is_symlink() or output.is_junction() or output.resolve() != ROOT / output.name:
        raise ValueError("generated directory must be a direct child of the system")
    if archive.is_symlink() or archive.resolve() != ROOT / archive.name:
        raise ValueError("generated zip must be a direct child of the system")
    with tempfile.TemporaryDirectory(prefix="vectospec-package-") as folder:
        stage = Path(folder) / "vectospec"
        for path in source_paths():
            target = stage / path.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
        zipped = Path(folder) / archive.name
        with zipfile.ZipFile(zipped, "w", zipfile.ZIP_DEFLATED) as bundle:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(stage.parent).as_posix())
        if output.exists():
            shutil.rmtree(output)
        shutil.copytree(stage, output / "vectospec")
        shutil.copy2(zipped, archive)
    print(f"Prepared {archive.name} and extracted copy.")


if __name__ == "__main__":
    main()
