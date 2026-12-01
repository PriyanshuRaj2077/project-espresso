#!/usr/bin/env python3
"""Native Windows/cross-platform CLI for project-expresso labs."""

from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
TRACKS_DIR = REPO_ROOT / "tracks"
GRADERS_DIR = REPO_ROOT / ".hidden-graders"
STATE_DIR = REPO_ROOT / ".lab-state"
CONFIG_PATH = STATE_DIR / "config.json"
PROGRESS_PATH = STATE_DIR / "progress.json"
CHECK_TIMEOUT_SECONDS = 120


def ensure_state_dir() -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        with path.open("r", encoding="utf-8") as fh:
            return json.load(fh)
    except (json.JSONDecodeError, OSError):
        return default


def save_json(path: Path, data: Any) -> None:
    ensure_state_dir()
    tmp_path = path.with_suffix(".tmp")
    with tmp_path.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    tmp_path.replace(path)


def load_config() -> dict[str, Any]:
    cfg = load_json(CONFIG_PATH, {})
    if not isinstance(cfg, dict):
        cfg = {}
    mode = cfg.get("mode", "easy")
    if mode not in ("easy", "hard"):
        mode = "easy"
    return {"mode": mode}


def load_progress() -> dict[str, Any]:
    data = load_json(PROGRESS_PATH, {})
    if not isinstance(data, dict):
        data = {}
    chapters = data.get("chapters")
    if not isinstance(chapters, dict):
        chapters = {}
    activity = data.get("activity_by_date")
    if not isinstance(activity, dict):
        activity = {}
    return {"chapters": chapters, "activity_by_date": activity}


def parse_chapter_ref(ref: str) -> tuple[str, str, str]:
    normalized = ref.replace("\\", "/").strip("/")
    parts = [p for p in normalized.split("/") if p]
    if len(parts) != 2 or any(p in (".", "..") for p in parts):
        raise ValueError(
            f"Invalid chapter reference '{ref}'. Expected <track>/<chapter-slug>."
        )
    track, chapter = parts
    return track, chapter, f"{track}/{chapter}"


def resolve_chapter_dir(track: str, chapter: str) -> Path:
    chapter_dir = TRACKS_DIR / track / chapter
    if not chapter_dir.is_dir() or not (chapter_dir / "tasks.json").is_file():
        raise FileNotFoundError(
            f"Chapter '{track}/{chapter}' not found under {TRACKS_DIR}."
        )
    return chapter_dir


def load_tasks(chapter_dir: Path) -> list[dict[str, Any]]:
    tasks = load_json(chapter_dir / "tasks.json", [])
    if not isinstance(tasks, list):
        raise ValueError(f"Invalid tasks.json in {chapter_dir}")
    return tasks


def load_hints(chapter_dir: Path) -> dict[str, dict[str, str]]:
    hints = load_json(chapter_dir / "hints.json", {})
    if not isinstance(hints, dict):
        raise ValueError(f"Invalid hints.json in {chapter_dir}")
    return hints


def discover_chapters() -> list[tuple[str, str, Path]]:
    found: list[tuple[str, str, Path]] = []
    if not TRACKS_DIR.is_dir():
        return found
    for track_dir in sorted(TRACKS_DIR.iterdir()):
        if not track_dir.is_dir() or track_dir.name.startswith("."):
            continue
        for ch_dir in sorted(track_dir.iterdir()):
            if not ch_dir.is_dir() or ch_dir.name.startswith("."):
                continue
            if (ch_dir / "tasks.json").is_file():
                found.append((track_dir.name, ch_dir.name, ch_dir))
    return found


def safe_rmtree(target: Path) -> None:
    if not target.exists():
        return

    def _on_error(func: Any, path_str: str, _exc_info: Any) -> None:
        try:
            os.chmod(path_str, stat.S_IWRITE)
            func(path_str)
        except OSError:
            pass

    for attempt in range(3):
        try:
            shutil.rmtree(target, onerror=_on_error)
            if not target.exists():
                return
        except OSError:
            if attempt == 2:
                raise
        time.sleep(0.1)


