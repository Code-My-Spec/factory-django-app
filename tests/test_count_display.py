import re

import pytest
from django.test import Client

from notes.models import Note

pytestmark = pytest.mark.django_db
COUNT = re.compile(r"\b\d+ notes?\b")


def page():
    return Client().get("/").content.decode()


def make(n):
    for i in range(n):
        Note.objects.create(text=f"n{i}")


def test_zero_shows_no_count():
    html = page()
    assert not COUNT.search(html)
    assert "No notes yet." in html


@pytest.mark.parametrize("n,text", [(1, "1 note"), (2, "2 notes"), (10, "10 notes")])
def test_count_text(n, text):
    make(n)
    assert f"<p>{text}</p>" in page()


def test_delete_lowers_count():
    make(3)
    Note.objects.first().delete()
    assert "<p>2 notes</p>" in page()
    Note.objects.all().delete()
    assert not COUNT.search(page())


def test_edit_keeps_count():
    make(2)
    n = Note.objects.first()
    n.text = "changed"
    n.save()
    assert "<p>2 notes</p>" in page()
