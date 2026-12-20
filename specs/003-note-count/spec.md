# Feature Specification: Note Count

**Feature Branch**: `003-note-count`

**Created**: 2026-12-20

**Status**: Draft

**Input**: User description: "Count the notes. Above the list, show how many notes there are, like '3 notes'. Say '1 note' for one. Show nothing when there are none."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - See how many notes I have (Priority: P1)

A person viewing the list of notes sees a short count above the list, such as "3 notes", so they know how many notes exist without counting them.

**Why this priority**: This is the whole feature.

**Independent Test**: Create a known number of notes, open the list, and read the text above it.

**Acceptance Scenarios**:

1. **Given** 3 notes exist, **When** the list is shown, **Then** "3 notes" appears above the list.
2. **Given** exactly 1 note exists, **When** the list is shown, **Then** "1 note" appears above the list.
3. **Given** no notes exist, **When** the list is shown, **Then** no count text is shown.
4. **Given** 3 notes exist, **When** a note is deleted, **Then** the list shows "2 notes".
5. **Given** 1 note exists, **When** it is deleted, **Then** the count disappears.

### Edge Cases

- Exactly 1 note uses the singular "note"; every other non-zero count uses "notes".
- With zero notes, nothing appears, not even "0 notes" or an empty placeholder.
- The count changes after a note is added or deleted; editing a note does not change it.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST show the total number of notes, followed by the word "notes", above the list of notes (e.g., "3 notes").
- **FR-002**: The system MUST show "1 note" when exactly one note exists.
- **FR-003**: The system MUST show no count text when no notes exist.
- **FR-004**: The count MUST match the number of notes in the list whenever the list is shown.

### Key Entities

- **Note**: An existing note; the count is the number of notes.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For 0, 1, 2, and 10 notes, the text above the list is respectively nothing, "1 note", "2 notes", and "10 notes" in 100% of checks.
- **SC-002**: The count always equals the number of notes visible in the list.
- **SC-003**: A person can read how many notes they have at a glance, with no counting.

## Assumptions

- The count covers all notes in the list; there is no filtering or paging, so the count equals the list length.
- The count is plain text in the form "N notes"; styling is left to the existing look of the page.
- The count appears only on the notes list page.
- No previous feedback exists to incorporate: the last spec was returned with nothing.
