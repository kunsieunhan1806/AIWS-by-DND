#!/usr/bin/env python3
"""Prepare editable SOP and AI Work Contract drafts in an installed project."""
from __future__ import annotations

import argparse
from datetime import date
import json
from pathlib import Path
from string import Template
import sys

from _common import find_ai_work_root, read_text


DRAFTS = (
    ("SOP_MASTER", "SOP Master"),
    ("AI_WORK_CONTRACT", "AI Work Contract"),
)


def prepare(root: Path, project_name: str) -> None:
    ai_work = root / ".ai-work"
    output_dir = ai_work / "truth_drafts"
    if output_dir.resolve() != output_dir:
        raise ValueError(f"draft directory resolves to another location: {output_dir}")

    templates = ai_work / "truth" / "templates"
    documents = {}
    updated_at = date.today().isoformat()
    for stem, label in DRAFTS:
        title = f"{label} — {project_name}"
        template = Template(read_text(templates / f"{stem}_starter.md"))
        documents[output_dir / f"{stem}.md"] = template.substitute(
            title=json.dumps(title, ensure_ascii=False), heading=title,
            updated_at=updated_at,
        )

    for path in documents:
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"expected a regular draft file or an unused path: {path}")

    output_dir.mkdir(exist_ok=True)
    for path, content in documents.items():
        try:
            stream = path.open("x", encoding="utf-8", newline="\n")
        except FileExistsError:
            print(f"Kept existing draft: {path}")
            continue
        try:
            with stream:
                stream.write(content)
        except OSError:
            path.unlink(missing_ok=True)
            raise
        print(f"Created draft: {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-name", required=True, help="Name to use in the draft titles")
    args = parser.parse_args()
    name = args.project_name.strip()
    if not name or name.splitlines() != [name]:
        parser.error("--project-name must be a nonempty single line")
    try:
        prepare(find_ai_work_root(Path.cwd()), name)
    except (OSError, ValueError, KeyError) as error:
        print(f"Could not prepare Truth drafts: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