def chapter_status_label(
    chapter_key: str, total_tasks: int, progress: dict[str, Any]
) -> str:
    ch_state = progress["chapters"].get(chapter_key)
    if not isinstance(ch_state, dict):
        return "Not Started"
    passed = int(ch_state.get("passed_count", 0))
    total = int(ch_state.get("total_count", total_tasks)) or total_tasks
    completed = bool(ch_state.get("completed", False))
    last_checked = ch_state.get("last_checked")
    if completed:
        if ch_state.get("completed_mode") == "hard":
            return f"Completed [HARD] ({passed}/{total})"
        return f"Completed ({passed}/{total})"
    if last_checked or passed > 0:
        return f"In Progress ({passed}/{total})"
    return "Not Started"


def cmd_list(_args: argparse.Namespace) -> int:
    config = load_config()
    progress = load_progress()
    chapters = discover_chapters()
    print(f"project-expresso | Mode: {config['mode'].upper()}")
    print("-" * 60)
    if not chapters:
        print("No chapters found under tracks/.")
        return 0
    current_track = None
    for track, chapter, ch_dir in chapters:
        if track != current_track:
            print(f"\n[{track}]")
            current_track = track
        tasks = load_tasks(ch_dir)
        status = chapter_status_label(f"{track}/{chapter}", len(tasks), progress)
        print(f"  {track}/{chapter:<28} {status}")
    return 0


def print_tasks_block(
    chapter_key: str, tasks: list[dict[str, Any]], progress: dict[str, Any]
) -> None:
    ch_state = progress["chapters"].get(chapter_key, {})
    task_states = ch_state.get("tasks", {}) if isinstance(ch_state, dict) else {}
    print(f"Tasks for {chapter_key} ({len(tasks)} total):")
    for idx, task in enumerate(tasks, start=1):
        tid = task["id"]
        title = task.get("title", tid)
        desc = task.get("description", "")
        interview_tag = " [INTERVIEW]" if task.get("interview") else ""
        t_state = task_states.get(tid, {})
        mark = "[PASS]" if t_state.get("passed") else "[    ]"
        print(f"  {idx}. {mark} {tid}: {title}{interview_tag}")
        if desc:
            print(f"     {desc}")


def cmd_start(args: argparse.Namespace) -> int:
    track, chapter, chapter_key = parse_chapter_ref(args.chapter)
    ch_dir = resolve_chapter_dir(track, chapter)
    starter_dir = ch_dir / "starter"
    workspace_dir = ch_dir / "workspace"
    lesson_path = ch_dir / "lesson.md"

    if not starter_dir.is_dir():
        raise FileNotFoundError(f"Starter directory missing at {starter_dir}")

    if workspace_dir.exists():
        print(
            f"Workspace already exists at {workspace_dir} (kept intact; use 'lab reset {chapter_key}' to reset)."
        )
    else:
        shutil.copytree(starter_dir, workspace_dir)
        print(f"Initialized workspace at {workspace_dir}")

    print(f"Lesson: {lesson_path}")
    print()
    tasks = load_tasks(ch_dir)
    progress = load_progress()
    print_tasks_block(chapter_key, tasks, progress)
    return 0


def cmd_tasks(args: argparse.Namespace) -> int:
    track, chapter, chapter_key = parse_chapter_ref(args.chapter)
    ch_dir = resolve_chapter_dir(track, chapter)
    tasks = load_tasks(ch_dir)
    progress = load_progress()
    print_tasks_block(chapter_key, tasks, progress)
    return 0


