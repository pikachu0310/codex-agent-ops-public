#!/usr/bin/env python3
from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = ("ME.md", "PROJECTS.md", "CANDIDATES.md")


def run(command: list[str]) -> None:
    subprocess.run(command, cwd=ROOT, check=True)


def assert_contract(destination: Path) -> None:
    context = destination / "context"
    for name in EXPECTED:
        path = context / name
        assert path.is_file(), f"missing {path}"
        assert path.read_text(encoding="utf-8").strip(), f"empty {path}"

    marker = "\nPRESERVE_EXISTING_CONTENT\n"
    me = context / "ME.md"
    me.write_text(me.read_text(encoding="utf-8") + marker, encoding="utf-8")
    return None


def test_bash(base: Path) -> None:
    destination = base / "bash"
    run(["bash", str(ROOT / "scripts/bootstrap.sh"), "--destination", str(destination)])
    assert_contract(destination)
    run(["bash", str(ROOT / "scripts/bootstrap.sh"), "--destination", str(destination)])
    assert "PRESERVE_EXISTING_CONTENT" in (destination / "context/ME.md").read_text(encoding="utf-8")


def test_powershell(base: Path) -> str:
    executable = shutil.which("pwsh") or shutil.which("powershell.exe")
    if not executable:
        return "SKIP powershell unavailable"

    destination = base / "powershell"
    script = ROOT / "scripts/bootstrap.ps1"
    command = [executable, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), "-Destination", str(destination)]

    try:
        run(command)
    except subprocess.CalledProcessError:
        if executable.lower().endswith("powershell.exe") and shutil.which("wslpath"):
            windows_script = subprocess.check_output(["wslpath", "-w", str(script)], text=True).strip()
            windows_destination = subprocess.check_output(["wslpath", "-w", str(destination)], text=True).strip()
            command = [executable, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", windows_script, "-Destination", windows_destination]
            run(command)
        else:
            raise

    assert_contract(destination)
    run(command)
    assert "PRESERVE_EXISTING_CONTENT" in (destination / "context/ME.md").read_text(encoding="utf-8")
    return "PASS powershell"


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="codex-agent-ops-public-") as temporary:
        base = Path(temporary)
        test_bash(base)
        powershell = test_powershell(base)
    print(f"BOOTSTRAP_TEST_OK bash=PASS powershell={powershell}")


if __name__ == "__main__":
    main()
