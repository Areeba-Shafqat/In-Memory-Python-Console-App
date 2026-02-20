---
id: 003
title: Intelligent Recurring Tasks and Due Date Reminders Specification
stage: spec
date: 2026-02-20
surface: agent
model: qwen-max
feature: 003-intelligent-recurring-due
branch: 003-intelligent-recurring-due
user: Pc
command: /sp.specify Advanced Level: Intelligent Features for The Evolution of Todo App
labels: ["spec", "intelligent-features", "recurring-tasks", "due-dates", "reminders"]
links:
  spec: specs/003-intelligent-recurring-due/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-intelligent-recurring-due/spec.md
  - specs/003-intelligent-recurring-due/checklists/requirements.md
tests:
  - None (specification phase)
---

## Prompt

/sp.specify Advanced Level: Intelligent Features for The Evolution of Todo App Reference: Build strictly upon the completed Phase I (basic CRUD + Mark Complete) and Intermediate Level (Priorities, Tags, Search, Filter, Sort) specifications. Do NOT remove, break, reinterpret, or degrade any existing features. All new functionality is additive only — existing tasks MUST remain fully compatible and functional (new fields get sensible defaults, old commands continue working unchanged). Objective: Elevate the in-memory console todo application to "intelligent" level by adding smart automation features: recurring tasks (auto-reschedule on completion) and due dates with time-based reminders (visual indicators + basic console alerts), making the app more proactive and useful for real daily workflows. Target audience: Hackathon judges assessing full progression of the "Evolution of Todo" project — from simple MVP to intelligent, feature-rich console tool using agentic workflow (spec → plan → tasks → qwen code gen only). Focus: Implement these 2 advanced features only: 1. Recurring Tasks - Support recurrence patterns: daily, weekly, monthly, yearly (simple string-based e.g., "daily", "weekly", "monthly", "yearly") - When marking a recurring task complete → auto-create a new instance with next occurrence date, mark original complete but keep as history - Optional: end date or occurrence count limit (but keep simple — default unlimited) 2. Due Dates & Time Reminders - Set due date + optional time (using datetime) - Display indicators in list view: overdue (past due date, e.g., [OVERDUE] red-like text or **), upcoming (within 24h, e.g., [SOON]), future - Basic reminders: On app start or list command, show highlighted upcoming/overdue tasks (print warning section) - No browser/push notifications (CLI-only) — use console output for alerts Success criteria: - Both features fully integrated and demonstrable in console. - View/List command enhanced: show Due: YYYY-MM-DD HH:MM | Recur: daily/weekly/etc. | Indicators ([OVERDUE], [SOON], etc.) - Recurring: When toggle_complete on recurring task → create new task with same title/desc/priority/tags, next due date calculated, original marked complete + note "Recurred from ID X" - Due date input: Simple text prompts (e.g., "Enter due date (YYYY-MM-DD [HH:MM]): ", parse with datetime.strptime, allow optional time) - Backward compatibility: Old tasks (no due/recurrence) show "No due date" or "-" and no recurrence - UX: Validate inputs (valid date/time), helpful errors (e.g., "Invalid date format — use YYYY-MM-DD") - Search/Filter extended optionally: filter by overdue/upcoming (but core success on display/reminders) - Clean, modular updates to models, storage, commands, cli. Constraints: - Technology stack: UV, Python 3.13+, qwen + Spec-Kit Plus. - In-memory ONLY (no files, DB, persistence — everything runtime session) - Console-only: Built-in input/print — NO external libs (no curses, tkcalendar, rich for colors, no schedule/APScheduler) - Date handling: Use datetime module only (strptime for parsing, timedelta for recurrence calculation) - Recurrence calculation: Simple logic (e.g., next_daily = due + timedelta(days=1), weekly +7 days, monthly same day next month via replace(), yearly replace(year+1)) - No real-time scheduler/timer (app must be running for reminders — on launch/list show alerts) - No browser notifications (impossible in pure console without deps) - Type hints, PEP 8, docstrings, clean code principles. - All code via qwen generation only. Not building: - Persistent storage or saving recurring history across sessions. - Complex recurrence (every 2 weeks, weekdays only, custom cron-like). - Real push/email/SMS reminders (CLI limits). - GUI date picker (text input only). - Auto-background reminders when app closed. - Advanced filtering/sorting on due dates (optional extension later). Deliverables expectation: - Updated /src: models.py (add due_date: Optional[datetime], recurrence: Optional[str]) - storage.py (updated add/update methods for new fields, new recur logic in toggle_complete) - commands.py (new set_due, set_recurring funcs, enhanced list with indicators) - cli.py (updated prompts, parsing, alert section on startup/list) - README.md updated with examples (e.g., "due 5 2025-12-25 14:00", "recur 5 weekly") - Working demo: Add recurring task → complete → see new instance appear with next date; see overdue/upcoming highlighted. Generate this specification now as the authoritative document for Advanced Level development.

## Response snapshot

Created comprehensive specification document for intelligent todo features (recurring tasks + due dates with reminders). Key deliverables:
- Branch `003-intelligent-recurring-due` created and checked out
- Specification written to `specs/003-intelligent-recurring-due/spec.md` with 5 prioritized user stories, 17 functional requirements, key entities, and 9 measurable success criteria
- Quality checklist created at `specs/003-intelligent-recurring-due/checklists/requirements.md` - all items passed validation
- No [NEEDS CLARIFICATION] markers remain - all gaps filled with informed guesses based on context
- Specification ready for `/sp.plan` or `/sp.clarify` phase

## Outcome

- ✅ Impact: Specification complete and validated for advanced intelligent features (recurring tasks + due dates with reminders)
- 🧪 Tests: Specification quality checklist created and all items passed (16/16 checks passed)
- 📁 Files: 2 files created (spec.md, requirements.md checklist)
- 🔁 Next prompts: Ready for `/sp.plan` to create technical architecture plan
- 🧠 Reflection: Specification maintains strict backward compatibility with Phase I and Intermediate levels, all new functionality is additive only

## Evaluation notes (flywheel)

- Failure modes observed: None - specification generation completed successfully
- Graders run and results: N/A (specification phase)
- Prompt variant: N/A
- Next experiment: Proceed to `/sp.plan` to create technical architecture and implementation plan
