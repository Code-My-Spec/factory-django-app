# Quickstart: Validate Delete a Note

Prerequisites: `uv sync`

1. Run the tests: `uv run pytest`. The new delete tests and the existing tests must all pass.
2. Manual check:
   - `uv run python manage.py migrate`
   - `uv run python manage.py runserver`
   - Open http://127.0.0.1:8000/, add two notes, and click Delete on one. Expect a redirect to the list with only the other note.
   - Reload. The deleted note stays gone.
   - Delete the last note. Expect "No notes yet.".

Details: [contracts/delete-note.md](./contracts/delete-note.md), [data-model.md](./data-model.md).
