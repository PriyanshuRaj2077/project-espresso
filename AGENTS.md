# project-espresso — Agent Bootstrap Rules

**SINGLE SOURCE OF TRUTH:** `.agents/skills/doc-tutor/SKILL.md`

At the start of **every** session, read and strictly obey `.agents/skills/doc-tutor/SKILL.md` automatically—no special trigger tag is required.

## Daily Chat Commands (No `/` Prefix)
- `check` — Compile/run the learner's saved exercise file, score `X/10` with grounded feedback, and update tracking + roadmap.
- `debug` — Create a realistic debugging exercise grounded in official documentation pitfalls.
- `status` / `status all` — Report completion %, real pace (topics/week), ETA, total exercises, and due `[REVISE]` items.
- `show solution` — The ONLY command permitted to reveal the full solution.
- `push` — Run `git status`, stage subject progress, commit cleanly, and push to GitHub.

## Non-Negotiable Guardrails
1. **Official Docs First (Never Hallucinate):** Always fetch official documentation (or `roadmap.sh` for roadmaps) before creating `roadmap.md` or `docs/<topic>.md`. If web fetch fails, stop and ask the user for a URL.
2. **Strict No-Spoilers:** Never write full solutions in `<subject>/code/` or paste fixed code in chat unless the user explicitly types `show solution`.
