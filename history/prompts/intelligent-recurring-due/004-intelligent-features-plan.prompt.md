---
id: 004
title: Intelligent Features Technical Plan and Architecture
stage: plan
date: 2026-02-20
surface: agent
model: qwen-max
feature: 003-intelligent-recurring-due
branch: 003-intelligent-recurring-due
user: Pc
command: /sp.plan Advanced Level: Intelligent Features
labels: ["plan", "intelligent-features", "recurring-tasks", "due-dates", "architecture"]
links:
  spec: specs/003-intelligent-recurring-due/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-intelligent-recurring-due/plan.md
  - specs/003-intelligent-recurring-due/research.md
  - specs/003-intelligent-recurring-due/data-model.md
  - specs/003-intelligent-recurring-due/contracts/commands.md
  - specs/003-intelligent-recurring-due/quickstart.md
tests:
  - None (planning phase)
---

## Prompt

/sp.plan Advanced Level: Intelligent Features – Technical Plan & Architecture

Reference: Use ONLY the latest generated specification for "Advanced Level: Intelligent Features for The Evolution of Todo App" as the single source of truth. Do NOT add, remove, reinterpret, or contradict any requirements, success criteria, constraints, or "not building" items from that spec. All additions MUST remain backward compatible with Phase I (basic CRUD + Mark) and Intermediate Level (priorities, tags, search, filter, sort).

Objective of this plan: Provide a precise technical blueprint that connects the high-level advanced spec to implementable code changes. Define updated architecture, data model extensions, new logic flows (especially recurrence & reminders), CLI integrations, project structure updates, and qwen-friendly implementation approach — all while keeping everything in-memory, console-only, and built-in Python.

Target output format:
- Markdown with clear headings, subsections, numbered lists, and bullet points
- Simple text-based diagram (ascii or Mermaid) for task lifecycle / recurrence flow
- Pseudocode snippets for critical parts (e.g., next due date calculation, reminder logic)
- File-by-file change summary

Key sections to cover:

1. Overall Architecture Overview
   - Still purely in-memory: Single TodoRepository instance holding List[Task]
   - Enhanced separation: models (updated Task), storage (new methods for due/recurrence), commands (new setters + enhanced toggle_complete + reminder funcs), cli (new prompts + alert display)
   - Key flows: On mark complete → if recurring → create & add next instance
   - On app start / list command → scan & display overdue/upcoming alerts

2. Data Model Updates (models.py)
   - Extend existing Task dataclass:
     - Existing fields: id, title, description, completed, priority, tags
     - New fields (optional, defaults preserve compatibility):
       - due_date: Optional[datetime.datetime] = None
       - recurrence: Optional[str] = None  # values: "daily", "weekly", "monthly", "yearly"
   - Add helper method to Task (optional): is_overdue() → bool, is_upcoming(hours=24) → bool
   - Rationale: datetime for precise calculations, Optional to avoid breaking old tasks

3. Storage / Repository Updates (storage.py)
   - New/updated methods:
     - set_due_date(task_id: int, due_str: str) → parse with datetime.strptime, support "YYYY-MM-DD" or "YYYY-MM-DD HH:MM"
     - set_recurrence(task_id: int, pattern: str) → validate ("daily","weekly","monthly","yearly")
     - toggle_complete(task_id: int) → if recurrence: calculate next_due, create new Task copy with next_due + reset completed=False, add to storage, mark original complete + optional note
     - get_upcoming_tasks(hours: int = 24) → list of tasks where due_date in future but within hours
     - get_overdue_tasks() → list where due_date < now and not completed
   - ID handling: new recurring tasks get new auto-increment IDs
   - Next due calculation logic (pseudocode):
     if pattern == "daily": next = current_due + timedelta(days=1)
     if "weekly": + timedelta(days=7)
     if "monthly": try: replace(month=current.month+1) except: replace(month=1, year+=1)
     if "yearly": replace(year+=1)
     Preserve time if set

4. Reminder & Alert System
   - No scheduler → passive alerts only
   - In cli: On startup (main loop start) and after every "list" → call show_alerts()
   - show_alerts(): Print section like:
     "Overdue Tasks:"
     "Upcoming (next 24h):"
     Then list relevant tasks with indicators
   - Indicators in list view: e.g., **[OVERDUE]** or **(SOON)** before title

