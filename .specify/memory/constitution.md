<!-- SYNC IMPACT REPORT
Version change: 1.0.0 -> 1.1.0
Modified principles: Phase I principles expanded with Intermediate Level features
Added sections: Technology Stack & Dependencies, Data Model Evolution Rules, CLI & User Experience Principles, Feature-Specific Rules, Code Quality & Clean Code Mandates, Development Process Constraints, Evolution & Phase Rules
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending review
- README.md ⚠ pending review
Follow-up TODOs: None
-->

# The Evolution of Todo - Phase I & II Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Preamble
This constitution establishes the foundational rules, principles, and guidelines for developing a basic in-memory todo console application. It governs the spec-driven, AI-only development workflow ensuring adherence to clean code practices and the specified technology stack. All development activities must follow the prescribed agentic workflow: Spec → Plan → Tasks → Implement via AI. This constitution now includes provisions for both Phase I (basic CRUD) and Phase II (Intermediate Level) features.

## Core Principles

### Spec-Driven Development
<!-- Example: I. Library-First -->
All code must originate from detailed specifications refined iteratively. Features are designed and validated in specification documents before any implementation begins. Specifications must include acceptance criteria, edge cases, and test scenarios.
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### No Manual Coding
<!-- Example: II. CLI Interface -->
All implementation must be performed exclusively through qwen AI assistance; human role is limited to prompting, reviewing, and approving generated code. No manual code editing or writing is permitted during the implementation phase.
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### Clean Code Adherence
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
All code must follow PEP8 standards, maintain modular structure, use meaningful names, and include comprehensive error handling. Code quality is verified through static analysis tools and peer review.
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### Iteration and Transparency
<!-- Example: IV. Integration Testing -->
All specifications, prompts, and development iterations must be tracked and documented in the repository. This ensures transparency and reproducibility of the development process.
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### Technology Stack Compliance
Development must utilize UV for project setup and dependency management, Python 3.13+, and prefer standard library modules. Any additional dependencies must be justified and approved.
- Python 3.13+ only
- UV for project/dependency management (pyproject.toml)
- No external libraries for CLI features in Intermediate (use only built-ins: input, print, dataclasses, datetime, typing, collections)
- Allowed: dataclasses for models, list/dict for storage, enum if needed for status/priority
- Forbidden: rich, click, typer, colorama, any TUI libs (keep pure console), any persistence libs
- All code MUST use type hints (from typing import ...), follow PEP 8, and be readable/self-documenting

### Functional Boundaries
The application must implement exactly 5 core features from Phase I: Add task (with title and description), View tasks with status, Update task, Delete by ID, and Mark complete/incomplete. Storage is limited to in-memory solutions (lists, dictionaries, or classes). The interface must be CLI-based with proper input validation.

## Project DNA & Overall Philosophy
- This is "The Evolution of Todo" – a progressive, phase-based todo app demo for hackathon showcasing agentic dev workflow (spec → plan → tasks → qwen implementation).
- Always CLI-first, console-based interaction only (no GUI, web, or mobile until later phases).
- In-memory storage ONLY until persistence phase is explicitly specified (no files, JSON, SQLite, etc. in Intermediate).
- Every feature addition must maintain backward compatibility with previous phases (basic features always work as before).

## Data Model Evolution Rules
- Task model starts as: id (int, auto-increment), title (str), description (str), completed (bool)
- For Intermediate Level: ADD these optional fields ONLY when feature requires:
  - priority (str or enum: "high", "medium", "low" – default "medium")
  - tags (list[str] – e.g., ["work", "home"] – empty list default)
- New fields MUST be optional/backward compatible (existing tasks get defaults)
- Never remove or rename existing fields
- Use dataclass with field(default=...) for clean defaults

## CLI & User Experience Principles
- Keep simple text-based menu OR command-line style (e.g., "add", "list", "prioritize 3 high", "tag 5 work project", "search keyword", "filter completed", "sort priority")
- All new commands MUST integrate into existing loop/menu without breaking old ones
- Input validation: graceful handling of invalid IDs, priorities, tags
- Display improvements: show priority (H/M/L), tags in list view, clear formatting (use simple ascii tables or aligned prints)
- No colors/ansi unless zero-dependency way (avoid for now)

## Feature-Specific Rules for Intermediate Level
- Priorities: must be one of high/medium/low, case-insensitive input, display as [H]/[M]/[L]
- Tags/Categories: free-text strings, comma-separated input, display comma-joined
- Search: keyword in title OR description (case-insensitive substring)
- Filter: by status (completed/pending), priority, tag (exact match)
- Sort: by priority (high>medium>low), then by title alpha, or other (user choice via command)
- All operations must preserve task order unless sorted explicitly
- View/List MUST show enhanced info: ID | Priority | Status | Title | Tags | Description preview

## Code Quality & Clean Code Mandates
- Separation of concerns: models.py, storage.py (in-memory class/repo), commands.py (feature functions), cli.py (interaction loop)
- Every function < 30 lines, single responsibility
- Error handling: raise meaningful ValueError/User-friendly print
- No global variables except controlled storage instance
- Docstrings on all public functions/classes
- No magic numbers/strings – use constants/enums

## Development Process Constraints
- All code generation via qwen ONLY – no manual edits
- Every implementation step MUST reference this constitution + latest spec/plan
- Specs history folder MUST capture every iteration
- No premature optimization or advanced features (e.g., no recurring, no dates/reminders yet)

## Evolution & Phase Rules
- Intermediate features are additive – basic Phase I always remains intact
- When adding new fields/commands, update storage & list functions accordingly
- Future phases (Advanced) will override ONLY if explicitly allowed in new constitution update

## Development Workflow
All development follows the strict sequence: Start with spec writing using Spec-Kit Plus, generate plan from spec, break plan into atomic tasks, for each task prompt qwen for code, test in memory, iterate if needed, and document all in specs history folder.

## Deliverables Enforcement
The repository must include: constitution.md, specs-history/ directory, src/ directory, and README.md with setup instructions (e.g., uv venv && uv run src/main.py). The final product must demonstrate a working console application that includes both Phase I and Phase II features.

## Governance
This constitution supersedes all other development practices for this project. Amendments can only be made through qwen prompts when specifications change significantly. All development activities must verify compliance with these principles. Version: 1.1.0 | Ratified: 2026-02-15 | Last Amended: 2026-02-16
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

**Version**: 1.1.0 | **Ratified**: 2026-02-15 | **Last Amended**: 2026-02-16
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->