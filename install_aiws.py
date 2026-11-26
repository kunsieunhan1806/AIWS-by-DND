#!/usr/bin/env python3
"""Install the complete AIWS payload into a project that does not have AIWS."""
from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import sys

PACKAGE = Path(__file__).resolve().parent
PAYLOAD = PACKAGE / "payload"
sys.dont_write_bytecode = True
sys.path.insert(0, str(PAYLOAD / "tooling"))
from _common import PAYLOAD_MAP, read_text  # noqa: E402
from account_id import ACCOUNT_ID_RE  # noqa: E402


RULE_FILES = {
    "agents": "AGENTS.md",
    "copilot": ".github/copilot-instructions.md",
}
RUNTIME_DIRS = (
    "aip/exec", "aip/plans", "aip/local", "workspaces", "history/trail",
    "history/evidence", "history/archive", "wiki/reference", "wiki/task_lens_presets",
)


def run_tool(target: Path, name: str, *args: str) -> None:
    script = target / ".ai-work/tooling" / name
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(script), *args], cwd=target, check=True)


def preflight(target: Path, rule_files: list[str], append_existing: bool) -> None:
    if not target.is_dir():
        raise ValueError(f"target must be an existing directory: {target}")
    if target == PACKAGE or PACKAGE in target.parents:
        raise ValueError("choose a project outside the AIWS package")
    parents = {str(Path(relative).parent) for relative in rule_files} - {"."}
    for relative in [".gitattributes", ".gitignore", ".ai-work", ".claude", ".claude/skills",
                     ".claude/commands", *parents, *rule_files]:
        path = target / relative
        if target not in path.resolve().parents:
            raise ValueError(f"destination resolves outside the project: {path}")
    for relative in [".gitattributes", ".gitignore"]:
        path = target / relative
        if path.exists() and not path.is_file():
            raise ValueError(f"expected a file: {path}")
    for relative in {".claude", *parents}:
        path = target / relative
        if path.exists() and not path.is_dir():
            raise ValueError(f"expected a directory: {path}")
    for relative in [".ai-work", ".claude/skills", ".claude/commands"]:
        path = target / relative
        if path.exists():
            raise ValueError(f"install conflict at {path}, see install_guide.md")
    for relative in rule_files:
        path = target / relative
        if not path.exists():
            continue
        existing = read_text(path)
        if "AIWS:BEGIN rules" in existing or "AI Work System MVP" in existing:
            raise ValueError(f"existing AIWS rules at {path}, see UPGRADE_NOTES.md")
        if not append_existing:
            raise ValueError(f"rule file exists: {path}; use --append-existing-rules to preserve and append")
    for section, _ in PAYLOAD_MAP:
        if not (PAYLOAD / section).is_dir():
            raise ValueError(f"missing package section: {section}")
    for name in ("index.aiws.jsonl", "relations.aiws.jsonl"):
        if not (PAYLOAD / "aiws_wiki_index" / name).is_file():
            raise ValueError(f"missing package wiki projection: {name}")


def ensure_ignored(target: Path, pattern: bytes) -> None:
    path = target / ".gitignore"
    original = path.read_bytes() if path.exists() else b""
    if pattern in original.splitlines() or pattern.lstrip(b"/") in original.splitlines():
        return
    newline = b"\r\n" if b"\r\n" in original else b"\n"
    prefix = newline if original and not original.endswith(b"\n") else b""
    with path.open("ab") as file:
        file.write(prefix + pattern + newline)


def install(target: Path, name: str, account_id: str, tools: list[str],
            claude_file: str, append_existing: bool) -> None:
    rule_files = [claude_file if tool == "claude" else RULE_FILES[tool] for tool in tools]
    preflight(target, rule_files, append_existing)
    ai_work = target / ".ai-work"
    for section, destination in PAYLOAD_MAP:
        if section != "wiki_source_profiles":
            shutil.copytree(PAYLOAD / section, target / destination)
    for relative in RUNTIME_DIRS:
        (ai_work / relative).mkdir(parents=True, exist_ok=True)

    sources = ai_work / "wiki_sources"
    for name_in_index in ("index.aiws.jsonl", "relations.aiws.jsonl"):
        shutil.copy2(PAYLOAD / "aiws_wiki_index" / name_in_index, sources / name_in_index)
    for relative in ("truth/SOP_MASTER.md", "truth/AI_WORK_CONTRACT.md",
                     "wiki_sources/index.jsonl", "wiki_sources/relations.jsonl"):
        (ai_work / relative).touch(exist_ok=False)
    (sources / "index.local.sources.json").write_text("[]\n", encoding="utf-8")
    wiki_templates = ai_work / "truth/canonical/wiki_guidelines/install"
    shutil.copy2(wiki_templates / "document_search_guidelines.template.md",
                 ai_work / "wiki/reference/document_search_guidelines.md")
    shutil.copy2(ai_work / "truth/canonical/methodology/30_templates/task_lens_presets.default.yml",
                 ai_work / "wiki/task_lens_presets/starter_lenses.yml")
    try:
        with (target / ".gitattributes").open("x", encoding="utf-8") as attributes:
            attributes.write("* -text\n")
    except FileExistsError:
        pass

    run_tool(target, "merge_wiki_source_profiles.py", "--from",
             str(PAYLOAD / "wiki_source_profiles"), "--into", str(sources / "profiles"), "--apply")
    run_tool(target, "account_id.py", "set", "--account-id", account_id)
    run_tool(target, "project_profile.py", "init")
    run_tool(target, "project_profile.py", "check")
    if "claude" in tools and claude_file == "CLAUDE.local.md":
        ensure_ignored(target, b"/CLAUDE.local.md")
    options = ["--append-existing"] if append_existing else []
    run_tool(target, "compose_aiws_rules.py", "--init", "--tools", ",".join(tools),
             "--claude-file", claude_file, "--project-name", name, "--apply", *options)
    run_tool(target, "compose_aiws_rules.py", "--check")
    run_tool(target, "optional_deployment_helpers/aiws_smoke_check.py")
    print(f"AIWS installed at {target}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    if sys.version_info < (3, 10):
        parser.error("AIWS requires Python 3.10 or later")
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--name", required=True, help="short name of the project")
    parser.add_argument("--account-id", required=True, help="owner-confirmed local account ID")
    parser.add_argument("--tools", default="claude", help="comma-separated claude,agents,copilot")
    parser.add_argument("--claude-file", choices=("CLAUDE.local.md", "CLAUDE.md"), default="CLAUDE.local.md")
    parser.add_argument("--append-existing-rules", action="store_true")
    args = parser.parse_args()
    tools = list(dict.fromkeys(part.strip() for part in args.tools.split(",")))
    if any(tool not in ("claude", *RULE_FILES) for tool in tools):
        parser.error("--tools accepts claude,agents,copilot")
    if not args.name.strip() or len(args.name.splitlines()) != 1:
        parser.error("--name must be a nonempty single line")
    account_id = args.account_id.strip().lower()
    if not ACCOUNT_ID_RE.fullmatch(account_id):
        parser.error("--account-id must be 1–64 letters, digits, underscores or hyphens and start with a letter or digit")
    try:
        install(args.target.resolve(), args.name.strip(), account_id, tools,
                args.claude_file, args.append_existing_rules)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"AIWS install stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
