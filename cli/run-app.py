#!/usr/bin/env python3
"""Native Spring Boot 4 runner for project-expresso workspaces."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
TRACKS_DIR = REPO_ROOT / "tracks"


def parse_chapter_ref(ref: str) -> tuple[str, str, str]:
    normalized = ref.replace("\\", "/").strip("/")
    parts = [p for p in normalized.split("/") if p]
    if len(parts) != 2 or any(p in (".", "..") for p in parts):
        raise ValueError(
            f"Invalid chapter reference '{ref}'. Expected <track>/<chapter-slug>."
        )
    track, chapter = parts
    return track, chapter, f"{track}/{chapter}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="run-app",
        description="Run a Spring Boot chapter workspace offline via mvn -o spring-boot:run",
    )
    parser.add_argument("chapter", help="Chapter path: <track>/<chapter-slug>")
    args = parser.parse_args(argv)

    try:
        track, chapter, chapter_key = parse_chapter_ref(args.chapter)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    workspace_dir = TRACKS_DIR / track / chapter / "workspace"
    pom_path = workspace_dir / "pom.xml"
    if not pom_path.is_file():
        print(
            f"Error: pom.xml not found at {pom_path}. Ensure '{chapter_key}' is a Maven Spring Boot chapter and run 'lab start {chapter_key}' first.",
            file=sys.stderr,
        )
        return 1

    mvn_bin = shutil.which("mvn") or shutil.which("mvn.cmd")
    if not mvn_bin:
        print(
            "Error: Maven ('mvn') was not found on PATH. Ensure Apache Maven 3.9+ is installed and on PATH.",
            file=sys.stderr,
        )
        return 1

    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    env["JAVA_TOOL_OPTIONS"] = "-Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8"

    print(f"Starting {chapter_key} offline via '{mvn_bin} -o spring-boot:run'...")
    print(f"Workspace: {workspace_dir}")
    print("Press Ctrl+C to stop.")
    print("-" * 60)

    try:
        proc = subprocess.run(
            [mvn_bin, "-o", "spring-boot:run"],
            cwd=str(workspace_dir),
            env=env,
        )
        return proc.returncode
    except KeyboardInterrupt:
        print("\nApplication stopped.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
