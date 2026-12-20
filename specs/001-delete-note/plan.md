# Implementation Plan: Delete a Note

**Branch**: `001-delete-note` | **Date**: 2026-12-20 | **Spec**: [spec.md](./spec.md)

## Summary

Add a Delete button to each note in the list. The button submits a POST to a new `delete` view that removes that one note and redirects to the list. The view tolerates a note that is already gone. No model or migration change.

## Technical Context

**Language/Version**: Python 3.14, Django 6.1 (`>=6.1,<6.2`)
**Primary Dependencies**: Django only. No new dependencies.
**Storage**: SQLite, existing `notes_note` table. No schema change.
**Testing**: pytest-django and pytest-bdd, run with `uv run pytest`
**Target Platform**: Server-rendered web app (gunicorn and whitenoise, as it is today)
**Project Type**: Single Django project (`config/`, `notes/`, `tests/`)
**Performance Goals**: N/A (one-row delete)
**Constraints**: Change as little of the app as the spec needs. Run everything through `uv`.
**Scale/Scope**: One URL, one view, one template edit, and tests.

## Constitution Check

`.specify/memory/constitution.md` is still the unfilled template. It defines no principles, so no gates apply. The plan follows the user's constraint of a minimal change. Re-checked after design: no violations.

## Project Structure

### Documentation (this feature)

```text
specs/001-delete-note/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── delete-note.md
└── tasks.md             # created by /speckit-tasks
```

### Source Code (repository root)

```text
config/urls.py                      # unchanged (the notes URL is added in notes/, see below)
notes/views.py                      # add delete(request, pk)
notes/templates/notes/index.html    # add a per-note Delete form
tests/                              # add delete tests (pytest-bdd feature + steps, plus pytest-django tests)
```

**Structure Decision**: Keep the existing layout. The only URL change is one `path` entry added to `urlpatterns` in `config/urls.py`, because the app has no `notes/urls.py`. No new modules in app code.

## Complexity Tracking

No violations.