def cmd_hint(args: argparse.Namespace) -> int:
    track, chapter, chapter_key = parse_chapter_ref(args.chapter)
    ch_dir = resolve_chapter_dir(track, chapter)
    tasks = load_tasks(ch_dir)
    task_ids = {t["id"] for t in tasks}
    task_id = args.task_id
    if task_id not in task_ids:
        print(f"Error: Unknown task '{task_id}' in {chapter_key}.", file=sys.stderr)
        return 1

    level = str(args.level)
    if level not in ("1", "2", "3"):
        print("Error: Hint level must be 1, 2, or 3.", file=sys.stderr)
        return 1

    config = load_config()
    if config["mode"] == "hard" and level == "3":
        print(
            "Hard Mode is active: Level 3 hints are locked. Switch with 'lab mode easy' to unlock level 3.",
            file=sys.stderr,
        )
        return 1

    hints = load_hints(ch_dir)
    task_hints = hints.get(task_id, {})
    if level not in task_hints:
        print(
            f"Error: No level {level} hint defined for {chapter_key} {task_id}.",
            file=sys.stderr,
        )
        return 1

    progress = load_progress()
    ch_state = progress["chapters"].setdefault(
        chapter_key,
        {
            "tasks": {},
            "passed_count": 0,
            "total_count": len(tasks),
            "completed": False,
            "completed_mode": None,
            "last_checked": None,
            "daily_activity": {},
        },
    )
    t_state = ch_state["tasks"].setdefault(
        task_id, {"passed": False, "failed_attempts": 0, "hints_used": []}
    )
    used = [int(h) for h in t_state.get("hints_used", [])]

    level_int = int(level)
    if level_int == 2 and 1 not in used:
        print(
            f"Hint level 2 is locked for {task_id}. Unlock level 1 first: lab hint {chapter_key} {task_id} 1",
            file=sys.stderr,
        )
        return 1
    if level_int == 3 and 2 not in used:
        print(
            f"Hint level 3 is locked for {task_id}. Unlock level 2 first: lab hint {chapter_key} {task_id} 2",
            file=sys.stderr,
        )
        return 1

    if level_int not in used:
        used.append(level_int)
        used.sort()
        t_state["hints_used"] = used
        save_json(PROGRESS_PATH, progress)

    print(f"[{chapter_key} | {task_id} | Hint {level}]")
    print(task_hints[level])
    return 0


def cmd_reset(args: argparse.Namespace) -> int:
    track, chapter, chapter_key = parse_chapter_ref(args.chapter)
    ch_dir = resolve_chapter_dir(track, chapter)
    starter_dir = ch_dir / "starter"
    workspace_dir = ch_dir / "workspace"

    if not starter_dir.is_dir():
        raise FileNotFoundError(f"Starter directory missing at {starter_dir}")

    if not args.force:
        answer = input(
            f"Reset {chapter_key}/workspace to clean starter? Historical stats are kept. [y/N]: "
        ).strip()
        if answer.lower() not in ("y", "yes"):
            print("Reset cancelled.")
            return 0

    safe_rmtree(workspace_dir)
    shutil.copytree(starter_dir, workspace_dir)
    print(f"Reset {chapter_key}/workspace from starter/ (historical stats preserved).")
    return 0


def cmd_mode(args: argparse.Namespace) -> int:
    mode = args.mode.lower()
    if mode not in ("easy", "hard"):
        print("Error: Mode must be 'easy' or 'hard'.", file=sys.stderr)
        return 1
    save_json(CONFIG_PATH, {"mode": mode})
    print(f"Completion mode set to: {mode.upper()}")
    return 0


def parse_grader_results(stdout: str) -> dict[str, tuple[str, str]]:
    parsed: dict[str, tuple[str, str]] = {}
    for raw_line in stdout.splitlines():
        line = raw_line.strip()
        if not line.startswith("RESULT|"):
            continue
        parts = line.split("|", 3)
        if len(parts) != 4:
            continue
        _, task_id, status, message = parts
        status_norm = status.strip().upper()
        if status_norm in ("PASS", "FAIL"):
            parsed[task_id.strip()] = (status_norm, message.strip())
    return parsed


