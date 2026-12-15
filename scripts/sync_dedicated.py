#!/usr/bin/env python3
"""Sync dedicated skill repos from this kit, or check them for drift.

The kit (aruntito/skills) is the source of truth. Each dedicated repo
(aruntito/<skill>) mirrors that skill's SKILL.md at its root plus its
references/ folder. README.md and LICENSE in a dedicated repo are its own
and are never touched by this script.

Usage:
    python3 scripts/sync_dedicated.py --check ../dedicated
    python3 scripts/sync_dedicated.py --write ../dedicated

The argument is the directory containing one checkout per dedicated repo,
named exactly after the skill. Exit code 1 means drift or a missing file.
"""

import filecmp
import shutil
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SKILLS = KIT / "skills"


def skill_files(skill_dir: Path):
    """Yield (source, relative destination) for files a dedicated repo mirrors."""
    yield skill_dir / "SKILL.md", Path("SKILL.md")
    yield KIT / "PORTABILITY.md", Path("PORTABILITY.md")
    references = skill_dir / "references"
    if references.is_dir():
        for path in sorted(references.rglob("*")):
            if path.is_file():
                yield path, Path("references") / path.relative_to(references)


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in ("--check", "--write"):
        print(__doc__)
        return 2
    mode, dedicated_root = sys.argv[1], Path(sys.argv[2])
    problems = []

    for skill_dir in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        repo = dedicated_root / skill_dir.name
        for source, relative in skill_files(skill_dir):
            target = repo / relative
            if mode == "--write":
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
                print(f"synced {skill_dir.name}/{relative}")
            elif not target.is_file():
                problems.append(f"missing {target}")
            elif not filecmp.cmp(source, target, shallow=False):
                problems.append(f"drift {target} differs from {source}")

    if problems:
        print("\n".join(problems))
        return 1
    print("all dedicated repos match the kit" if mode == "--check" else "sync complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
