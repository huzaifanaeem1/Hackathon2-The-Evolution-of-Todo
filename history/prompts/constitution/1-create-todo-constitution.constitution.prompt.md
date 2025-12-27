---
id: 1
title: Create Todo Constitution
stage: constitution
date: 2025-12-26
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-app
branch: master
user: user
command: /sp.constitution
labels: [constitution,spec-driven,todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

Project Name:
The Evolution of Todo – Phase I (In-Memory CLI App)

System Goal:
Build a clean, spec-driven, in-memory Python console Todo application.
Students act as Product Architects, not coders.
All development must follow the Agentic Dev Stack workflow.

Core Rules:
1. No manual coding is allowed.
   - All code must be generated via Claude Code.
   - Humans only write specifications, plans, and feedback.

2. Spec-Driven Development is mandatory.
   - Constitution → Specification → Plan → Tasks → Implementation
   - Every change must be traceable to a spec.

3. Clean Architecture First.
   - Clear separation of concerns.
   - No monolithic scripts.
   - Readable, maintainable Python structure.

4. Deterministic & Testable Behavior.
   - Each feature must be predictable.
   - No hidden state or side effects.

5. Scope Discipline.
   - This phase is CLI-only.
   - In-memory storage only (no files, no DB).
   - No async, no networking, no cloud concepts yet.

Technology Constraints:
- Python 3.13+
- UV for environment management
- Console-based interface only

Definition of Done:
- CLI app runs locally
- All 5 basic Todo features work correctly
- Repo contains full spec history and documentation
- No unused code or speculative features

## Response snapshot

Created the project constitution for "The Evolution of Todo – Phase I (In-Memory CLI App)" with six core principles:
1. No Manual Coding (NON-NEGOTIABLE)
2. Spec-Driven Development (NON-NEGOTIABLE)
3. Clean Architecture First
4. Deterministic & Testable Behavior
5. Scope Discipline (NON-NEGOTIABLE)
6. Technology Standards

Also included sections for Additional Constraints, Development Workflow, and Governance, with a Sync Impact Report at the top.

## Outcome

- ✅ Impact: Created initial project constitution with all required principles and governance structure
- 🧪 Tests: N/A
- 📁 Files: Updated .specify/memory/constitution.md with project-specific constitution
- 🔁 Next prompts: Proceed with specification creation using /sp.specify
- 🧠 Reflection: Constitution properly reflects all project requirements and constraints

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create specification based on this constitution