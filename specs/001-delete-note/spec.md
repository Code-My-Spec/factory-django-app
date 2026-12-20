# Feature Specification: Delete a Note

**Feature Branch**: `feature/delete-note`

**Created**: 2026-12-20

**Status**: Draft

**Input**: User description: "Let me delete a note from the list. Each note gets a Delete button. Clicking it removes that note and takes me back to the list."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Delete a note from the list (Priority: P1)

As a person using the notes list, I want a Delete button next to each note so I can remove notes I no longer need. When I click it, that note is removed and I am shown the list again without it.

**Why this priority**: This is the whole feature. Without it, notes can never be removed.

**Independent Test**: Add two notes, click Delete on one, and confirm the list shows only the other note.

**Acceptance Scenarios**:

1. **Given** the list shows several notes, **When** I look at the list, **Then** every note has its own Delete button.
2. **Given** the list shows notes A, B and C, **When** I click Delete on B, **Then** I am taken back to the list, which shows A and C and no longer shows B.
3. **Given** I deleted a note, **When** I reload the list or return to it later, **Then** the deleted note is still gone.
4. **Given** the list shows exactly one note, **When** I click Delete on it, **Then** I am taken back to the list, which shows the "No notes yet." message.

---

### Edge Cases

- A note is already deleted when someone tries to delete it (for example, a second tab or a double click): the person is still taken back to the list with no error, and other notes are not affected.
- Two notes have identical text: deleting one removes only the note whose button was clicked, and the other stays.
- Deleting a note does not change the order or content of the remaining notes.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The list MUST show a Delete button for every note.
- **FR-002**: Clicking a note's Delete button MUST permanently remove that note and only that note.
- **FR-003**: After a delete, the system MUST take the person back to the list, which MUST reflect the removal.
- **FR-004**: A deleted note MUST stay gone on later visits to the list.
- **FR-005**: Deleting a note that no longer exists MUST NOT show an error. The person is taken back to the list.
- **FR-006**: Deleting a note MUST NOT change the remaining notes or their order.

### Key Entities *(include if feature involves data)*

- **Note**: A short piece of text shown in the list, with a creation time. This feature adds the ability to remove a note permanently.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person can delete a note in a single click from the list.
- **SC-002**: After clicking Delete, the person sees the updated list without the note, with no extra navigation.
- **SC-003**: In testing, 100% of deletions remove exactly the chosen note and leave every other note unchanged.
- **SC-004**: A deleted note does not reappear on any later visit to the list.

## Assumptions

- No confirmation prompt is shown before deleting. The request describes one click that removes the note.
- Deletion is permanent. There is no undo or trash.
- Any person who can see the list can delete any note, since the app has no accounts or ownership.
- The Delete button is on the list page only. There is no separate note detail page.
- No success message is shown after deleting. The note disappearing from the list is the feedback.
- Deleting several notes at once is out of scope.
- Adding notes and the list layout stay as they are today.
