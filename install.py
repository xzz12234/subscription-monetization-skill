#!/usr/bin/env python3
"""Install this checkout into the current user's Codex skills without overwriting a different version."""
import argparse
import os
from pathlib import Path
import shutil
import sys
import tempfile

NAME = "subscription-monetization"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
FILES = (
    "SKILL.md", "agents/openai.yaml", "references/experiments.md",
    "references/measurement.md", "references/markets.md",
    "references/creative.md", "references/offers.md", "references/feedback.md",
    "references/joint.md", "scripts/economics.py", "scripts/growth.py", "scripts/joint.py",
)


def check(src, dst):
    if dst.is_symlink() or not dst.is_dir():
        raise ValueError(f"Expected skill directory: {dst}")
    for item in FILES:
        target = dst / item
        if target.resolve() != dst.resolve() / item or not target.is_file():
            raise ValueError(f"Missing or linked file: {target}")
        if target.read_bytes() != (src / item).read_bytes():
            raise ValueError(f"Different version at {target}. No overwrite. Back up and move it before reinstalling.")


def install(root, verify=False):
    destination = root / NAME
    if verify or destination.exists() or destination.is_symlink():
        check(SOURCE, destination)
        return destination
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root, prefix=".install-") as folder:
        staged = Path(folder) / NAME
        for item in FILES:
            target = staged / item
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / item, target)
        check(SOURCE, staged)
        if destination.exists() or destination.is_symlink():
            raise ValueError(f"Destination changed, stopped: {destination}")
        staged.rename(destination)
    check(SOURCE, destination)
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="compare installed files without writing")
    args = parser.parse_args()
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    try:
        print("Verified", install(home / "skills", args.verify))
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
