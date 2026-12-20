# Research: Delete a Note

No NEEDS CLARIFICATION items remain. Decisions:

## HTTP method
- **Decision**: POST only, `require_POST`. A GET returns 405.
- **Rationale**: Deleting changes state. A GET would let prefetchers and crawlers delete notes. CSRF protection comes from the `{% csrf_token %}` the page already uses.
- **Alternatives**: GET link (unsafe). JavaScript `fetch` with DELETE (the spec asks for server-rendered pages and a redirect).

## Missing note (FR-005)
- **Decision**: `Note.objects.filter(pk=pk).delete()`, then redirect. It does nothing and raises no error when the row is absent.
- **Alternatives**: `get_object_or_404` (shows an error and breaks the double-click case). `get` inside try/except (more code, same result).

## Identifying the note (identical text edge case)
- **Decision**: Delete by primary key in the URL, `notes/<int:pk>/delete/`.
- **Alternatives**: Delete by text (removes the wrong or several notes).

## Redirect
- **Decision**: `redirect("index")`, matching the existing add-note flow (POST, redirect, GET).

## Ordering (FR-006)
- No change. The list query is untouched, and deleting a row cannot reorder the others.

## Tests
- **Decision**: pytest-django tests for the view (delete, missing note, identical text, GET rejected). One pytest-bdd feature covers the four acceptance scenarios. Both run through `uv run pytest`.
