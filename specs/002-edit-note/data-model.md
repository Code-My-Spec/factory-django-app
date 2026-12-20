# Data Model: Edit a Note

No change. `Note` (`text` CharField max 500, `created` DateTimeField auto_now_add) is unchanged and no migration is needed.

Edit updates only `text`. `created` and `pk` are untouched, so ordering is preserved.

Validation: `text.strip()` must be non-empty; the stripped value is stored (same as create).
