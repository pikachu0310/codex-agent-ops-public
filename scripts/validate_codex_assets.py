#!/usr/bin/env python3
"""Run the current Codex App's official validators against public assets."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def resolve_codex_home(argument: str | None) -> Path:
    if argument:
        return Path(argument).expanduser().resolve()
    configured = os.environ.get("CODEX_HOME")
    if configured:
        return Path(configured).expanduser().resolve()
    return Path.home() / ".codex"


def run_validator(script: Path, target: Path) -> tuple[bool, str]:
    result = subprocess.run(
        [sys.executable, str(script), str(target)],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    return result.returncode == 0, result.stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--codex-home",
        help="Codex home containing skills/.system (for WSL, usually /mnt/c/Users/<user>/.codex)",
    )
    args = parser.parse_args()

    codex_home = resolve_codex_home(args.codex_home)
    skill_validator = codex_home / "skills/.system/skill-creator/scripts/quick_validate.py"
    plugin_validator = codex_home / "skills/.system/plugin-creator/scripts/validate_plugin.py"

    missing = [str(path) for path in (skill_validator, plugin_validator) if not path.is_file()]
    if missing:
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": "Codex App validators were not found. Pass --codex-home for the current installation.",
                    "missing": missing,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 2

    skill_files = sorted((ROOT / ".agents/skills").rglob("SKILL.md"))
    skill_files += sorted((ROOT / "plugins").rglob("SKILL.md"))
    failures: list[dict[str, str]] = []

    for skill_file in skill_files:
        ok, output = run_validator(skill_validator, skill_file.parent)
        if not ok:
            failures.append(
                {
                    "type": "skill",
                    "path": skill_file.relative_to(ROOT).as_posix(),
                    "output": output,
                }
            )

    plugin = ROOT / "plugins/codex-intent"
    plugin_ok, plugin_output = run_validator(plugin_validator, plugin)
    if not plugin_ok:
        failures.append(
            {
                "type": "plugin",
                "path": plugin.relative_to(ROOT).as_posix(),
                "output": plugin_output,
            }
        )

    result = {
        "ok": not failures,
        "codexHome": str(codex_home),
        "skillsChecked": len(skill_files),
        "pluginsChecked": 1,
        "failures": failures,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
