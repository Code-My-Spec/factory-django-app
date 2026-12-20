# Research: Edit a Note

No NEEDS CLARIFICATION items. Decisions:

- **Form handling**: Plain view reading `request.POST["text"]`, matching `index` and `delete`. Rejected a Django `ModelForm`: it would add a new pattern and change validation behavior (the create path has no form) for no spec benefit.
- **Validation parity (FR-006)**: Create accepts text only if `.strip()` is non-empty and saves the stripped text. Edit does the same. Create enforces no length check beyond the model's `max_length=500`, so edit adds none.
- **Missing note (FR-008)**: `get_object_or_404(Note, pk=pk)` for both GET and POST. This differs from delete, which tolerates a missing note, because the spec requires 404 here.
- **Cancel (FR-009, FR-010)**: An `<a href="{% url 'index' %}">Cancel</a>`. A link sends no POST, so nothing can be saved, including after a failed save re-render.
- **Methods**: GET shows the form and POST saves. Other methods return 405 via `require_http_methods(["GET", "POST"])`.
- **Ordering**: The list orders by `-created`, which an edit does not touch, so position is unchanged.
