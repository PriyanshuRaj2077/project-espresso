# `project-expresso` Native CLI & Chapter Contract

`project-expresso` runs natively on Windows with **Java 25**, **Maven Offline Mode (`mvn -o`)**, and **Python 3.10+** (standard library only — zero third-party pip packages, no Docker).

---

## 1. Chapter Directory Contract

Every chapter lives at:

```text
tracks/<track>/<chapter-slug>/
├── lesson.md      # 4 sections: Problem Context, Concise Concept Lesson, Your Turn, Interview Defense
├── tasks.json     # Ordered task definitions
├── hints.json     # 3 progressive hints per task ("1", "2", "3")
├── starter/       # Immutable clean initial files used by `lab start` and `lab reset`
└── workspace/     # Learner's editable working directory
```

### `tasks.json` Schema

Ordered JSON array of task objects:

```json
[
  {
    "id": "task-1",
    "title": "Short task title",
    "description": "What the learner must implement or explain.",
    "interview": false
  }
]
```

### `hints.json` Schema

JSON object keyed by task ID, with levels `"1"`, `"2"`, and `"3"`:

```json
{
  "task-1": {
    "1": "Concept nudge",
    "2": "Debugging direction",
    "3": "High-level structure without copy-pasteable solution code"
  }
}
```

---

## 2. Hidden Grader Contract

Each chapter's hidden grader lives at:

```text
.hidden-graders/<track>/<chapter-slug>/
└── grade.py       # Cross-platform Python 3 script (NO bash .sh scripts)
```

### Invocation

`lab check <track>/<chapter-slug>` copies `workspace/` into an isolated `tempfile.TemporaryDirectory()` (excluding `target/` and `*.class`), then invokes:

```text
python grade.py <temp_workspace_dir>
```

with environment variables:
- `PYTHONUTF8=1`
- `JAVA_TOOL_OPTIONS=-Dfile.encoding=UTF-8`

so UTF-8 characters (including `₹`) work reliably on Windows stdout.

### Strict Machine-Readable Grader Output Contract

For **every** task in `tasks.json`, `grade.py` **MUST** print exactly one parseable line to `stdout`:

```text
RESULT|<task-id>|<PASS or FAIL>|<concise non-spoiler diagnostic message>
```

- **Exit code `0`:** every task passed.
- **Exit code `1`:** one or more tasks failed.
- **Spoiler guard:** diagnostics must never print reference solution code.

---

## 3. CLI Commands

Run via `.\cli\lab.cmd` (PowerShell/CMD) or `./cli/lab` (Git Bash/Linux/macOS):

- `lab list` — List all tracks and chapters with current progress and Hard Mode badges.
- `lab start <track>/<chapter>` — Copy `starter/` to `workspace/` (only if `workspace/` does not exist) and print `lesson.md` path + tasks.
- `lab tasks <track>/<chapter>` — Display ordered tasks for the chapter.
- `lab hint <track>/<chapter> <task-id> <1|2|3>` — Reveal progressive hint (`2` requires `1`; `3` requires `2` and is locked in Hard Mode).
- `lab reset <track>/<chapter> [--force]` — Wipe `workspace/` and restore from `starter/` (preserves `.lab-state/` stats/streaks).
- `lab mode <easy|hard>` — Set active completion mode in `.lab-state/config.json` (default: `easy`).
- `lab check <track>/<chapter>` — Run isolated offline grading and record results in `.lab-state/progress.json`.
- `lab stats` — Display completions, Hard Mode badges, daily streak, 12-week ASCII Year Board, and top 5 weak spots.
- `lab state-clear <track>/<chapter>` — Remove one chapter's test entries and its sole activity contributions from `.lab-state/progress.json`.

### Live Spring Boot Runner

```powershell
.\cli\run-app.cmd <track>/<chapter>
```

Validates `tracks/<track>/<chapter>/workspace/pom.xml`, resolves `mvn` natively, and launches `mvn -o spring-boot:run` with UTF-8 encoding so `http://localhost:8081` is immediately reachable.
