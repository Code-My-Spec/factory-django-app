# Data Model: Delete a Note

**Note** (existing, unchanged): `text` (CharField, max 500), `created` (DateTimeField, auto_now_add), and the implicit integer `id`.

No fields, migrations or relationships change. The one new operation is permanent hard deletion by `id`. There is no soft delete and no state transition.
