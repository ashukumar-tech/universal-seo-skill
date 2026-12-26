#!/usr/bin/env python3
"""Universal, agent-agnostic CLI runner for universal-seo-skill scripts."""

from __future__ import annotations

import pathlib
import subprocess
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent


def list_scripts() -> int:
    scripts = sorted(
        p.name for p in SCRIPTS_DIR.glob("*.py") if p.name not in {"seo_cli.py", "runtime.py"}
    )
    print(f"Available scripts ({len(scripts)}):")
    for name in scripts:
        print(f"  - {name}")
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in {"-h", "--help"}:
        print("Usage:")
        print("  python scripts/seo_cli.py --list")
        print("  python scripts/seo_cli.py run <script.py> [args...]")
        return 0

    if argv[0] == "--list":
        return list_scripts()

    if argv[0] == "run":
        if len(argv) < 2:
            print("Error: missing script name after 'run'", file=sys.stderr)
            return 2
        script_name = argv[1]
        script_args = argv[2:]
    else:
        script_name = argv[0]
        script_args = argv[1:]

    if not script_name.endswith(".py"):
        script_name += ".py"

    target = (SCRIPTS_DIR / script_name).resolve()
    if target.parent != SCRIPTS_DIR or not target.exists():
        print(f"Error: script not found: {script_name}", file=sys.stderr)
        print("Run 'python scripts/seo_cli.py --list' to see available scripts.", file=sys.stderr)
        return 1

    cmd = [sys.executable, str(target), *script_args]
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
