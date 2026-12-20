# Contract: Edit a Note

## `GET /notes/<int:pk>/edit/` (URL name `edit`)

| Case | Response |
|------|----------|
| Note exists | `200`. Form posting to the same URL, with `{% csrf_token %}`, a text input pre-filled with the note's text, a Save button, and a Cancel link to `/` (name `index`). |
| Note does not exist | `404` |

## `POST /notes/<int:pk>/edit/`

| Case | Response |
|------|----------|
| Valid text (non-blank after trimming) | Note's text is replaced with the trimmed text. `302` to `/`. |
| Empty or whitespace-only text | `200`. Form re-rendered with "Text is required." and a Cancel link. Note unchanged. |
| Note does not exist | `404`, no change |
| Missing or invalid CSRF token | `403` (Django default) |
| Any method other than GET or POST | `405` |

Only the note with that `pk` is affected.

## Cancel

A link (`<a href="/">`), not a form submission. Following it makes no request to the edit URL, so nothing is saved.

## List page (`GET /`)

Each `<li>` also shows `<a href="{% url 'edit' note.pk %}">Edit</a>` next to the existing Delete button.
