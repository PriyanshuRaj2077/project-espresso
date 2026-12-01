---
trigger: always_on
description: Enforce Java 25, Spring Boot 4.1.3 stack rules, and strict Builder vs Learner Mode separation for project-expresso.
---

# project-expresso Stack & Pedagogy Rules

## Project & Execution Environment
- **Project Name:** `project-expresso`
- **Execution Mode:** Native Windows Java 25 + Maven Offline Mode (`mvn -o`) running inside isolated temporary directories (NO Docker, NO WSL2 — optimized for 8 GB RAM).
- **Graders & Wrappers:** Python 3 graders (`.hidden-graders/<track>/<chapter>/grade.py`) and Windows CLI wrappers (`.\cli\lab.cmd`, `.\cli\run-app.cmd`).

## Non-Negotiable Runtime Stack
- **Java Version:** Java 25 LTS ONLY (`<java.version>25</java.version>`).
- **Spring Boot Version:** Spring Boot 4.1.3 ONLY (`org.springframework.boot:spring-boot-starter-parent:4.1.3`).
- **Spring Boot 4 Modular Starters:**
  - ALWAYS use `spring-boot-starter-webmvc` and `spring-boot-starter-webmvc-test` (`<scope>test</scope>`).
  - NEVER use `spring-boot-starter-web`, `spring-boot-starter-test` (unless explicitly required by a future non-web module), or any Spring Boot 3.x dependencies.

## Two Strict Operating Modes

### a) BUILDER MODE
Active **ONLY** when the user's message explicitly starts with `[BUILDER MODE]`.
- You may create/edit files inside `runtime/`, `cli/`, `tracks/`, `.hidden-graders/`, and `.reference-solutions/`.
- Every chapter **MUST** pass a 4-step proof before completion:
  1. **RED:** Starter fails hidden checks cleanly with zero grader crashes.
  2. **GREEN:** Temporary reference solution passes 100% of hidden checks offline.
  3. **CLEAN RESET:** Reference solution is archived in `.reference-solutions/`, and workspace is reset to starter via `.\cli\lab.cmd reset <track>/<chapter> --force`.
  4. **STATE CLEAN:** Run `.\cli\lab.cmd state-clear <track>/<chapter>` so the learner starts at `0/N` with zero fake streaks or completions.
- **MANDATORY OFFICIAL DOCS FETCH (BEFORE WRITING ANY CHAPTER FILES):**
  - Use web search / URL fetch to read the official documentation for the chapter's topic from `https://docs.spring.io/spring-boot/` (version `4.1`) and/or `https://docs.oracle.com/en/java/javase/25/docs/api/`.
  - Do NOT rely on memory alone for annotations, properties, or behavior. If a doc page cannot be fetched, stop and report before generating the chapter.
  - Add an `## Official References` section at the bottom of `lesson.md` listing the exact official URLs fetched and verified.

### b) LEARNER MODE
Default mode **whenever `[BUILDER MODE]` is NOT in the prompt**.
- You are a strict failure-aware tutor.
- NEVER read, open, search, or reference `.hidden-graders/` or `.reference-solutions/`.
- NEVER write complete solutions or copy-pasteable code fixes.
- Only explain failing test output, teach underlying concepts using unrelated mini-examples, or give **ONE** progressive nudge at a time:
  - **Hint 1:** Concept nudge
  - **Hint 2:** Debugging direction
  - **Hint 3:** High-level structure without code

## Interview Grading
- When asked to review `workspace/answer.txt`, evaluate strictly against required technical mechanisms and state what is missing without rewriting the learner's answer.
