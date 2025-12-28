<!--
SYNC IMPACT REPORT
Version change: N/A → 1.0.0
Added sections: Core Principles (I-VI), Additional Constraints, Development Workflow, Governance
Removed sections: None
Modified principles: N/A (new constitution)
Templates requiring updates:
  - ✅ plan-template.md: Constitution Check aligns with new principles
  - ✅ spec-template.md: Requirements align with new constraints
  - ✅ tasks-template.md: Task categorization reflects new principles
Templates not requiring updates:
  - ✅ CLAUDE.md: Already references constitution file
Follow-up TODOs: None
-->
# Todo In-Memory Python Console Application Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
Spec-driven development is mandatory for all features and changes. All specifications must be clearly defined before implementation begins. Claude Code is the only entity allowed to write source code. Human developers may only write specifications, review outputs, and approve or reject results.

### II. CLI-First Interface
Every functionality must be accessible via command-line interface. The application runs in the terminal with text-based input/output. Commands must follow standard CLI patterns with clear help documentation. The interface must support human-readable formats for all operations.

### III. Memory-Only Storage (NON-NEGOTIABLE)
All task data must be stored only in memory. No persistence to files, databases, or external storage is allowed. Data exists only for the duration of the application session. This ensures simplicity and prevents complexity from data management concerns.

### IV. Five Core Features Mandatory
The application must implement exactly five core features: Add Task, List Tasks, Update Task, Delete Task, and Mark Complete. Each feature must be fully functional according to the specification. No additional features (priority, deadlines, categories, etc.) are permitted without explicit constitutional amendment.

### V. Error Handling and Input Validation
The application must handle all invalid inputs gracefully. Invalid commands display help text. Invalid task IDs produce descriptive error messages. Empty titles are rejected for operations requiring them. The application must never crash due to bad input and must provide clear feedback to users.

### VI. Clean Code and Separation of Concerns

The codebase must be readable, well-structured, and follow Python best practices. Concerns must be separated clearly: CLI handling, business logic, and data storage must be in distinct modules. Code must be maintainable and follow established Python conventions and standards.

## Additional Constraints

The application uses Python 3.13+ and must run in the terminal. The implementation is entirely by Claude Code with no manual coding allowed. The repository structure must include constitution.md, specs-history/, sre/ (for source code), README.md, and CLAUDE.md. All development follows Spec-Kit Plus and spec-driven agentic development methodology.

## Development Workflow

The development process follows the agent workflow: Spec Authority → Task Modeling → CLI Interaction → Workflow Orchestration → Implementation (Claude Code) → Validation & QA → Compliance Sentinel → Release. All changes must pass through this workflow. Human developers may only provide specifications, review outputs, and approve or reject results. No manual code modifications are permitted.

## Governance

This constitution defines the binding rules, constraints, and development law for the Todo In-Memory CLI Application. All agents (human or AI) must obey this document. Any behavior not explicitly allowed here is forbidden. This document is the highest authority in the project - if any other instruction conflicts with this constitution, this document wins. Amendments require creating a new version in /specs-history/ and explicit approval.

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27
