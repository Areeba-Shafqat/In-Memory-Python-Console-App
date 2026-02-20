# Research for Todo Enhancement - Organization & Usability Features

## Decision Log

### 1. Priority Representation
- **Decision**: Use string type for priority field instead of Enum
- **Rationale**: Aligns with constitution requirement of zero dependencies for Phase II. Using string values "high", "medium", "low" with validation is simpler than importing Enum from enum module. Also makes serialization/deserialization easier if persistence is added later.
- **Alternatives considered**: 
  - Enum class: More type-safe but requires import
  - Integer values: Less readable and harder to validate

### 2. Default Values for Existing Tasks
- **Decision**: Apply default values ("medium" priority, empty tags list) dynamically when needed rather than modifying existing tasks
- **Rationale**: Maintains backward compatibility without altering existing data structures. When displaying or operating on older tasks, provide defaults on-the-fly.
- **Alternatives considered**:
  - Update all existing tasks: Would complicate the storage layer and risk data loss
  - Special handling in dataclass: Could be done with field(default_factory) but dynamic defaults are cleaner

### 3. CLI Command Parsing Strategy
- **Decision**: Use simple string splitting with validation for command parsing
- **Rationale**: Keeps implementation simple without external dependencies. Case-insensitive comparison for commands and arguments. Follows constitution's requirement to use only built-in libraries.
- **Implementation**: Split input on spaces, validate first token as command, parse remaining tokens as arguments with validation

### 4. Display Format for Enhanced Tasks
- **Decision**: Use compact format with priority indicators [H]/[M]/[L] and comma-separated tags
- **Format**: `{id} [{priority_indicator}] {status_symbol} {title:<20} #{tags_joined} {description_preview}`
- **Example**: `3 [H] ✅ Buy groceries      #work #shopping Milk, eggs, bread`
- **Rationale**: Compact, readable, and fits well in console output without requiring complex table formatting

### 5. Sorting Algorithm Implementation
- **Decision**: Implement priority sorting using custom key function with mapping dictionary
- **Implementation**: Create priority_map = {"high": 1, "medium": 2, "low": 3} and use as sort key
- **Rationale**: Simple, efficient, and readable. Alphabetical sorting uses standard string comparison.

### 6. Filtering Logic
- **Decision**: Implement filtering as a series of conditional checks that can be combined
- **Implementation**: For each filter condition, check if the parameter is None (no filter) or matches the task property
- **Rationale**: Allows flexible combination of filters (AND logic) while keeping the code readable and maintainable

## Technical Approaches Resolved

### Data Model Extension
- Extend existing Task dataclass with two new optional fields
- Use dataclasses.field(default="medium") for priority
- Use dataclasses.field(default_factory=list) for tags
- This ensures new tasks get proper defaults while existing tasks are handled dynamically

### Storage Layer Updates
- Extend existing repository class with new methods
- Maintain all existing functionality for backward compatibility
- Add search, filter, and sort methods that return new lists without modifying storage order

### Command Functions
- Add new functions for each feature in commands.py
- Keep functions under 30 lines following constitution guidelines
- Include proper error handling and validation

### CLI Integration
- Extend existing command loop with new command handlers
- Maintain backward compatibility with existing commands
- Add enhanced display function for showing all task details