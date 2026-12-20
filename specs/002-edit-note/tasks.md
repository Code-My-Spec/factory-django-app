# Tasks: Edit a Note

**Input**: `/specs/002-edit-note/` (plan.md, spec.md, data-model.md, contracts/edit-note.md)

No setup or foundational work: no model, migration, or dependency change.

## Phase 1: User Story 1 - Change the text of an existing note (P1) 🎯 MVP

**Goal**: Each note has an Edit link; the form is pre-filled; saving updates only that note and returns to the list.

**Independent Test**: Follow a note's Edit link, change the text, save, and see the new text in the list.

- [X] T001 [US1] Add `edit(request, pk)` in `notes/views.py`: `get_object_or_404` for GET and POST, `require_http_methods(["GET", "POST"])`, on POST store the trimmed text (`Note.text` per data-model.md) and redirect to `index`. Follow contracts/edit-note.md.
- [X] T002 [US1] Add `path("notes/<int:pk>/edit/", views.edit, name="edit")` in `config/urls.py`
- [X] T003 [P] [US1] Create the edit form template in `notes/templates/notes/edit.html`: POST form with `{% csrf_token %}`, text input pre-filled with the note's text, and a Save button
- [X] T004 [P] [US1] Add an `<a href="{% url 'edit' note.pk %}">Edit</a>` link next to Delete for each note in `notes/templates/notes/index.html`
- [X] T005 [P] [US1] Add edit tests in `tests/acceptance/edit_note.feature` and `tests/acceptance/test_edit_note.py` (pytest-bdd, as in the delete tests): the Edit link shows, the form is pre-filled, a save updates the text, other notes are unchanged, and a missing note returns 404

**Checkpoint**: US1 works on its own.

---

## Phase 2: User Story 2 - Reject an invalid edit (P2)

**Goal**: Blank or whitespace-only text is rejected with "Text is required."; the note is unchanged.

**Independent Test**: Clear the text, save, and see the error with the stored note unchanged.

- [X] T006 [US2] In `notes/views.py` (`edit`), on blank text after trimming, re-render `notes/edit.html` with a "Text is required." error (200) and leave the note unchanged. Same rule as create.
- [X] T007 [P] [US2] Show the error message in `notes/templates/notes/edit.html`
- [X] T008 [P] [US2] Add blank-text scenarios (empty and whitespace-only) in `tests/acceptance/edit_note.feature` and `tests/acceptance/test_edit_note.py`

---

## Phase 3: User Story 3 - Cancel an edit (P2)

**Goal**: The form has a Cancel link back to the list that saves nothing.

**Independent Test**: Open the form, change the text, click Cancel, and see the original text in the list.

- [X] T009 [US3] Add `<a href="{% url 'index' %}">Cancel</a>` to `notes/templates/notes/edit.html`. It must also show on the error re-render.
- [X] T010 [P] [US3] Add a test in `tests/acceptance/test_edit_note.py` that the form (and the blank-text re-render) contains a Cancel link to `/`

---

## Phase 4: Existing tests (Tester only)

- [ ] T012 [Tester] In `tests/acceptance/test_delete_note.py`, make `ListPage` read only the note text, excluding the Edit link's text (track `<a>` like `<button>`). Scenarios and assertions are unchanged. Builder does not do this task and leaves all tests alone.

---

## Final Phase: Validation

- [ ] T011 (after T012) Run `uv run pytest` and the manual checks in `specs/002-edit-note/quickstart.md`

---

## Dependencies & Order

- T001 → T002 (URL needs the view); T003 and T004 need T002 for `{% url 'edit' %}` to resolve.
- T006 and T007 need T001 and T003. T009 needs T003.
- T005, T008, and T010 edit the same test files, so run them in order, not in parallel with each other.
- Parallel: T003 and T004 (different templates). T007 and T008 (different files).
- MVP: Phase 1 (T001–T005).
