---
id: 3
title: Todo-Enhancement-Technical-Plan
stage: plan
date: 2026-02-16
surface: agent
model: Qwen
feature: todo-enhancement
branch: 002-todo-enhancement
user: Pc
command: /sp.plan Intermediate Level: Organization & Usability Features – Technical Plan & Architecture
labels: [plan, todo-app, enhancement, architecture, design]
links:
  spec: ../specs/002-todo-enhancement/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-todo-enhancement/plan.md
  - specs/002-todo-enhancement/research.md
  - specs/002-todo-enhancement/data-model.md
  - specs/002-todo-enhancement/quickstart.md
  - specs/002-todo-enhancement/contracts/todo-contracts.md
tests:

---

## Prompt

---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
handoffs: 
  - label: Create Tasks
    agent: sp.tasks
    prompt: Break the plan into tasks
    send: true
  - label: Create Checklist
    agent: sp.checklist
    prompt: Create a checklist for the following domain...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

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

/sp.plan /sp.plan Intermediate Level: Organization & Usability Features – Technical Plan & Architecture

Reference: Use ONLY the latest generated specification for "Intermediate Level: Organization & Usability Features for The Evolution of Todo App" as the single source of truth. Do NOT add, remove, reinterpret, or contradict any requirements, success criteria, constraints, or "not building" items from that spec. Preserve 100% compatibility with completed Phase I basic features.

Objective of this plan: Bridge the high-level spec to concrete, implementable code by defining architecture, technical decisions, data model extensions, CLI integration strategy, project structure updates, and implementation approach — all to be executed via qwen-generated code in subsequent steps (no manual coding).

Target output format:
- Markdown with clear sections and subsections
- Text-based architecture diagram (Mermaid flowchart or simple ascii if needed)
- Numbered/bulleted lists for decisions, flows, commands
- Proposed updates to existing file structure
- High-level pseudocode or flow for key operations where helpful

Key sections to cover:

1. Overall Architecture Overview
   - In-memory only: Single runtime session storage (list of enhanced Task objects)
   - Separation of concerns: models (data), storage/repo (CRUD + new ops), commands (business logic for features), cli (user loop + input parsing)
   - Evolution from Phase I: Extend existing components minimally (add fields/methods, new functions/commands)

2. Data Model Updates
   - Enhance Task (use dataclass from dataclasses):
     - Existing: id: int (auto-increment), title: str, description: str, completed: bool (default False)
     - New fields (optional/backward compatible):
       - priority: str (values: "high", "medium", "low" — default "medium")
       - tags: list[str] (default factory=list)
   - Rationale: str for priority (simple, no Enum needed in Phase I/II to keep deps zero); list[str] for tags (flexible, easy to search/join)
   - ID generation: Continue auto-increment (e.g., max ID +1 or len(storage)+1)

3. Storage / Repository Updates
   - In-memory: List[Task] in a class (e.g., TodoRepository) or global list with helper functions
   - New/updated methods:
     - add_task(title, desc, priority="medium", tags=None)
     - get_task_by_id(id) → Task or None
     - update_task(id, title=None, desc=None, priority=None, tags=None)  # partial updates
     - delete_task(id)
     - toggle_complete(id)
     - New: set_priority(id, level), add_tags(id, tags_list), remove_tags(id, tags_list) — optional helpers
     - search(keyword) → list[Task] (title or desc contains keyword, case-insensitive)
     - filter(status=None, priority=None, tag=None) → list[Task] (AND conditions, None = no filter)
     - sort_tasks(tasks_list, by="priority"|"alpha"|"created") → sorted list (non-destructive)

4. CLI Design & Command Integration
   - Retain existing loop/menu (e.g., numbered options or command-based input)
   - New/updated commands (case-insensitive parsing recommended):
     - "priority <id> <level>" or "set-priority <id> high/medium/low"
     - "tag <id> <tag1>[,<tag2>]" or "add-tags <id> work,home"
     - "search <keyword>"
     - "filter status pending/completed" | "filter priority high" | "filter tag work"
     - "sort priority" | "sort alpha" | "sort reset" (back to creation order)
   - List/View enhancements: Display format e.g.,
     "3 [H] ✅ Buy groceries     #work #shopping   Milk, eggs, bread"
     Use fixed-width padding or simple alignment for readability (no tables if complex)
   - Input handling: Split command args, validate ID (int), priority (one of 3), etc.
   - Errors: Print friendly messages e.g., "Task 99 not found", "Invalid priority: use high/medium/low"

