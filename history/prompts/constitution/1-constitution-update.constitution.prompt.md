---
id: 1
title: constitution-update
stage: constitution
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Claude Code
command: sp.constitution
labels: ["constitution","spec-driven-development","todo-app"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---
\n
## Prompt
\n
```text
# /sp.constitution

## Project Title

**Phase I: Todo In-Memory Python Console Application**

---

## 1. Purpose of This Constitution

This constitution defines the **binding rules, constraints, and development law** for the Todo In-Memory CLI Application.

All agents (human or AI) **must obey this document**. Any behavior not explicitly allowed here is forbidden.

This project follows **Spec-Kit Plus** and **spec-driven agentic development**.

---

## 2. Core Objective

Build a **command-line todo application** that:

* Runs in the terminal
* Uses **Python 3.13+**
* Stores tasks **only in memory**
* Implements **exactly five (5) core features**
* Is implemented **entirely by Claude Code** (no manual coding)

---

## 3. Non-Negotiable Constraints

### 3.1 Development Method

* Spec-driven development is mandatory
* Claude Code is the **only entity allowed to write source code**
* Human developers may only:

  * Write specifications
  * Review outputs
  * Approve or reject resultson status

### 6.4 Delete Task

* Permanently removes task
* Requires valid task ID
* Action is irreversible

### 6.5 Mark Complete

* Toggles completion status
* Requires valid task ID

---

## 7. Error Handling Rules

* Invalid command → display help
* Invalid ID → descriptive error
* Empty title → reject operation
* Application must never crash due to bad input

---

## 8. Clean Code & Structure Rules

The generated code MUST:

* Be readable and well-structured
* Separate concerns clearly:

  * CLI handling
  * Business logic
  * Data storage
* Follow Python best practices

---

## 9. Repository Structure (Mandatory)

The GitHub repository MUST contain:

```
/constitution.md          (this file)
/specs-history/           (all specification versions)
/sre/                     (Python source code)
README.md                 (setup & usage)
CLAUDE.md                 (Claude Code instructions)
```

---

## 10. Prohibited Actions

The following are strictly forbidden:

* Adding extra features (priority, deadlines, auth, etc.)
* Persisting data
* Manual code edits
* Refactoring without spec changes
* Using external libraries without specification

---

## 11. Validation & Compliance

Before release, the system MUST:

* Pass all command-level behaviors
* Implement all five features
* Respect memory-only constraint
* Follow this constitution exactly

Any violation = **automatic rejection**.

---

## 12. Amendment Rule

This constitution may only be changed by:

* Creating a new version in `/specs-history/`
* Explicitly approving the change

No silent changes are allowed.

---

## 13. Authority Clause

This document is the **highest authority** in the project.

If any other instruction conflicts with this constitution, **this document wins**.

---

**End
```
\n
## Response snapshot
\n
Updated the constitution template at `.specify/memory/constitution.md` to reflect the Todo In-Memory Python Console Application requirements. The new constitution includes six core principles: Spec-Driven Development (NON-NEGOTIABLE), CLI-First Interface, Memory-Only Storage (NON-NEGOTIABLE), Five Core Features Mandatory, Error Handling and Input Validation, and Clean Code and Separation of Concerns. The document also defines Additional Constraints, Development Workflow, and Governance sections. A Sync Impact Report was added to document the changes made to templates and dependencies.
\n
## Outcome
\n
- ✅ Impact: Created new constitution file with project-specific principles and constraints
- 🧪 Tests: No tests required for constitution update
- 📁 Files: Updated .specify/memory/constitution.md with new content
- 🔁 Next prompts: Implementation of the todo application according to the constitution
- 🧠 Reflection: The constitution now clearly defines the boundaries and rules for the todo application project
\n
## Evaluation notes (flywheel)
\n
- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementing the todo application according to the constitution