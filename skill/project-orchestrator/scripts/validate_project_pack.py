#!/usr/bin/env python3
"""Validate a project-orchestrator specification pack."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from init_project_pack import expected_files


PLACEHOLDER_RE = re.compile(r"\b(?:TBD|TODO)\b|待定|待补充", re.IGNORECASE)
STATE_FIELDS = ("Current Phase", "Execution Approved", "Next Action")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate a minimal or standard Project Orchestrator specification pack."
    )
    parser.add_argument("target", type=Path, help="Project directory to validate")
    parser.add_argument(
        "--profile", choices=("minimal", "standard"), default="standard"
    )
    parser.add_argument(
        "--ui", action="store_true", help="Require DESIGN_SPEC.md for UI projects"
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    target = args.target.resolve()
    names = expected_files(args.profile, args.ui)
    errors: list[str] = []

    for name in names:
        path = target / name
        if not path.is_file():
            errors.append(f"MISSING {name}")
            continue
        for line_number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            if PLACEHOLDER_RE.search(line):
                errors.append(f"PLACEHOLDER {name}:{line_number}")

    state_path = target / "PROJECT_STATE.md"
    if state_path.is_file():
        state_text = state_path.read_text(encoding="utf-8")
        for field in STATE_FIELDS:
            if not re.search(rf"^\s*[-*]?\s*{re.escape(field)}\s*:", state_text, re.MULTILINE):
                errors.append(f"STATE_FIELD PROJECT_STATE.md:{field}")

    if errors:
        print("\n".join(errors))
        return 1

    print(f"VALID {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