def cmd_check(args: argparse.Namespace) -> int:
    track, chapter, chapter_key = parse_chapter_ref(args.chapter)
    ch_dir = resolve_chapter_dir(track, chapter)
    workspace_dir = ch_dir / "workspace"
    grader_path = GRADERS_DIR / track / chapter / "grade.py"

    if not workspace_dir.is_dir():
        print(
            f"Workspace does not exist yet. Run 'lab start {chapter_key}' first.",
            file=sys.stderr,
        )
        return 1
    if not grader_path.is_file():
        print(f"Error: Hidden grader not found at {grader_path}.", file=sys.stderr)
        return 1

    tasks = load_tasks(ch_dir)
    config = load_config()
    current_mode = config["mode"]

    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    env["JAVA_TOOL_OPTIONS"] = "-Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8"

    tmp_dir = tempfile.mkdtemp(prefix="expresso-check-")
    try:
        temp_ws = Path(tmp_dir) / "workspace"
        shutil.copytree(
            workspace_dir,
            temp_ws,
            ignore=shutil.ignore_patterns("target", "*.class"),
        )
        try:
            proc = subprocess.run(
                [sys.executable, str(grader_path), str(temp_ws)],
                env=env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=CHECK_TIMEOUT_SECONDS,
            )
        except subprocess.TimeoutExpired:
            print(
                f"Error: Grader timed out after {CHECK_TIMEOUT_SECONDS}s for {chapter_key}.",
                file=sys.stderr,
            )
            return 1
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    results = parse_grader_results(proc.stdout)
    missing = [t["id"] for t in tasks if t["id"] not in results]
    if missing:
        print(
            f"Error: Grader output for {chapter_key} did not report tasks: {', '.join(missing)}",
            file=sys.stderr,
        )
        if proc.stdout.strip():
            print("--- Grader stdout ---", file=sys.stderr)
            print(proc.stdout.strip(), file=sys.stderr)
        if proc.stderr.strip():
            print("--- Grader stderr ---", file=sys.stderr)
            print(proc.stderr.strip(), file=sys.stderr)
        return 1

    progress = load_progress()
    ch_state = progress["chapters"].setdefault(
        chapter_key,
        {
            "tasks": {},
            "passed_count": 0,
            "total_count": len(tasks),
            "completed": False,
            "completed_mode": None,
            "last_checked": None,
            "daily_activity": {},
        },
    )
    if "daily_activity" not in ch_state or not isinstance(ch_state["daily_activity"], dict):
        ch_state["daily_activity"] = {}

    prev_completed = bool(ch_state.get("completed", False))
    prev_mode = ch_state.get("completed_mode")
    newly_passed = 0
    passed_count = 0

    print(f"Check Results: {chapter_key} (mode: {current_mode.upper()})")
    print("-" * 72)
    for task in tasks:
        tid = task["id"]
        title = task.get("title", tid)
        status, message = results[tid]
        t_state = ch_state["tasks"].setdefault(
            tid, {"passed": False, "failed_attempts": 0, "hints_used": []}
        )
        was_passed = bool(t_state.get("passed", False))
        if status == "PASS":
            passed_count += 1
            if not was_passed:
                newly_passed += 1
            t_state["passed"] = True
        else:
            t_state["passed"] = False
            t_state["failed_attempts"] = int(t_state.get("failed_attempts", 0)) + 1
        print(f"  [{status}] {tid} ({title}): {message}")

    total_count = len(tasks)
    completed = total_count > 0 and passed_count == total_count
    newly_completed = 1 if (completed and not prev_completed) else 0

    ch_state["passed_count"] = passed_count
    ch_state["total_count"] = total_count
    ch_state["completed"] = completed
    if completed:
        if prev_completed and prev_mode == "hard":
            ch_state["completed_mode"] = "hard"
        else:
            ch_state["completed_mode"] = current_mode
    elif not prev_completed:
        ch_state["completed_mode"] = None
    ch_state["last_checked"] = datetime.now().isoformat(timespec="seconds")

    today_key = date.today().isoformat()
    global_day = progress["activity_by_date"].setdefault(
        today_key, {"checks": 0, "tasks_passed": 0, "chapters_completed": 0}
    )
    ch_day = ch_state["daily_activity"].setdefault(
        today_key, {"checks": 0, "tasks_passed": 0, "chapters_completed": 0}
    )
    for bucket in (global_day, ch_day):
        bucket["checks"] = int(bucket.get("checks", 0)) + 1
        bucket["tasks_passed"] = int(bucket.get("tasks_passed", 0)) + newly_passed
        bucket["chapters_completed"] = (
            int(bucket.get("chapters_completed", 0)) + newly_completed
        )

    save_json(PROGRESS_PATH, progress)
    print("-" * 72)
    print(f"Summary: {passed_count}/{total_count} tasks passed.")
    return 0 if completed else 1


