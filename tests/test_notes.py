import pytest

from notes.models import Note


def test_up(client):
    assert client.get("/up", headers={"host": "anything.example"}).status_code == 200


@pytest.mark.django_db
def test_add_a_note(client):
    client.post("/", {"text": "Buy milk"})
    assert "Buy milk" in client.get("/").content.decode()
    assert Note.objects.count() == 1


@pytest.mark.django_db
def test_delete_removes_only_that_note(client):
    a = Note.objects.create(text="Same")
    Note.objects.create(text="Same")
    r = client.post(f"/notes/{a.pk}/delete/")
    assert r.status_code == 302 and r["Location"] == "/"
    assert Note.objects.count() == 1
    assert not Note.objects.filter(pk=a.pk).exists()


@pytest.mark.django_db
def test_delete_missing_note_redirects(client):
    r = client.post("/notes/999/delete/")
    assert r.status_code == 302 and r["Location"] == "/"


@pytest.mark.django_db
def test_delete_get_not_allowed(client):
    n = Note.objects.create(text="x")
    assert client.get(f"/notes/{n.pk}/delete/").status_code == 405
    assert Note.objects.count() == 1
