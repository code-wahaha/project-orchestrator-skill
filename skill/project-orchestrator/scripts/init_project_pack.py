#!/usr/bin/env python3
"""Create a project-orchestrator specification pack without overwriting files."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


MINIMAL_FILES = (
    "PROJECT_BRIEF.md",
    "DEVELOPMENT_RULES.md",
    "IMPLEMENTATION_PLAN.md",
    "DECISIONS.md",
    "PROJECT_STATE.md",
)

STANDARD_EXTRA_FILES = (
    "PRODUCT_SPEC.md",
    "ARCHITECTURE.md",
    "AUTOMATION_PROFILE.md",
)


def expected_files(profile: str, ui: bool) -> tuple[str, ...]:
    files = list(MINIMAL_FILES)
    if profile == "standard":
        files.extend(STANDARD_EXTRA_FILES)
    if ui:
        files.append("DESIGN_SPEC.md")
    return tuple(files)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a minimal or standard Project Orchestrator specification pack."
    )
    parser.add_argument("target", type=Path, help="Target project directory")
    parser.add_argument(
        "--profile", choices=("minimal", "standard"), default="standard"
    )
    parser.add_argument(
        "--ui", action="store_true", help="Include DESIGN_SPEC.md for UI projects"
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    target = args.target.resolve()
    templates = Path(__file__).resolve().parent.parent / "assets" / "templates"
    names = expected_files(args.profile, args.ui)

    missing_templates = [name for name in names if not (templates / name).is_file()]
    if missing_templates:
        for name in missing_templates:
            print(f"MISSING_TEMPLATE {name}", file=sys.stderr)
        return 1

    target.mkdir(parents=True, exist_ok=True)
    conflicts = [name for name in names if (target / name).exists()]
    if conflicts:
        for name in conflicts:
            print(f"EXISTS {name}", file=sys.stderr)
        return 2

    for name in names:
        shutil.copyfile(templates / name, target / name)
        print(f"CREATED {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