def compute_streaks(activity_by_date: dict[str, dict[str, int]]) -> tuple[int, int]:
    active_dates = sorted(
        date.fromisoformat(d)
        for d, stats in activity_by_date.items()
        if int(stats.get("checks", 0)) > 0
    )
    if not active_dates:
        return 0, 0

    longest = 1
    run = 1
    for prev, curr in zip(active_dates, active_dates[1:]):
        if (curr - prev).days == 1:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 1

    active_set = set(active_dates)
    today = date.today()
    anchor = today if today in active_set else (today - timedelta(days=1))
    current = 0
    while anchor in active_set:
        current += 1
        anchor -= timedelta(days=1)
    return current, longest


def activity_glyph(stats: dict[str, int] | None) -> str:
    if not stats:
        return "·"
    score = (
        int(stats.get("checks", 0))
        + int(stats.get("tasks_passed", 0)) * 2
        + int(stats.get("chapters_completed", 0)) * 3
    )
    if score <= 0:
        return "·"
    if score <= 2:
        return "░"
    if score <= 5:
        return "▒"
    if score <= 9:
        return "▓"
    return "█"


def render_year_board(activity_by_date: dict[str, dict[str, int]]) -> list[str]:
    today = date.today()
    current_week_monday = today - timedelta(days=today.weekday())
    start_monday = current_week_monday - timedelta(weeks=11)
    day_labels = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    lines = ["12-Week Activity Board:"]
    for row in range(7):
        cells = []
        for col in range(12):
            day = start_monday + timedelta(weeks=col, days=row)
            if day > today:
                cells.append(" ")
            else:
                cells.append(activity_glyph(activity_by_date.get(day.isoformat())))
        lines.append(f"  {day_labels[row]} {' '.join(cells)}")
    lines.append("  Legend: · 0  ░ 1-2  ▒ 3-5  ▓ 6-9  █ 10+")
    return lines


def cmd_stats(_args: argparse.Namespace) -> int:
    config = load_config()
    progress = load_progress()
    chapters = discover_chapters()
    total_chapters = len(chapters)
    completed_chapters = 0
    hard_badges = 0

    for track, chapter, _ in chapters:
        ch_state = progress["chapters"].get(f"{track}/{chapter}", {})
        if ch_state.get("completed"):
            completed_chapters += 1
            if ch_state.get("completed_mode") == "hard":
                hard_badges += 1

    current_streak, longest_streak = compute_streaks(progress["activity_by_date"])

    print(f"project-expresso Stats | Active Mode: {config['mode'].upper()}")
    print("=" * 60)
    print(f"Chapters Completed : {completed_chapters}/{total_chapters}")
    print(f"Hard Mode Badges   : {hard_badges}")
    print(f"Current Streak     : {current_streak} day(s)")
    print(f"Longest Streak     : {longest_streak} day(s)")
    print()
    for line in render_year_board(progress["activity_by_date"]):
        print(line)

    weak_spots: list[tuple[int, bool, int, str, str, list[int], bool]] = []
    for ch_key, ch_state in progress["chapters"].items():
        if not isinstance(ch_state, dict):
            continue
        for tid, t_state in ch_state.get("tasks", {}).items():
            fails = int(t_state.get("failed_attempts", 0))
            hints = t_state.get("hints_used", [])
            passed = bool(t_state.get("passed", False))
            if fails > 0 or hints:
                score = fails * 2 + len(hints)
                weak_spots.append((score, not passed, fails, ch_key, tid, hints, passed))

    weak_spots.sort(key=lambda item: (-item[0], item[6], -item[2], item[3], item[4]))
    print()
    print("Top 5 Weak Spots:")
    if not weak_spots:
        print("  None recorded yet.")
    else:
        for _, _, fails, ch_key, tid, hints, passed in weak_spots[:5]:
            state_tag = "PASS" if passed else "FAIL"
            hints_str = ",".join(str(h) for h in hints) if hints else "none"
            print(
                f"  - {ch_key} {tid} [{state_tag}]: {fails} failed attempt(s), hints used: {hints_str}"
            )
    return 0


