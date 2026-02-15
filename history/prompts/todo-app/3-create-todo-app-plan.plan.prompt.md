---
id: 3
title: create-todo-app-plan
stage: plan
date: 2026-02-15
surface: agent
model: qwen
feature: todo-app
branch: 001-todo-app
user: Pc
command: /sp.plan
labels: [plan,spec-kit-plus,hackathon,todo-app]
links:
  spec: specs/001-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-app/plan.md
 - specs/001-todo-app/research.md
 - specs/001-todo-app/data-model.md
 - specs/001-todo-app/quickstart.md
 - specs/001-todo-app/contracts/api-contract.md
tests:
 - none
---

## Prompt

```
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


/sp.plan /sp.plan Phase I: Todo In-Memory Python Console App – Technical Plan & Architecture

Reference: Use the previously generated specification for "Phase I: Todo In-Memory Python Console App" as the single source of truth. Do not add, remove, or reinterpret any requirements, success criteria, constraints, or "not building" items from the spec.

Objective of this phase: Generate a clear, actionable technical plan that bridges the high-level spec to implementable code. Focus on how to build the in-memory todo console app using Python 3.13+, UV for dependency/project management, clean code principles, and modular structure — all to be implemented purely via qwen code generation in later steps.

Target output format:
- Use Markdown with clear sections
- Include architecture overview diagram (text-based/Mermaid if possible)
- List key technical decisions with rationale
- Proposed project file/folder structure
- High-level data model & flow
- Command-line interface design
- Error handling & user experience strategy
- Testing & validation approach (even if minimal for Phase I)
- Any dependencies (keep minimal since in-memory only)

Key elements to cover:

1. Overall Architecture
   - Simple in-memory storage (recommend: list of dicts or dataclass-based Task objects)
   - Separation of concerns: data model, business logic (CRUD operations), CLI interface
   - No persistence → everything lives in a single runtime session

2. Data Model
   - Task entity: fields (id: int auto-increment, title: str, description: str, completed: bool default False, created_at: datetime optional for display)
   - Storage: global list or class with in-memory collection

3. Core Features Implementation Approach
   - Add: prompt for title & description, generate unique ID, append to storage
   - View/List: display numbered list with ID, title, status (✅/❌), description preview
   - Update: select by ID, allow changing title/description (keep completed status unless specified)
   - Delete: remove by ID, confirm if needed
   - Mark Complete/Incomplete: toggle completed flag by ID

4. CLI Design
   - Simple text menu loop: show numbered options (1. Add, 2. List, 3. Update, 4. Delete, 5. Mark, 0. Exit)
   - OR command-based: accept inputs like "add", "list", "update 3", etc.
   - Clear prompts, input validation, helpful error messages (e.g., "Task ID 5 not found")
   - Use only built-in Python (input(), print()) — no external CLI libs like click/typer in Phase I

5. Project Structure (UV + Python best practices)
   - Root:
     - pyproject.toml (UV managed)
     - README.md (setup, run instructions: uv sync && uv run src/main.py)
     - constitution.md (project constitution/rules)
     - specs_history/ (all .spec files including this one)
   - src/
     - __init__.py
     - models.py (Task dataclass or dict schema)
     - storage.py (in-memory repo class or functions)
     - commands.py (functions for each operation: add_task, list_tasks, etc.)
     - cli.py (main loop, user interaction)
     - main.py (entry point)

6. Technical Decisions & Rationale
   - Use dataclasses (from dataclasses import dataclass) for Task → clean, readable, type-safe
   - No external deps except what's needed for UV itself
   - Follow PEP 8 + type hints (Python 3.13)
   - Basic error handling: ValueError for invalid ID/input, graceful failure
   - No unit tests in core app (focus on working demo), but mention where tests could go later

7. Development Constraints Reminder
   - All actual code files must be generated via qwen in implement phase — this plan is only for guiding that
   - Keep it minimal & focused — no extras like colors, rich output, persistence, priorities, etc.
   - Ensure plan enables clean qwen prompting for each file/task later

Success for this plan:
- Plan is detailed enough that qwen can implement each module/file with minimal clarification
- Aligns 100% with the original spec (5 features, in-memory, console, clean structure)
- Judges can see thoughtful design decisions for hackathon-quality code
- Sets up for easy task breakdown in next phase (/sp.tasks)

Generate this plan now based on the spec.

## Response snapshot

I'll help you create a technical plan for the Todo In-Memory Python Console App. First, let me run the setup script to get the necessary paths:

...

Great! Now I'll read the feature specification and constitution to create the technical plan:

...

Now I'll read the constitution file:

...

Now I'll read the plan template to understand the structure:

...

Now I'll create the implementation plan based on the feature specification and constitution:

...

Now I'll create the research.md file for Phase 0:

...

Now I'll create the data-model.md file for Phase 1:

...

Now I'll create the quickstart.md file for Phase 1:

...

Now I'll create a basic API contract document:

...

Now I'll update the plan.md file to reflect that Phase 0 and Phase 1 are complete:

...

## Outcome

- ✅ Impact: Created comprehensive technical plan with research, data model, quickstart guide, and API contracts
- 🧪 Tests: none
- 📁 Files: specs/001-todo-app/plan.md, specs/001-todo-app/research.md, specs/001-todo-app/data-model.md, specs/001-todo-app/quickstart.md, specs/001-todo-app/contracts/api-contract.md
- 🔁 Next prompts: Break the plan into tasks for implementation
- 🧠 Reflection: Successfully implemented the technical plan following the template structure and requirements

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A