import pytest

from notes.models import Note


def test_up(client):
    assert client.get("/up", headers={"host": "anything.example"}).status_code == 200


@pytest.mark.django_db
def test_add_a_note(client):
    client.post("/", {"text": "Buy milk"})
    assert "Buy milk" in client.get("/").content.decode()
    assert Note.objects.count() == 1
