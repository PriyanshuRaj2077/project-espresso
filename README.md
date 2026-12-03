# project-espresso

A language-agnostic, first-principles, official-documentation-first learning hub powered by `.agents/skills/doc-tutor/SKILL.md`.

## Layout

The repository root holds only rule/skill files and one folder per subject (`<subject>/`), enabling parallel learning across multiple technologies without coupling or boilerplate.

```text
.
├── .agents/          # Workspace skills & rules (doc-tutor)
├── AGENTS.md         # Core agent instructions
├── .gitignore
├── README.md
└── <subject>/        # Independent subject workspaces (e.g., java-25/, spring-boot/, react/)
```

## Daily Chat Commands

Type any of these commands directly in chat (no slash needed):

- `check` — Verify your current solution against the active subject's topic/tests and official docs.
- `debug` — Diagnose failing code or errors step-by-step without spoiling the full solution.
- `status` (`status all`) — Inspect progress in the current subject or across all subjects.
- `show solution` — Reveal the verified reference explanation/solution after attempting or requesting it.
- `push` — Stage, commit, and push verified progress to GitHub.
