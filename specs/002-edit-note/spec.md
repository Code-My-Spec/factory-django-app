# Feature Specification: Edit a Note

**Feature Branch**: `feature/note-tm9`

**Created**: 2026-12-20

**Status**: Draft

**Input**: User description: "Edit a note. Let me change the text of a note I already wrote. Each note gets an Edit link that opens a small form with the current text. Saving takes me back to the list. The form has a Cancel link that goes back to the list without saving."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Change the text of an existing note (Priority: P1)

A user sees a note in the list that needs correcting or updating. They choose that note's Edit link, see a small form pre-filled with the note's current text, change it, and save. They return to the list and see the updated text.

**Why this priority**: This is the whole feature; without it, a mistake in a note can only be fixed by deleting and rewriting it.

**Independent Test**: With at least one note present, follow its Edit link, change the text, save, and confirm the list shows the new text.

**Acceptance Scenarios**:

1. **Given** the list shows a note, **When** the user looks at that note, **Then** it has an Edit link.
2. **Given** the user follows a note's Edit link, **When** the form opens, **Then** it shows that note's current text, ready to change.
3. **Given** the edit form is open, **When** the user changes the text and saves, **Then** they are taken back to the list, which shows the new text in place of the old.
4. **Given** several notes exist, **When** the user edits one, **Then** all other notes are unchanged.

---

### User Story 2 - Reject an invalid edit (Priority: P2)

A user clears the text, or enters only blank space, and tries to save. The note is not changed, and the user is told the text is required and stays on the form.

**Why this priority**: Protects existing notes from being accidentally emptied.

**Independent Test**: Open the edit form, clear the text, save, and confirm an error shows and the stored note is unchanged.

**Acceptance Scenarios**:

1. **Given** the edit form is open, **When** the user saves empty or blank text, **Then** the form is shown again with a message that text is required, and the note keeps its previous text.

---

### User Story 3 - Cancel an edit (Priority: P2)

A user opens the edit form, then decides not to change the note. They choose the Cancel link and return to the list without anything being saved.

**Why this priority**: Gives a clear way out of the form without risking a change to the note.

**Independent Test**: Open the edit form, change the text, choose Cancel, and confirm the list shows the original text.

**Acceptance Scenarios**:

1. **Given** the edit form is open, **When** the user looks at it, **Then** it shows a Cancel link alongside the save action.
2. **Given** the edit form is open with changed text, **When** the user chooses Cancel, **Then** they are taken back to the list and the note keeps its previous text.

---

### Edge Cases

- The user opens the edit form for a note that no longer exists (for example, deleted in another tab): they see a "not found" response and nothing is changed.
- The user saves without changing anything: they return to the list and the note is unchanged.
- The user abandons the form without saving (by choosing Cancel or otherwise leaving): the note is unchanged.
- The user chooses Cancel after a failed save attempt (blank text): they return to the list and the note is unchanged.
- Very long text: it is accepted or rejected under the same limits that apply when a note is first written.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Each note in the list MUST display an Edit link.
- **FR-002**: Following an Edit link MUST open a form showing the current text of that specific note.
- **FR-003**: Saving the form with valid text MUST replace the note's text with the submitted text.
- **FR-004**: After a successful save, the user MUST be taken back to the list of notes.
- **FR-005**: Saving empty or whitespace-only text MUST be rejected, leave the note unchanged, and show the user a message that text is required.
- **FR-006**: Text validation on edit MUST follow the same rules as when a note is first created.
- **FR-009**: The edit form MUST display a Cancel link.
- **FR-010**: Choosing Cancel MUST take the user back to the list of notes without saving any changes, even if the text was modified.
- **FR-007**: Editing a note MUST NOT affect any other note.
- **FR-008**: Requesting the edit form for, or saving an edit to, a note that does not exist MUST result in a "not found" response and no changes.

### Key Entities *(include if feature involves data)*

- **Note**: A piece of text the user has written and that appears in the list. This feature changes the text of an existing note; the note stays the same note and keeps its position and any other attributes it already has.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can correct a note's text, from the list to seeing the updated list, in under 30 seconds.
- **SC-002**: 100% of notes in the list show an Edit link.
- **SC-003**: After a successful edit, the list shows the new text and no longer shows the old text in 100% of cases.
- **SC-005**: 100% of edit forms show a Cancel link, and choosing it leaves the stored note unchanged and returns the user to the list.
- **SC-004**: Attempts to save blank text leave the stored note unchanged in 100% of cases.

## Assumptions

- Only the text of a note can be edited; no other fields are changed.
- The app has no sign-in or per-user ownership; anyone who can see the list can edit any note, consistent with the existing create and delete behavior.
- The edit form is a separate page rather than inline in the list.
- Validation rules and limits match those of the existing note creation form.
- Cancel discards any typed changes immediately, with no "discard changes?" prompt.
- No confirmation step, edit history, or undo is provided.
- A successful save shows no extra message beyond returning to the list with the updated text.
- Notes keep their existing order in the list after an edit.
