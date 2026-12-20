# Implementation Plan: Edit a Note

**Branch**: `002-edit-note` | **Date**: 2026-12-20 | **Spec**: [spec.md](./spec.md)

## Summary

Add an Edit link to each note in the list. It opens a separate page (`GET /notes/<pk>/edit/`) with a form pre-filled with the note's text, a Save button, and a Cancel link back to the list. Saving (POST) trims and validates the text the same way note creation does, updates only that note, and redirects to the list. Blank text re-renders the form with "Text is required." and leaves the note unchanged. Cancel is a plain link to `/`, so nothing is submitted or saved. A missing note returns 404. No model or migration change.

## Technical Context

**Language/Version**: Python 3.14, Django 6.1 (`>=6.1,<6.2`)
**Primary Dependencies**: Django only. No new dependencies.
**Storage**: SQLite, existing `notes_note` table. No schema change.
**Testing**: pytest-django and pytest-bdd, run with `uv run pytest`
**Target Platform**: Server-rendered web app (as it is today)
**Project Type**: Single Django project (`config/`, `notes/`, `tests/`)
**Performance Goals**: N/A (one-row read and update)
**Constraints**: Change as little of the app as the spec needs. Run everything through `uv`.
**Scale/Scope**: One URL, one view, one new template, one link added to an existing template, and tests.

## Constitution Check

`.specify/memory/constitution.md` is still the unfilled template. It defines no principles, so no gates apply. The plan follows the user's constraint of a minimal change. Re-checked after design: no violations.

## Project Structure

### Documentation (this feature)

```text
specs/002-edit-note/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── edit-note.md
└── tasks.md             # created by /speckit-tasks
```

### Source Code (repository root)

```text
config/urls.py                      # add path("notes/<int:pk>/edit/", views.edit, name="edit")
notes/views.py                      # add edit(request, pk)
notes/templates/notes/index.html    # add an Edit link per note
notes/templates/notes/edit.html     # new: edit form with Save button and Cancel link
tests/                              # add edit tests (pytest-bdd feature + steps, plus pytest-django tests)
```

**Structure Decision**: Keep the existing layout. As with delete, the URL goes in `config/urls.py` because the app has no `notes/urls.py`. The edit form is its own template because the spec calls for a separate page.

## Impact on Existing Tests

The new Edit link sits inside each `<li>`. `tests/acceptance/test_delete_note.py` (`ListPage`) collects all text in the `<li>` as the note text, so it would now read "A Edit" instead of "A" and the delete-note tests would fail.

- **Tester**: change the delete-note tests to read only the note text (ignore text inside the Edit `<a>`, as it already ignores the `<button>`). Keep the scenarios and assertions the same.
- **Builder**: does not touch any test files. The `<li>` markup stays as designed; the app is not bent to suit the old tests.

## Complexity Tracking

No violations.
