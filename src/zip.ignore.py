"""zip.ignore(create,load,apply) patterns."""

from __future__ import annotations

import sys
from fnmatch import fnmatch
from pathlib import Path


def ensure_ignore_file(source_dir: Path) -> Path | None:
    """Check if zip.ignore exists, if not then create it via user prompt.

    Behavior:
    - If <source_dir>/zip.ignore already exists, use it and skip prompting.
    - If it does not exist, prompt user to create it.
    - User can skip creation; then no ignore filters are used.
    """
    ignore_file = source_dir / "zip.ignore"

    if ignore_file.exists() and ignore_file.is_file():
        return ignore_file

    # Avoid blocking in non-interactive environments.
    if not sys.stdin.isatty():
        return None

    print(f"No zip.ignore found in: {source_dir}")
    create_choice = input("Create zip.ignore now? [y/N/s(skip)]: ").strip().lower()

    if create_choice not in {"y", "yes"}:
        print("No ignore filters will be applied.")
        return None

    print("Enter ignore filters (one per line).")
    print("Examples: *.tmp, .md, __pycache__/, tähtis.txt, build/**")
    print("Press Enter on an empty line to finish.")

    lines: list[str] = []
    while True:
        line = input("filter> ").strip()
        if line == "":
            break
        lines.append(line)

    content = "\n".join(lines)
    if content:
        content += "\n"

    ignore_file.write_text(content, encoding="utf-8")
    print(f"Created: {ignore_file}")
    return ignore_file


def load_ignore_patterns(source_dir: Path) -> list[str]:
    """Load ignore patterns from <source_dir>/zip.ignore.

    Rules:
    - Empty lines are ignored.
    - Lines starting with '#' are comments and ignored.
    - All other lines are treated as patterns.
    """
    ignore_file = source_dir / "zip.ignore"
    if not ignore_file.exists() or not ignore_file.is_file():
        return []

    patterns: list[str] = []
    for line in ignore_file.read_text(encoding="utf-8").splitlines():
        cleaned = line.strip()
        if not cleaned or cleaned.startswith("#"):
            continue
        patterns.append(cleaned)

    return patterns


def should_skip(relative_path: Path, patterns: list[str]) -> bool:
    """Return True if relative_path matches any ignore pattern."""
    rel = relative_path.as_posix()

    for pattern in patterns:
        # Directory rule like "node_modules/" or "build/"
        # -> skip everything inside that directory.
        if pattern.endswith("/"):
            directory = pattern.rstrip("/")
            if rel == directory or rel.startswith(f"{directory}/"):
                return True
            continue

        # This is dumb because you can't have a file named "important.txt" and ignore all ".txt" files at the same time. :)
        # Extension shorthand like ".txt"
        if pattern.startswith(".") and "/" not in pattern and "*" not in pattern:
            if rel.endswith(pattern):
                return True
            continue

        # Direct exact path match.
        if rel == pattern:
            return True

        # Wildcard match (e.g. "*.tmp", "build/**", etc.).
        if fnmatch(rel, pattern):
            return True

    return False