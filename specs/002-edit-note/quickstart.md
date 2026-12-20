# Quickstart: Validate Edit a Note

Prerequisites: `uv sync`

1. Run the tests: `uv run pytest`. The new edit tests and the existing tests must all pass.
2. Manual check:
   - `uv run python manage.py migrate`
   - `uv run python manage.py runserver`
   - Open http://127.0.0.1:8000/, add two notes, and click Edit on one. Expect a form pre-filled with its text.
   - Change the text and Save. Expect the list with the new text, the other note unchanged, same position.
   - Edit again, clear the text, Save. Expect "Text is required." and the form still shown; the note is unchanged in the list.
   - Edit again, change the text, click Cancel. Expect the list with the original text.
   - Visit `/notes/999/edit/`. Expect 404.

Details: [contracts/edit-note.md](./contracts/edit-note.md), [data-model.md](./data-model.md).
