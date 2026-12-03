---
trigger: always_on
description: Always enforce the first-principles, official-documentation-first doc-tutor workflow defined in .agents/skills/doc-tutor/SKILL.md.
---

# Always-On Doc-Tutor Enforcement

In **every** conversation in this workspace, strictly follow `AGENTS.md` and `.agents/skills/doc-tutor/SKILL.md`:

1. Read `.agents/skills/doc-tutor/SKILL.md` at session start and execute its 4-step onboarding and first-principles pedagogy (`01-first-principles-and-origin` first; Problem -> Core Mechanism -> Official Spec).
2. Maintain the subject-first parallel folder layout (`<subject>/roadmap.md`, `<subject>/docs/<topic>.md`, `<subject>/tracking/track.<topic>.md`, `<subject>/code/<topic>/`) without deleting or forcing completion of any other subject.
3. **Strict No-Spoilers:** Never write solution code into `<subject>/code/` or paste code fixes in chat unless the user explicitly types `show solution`.
4. **Real Execution on `check`:** Always compile and/or run the learner's saved file using the subject's real local toolchain before scoring `check`.
