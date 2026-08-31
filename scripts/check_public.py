#!/usr/bin/env python3
"""Fail-closed checks for the public Codex Agent Ops snapshot."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    ".agents/plugins/marketplace.json",
    ".agents/references/accessibility-checklist.md",
    ".agents/skills/frontend-design/SKILL.md",
    ".agents/skills/frontend-ui-engineering/SKILL.md",
    ".agents/skills/git-commit-style-gitmoji/SKILL.md",
    ".agents/skills/open-in-vscode/SKILL.md",
    ".agents/skills/grill-me/SKILL.md",
    ".agents/skills/grilling/SKILL.md",
    ".agents/skills/iterate-to-evidence/SKILL.md",
    ".agents/skills/japanese-cognitive-rhythm-writing/SKILL.md",
    ".agents/skills/japanese-tech-writing/SKILL.md",
    ".agents/skills/natural-japanese/SKILL.md",
    ".agents/skills/prepare-release-candidate/SKILL.md",
    ".agents/skills/react-best-practices/SKILL.md",
    ".agents/skills/research-and-align/SKILL.md",
    ".agents/skills/unity-skills/SKILL.md",
    ".agents/skills/unity-skills/skills/SKILL.md",
    ".agents/skills/web-design-guidelines/SKILL.md",
    ".codex/config.example.toml",
    ".github/workflows/validate.yml",
    "AGENTS.md",
    "LICENSE",
    "README.md",
    "SECURITY.md",
    "THIRD_PARTY_NOTICES.md",
    "article/trap.md",
    "config/plugins.snapshot.json",
    "config/skills.lock.json",
    "context/examples/ME.example.md",
    "context/examples/PROJECTS.example.md",
    "context/examples/CANDIDATES.example.md",
    "docs/architecture.md",
    "docs/operations.md",
    "docs/setup-windows-wsl.md",
    "docs/skill-provenance.md",
    "docs/validation.md",
    "plugins/codex-intent/.codex-plugin/plugin.json",
    "plugins/codex-intent/scripts/check.ps1",
    "plugins/codex-intent/skills/codex-intent/SKILL.md",
    "scripts/bootstrap.ps1",
    "scripts/bootstrap.sh",
    "scripts/check_public.py",
    "scripts/install-plugin.ps1",
    "scripts/validate_codex_assets.py",
)

FORBIDDEN_TRACKED_PATHS = (
    "context/ME.md",
    "context/PROJECTS.md",
    "context/CANDIDATES.md",
    "context/PERSONAL.md",
)

TEXT_PATTERNS = (
    ("OpenAI-style API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("private key block", re.compile(r"BEGIN [A-Z0-9 ]*PRIVATE KEY")),
    ("Codex thread URL", re.compile(r"codex://threads/[0-9a-fA-F-]{20,}")),
    ("UUID", re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}\b")),
    ("personal WSL home", re.compile(re.escape("/home/" + "pikachu0310"), re.IGNORECASE)),
    ("personal Windows profile", re.compile(re.escape("C:\\Users\\" + "pikac"), re.IGNORECASE)),
    ("personal email", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!example\.com\b|users\.noreply\.github\.com\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", re.IGNORECASE)),
)

MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKILL_NAME = re.compile(r"(?m)^name:\s*[\"']?([^\"'\r\n]+)[\"']?\s*$")


def run_git(*args: str, check: bool = True) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=check,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def candidate_files() -> list[Path]:
    result = run_git(
        "ls-files", "--cached", "--others", "--exclude-standard", "-z", check=False
    )
    if result.returncode != 0:
        return sorted(path for path in ROOT.rglob("*") if path.is_file() and ".git" not in path.parts)
    names = [name for name in result.stdout.decode("utf-8").split("\0") if name]
    return sorted(ROOT / name for name in names if (ROOT / name).is_file())


def display(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def read_json(path: Path, errors: list[str]) -> object | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        errors.append(f"invalid JSON: {display(path)}")
        return None


def tree_sha256(directory: Path) -> str:
    """Hash relative paths and file contents, independent of timestamps and modes."""
    digest = hashlib.sha256()
    paths = (
        item
        for item in directory.rglob("*")
        if item.is_file()
        and "__pycache__" not in item.parts
        and item.suffix not in {".pyc", ".pyo"}
    )
    for path in sorted(paths):
        relative = path.relative_to(directory).as_posix().encode("utf-8")
        digest.update(relative)
        digest.update(b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def public_skill_names(errors: list[str]) -> list[str]:
    roots = (ROOT / ".agents/skills", ROOT / "plugins")
    names: list[str] = []
    for root in roots:
        if not root.exists():
            continue
        for path in sorted(root.rglob("SKILL.md")):
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                errors.append(f"cannot read Skill frontmatter: {display(path)}")
                continue
            match = SKILL_NAME.search(text)
            if not match:
                errors.append(f"Skill name missing from frontmatter: {display(path)}")
                continue
            names.append(match.group(1).strip())
    duplicates = sorted({name for name in names if names.count(name) > 1})
    for name in duplicates:
        errors.append(f"duplicate public Skill name: {name}")
    return names


def check_required(errors: list[str]) -> None:
    tracked_result = run_git("ls-files", "-z", check=False)
    tracked = (
        set(tracked_result.stdout.decode("utf-8").split("\0"))
        if tracked_result.returncode == 0
        else set()
    )
    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"missing required file: {relative}")
        elif tracked_result.returncode == 0 and relative not in tracked:
            errors.append(f"required file is not tracked: {relative}")


def check_tracked_paths(files: list[Path], errors: list[str]) -> None:
    relative = {display(path) for path in files}
    for forbidden in FORBIDDEN_TRACKED_PATHS:
        if forbidden in relative:
            errors.append(f"live context must not be public: {forbidden}")
    for path in relative:
        if path.startswith("archive/"):
            errors.append(f"private archive must not be public: {path}")
        if path.startswith("article/assets/raw/") or path.startswith("article/assets/private/"):
            errors.append(f"raw article asset must not be public: {path}")


def check_text(path: Path, data: bytes, errors: list[str]) -> None:
    if b"\0" in data:
        return
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        errors.append(f"text file is not UTF-8: {display(path)}")
        return
    for label, pattern in TEXT_PATTERNS:
        if pattern.search(text):
            errors.append(f"{label} pattern detected: {display(path)}")


def check_image_metadata(path: Path, data: bytes, errors: list[str]) -> None:
    suffix = path.suffix.lower()
    if suffix == ".png" and data.startswith(b"\x89PNG\r\n\x1a\n"):
        position = 8
        while position + 12 <= len(data):
            length = int.from_bytes(data[position : position + 4], "big")
            chunk = data[position + 4 : position + 8]
            if chunk in {b"tEXt", b"zTXt", b"iTXt", b"eXIf"}:
                errors.append(f"PNG metadata chunk {chunk.decode('ascii')} detected: {display(path)}")
            position += 12 + length
    elif suffix in {".jpg", ".jpeg"} and b"Exif\x00\x00" in data[:65536]:
        errors.append(f"JPEG EXIF metadata detected: {display(path)}")


def check_markdown_links(path: Path, data: bytes, errors: list[str]) -> None:
    if path.suffix.lower() != ".md" or b"\0" in data:
        return
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return
    for raw_target in MARKDOWN_LINK.findall(text):
        target = raw_target.strip().strip("<>").split()[0]
        if not target or target.startswith(("#", "https://", "http://", "mailto:", "codex://", "//wsl.")):
            continue
        if re.match(r"^[A-Za-z]:/", target):
            continue
        target = unquote(target.split("#", 1)[0])
        if not target:
            continue
        linked = (path.parent / target).resolve()
        try:
            linked.relative_to(ROOT)
        except ValueError:
            errors.append(f"Markdown link escapes repository: {display(path)}")
            continue
        if not linked.exists():
            errors.append(f"broken local Markdown link in {display(path)}: {target}")


def check_manifests(errors: list[str]) -> None:
    marketplace_path = ROOT / ".agents/plugins/marketplace.json"
    plugin_path = ROOT / "plugins/codex-intent/.codex-plugin/plugin.json"
    lock_path = ROOT / "config/skills.lock.json"
    plugins_path = ROOT / "config/plugins.snapshot.json"

    marketplace = read_json(marketplace_path, errors)
    plugin = read_json(plugin_path, errors)
    skill_lock = read_json(lock_path, errors)
    plugin_snapshot = read_json(plugins_path, errors)

    if isinstance(marketplace, dict):
        if marketplace.get("name") != "codex-agent-ops-public":
            errors.append("marketplace name must be codex-agent-ops-public")
        entries = marketplace.get("plugins")
        if not isinstance(entries, list) or len(entries) != 1:
            errors.append("marketplace must contain exactly one plugin")
        elif entries[0].get("name") != "codex-intent":
            errors.append("marketplace plugin must be codex-intent")

    if isinstance(plugin, dict):
        if plugin.get("name") != "codex-intent":
            errors.append("plugin manifest name must be codex-intent")
        if plugin.get("license") != "MIT":
            errors.append("codex-intent must declare MIT license")
        if plugin.get("skills") != "./skills/":
            errors.append("codex-intent skills path must be ./skills/")

    if isinstance(skill_lock, dict):
        skills = skill_lock.get("skills")
        if not isinstance(skills, list):
            errors.append("skills.lock.json must contain a skills array")
        else:
            names: set[str] = set()
            expected_public_names: set[str] = set()
            for entry in skills:
                if not isinstance(entry, dict) or not isinstance(entry.get("name"), str):
                    errors.append("skills.lock.json contains an invalid entry")
                    continue
                name = entry["name"]
                if name in names:
                    errors.append(f"duplicate skill lock entry: {name}")
                names.add(name)
                if entry.get("distribution") == "vendored":
                    expected_public_names.add(name)
                    nested = entry.get("nestedSkillNames", [])
                    if not isinstance(nested, list) or not all(isinstance(item, str) for item in nested):
                        errors.append(f"invalid nested Skill inventory: {name}")
                    else:
                        expected_public_names.update(nested)

                    vendored = ROOT / entry.get("path", "")
                    if not vendored.exists():
                        errors.append(f"vendored skill missing: {name}")
                    elif entry.get("sha256"):
                        if not vendored.is_file():
                            errors.append(f"vendored skill hash target is not a file: {name}")
                        elif hashlib.sha256(vendored.read_bytes()).hexdigest() != entry["sha256"]:
                            errors.append(f"vendored skill hash mismatch: {name}")
                    elif entry.get("treeSha256"):
                        if not vendored.is_dir():
                            errors.append(f"vendored skill tree target is not a directory: {name}")
                        elif tree_sha256(vendored) != entry["treeSha256"]:
                            errors.append(f"vendored skill tree hash mismatch: {name}")
                    else:
                        errors.append(f"vendored skill has no integrity hash: {name}")

                    supporting = entry.get("supportingFiles", [])
                    if not isinstance(supporting, list):
                        errors.append(f"invalid supporting-file inventory: {name}")
                    else:
                        for support in supporting:
                            if not isinstance(support, dict):
                                errors.append(f"invalid supporting file entry: {name}")
                                continue
                            support_path = ROOT / support.get("path", "")
                            expected_hash = support.get("sha256")
                            if not support_path.is_file():
                                errors.append(f"supporting file missing: {name}")
                            elif not isinstance(expected_hash, str):
                                errors.append(f"supporting file hash missing: {name}")
                            elif hashlib.sha256(support_path.read_bytes()).hexdigest() != expected_hash:
                                errors.append(f"supporting file hash mismatch: {name}")

            actual_public_names = set(public_skill_names(errors))
            if actual_public_names != expected_public_names:
                missing = sorted(expected_public_names - actual_public_names)
                extra = sorted(actual_public_names - expected_public_names)
                if missing:
                    errors.append(f"public Skill inventory is missing: {', '.join(missing)}")
                if extra:
                    errors.append(f"unlocked public Skills found: {', '.join(extra)}")

        inventory = skill_lock.get("visibleSkillInventory")
        if not isinstance(inventory, dict) or not isinstance(inventory.get("groups"), list):
            errors.append("skills.lock.json must contain visibleSkillInventory groups")
        else:
            visible: list[str] = []
            for group in inventory["groups"]:
                if not isinstance(group, dict) or not isinstance(group.get("names"), list):
                    errors.append("visible Skill inventory contains an invalid group")
                    continue
                if not all(isinstance(item, str) for item in group["names"]):
                    errors.append("visible Skill inventory contains a non-string name")
                    continue
                visible.extend(group["names"])
            if len(visible) != inventory.get("entryCount"):
                errors.append("visible Skill entry count does not match inventory")
            if len(set(visible)) != inventory.get("distinctNameCount"):
                errors.append("visible Skill distinct-name count does not match inventory")

    if isinstance(plugin_snapshot, dict):
        installed = plugin_snapshot.get("installedInReferenceEnvironment")
        if not isinstance(installed, list) or not installed:
            errors.append("plugins.snapshot.json must contain installed plugin inventory")

    config_path = ROOT / ".codex/config.example.toml"
    if config_path.is_file():
        config = config_path.read_text(encoding="utf-8")
        if 'approval_policy = "never"' in config:
            errors.append("public config must not disable approval prompts")
        if 'sandbox_mode = "danger-full-access"' in config:
            errors.append("public config must not use danger-full-access")
        if re.search(r"(?m)^\s*model\s*=", config):
            errors.append("public config must not pin a volatile model name")


def check_git_authors(errors: list[str]) -> None:
    result = run_git("log", "--format=%ae", check=False)
    if result.returncode != 0:
        return
    for email in {line.strip() for line in result.stdout.decode("utf-8").splitlines() if line.strip()}:
        if email.endswith("@users.noreply.github.com") or email.endswith("@example.com"):
            continue
        errors.append("Git history contains a non-noreply author email")
        break


def check_history(errors: list[str]) -> int:
    revisions = run_git("rev-list", "--all", check=False)
    if revisions.returncode != 0:
        return 0
    checked = 0
    for revision in revisions.stdout.decode("ascii").splitlines():
        tree = run_git("ls-tree", "-r", "--name-only", "-z", revision)
        for name in [item for item in tree.stdout.decode("utf-8").split("\0") if item]:
            if name.startswith(".git/"):
                continue
            blob = run_git("show", f"{revision}:{name}", check=False)
            if blob.returncode != 0:
                continue
            checked += 1
            virtual = ROOT / name
            before = len(errors)
            check_text(virtual, blob.stdout, errors)
            if len(errors) > before:
                errors[-1] += f" at commit {revision[:12]}"
    return checked


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--history", action="store_true", help="scan every file in reachable Git history")
    args = parser.parse_args()

    errors: list[str] = []
    check_required(errors)
    files = candidate_files()
    check_tracked_paths(files, errors)

    for path in files:
        data = path.read_bytes()
        check_text(path, data, errors)
        check_image_metadata(path, data, errors)
        check_markdown_links(path, data, errors)

    check_manifests(errors)
    check_git_authors(errors)
    history_files = check_history(errors) if args.history else 0

    result = {
        "ok": not errors,
        "files": len(files),
        "historyFiles": history_files,
        "errors": sorted(set(errors)),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
