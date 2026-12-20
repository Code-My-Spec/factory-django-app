# Quickstart: Validate Note Count

Prerequisites: `uv sync`

1. Run the tests: `uv run pytest`. New count tests and existing tests must pass.
2. Manual check:
   - `uv run python manage.py migrate`
   - `uv run python manage.py runserver`
   - Open http://127.0.0.1:8000/ with no notes: no count shown.
   - Add one note: "1 note". Add two more: "3 notes".
   - Delete one: "2 notes". Edit one: count unchanged. Delete all: count disappears.

Details: [contracts/note-count.md](./contracts/note-count.md), [data-model.md](./data-model.md).
