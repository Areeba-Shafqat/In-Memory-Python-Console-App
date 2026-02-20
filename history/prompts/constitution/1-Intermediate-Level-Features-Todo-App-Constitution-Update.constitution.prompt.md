---
id: 1
title: Intermediate-Level-Features-Todo-App-Constitution-Update
stage: constitution
date: 2026-02-16
surface: agent
model: Qwen
feature: todo-app
branch: main
user: Pc
command: /sp.constitution Intermediate Level Features for The Evolution of Todo App – Project Constitution Update
labels: [constitution, todo-app, intermediate-level]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:

---

## Prompt

---
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
handoffs: 
  - label: Build Specification
    agent: sp.specify
    prompt: Implement the feature specification based on the updated constitution. I want to build...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.

/sp.constitution /sp.constitution Intermediate Level Features for The Evolution of Todo App – Project Constitution Update

Reference: Build upon the existing constitution from Phase I (in-memory Python console app with basic CRUD: Add, Delete, Update, View, Mark Complete). Do NOT contradict or remove any Phase I rules unless explicitly stated here. This is an additive update for Intermediate Level progression.

Objective: Define immutable, non-negotiable principles, standards, and constraints that must be followed for all future code generation and feature additions in Intermediate Level (and beyond), ensuring consistency, clean evolution, and hackathon-quality maintainability.

Target output: Update/create constitution.md in .specify/memory/constitution.md (or equivalent path in your Spec-Kit Plus setup). Use clear Markdown sections with numbered Articles/Principles where possible.

Core Articles / Principles to include and enforce:

1. Project DNA & Overall Philosophy
   - This is "The Evolution of Todo" – a progressive, phase-based todo app demo for hackathon showcasing agentic dev workflow (spec → plan → tasks → qwen implementation).
   - Always CLI-first, console-based interaction only (no GUI, web, or mobile until later phases).
   - In-memory storage ONLY until persistence phase is explicitly specified (no files, JSON, SQLite, etc. in Intermediate).
   - Every feature addition must maintain backward compatibility with previous phases (basic features always work as before).

2. Technology Stack & Dependencies (Immutable)
   - Python 3.13+ only
   - UV for project/dependency management (pyproject.toml)
   - No external libraries for CLI features in Intermediate (use only built-ins: input, print, dataclasses, datetime, typing, collections)
   - Allowed: dataclasses for models, list/dict for storage, enum if needed for status/priority
   - Forbidden: rich, click, typer, colorama, any TUI libs (keep pure console), any persistence libs
   - All code MUST use type hints (from typing import ...), follow PEP 8, and be readable/self-documenting

3. Data Model Evolution Rules
   - Task model starts as: id (int, auto-increment), title (str), description (str), completed (bool)
   - For Intermediate Level: ADD these optional fields ONLY when feature requires:
     - priority (str or enum: "high", "medium", "low" – default "medium")
     - tags (list[str] – e.g., ["work", "home"] – empty list default)
   - New fields MUST be optional/backward compatible (existing tasks get defaults)
   - Never remove or rename existing fields
   - Use dataclass with field(default=...) for clean defaults

4. CLI & User Experience Principles
   - Keep simple text-based menu OR command-line style (e.g., "add", "list", "prioritize 3 high", "tag 5 work project", "search keyword", "filter completed", "sort priority")
   - All new commands MUST integrate into existing loop/menu without breaking old ones
   - Input validation: graceful handling of invalid IDs, priorities, tags
   - Display improvements: show priority (H/M/L), tags in list view, clear formatting (use simple ascii tables or aligned prints)
   - No colors/ansi unless zero-dependency way (avoid for now)

5. Feature-Specific Rules for Intermediate Level
   - Priorities: must be one of high/medium/low, case-insensitive input, display as [H]/[M]/[L]
   - Tags/Categories: free-text strings, comma-separated input, display comma-joined
   - Search: keyword in title OR description (case-insensitive substring)
   - Filter: by status (completed/pending), priority, tag (exact match)
   - Sort: by priority (high>medium>low), then by title alpha, or other (user choice via command)
   - All operations must preserve task order unless sorted explicitly
   - View/List MUST show enhanced info: ID | Priority | Status | Title | Tags | Description preview

6. Code Quality & Clean Code Mandates
   - Separation of concerns: models.py, storage.py (in-memory class/repo), commands.py (feature functions), cli.py (interaction loop)
   - Every function < 30 lines, single responsibility
   - Error handling: raise meaningful ValueError/User-friendly print
   - No global variables except controlled storage instance
   - Docstrings on all public functions/classes
   - No magic numbers/strings – use constants/enums

7. Development Process Constraints
   - All code generation via qwen ONLY – no manual edits
   - Every implementation step MUST reference this constitution + latest spec/plan
   - Specs history folder MUST capture every iteration
   - No premature optimization or advanced features (e.g., no recurring, no dates/reminders yet)

8. Evolution & Phase Rules
   - Intermediate features are additive – basic Phase I always remains intact
   - When adding new fields/commands, update storage & list functions accordingly
   - Future phases (Advanced) will override ONLY if explicitly allowed in new constitution update

Generate/Update the constitution.md now with these principles as the authoritative rules for Intermediate Level development. Make it concise yet comprehensive (800-1500 words), using bullet points, numbered lists, and bold headings for readability. Ensure it is self-contained and forces AI agents to follow these rules strictly in all future generations.

## Response snapshot

The constitution file at .specify/memory/constitution.md has been successfully updated to include the Intermediate Level features for The Evolution of Todo App. The new constitution incorporates all the specified principles:

1. Project DNA & Overall Philosophy
2. Technology Stack & Dependencies (Immutable)
3. Data Model Evolution Rules
4. CLI & User Experience Principles
5. Feature-Specific Rules for Intermediate Level
6. Code Quality & Clean Code Mandates
7. Development Process Constraints
8. Evolution & Phase Rules

The version has been incremented from 1.0.0 to 1.1.0 to reflect the addition of new principles and sections. The updated constitution maintains all Phase I rules while adding the new Intermediate Level requirements. The file follows proper Markdown formatting and contains no placeholder tokens.

## Outcome

- ✅ Impact: Updated constitution to include Intermediate Level features while preserving Phase I rules
- 🧪 Tests: No tests required for this change
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: Ready to proceed with implementing the Intermediate Level features based on the updated constitution
- 🧠 Reflection: The constitution now properly guides future development with clear principles for both Phase I and Phase II features

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard constitution update prompt
- Next experiment (smallest change to try): Implement the first Intermediate Level feature based on the updated constitution