#!/usr/bin/env python3
"""Hidden grader for core-java/01-hello-java."""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

TASK_IDS = ["task-1", "task-2", "task-3", "task-4", "task-5"]
HARNESS_PATH = Path(__file__).resolve().parent / "CounterTestHarness.java"


def emit_all_fail(message: str) -> int:
    clean_msg = message.replace("|", "/").replace("\n", " ").strip()
    for tid in TASK_IDS:
        print(f"RESULT|{tid}|FAIL|{clean_msg}")
    return 1


def evaluate_answer_txt(answer_path: Path) -> tuple[bool, str]:
    if not answer_path.is_file():
        return False, "answer.txt is missing."

    raw_lines = answer_path.read_text(encoding="utf-8", errors="replace").splitlines()
    content_lines = [
        line.strip() for line in raw_lines if line.strip() and not line.strip().startswith("#")
    ]
    text = " ".join(content_lines).lower()
    if len(text) < 20:
        return (
            False,
            "answer.txt needs a written explanation of print vs println (cursor and newline behavior).",
        )

    mentions_print = "print(" in text or "system.out.print" in text or "print " in text
    print_cursor_ok = any(
        kw in text
        for kw in (
            "same line",
            "cursor",
            "no newline",
            "without a newline",
            "without newline",
            "does not add a newline",
            "doesn't add a newline",
            "stays on",
            "remains on",
        )
    )
    mentions_println = "println" in text
    println_newline_ok = any(
        kw in text
        for kw in (
            "newline",
            "new line",
            "next line",
            "line break",
            "line-break",
            "moves to",
            "advances",
        )
    )

    missing = []
    if not (mentions_print and print_cursor_ok):
        missing.append("how print() keeps output/cursor on the same line without a newline")
    if not (mentions_println and println_newline_ok):
        missing.append("how println() adds a newline / moves the cursor to the next line")

    if missing:
        return False, "answer.txt is missing: " + "; ".join(missing) + "."
    return True, "answer.txt accurately explained print vs println cursor and newline behavior."


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: grade.py <temp_workspace_dir>", file=sys.stderr)
        return 1

    ws = Path(sys.argv[1])
    counter_java = ws / "Counter.java"
    if not counter_java.is_file():
        return emit_all_fail("Counter.java not found in workspace.")

    shutil.copy2(HARNESS_PATH, ws / "CounterTestHarness.java")

    env = os.environ.copy()
    env["JAVA_TOOL_OPTIONS"] = "-Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8"

    compile_proc = subprocess.run(
        ["javac", "-encoding", "UTF-8", "Counter.java", "CounterTestHarness.java"],
        cwd=str(ws),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if compile_proc.returncode != 0:
        err = compile_proc.stderr.strip() or compile_proc.stdout.strip() or "javac failed"
        first_err = " | ".join(err.splitlines()[:4])
        return emit_all_fail(f"Compilation failed: {first_err}")

    run_proc = subprocess.run(
        ["java", "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8", "-cp", str(ws), "CounterTestHarness"],
        cwd=str(ws),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    if run_proc.returncode != 0:
        err = run_proc.stderr.strip() or f"Harness exited with code {run_proc.returncode}"
        return emit_all_fail(f"Runtime error: {' '.join(err.splitlines()[:3])}")

    task_results: dict[str, tuple[str, str]] = {}
    t5_code_ok = False
    t5_code_msg = "predictPrintOutput() did not report."

    for raw_line in run_proc.stdout.splitlines():
        line = raw_line.strip()
        if line.startswith("RESULT|"):
            parts = line.split("|", 3)
            if len(parts) == 4:
                task_results[parts[1]] = (parts[2], parts[3])
        elif line.startswith("TASK5_CODE|"):
            parts = line.split("|", 2)
            if len(parts) == 3:
                t5_code_ok = parts[1] == "PASS"
                t5_code_msg = parts[2]

    t5_answer_ok, t5_answer_msg = evaluate_answer_txt(ws / "answer.txt")
    if t5_code_ok and t5_answer_ok:
        task_results["task-5"] = (
            "PASS",
            "predictPrintOutput() and answer.txt explanation both passed.",
        )
    else:
        parts = []
        if not t5_code_ok:
            parts.append(t5_code_msg)
        if not t5_answer_ok:
            parts.append(t5_answer_msg)
        task_results["task-5"] = ("FAIL", " ".join(parts))

    all_passed = True
    for tid in TASK_IDS:
        status, msg = task_results.get(tid, ("FAIL", "Grader did not emit result."))
        if status != "PASS":
            all_passed = False
        print(f"RESULT|{tid}|{status}|{msg}")

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
