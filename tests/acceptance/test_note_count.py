"""Acceptance tests for the note count above the list, driven through the page."""

import re
from html.parser import HTMLParser

import pytest
from django.test import Client
from pytest_bdd import given, parsers, scenarios, then, when

pytestmark = pytest.mark.django_db

scenarios("note_count.feature")

COUNT = re.compile(r"\b\d+\s+notes?\b")


class Page(HTMLParser):
    """Splits visible text into what is above the <ul> list and the list itself,
    and finds each note's Delete form."""

    def __init__(self, html):
        super().__init__()
        self.above = ""
        self.list_text = ""
        self.delete_forms = []
        self._in_ul = False
        self._skip = 0  # <title>, and the add form's button text
        self._form = None
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "ul":
            self._in_ul = True
        elif tag == "title":
            self._skip += 1
        elif tag == "form" and self._in_ul:
            self._form = {"action": attrs.get("action"), "fields": {}}
            self.delete_forms.append(self._form)
        elif tag == "input" and self._form is not None and attrs.get("name"):
            self._form["fields"][attrs["name"]] = attrs.get("value", "")

    def handle_endtag(self, tag):
        if tag == "ul":
            self._in_ul = False
        elif tag == "title":
            self._skip -= 1
        elif tag == "form":
            self._form = None

    def handle_data(self, data):
        if self._skip:
            return
        if self._in_ul:
            self.list_text += data
        else:
            self.above += data


@pytest.fixture
def browser():
    return Client(enforce_csrf_checks=True)


@pytest.fixture
def ctx():
    return {}


def _page(browser):
    response = browser.get("/")
    assert response.status_code == 200
    return Page(response.content.decode())


@given(parsers.re(r"(?P<n>\d+) notes? exists?"))
def _given_notes(browser, n):
    for i in range(int(n)):
        browser.get("/")
        token = browser.cookies["csrftoken"].value
        response = browser.post("/", {"text": f"note {i}", "csrfmiddlewaretoken": token})
        assert response.status_code == 302


@when("I open the list")
def _open(browser, ctx):
    ctx["page"] = _page(browser)


@when("I delete one note")
def _delete_one(browser, ctx):
    form = _page(browser).delete_forms[0]
    response = browser.post(form["action"], form["fields"])
    assert response.status_code == 302
    ctx["page"] = _page(browser)


@then(parsers.parse('"{text}" appears above the list'))
def _count_shown(ctx, text):
    page = ctx["page"]
    assert text in " ".join(page.above.split()), f"above the list: {page.above!r}"
    assert not COUNT.search(page.list_text), "the count must not be inside the list"


@then("no count text is shown")
def _no_count(ctx):
    page = ctx["page"]
    assert not COUNT.search(page.above), f"unexpected count: {page.above!r}"
    assert not COUNT.search(page.list_text)