5. Project Structure Updates (UV + Python)
   - Existing from Phase I:
     - pyproject.toml
     - README.md (update with new commands/examples)
     - constitution.md (reference, no change unless needed)
     - specs_history/ (add this plan/spec)
     - src/
       - models.py (update Task dataclass)
       - storage.py (update repo class/functions with new methods)
       - commands.py (add new funcs: set_priority, add_tags, search_tasks, filter_tasks, sort_tasks)
       - cli.py (update loop: parse new commands, call new funcs, enhanced display)
       - main.py (unchanged entry)
   - Add constants.py if needed (e.g., PRIORITY_LEVELS = ["high", "medium", "low"])

6. Technical Decisions & Rationale
   - Priority as str (not Enum): Zero deps, easy validation/display
   - Tags as list[str]: Simple membership check for filter (any(tag in task.tags))
   - Search/Filter/Sort: Return new lists (non-mutating) for display only — storage order preserved
   - Case-insensitivity: .lower() for comparisons (keyword, priority, tag match)
   - No sorting persistence: Sort applies per view command
   - Type hints everywhere, docstrings on new functions
   - Minimal code: Reuse Phase I patterns, add ~5-10 new functions max

7. Constraints & Reminders
   - Built-ins only: No rich/click/colorama/etc.
   - In-memory, no persistence
   - No due dates/filter by date (explicitly not in this spec)
   - All future qwen implementations MUST follow this plan + spec + constitution
   - Plan enables atomic task breakdown (one file/function per major change)

Success for this plan:
- Detailed enough for qwen to implement each part with few clarifications
- 100% aligned with Intermediate spec (3 features only, additive)
- Enables clean, hackathon-demo-ready evolution
- Prepares for /sp.tasks next

Generate this technical plan now.

## Response snapshot

I have successfully created the technical implementation plan for the "Todo Enhancement - Organization & Usability Features". Here's what was accomplished:

1. **Updated the plan.md file** with comprehensive technical details including:
   - Summary of the primary requirements
   - Technical context with language, dependencies, and constraints
   - Constitution check confirming compliance with project principles
   - Project structure for both documentation and source code
   - Phase 0 research tasks and expected outcomes
   - Phase 1 design elements for data model, storage layer, command functions, and CLI

2. **Created research.md** with key decisions on:
   - Priority representation (string vs enum)
   - Default values for existing tasks
   - CLI command parsing strategy
   - Display format for enhanced tasks
   - Sorting algorithm implementation
   - Filtering logic

3. **Created data-model.md** detailing:
   - Task entity fields and dataclass definition
   - Validation rules and state transitions
   - Repository interface with method specifications
   - Backward compatibility approach

4. **Created quickstart.md** with:
   - Setup instructions
   - Overview of new features
   - Available commands and usage examples
   - Enhanced display format information
   - Development guidelines

5. **Created contracts directory and todo-contracts.md** specifying:
   - Command interface contracts
   - Data contracts for Task objects
   - Enhanced display format specifications

6. **Updated agent context** by running the update-agent-context.ps1 script, which added the new technology details to the QWEN.md file.

All artifacts were created in the appropriate directory structure under specs/002-todo-enhancement/ as required. The plan fully complies with the constitution and maintains backward compatibility with Phase I features while adding the requested intermediate features.

## Outcome

- ✅ Impact: Comprehensive technical plan created with all required artifacts
- 🧪 Tests: Plan includes testable contracts and specifications
- 📁 Files: Multiple files created including plan.md, research.md, data-model.md, quickstart.md, and contracts
- 🔁 Next prompts: Ready to proceed with task breakdown using /sp.tasks
- 🧠 Reflection: Plan maintains full compliance with constitution while enabling the requested features

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard planning prompt
- Next experiment (smallest change to try): Break the plan into implementable tasks with /sp.tasks