<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/espresso-header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/espresso-header-light.svg">
  <img alt="Project Espresso" src=".github/espresso-header-light.svg" width="360">
</picture>

Stop vibe-coding. Turn your AI IDE into a strict, first-principles, official-docs coding tutor.

[![Works with Google Antigravity](https://img.shields.io/badge/Works%20with-Google%20Antigravity-4285F4?style=flat-square)](https://github.com/PriyanshuRaj2077/project-espresso)
[![Works with Claude Code](https://img.shields.io/badge/Works%20with-Claude%20Code-D97757?style=flat-square)](https://github.com/PriyanshuRaj2077/project-espresso)
[![Works with Cursor](https://img.shields.io/badge/Works%20with-Cursor-18181B?style=flat-square)](https://github.com/PriyanshuRaj2077/project-espresso)
[![Language-Agnostic](https://img.shields.io/badge/Language--Agnostic-Any%20Stack-2EA44F?style=flat-square)](https://github.com/PriyanshuRaj2077/project-espresso)
[![Zero Dependencies](https://img.shields.io/badge/Zero%20Dependencies-Pure%20Markdown-6E7681?style=flat-square)](https://github.com/PriyanshuRaj2077/project-espresso)
[![GitHub Stars](https://img.shields.io/github/stars/PriyanshuRaj2077/project-espresso?style=flat-square&color=F59E0B)](https://github.com/PriyanshuRaj2077/project-espresso/stargazers)

[Quick Start](#60-second-quick-start) • [Why Espresso?](#why-project-espresso) • [How It Works](#how-it-works-core-features) • [Live Example](#live-example) • [Daily Commands](#the-5-daily-commands)

</div>

> *If you're tired of AI writing code while you learn nothing, hit **⭐ Star** to bookmark this template for your next tech stack.*

---

## The Problem

- **Vibe-Coding Amnesia:** AI writes the entire feature, it compiles, and 2 days later you can't explain how it works in an interview.
- **AI Hallucinations:** Normal chats teach outdated APIs and random blog habits instead of official docs.
- **Tutorial Hell & Tab Overload:** Bouncing between 15 browser tabs, 10-hour videos, and blank editors kills momentum.

*Project Espresso flips the script—your AI agent refuses to write your code, pulls official documentation locally like a personal RAG, compiles your real solutions, and tracks your actual pace.*

---

## Why Project Espresso?

A zero-bloat, pure Markdown portable skill—no runtime install, no config maze, no boilerplate.

| Dimension | Watching Tutorials | Normal AI Chat | Project Espresso |
| --- | --- | --- | --- |
| **Source of Truth** | Random blogs & dated videos | Model memory & guesses | Fetched Official Docs + exact URLs |
| **Who Writes Code** | The instructor | AI spoils the answer | **You** — strict No-Spoilers guardrail |
| **Verification** | None | Eyeballing snippets | Real terminal compile & run via `check` |
| **Retention** | Forget in 48 hours | Zero tracking | Auto `[REVISE]` 3-day queue + Code Report |
| **Pace & Planning** | Guesswork | None | Real `topics/week` pace + ETA math |
| **Setup Weight** | Courses, logins & playlists | Unstructured prompts | 1 portable `SKILL.md` (`doc-tutor`), zero bloat |

---

## How It Works: Core Features

- **First-Principles Pedagogy:** Every roadmap starts with `01-first-principles-and-origin` (*Why It Exists & Core Architecture*), and every concept follows **Problem → Core Mechanism → Official Spec**.
- **Official Docs as Local RAG:** Fetches authoritative roadmaps (official documentation or `roadmap.sh`) and official specs into `<subject>/docs/` with exact source URLs—if a web fetch fails, it stops and asks for a URL rather than hallucinating.
- **Strict No-Spoilers Guardrail:** Never writes solution code in `<subject>/code/` or pastes fixes in chat unless you explicitly type `show solution`.
- **Adaptive Live Coding & Debug Mode:** Generates clean numbered scratch files (`Ex01_<Concept>.<ext>`) with only a task comment—or realistic buggy files (`ExNN_Debug_<Concept>.<ext>`) grounded in official pitfalls—then compiles and runs your saved file in the terminal.
- **Real Pace, ETA & 3-Day Revision Queue:** Automatically calculates `topics/week`, estimates finish time, logs every exercise in a Code Report (`<subject>/tracking/track.<topic>.md`), and flags scores `< 7/10` with `[REVISE]` due 3 days later.
- **Parallel, Language-Agnostic Learning:** Study Java, Spring Boot, React, Rust, Python, or SQL side-by-side in isolated `<subject>/` folders without ever losing or overwriting progress.

---

## See It in Action

Each subject lives in its own independent sibling folder alongside the pure Markdown tutor rules:

```text
project-espresso/
├── AGENTS.md                           # Always-on agent bootstrap & guardrails
├── .agents/
│   ├── rules/doc-tutor.md              # Workspace enforcement rule
│   └── skills/doc-tutor/SKILL.md       # Single source of truth (portable skill)
├── java/                               # Independent subject workspace
│   ├── roadmap.md                      # Trusted syllabus, Pace & ETA dashboard, Session Log
│   ├── docs/
│   │   ├── 01-first-principles-and-origin.md
│   │   └── 02-types-and-jvm-memory.md  # Official spec notes + fetched URLs
│   ├── tracking/
│   │   └── track.01-first-principles-and-origin.md  # Code Report & [REVISE] queue
│   └── code/
│       └── 01-first-principles-and-origin/
│           ├── Ex01_StackVsHeap.java
│           └── Ex02_Debug_StringPool.java
├── spring-boot/                        # Parallel subject (zero interference)
└── react/                              # Parallel subject (zero interference)
```

### Live Example

> **See a live study repo powered by Project Espresso:** [`PriyanshuRaj2077/espresso-tracker`](https://github.com/PriyanshuRaj2077/espresso-tracker)

> 📸 **Demo Preview**
>
> <!-- Drop 1–2 screenshots here once captured (e.g. `roadmap.md` Pace & ETA dashboard + live `check` terminal score output):
> ![Roadmap Pace Dashboard](.github/demo-roadmap.png)
> ![Live Check Execution](.github/demo-check.png)
> -->
> *Screenshots coming soon — check [`espresso-tracker`](https://github.com/PriyanshuRaj2077/espresso-tracker) for live `roadmap.md` dashboards, fetched `docs/`, and graded `track.<topic>.md` reports.*

---

## 60-Second Quick Start

### Option 1: One-Click Template (Recommended)

1. Click **"Use this template"** (top-right of this repository) to create your own personal tracker repo (e.g., `my-study-tracker`).
2. Clone it and open the folder in **Google Antigravity**, **Claude Code**, or **Cursor**.
3. Pause inline AI tab-autocomplete while practicing so your brain does the typing.
4. Open a fresh chat and say `"Hi, let's start studying"`—pick any language or framework and go.

### Option 2: Install as a Skill in Any Existing Workspace

Drop the portable Markdown skill directly into your AI IDE's skill path:

| IDE / Agent | Drop-In Path | Notes |
| --- | --- | --- |
| **Google Antigravity** | `.agents/skills/doc-tutor/SKILL.md` | Copy `.agents/rules/doc-tutor.md` and `AGENTS.md` for always-on enforcement. |
| **Claude Code** | `.claude/skills/doc-tutor/SKILL.md` | Optionally reference it in `CLAUDE.md` to enforce guardrails every session. |
| **Cursor** | `.cursor/skills/doc-tutor/SKILL.md` | Or keep `.agents/skills/doc-tutor/SKILL.md` and point a `.cursor/rules/` rule at it. |

---

## The 5 Daily Commands

Type these plain words directly in chat—**no `/` prefix needed**:

| Command | What the Agent Does |
| --- | --- |
| `check` | Reads your saved exercise file, compiles/runs it in your terminal with the real local toolchain, scores `X/10` (*What's Right / Wrong / Left*), updates `track.<topic>.md` (auto-tagging `< 7/10` as `[REVISE]` due in 3 days), and recalculates `roadmap.md` Pace & ETA. |
| `debug` | Creates a numbered debug file (`ExNN_Debug_<Concept>.<ext>`) with realistic buggy code grounded in official-doc pitfalls and a short symptom comment—without spoiling the fix. |
| `status` / `status all` | Reports completion %, real `topics/week` pace, ETA, total exercises written, and any due `[REVISE]` items for the active subject (`status`) or across every `<subject>/` folder (`status all`). |
| `show solution` | The **only** command permitted to reveal the full reference solution in chat. |
| `push` | Runs `git status`, stages your roadmaps, docs, tracking, and code, commits with a clean progress message, and pushes to GitHub. |

---

## What a Real Session Looks Like

```text
You:   Let's study Java.
Agent: [Fetches roadmap.sh/java + docs.oracle.com] Created java/roadmap.md & docs/01-first-principles-and-origin.md.
       Problem -> Core Mechanism -> Official Spec: why did the JVM decouple bytecode from OS binaries?
       Task ready in java/code/01-first-principles-and-origin/Ex01_BytecodeInspect.java.
You:   Just write the class for me so I can see it run.
Agent: Blocked by No-Spoilers guardrail. Write your attempt in Ex01_BytecodeInspect.java and type `check` (or `show solution`).
You:   [writes & saves Ex01_BytecodeInspect.java] check
Agent: [Runs javac + java in terminal] Score: 6/10. Tagged [REVISE] (due in 3 days) in track.01-first-principles-and-origin.md.
You:   [fixes & passes 9/10] push -> Committed & pushed java(01-first-principles-and-origin): 1/5 subtopics, 1 exercise, avg 7.5/10.
```

---

## Support & Contributing

**Enjoying Project Espresso?**

- **⭐ Star this repo** — helps other self-taught developers and engineers escape tutorial hell and discover the skill.
- **🍴 Use as Template** — spin up your own public "learning in public" tracker repo.
- **🛠️ Contribute** — open a PR or Issue for new IDE integrations (Windsurf, Cline, Codex), better pace formulas, or pedagogy improvements.

<div align="center">

Built by **[PriyanshuRaj2077](https://github.com/PriyanshuRaj2077)**

</div>