5. CLI Design & Command Integration (cli.py)
   - Retain existing menu/command loop
   - New commands (suggest case-insensitive parsing):
     - "due <id> <date> [time]" → e.g., "due 7 2025-12-31 18:00"
     - "recur <id> daily|weekly|monthly|yearly"
     - Existing "mark <id>" / toggle_complete now handles recurrence logic
   - Enhanced "list": add columns/info → Due: YYYY-MM-DD HH:MM | Recur: weekly | Indicators
   - Input parsing: split args, try-except for datetime parsing, validate recurrence pattern
   - Errors: "Invalid date format. Use YYYY-MM-DD [HH:MM]", "Unknown recurrence pattern"

6. Project Structure Updates
   - src/
     - models.py → update Task dataclass + add helper methods if needed
     - storage.py → add set_due_date, set_recurrence, enhanced toggle_complete, get_overdue/upcoming
     - commands.py → add set_due_command, set_recurring_command, update toggle_complete_command
     - cli.py → add new command handlers, implement show_alerts(), enhance list display
     - main.py → unchanged (or minor: call show_alerts() on start)
   - constants.py (if exists): add RECURRENCE_PATTERNS = ["daily", "weekly", "monthly", "yearly"]
   - README.md: Update with new command examples & screenshots/text demo of alerts/recurring

7. Technical Decisions & Rationale
   - datetime.strptime formats: try "%Y-%m-%d %H:%M" then "%Y-%m-%d"
   - Recurrence: simple offset logic (no rrule lib → keep zero deps)
   - No mutation on storage order → recurring adds new task at end
   - Alerts: simple print blocks before/after task list
   - Type hints + docstrings mandatory
   - Minimal additions: ~8-12 new/changed functions total

8. Constraints Reminder
   - Built-ins only: datetime, timedelta from datetime
   - No external libs, no persistence, no real-time
   - No complex recurrence rules
   - All code MUST be qwen-generated based on this plan + spec + constitution

Success for this plan:
- Sufficient detail for qwen to implement each file/module atomically
- 100% aligned with advanced spec (2 features only)
- Enables smooth hackathon demo: complete recurring task → see new one appear; set future due → see SOON/OVERDUE
- Prepares for clean /sp.tasks breakdown

Generate this technical plan now.

## Response snapshot

Created comprehensive technical plan for intelligent recurring tasks and due dates feature. Key deliverables:
- Branch `003-intelligent-recurring-due` active
- Plan written to `specs/003-intelligent-recurring-due/plan.md` with full technical context, constitution check, and implementation readiness
- Research document created with 7 technical decisions resolved (date parsing, recurrence calculation, indicators, command interface, recurring completion, reminders, backward compatibility)
- Data model document created with extended Task entity, helper methods, validation rules, state transitions, recurrence flow diagram
- Command contracts documented in `contracts/commands.md` with syntax, examples, error taxonomy
- Quick start guide created with 5 feature demos and full demo flow
- Agent context updated (QWEN.md) with Python 3.13+, standard library, in-memory storage
- Constitution re-check passed - all principles satisfied
- File-by-file implementation summary: ~265 lines across 5 files (models.py, storage.py, commands.py, cli.py, README.md)
- Ready for `/sp.tasks` phase

## Outcome

- ✅ Impact: Technical plan complete with all Phase 1 artifacts; implementation-ready for qwen code generation
- 🧪 Tests: Constitution check passed (9/9 principles satisfied); all technical decisions documented with rationale
- 📁 Files: 5 files created/updated (plan.md, research.md, data-model.md, contracts/commands.md, quickstart.md)
- 🔁 Next prompts: Ready for `/sp.tasks` to break implementation into atomic tasks
- 🧠 Reflection: Plan maintains zero external dependencies, backward compatibility, and clean code mandates per constitution

## Evaluation notes (flywheel)

- Failure modes observed: None - planning completed successfully
- Graders run and results: N/A (planning phase)
- Prompt variant: N/A
- Next experiment: Proceed to `/sp.tasks` to create atomic implementation tasks with acceptance criteria
