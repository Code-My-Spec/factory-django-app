# Research: Note Count

## Where to compute the count
- **Decision**: In the template, with `{{ notes|length }}`.
- **Rationale**: `notes` is already in the context and is evaluated for the list, so `length` adds no query and guarantees the count equals the list (FR-004). No view change.
- **Alternatives**: `Note.objects.count()` in the view adds a second query and a view change; rejected.

## Singular/plural
- **Decision**: `note{{ notes|length|pluralize }}`.
- **Rationale**: Built-in; gives "note" for 1 and "notes" otherwise.
- **Alternatives**: `{% if %}` branches; more markup for the same result.

## Zero notes
- **Decision**: Wrap in `{% if notes %}`. The existing "No notes yet." `<li>` stays.
- **Rationale**: Spec forbids count text at zero; the placeholder is not a count.
