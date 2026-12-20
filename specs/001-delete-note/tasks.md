# Tasks: Delete a Note

**Input**: `specs/001-delete-note/` (plan.md, spec.md, research.md, contracts/delete-note.md)

No setup or foundational work: the project, model and migrations already exist, and `Note` is unchanged (no `data-model.md` field changes).

## Phase 1: User Story 1 - Delete a note from the list (P1) 🎯 MVP

**Goal**: Each note has a Delete button that removes only that note and redirects to the list.

**Independent Test**: Add two notes, click Delete on one, and the list shows only the other.

- [X] T001 [US1] Add `delete(request, pk)` to `notes/views.py`: decorate with `require_POST`, run `Note.objects.filter(pk=pk).delete()`, then `redirect("index")` (see contracts/delete-note.md).
- [X] T002 [US1] Add `path("notes/<int:pk>/delete/", views.delete, name="delete")` to `urlpatterns` in `config/urls.py`.
- [X] T003 [US1] Add a per-note `<form method="post" action="{% url 'delete' note.pk %}">` with `{% csrf_token %}` and a `<button>Delete</button>` inside each `<li>` in `notes/templates/notes/index.html`. Leave the "No notes yet." empty state as is.
- [X] T004 [US1] Add pytest-django tests to `tests/test_notes.py`: delete removes only that note (including identical text, order preserved), a missing pk redirects with no error, and GET returns 405.
- [X] T005 [P] [US1] Add `tests/features/delete_note.feature` with the four acceptance scenarios from spec.md, and `tests/test_delete_note.py` with their pytest-bdd steps.

**Checkpoint**: `uv run pytest` passes. Walk through `quickstart.md`.

## Dependencies

- T001 → T002 → T003 (the template's `{% url 'delete' %}` needs the route).
- T004 and T005 need T001–T003 and can run in parallel with each other (different files).

## Strategy

US1 is the whole feature and the MVP. Do T001–T003, then the tests.
