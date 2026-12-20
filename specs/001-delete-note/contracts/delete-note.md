# Contract: Delete a Note

## `POST /notes/<int:pk>/delete/` (URL name `delete`)

| Case | Response |
|------|----------|
| Note exists | Note is deleted. `302` to `/` (name `index`). |
| Note does not exist | No change. `302` to `/`. No error. |
| Missing or invalid CSRF token | `403` (Django default) |
| Any method other than POST | `405` |

Only the note with that `pk` is affected.

## List page (`GET /`)

Each `<li>` shows the note text and a `<form method="post" action="{% url 'delete' note.pk %}">` with `{% csrf_token %}` and a `<button>Delete</button>`. The empty state still shows "No notes yet.".
