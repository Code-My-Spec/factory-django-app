# Tasks: Note Count

**Input**: `specs/003-note-count/` (plan.md, spec.md, contracts/note-count.md)
**Tests**: Included, as the plan calls for count tests. Existing test files are not touched.

No setup or foundational work: no new dependencies, model, view, URL, or migration (see data-model.md: no change).

## Phase 1: User Story 1 - See how many notes I have (Priority: P1) 🎯 MVP

**Goal**: Show "N notes" / "1 note" above the list, and nothing when there are none.

**Independent Test**: Create 0, 1, 2, and 10 notes, open `/`, and read the text above the list. Expect nothing, "1 note", "2 notes", "10 notes".

- [X] T001 [US1] Add `{% if notes %}<p>{{ notes|length }} note{{ notes|length|pluralize }}</p>{% endif %}` between the add form and the `<ul>` in `notes/templates/notes/index.html`. Keep it outside the `<ul>` and leave the "No notes yet." `<li>` unchanged (contracts/note-count.md).
- [X] T002 [P] [US1] Add pytest-django tests in `tests/test_note_count.py` for 0 notes (no count text, no "0 notes"), 1 note ("1 note"), 2 and 10 notes ("N notes"), count after delete (3→2, 1→gone), and count unchanged after edit. Run with `uv run pytest`.

**Checkpoint**: `uv run pytest` passes, including the existing tests.

## Dependencies & Execution Order

- T002 can be written in parallel with T001 (different files), but only passes once T001 is done.

## Implementation Strategy

MVP is the whole feature: T001, then T002. Finish with the manual check in quickstart.md.
