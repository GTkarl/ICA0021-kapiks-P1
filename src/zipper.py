#!/usr/bin/env python3
"""Create a ZIP backup from a source directory.

Tänane plaan
- Teha ära --source (peafunktsioon)
- Toetab --name (valikuline)
- Toetab zip.ignore faili, mis sisaldab mustrit failidele, mida ei tohiks lisada
- Hiljem implementeerida dry-run behaviour.
"""

from __future__ import annotations

"""
argparse: builds a command-line interface (CLI)
os: used here for recursive directory walking via os.walk
sys: allows printing errors to stderr and returning process exit codes
datetime: generates date/time part used in default ZIP file naming
Path: cleaner cross-platform path handling
ZipFile + ZIP_DEFLATED: create compressed ZIP archives
"""

import argparse
import importlib.util
import os
import sys
from datetime import datetime
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


# Load helper module from file name requested by the assignment: zip.ignore.py
# (The dot in file name cant be used normaly "import".)
def load_zip_ignore_module():
    module_path = Path(__file__).with_name("zip.ignore.py")
    spec = importlib.util.spec_from_file_location("zip_ignore_module", module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Failed to load zip.ignore.py module.")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


zip_ignore = load_zip_ignore_module()


# Parse command-line arguments and return them as a namespace.
def parse_args() -> argparse.Namespace:
    # Create parser with a short description shown in --help.
    parser = argparse.ArgumentParser(description="Create a ZIP backup from a directory.")

    parser.add_argument(
        "--source",
        required=True,
        help="Path to the directory that should be backed up.",
    )

    parser.add_argument(
        "--name",
        help="Optional output ZIP base name (without .zip).",
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would be added/skipped without creating ZIP file.",
    )

    return parser.parse_args()


# Build output ZIP filename.
# - If user provided --name, use that directly (<name>.zip).
# - Otherwise build backup_<folder>_YYYY-MM-DD_HH-MM.zip.
def build_output_name(source_dir: Path, custom_name: str | None) -> str:
    if custom_name:
        return f"{custom_name}.zip"

    # Include date + hour + minute in default filename.
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    return f"backup_{source_dir.name}_{timestamp}.zip"


# Yield every file path under source_dir recursively.
# Returns one file at a time instead of building a large list in memory first.
def iter_files(source_dir: Path):
    for root, _, files in os.walk(source_dir):
        root_path = Path(root)
        for file_name in files:
            yield root_path / file_name


def collect_files(source_dir: Path, ignore_patterns: list[str]) -> tuple[list[Path], int]:
    """Collect files that would be added and count skipped entries."""
    files_to_add: list[Path] = []
    skipped_count = 0

    for file_path in iter_files(source_dir):
        # Keep relative path inside ZIP.
        arcname = file_path.relative_to(source_dir)

        # Dosent include zip.ignore file in backup.
        if arcname.as_posix() == "zip.ignore":
            skipped_count += 1
            continue

        # Skip paths that match any ignore pattern.
        if zip_ignore.should_skip(arcname, ignore_patterns):
            skipped_count += 1
            continue

        files_to_add.append(file_path)

    return files_to_add, skipped_count


def main() -> int:
    # Read and validate user input arguments.
    args = parse_args()

    # Resolve source path to an absolute path (supports ~ expansion).
    source_dir = Path(args.source).expanduser().resolve()

    # Fail fast if source path does not exist or is not a directory.
    if not source_dir.exists() or not source_dir.is_dir():
        print("Source directory not found.", file=sys.stderr)
        return 1

    # Ensure zip.ignore exists or let user skip filter setup.
    # If file already exists, prompt is skipped and existing filters are used.
    if not args.dry_run:
        zip_ignore.ensure_ignore_file(source_dir)

    # Load ignore patterns from source_dir/zip.ignore (if file exists).
    ignore_patterns = zip_ignore.load_ignore_patterns(source_dir)

    # Determine output archive name/path.
    # ZIP is always created in current working directory.
    output_name = build_output_name(source_dir, args.name)
    output_path = Path.cwd() / output_name

    files_to_add, skipped_count = collect_files(source_dir, ignore_patterns)

    if args.dry_run:
        print("DRY RUN: ZIP file was not created.")
        print(f"Would add: {len(files_to_add)} files")
        print(f"Would skip: {skipped_count} files")
        print(f"Target ZIP: {output_path.name}")
        return 0

    # Open/create ZIP archive in write mode with deflate compression.
    with ZipFile(output_path, mode="w", compression=ZIP_DEFLATED) as zip_file:
        # Go through all source files and add each one to the archive.
        for file_path in files_to_add:
            # Keep relative path inside ZIP.
            arcname = file_path.relative_to(source_dir)
            zip_file.write(file_path, arcname=arcname)

    zip_size = output_path.stat().st_size

    print(f"Added: {len(files_to_add)} files")
    print(f"Skipped: {skipped_count} files")
    print(f"Created ZIP: {output_path.name}")
    print(f"Final size: {zip_size} bytes")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())