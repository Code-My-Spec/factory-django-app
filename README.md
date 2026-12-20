# Notes

A small Django app that a software factory builds on. Every feature after the first commit was ordered in a sentence and built by the [Django line](https://github.com/Code-My-Spec/factory-django) on the open-source [Factory](https://github.com/Code-My-Spec/factory) engine. The specs it was built from are in `specs/`, and the tests written from them are in `tests/acceptance/`.

```sh
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
uv run pytest -q
```

## License

This is a sample. Copy it and do what you like with it: [0BSD](LICENSE), no conditions, no credit needed.
