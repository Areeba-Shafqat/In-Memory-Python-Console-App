---
id: 1
title: create-project-constitution
stage: constitution
date: 2026-02-15
surface: agent
model: qwen
feature: none
branch: main
user: Pc
command: /sp.constitution
labels: [constitution,spec-kit-plus,hackathon]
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

## Prompt

```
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
   - Replace every placeholder with concrete text (no bracket tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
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

/sp.constitution You are an AI agent tasked with creating a "Constitution" file for a hackathon project called "The Evolution of Todo - Phase I: Todo In-Memory Python Console App". This constitution serves as the foundational set of rules, principles, and guidelines that all subsequent development steps must follow. It defines how the agentic development workflow (Spec → Plan → Tasks → Implement via AI) will be conducted, ensuring no manual coding, adherence to clean code, and use of the specified tech stack.

The constitution should be written in Markdown format (.md file) and include the following sections:

1. **Preamble**: A brief introduction stating the purpose of the constitution – to guide spec-driven, AI-only development for a basic in-memory todo console app.

2. **Core Principles**:
   - Spec-Driven Development: All code must originate from specifications refined iteratively.
   - No Manual Coding: All implementation via qwen AI; human role is only prompting and reviewing.
   - Clean Code Adherence: Follow PEP8, modular structure, meaningful names, error handling.
   - Iteration and Transparency: Track all specs, prompts, and iterations in the repo.

3. **Technology Constraints**:
   - Use UV for project setup and dependency management.
   - Python 3.13+ only, standard library preferred; justify any additions.
   - qwen for all generation (plans, tasks, code).
   - Spec-Kit Plus for structuring and validating specs (describe how specs will be formatted, e.g., YAML for features).

4. **Functional Boundaries**:
   - Implement exactly the 5 features: Add task (title, desc), View tasks with status, Update task, Delete by ID, Mark complete/incomplete.
   - In-memory storage only (e.g., list of dicts or classes).
   - CLI interactive with input validation.

5. **Workflow Rules**:
   - Start with spec writing using Spec-Kit Plus.
   - Generate plan from spec.
   - Break plan into atomic tasks.
   - For each task: Prompt qwen for code, test in memory, iterate if needed.
   - Document all in specs history folder.

6. **Deliverables Enforcement**:
   - Repo structure: constitution.md, specs-history/, src/, README.md with setup (e.g., uv venv && uv run src/main.py).
   - Ensure working demo in console.

7. **Amendment Clause**: How the constitution can be updated (only via qwen prompt if specs change).

Output only the Markdown content for the constitution.md file. Do not include any extra explanations or code outside the Markdown.

## Response snapshot

I'll help you create a constitution for your hackathon project. Let me first check if there's an existing constitution template in the expected location.

...

Now I'll create the constitution for "The Evolution of Todo - Phase I: Todo In-Memory Python Console App" based on your requirements. I'll fill in the template with the specific details for your project.

...

Now that I've created the constitution file, let me create the PHR (Prompt History Record) as required. First, I need to determine the stage and title.

...

I'll now create the PHR file with the specific details for the constitution creation.

...

## Outcome

- ✅ Impact: Created project constitution file with 7 required sections and principles
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: Build specification for the todo app
- 🧠 Reflection: Successfully implemented the constitution following the template structure and requirements

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A