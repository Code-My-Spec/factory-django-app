# UI Contract: Note Count

Page: `GET /` (notes list).

- Above the `<ul>`, when at least one note exists: `<p>N note(s)</p>`; text is exactly `1 note` for one, `N notes` otherwise.
- With no notes: no count element or text. The existing "No notes yet." list item remains.
- The count is not inside the `<ul>`/`<li>`.
- Adding or deleting a note changes it; editing does not.
