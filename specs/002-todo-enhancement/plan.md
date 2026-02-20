# Implementation Plan: Todo Enhancement - Organization & Usability Features

**Branch**: `002-todo-enhancement` | **Date**: 2026-02-16 | **Spec**: [link to spec](spec.md)
**Input**: Feature specification from `/specs/002-todo-enhancement/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan bridges the high-level specification for "Intermediate Level: Organization & Usability Features for The Evolution of Todo App" to concrete, implementable code. The primary requirement is to extend the existing in-memory todo console application with three new features: 1) Priority and tag assignment to tasks, 2) Search and filter capabilities, and 3) Sort functionality. The technical approach maintains backward compatibility with Phase I features while extending the data model, storage layer, command functions, and CLI interface.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Built-in libraries only (dataclasses, typing, collections, etc.)
**Storage**: In-memory only (list of Task objects in a repository class)
**Testing**: N/A (not specified in requirements)
**Target Platform**: Cross-platform console application
**Project Type**: Single console application
**Performance Goals**: N/A (not specified in requirements)
**Constraints**: 
- In-memory storage only (no files, databases)
- Console-only interface (no GUI)
- Built-in Python libraries only (no external dependencies like rich, click, colorama)
- All code generation via qwen only (no manual coding)
- Maintain backward compatibility with Phase I features
**Scale/Scope**: Single-user console application with typical todo list scale

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ **Technology Stack Compliance**: Using Python 3.13+ and built-in libraries only as required
- ✅ **Functional Boundaries**: Maintaining Phase I features (Add, Delete, Update, View, Mark Complete) while adding new features
- ✅ **Data Model Evolution Rules**: Adding optional priority and tags fields with proper defaults
- ✅ **CLI & User Experience Principles**: Keeping CLI-first approach with enhanced display
- ✅ **Code Quality & Clean Code Mandates**: Following separation of concerns with models.py, storage.py, commands.py, cli.py
- ✅ **Development Process Constraints**: All code generation via qwen only
- ✅ **Evolution & Phase Rules**: Features are additive, Phase I remains intact

## Project Structure

### Documentation (this feature)

```text
specs/002-todo-enhancement/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── models.py            # Enhanced Task dataclass with priority and tags
├── storage.py           # In-memory repository with CRUD + new operations
├── commands.py          # Business logic functions for new features
├── cli.py               # CLI loop and command parsing with enhanced display
└── main.py              # Entry point (unchanged from Phase I)
```

**Structure Decision**: Single project structure selected to maintain consistency with Phase I implementation. The architecture follows separation of concerns with distinct modules for data models, storage/repositories, business logic, and CLI interface.

## Phase 0: Outline & Research

### Research Tasks Identified

1. **Data Model Extension**: How to properly extend the existing Task dataclass with optional priority and tags fields while maintaining backward compatibility
2. **CLI Command Parsing**: Best approach for parsing new commands like "priority <id> <level>", "tag <id> <tags>", "search <keyword>", etc.
3. **Display Format**: Optimal format for showing enhanced task information (ID | Priority | Status | Title | Tags | Description preview)
4. **Sorting Algorithm**: Implementation of priority-based sorting (high > medium > low) and alphabetical sorting
5. **Filtering Logic**: Efficient implementation of filtering by status, priority, and tags

### Expected Research Outcomes

- Decision on priority representation (str vs enum) with rationale
- Approach for handling default values for existing tasks
- CLI command parsing strategy
- Display formatting approach
- Sorting and filtering algorithms

## Phase 1: Design & Contracts

### Data Model Design

**Task Entity**:
- id: int (auto-increment, existing)
- title: str (existing)
- description: str (existing)
- completed: bool (existing, default False)
- priority: str (new, values: "high", "medium", "low", default "medium")
- tags: list[str] (new, default empty list)

### Storage Layer Design

**TodoRepository Class**:
- Methods extended to handle new fields
- New methods for search, filter, and sort operations
- Backward compatibility for existing tasks

### Command Functions Design

**New Functions**:
- set_priority(task_id, level)
- add_tags(task_id, tags_list)
- remove_tags(task_id, tags_list)
- search_tasks(keyword)
- filter_tasks(status=None, priority=None, tag=None)
- sort_tasks(tasks_list, by="priority")

### CLI Design

**New Commands**:
- "priority <id> <level>" - Set task priority
- "tag <id> <tag1>,<tag2>" - Add tags to task
- "search <keyword>" - Search tasks
- "filter status|priority|tag <value>" - Filter tasks
- "sort priority|alpha|reset" - Sort tasks
- Enhanced "list" command to show all task details

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
