# Implementation Plan: Note Count

**Branch**: `003-note-count` | **Date**: 2026-12-20 | **Spec**: [spec.md](./spec.md)

## Summary

Show "N notes" (or "1 note") in a paragraph above the list on the notes page, and nothing when there are no notes. This is a template-only change: the index template already receives `notes`, so it renders `{{ notes|length }}` with Django's `pluralize` filter inside `{% if notes %}`. No view, URL, model, or migration change.

## Technical Context

**Language/Version**: Python 3.14, Django 6.1 (`>=6.1,<6.2`)
**Primary Dependencies**: Django only. No new dependencies.
**Storage**: SQLite, existing `notes_note` table. No schema change.
**Testing**: pytest-django and pytest-bdd, run with `uv run pytest`
**Target Platform**: Server-rendered web app (as it is today)
**Project Type**: Single Django project (`config/`, `notes/`, `tests/`)
**Performance Goals**: N/A (the queryset is already evaluated to render the list; `length` reuses it)
**Constraints**: Change as little of the app as the spec needs. Run everything through `uv`.
**Scale/Scope**: One template edit, plus tests.

## Constitution Check

`.specify/memory/constitution.md` is still the unfilled template. It defines no principles, so no gates apply. The plan follows the user's constraint of a minimal change. Re-checked after design: no violations.

## Project Structure

### Documentation (this feature)

```text
specs/003-note-count/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── note-count.md
└── tasks.md             # created by /speckit-tasks
```

### Source Code (repository root)

```text
notes/templates/notes/index.html    # add the count paragraph above the <ul>
tests/                              # add count tests (pytest-bdd feature + steps, plus pytest-django tests)
```

**Structure Decision**: Keep the existing layout. The count lives outside the `<ul>` so it is never mistaken for a note by the existing list-reading tests.

## Impact on Existing Tests

The count is a `<p>` outside the `<ul>`, so the `<li>`-based readers in `tests/acceptance/` are unaffected. The "No notes yet." placeholder stays as it is; it is not count text. Builder does not touch existing test files.

## Complexity Tracking

None.