def cmd_state_clear(args: argparse.Namespace) -> int:
    _, _, chapter_key = parse_chapter_ref(args.chapter)
    progress = load_progress()
    ch_state = progress["chapters"].pop(chapter_key, None)
    if ch_state is None:
        print(f"No recorded state for {chapter_key}.")
        return 0

    ch_daily = ch_state.get("daily_activity", {})
    if isinstance(ch_daily, dict):
        for day_key, deltas in ch_daily.items():
            global_day = progress["activity_by_date"].get(day_key)
            if not isinstance(global_day, dict):
                continue
            for field in ("checks", "tasks_passed", "chapters_completed"):
                global_day[field] = max(
                    0, int(global_day.get(field, 0)) - int(deltas.get(field, 0))
                )
            if all(int(global_day.get(f, 0)) == 0 for f in ("checks", "tasks_passed", "chapters_completed")):
                progress["activity_by_date"].pop(day_key, None)

    save_json(PROGRESS_PATH, progress)
    print(f"Cleared state for {chapter_key} from {PROGRESS_PATH}.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lab",
        description="project-expresso native Java 25 + Spring Boot 4.1.3 lab CLI",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List all tracks, chapters, and progress")
    p_list.set_defaults(func=cmd_list)

    p_start = sub.add_parser("start", help="Initialize workspace from starter/")
    p_start.add_argument("chapter", help="Chapter path: <track>/<chapter-slug>")
    p_start.set_defaults(func=cmd_start)

    p_tasks = sub.add_parser("tasks", help="Display tasks for a chapter")
    p_tasks.add_argument("chapter", help="Chapter path: <track>/<chapter-slug>")
    p_tasks.set_defaults(func=cmd_tasks)

    p_hint = sub.add_parser("hint", help="Reveal progressive hint (1, 2, or 3)")
    p_hint.add_argument("chapter", help="Chapter path: <track>/<chapter-slug>")
    p_hint.add_argument("task_id", help="Task ID (e.g. task-1)")
    p_hint.add_argument("level", help="Hint level: 1, 2, or 3")
    p_hint.set_defaults(func=cmd_hint)

    p_reset = sub.add_parser("reset", help="Restore workspace/ from starter/")
    p_reset.add_argument("chapter", help="Chapter path: <track>/<chapter-slug>")
    p_reset.add_argument("--force", action="store_true", help="Skip confirmation prompt")
    p_reset.set_defaults(func=cmd_reset)

    p_mode = sub.add_parser("mode", help="Set completion mode (easy or hard)")
    p_mode.add_argument("mode", choices=["easy", "hard"], help="Completion mode")
    p_mode.set_defaults(func=cmd_mode)

    p_check = sub.add_parser("check", help="Run isolated offline grading for a chapter")
    p_check.add_argument("chapter", help="Chapter path: <track>/<chapter-slug>")
    p_check.set_defaults(func=cmd_check)

    p_stats = sub.add_parser("stats", help="Display progress, streaks, and weak spots")
    p_stats.set_defaults(func=cmd_stats)

    p_clear = sub.add_parser(
        "state-clear", help="Builder Mode utility to clear one chapter from progress"
    )
    p_clear.add_argument("chapter", help="Chapter path: <track>/<chapter-slug>")
    p_clear.set_defaults(func=cmd_state_clear)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ValueError, FileNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
