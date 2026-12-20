"""Acceptance tests for deleting a note, driven through the page as a person would."""

from html.parser import HTMLParser

import pytest
from django.test import Client
from pytest_bdd import given, parsers, scenarios, then, when

pytestmark = pytest.mark.django_db

scenarios("delete_note.feature")


class ListPage(HTMLParser):
    """Reads the list page: each <li> text, and the form + button inside it."""

    def __init__(self, html):
        super().__init__()
        self.items = []
        self._item = None
        self._in_button = False
        self._in_link = False
        self._in_ul = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "ul":
            self._in_ul = True
        elif tag == "li" and self._in_ul:
            self._item = {"text": "", "form": None, "button": ""}
        elif tag == "form" and self._item is not None:
            self._item["form"] = {"action": attrs.get("action"), "method": attrs.get("method", "get"), "fields": {}}
        elif tag == "input" and self._item is not None and self._item["form"] is not None:
            if attrs.get("name"):
                self._item["form"]["fields"][attrs["name"]] = attrs.get("value", "")
        elif tag == "button" and self._item is not None:
            self._in_button = True
        elif tag == "a" and self._item is not None:
            self._in_link = True  # links such as Edit are not part of the note text

    def handle_endtag(self, tag):
        if tag == "ul":
            self._in_ul = False
        elif tag == "li" and self._item is not None:
            self._item["text"] = self._item["text"].strip()
            self.items.append(self._item)
            self._item = None
        elif tag == "button":
            self._in_button = False
        elif tag == "a":
            self._in_link = False

    def handle_data(self, data):
        if self._item is None:
            return
        if self._in_button:
            self._item["button"] += data
        elif self._in_link:
            pass
        else:
            self._item["text"] += data

    @property
    def texts(self):
        return [i["text"] for i in self.items]


@pytest.fixture
def browser(db):
    # Enforce CSRF like a real browser, so the Delete form must carry its token.
    return Client(enforce_csrf_checks=True)


@pytest.fixture
def ctx():
    return {}


def _page(browser):
    response = browser.get("/")
    assert response.status_code == 200
    return ListPage(response.content.decode())


def _add(browser, text):
    # Adding notes works through the page's own form (CSRF token included).
    page = browser.get("/")
    token = browser.cookies["csrftoken"].value
    response = browser.post("/", {"text": text, "csrfmiddlewaretoken": token})
    assert response.status_code == 302
    return page


def _click_delete(browser, item):
    form = item["form"]
    assert form is not None, f"no Delete form next to note {item['text']!r}"
    assert form["method"].lower() == "post"
    return browser.post(form["action"], form["fields"])


def _find(page, text, nth=0):
    matches = [i for i in page.items if i["text"].startswith(text)]
    assert len(matches) > nth, f"note {text!r} not on the list: {page.texts}"
    return matches[nth]


def _quoted(s):
    return [p for p in s.replace(" and ", ",").split(",") if p.strip()]


@given(parsers.re(r'the list shows the notes (?P<notes>.+)'))
def _given_notes(browser, notes):
    names = [n.strip().strip('"') for n in _quoted(notes)]
    for name in names:  # added in order, so the list shows them newest first
        _add(browser, name)


@when("I look at the list")
def _look(browser, ctx):
    ctx["page"] = _page(browser)


@when("I reload the list")
def _reload(browser, ctx):
    ctx["page"] = _page(browser)


@when(parsers.parse('I click Delete on "{text}" and then click the same Delete button again'))
def _delete_twice(browser, ctx, text):
    item = _find(_page(browser), text)
    ctx["response"] = _click_delete(browser, item)
    ctx["response"] = _click_delete(browser, item)


@when(parsers.parse('I click Delete on the first "{text}"'))
def _delete_first(browser, ctx, text):
    ctx["response"] = _click_delete(browser, _find(_page(browser), text, 0))


@when(parsers.parse('I click Delete on "{text}"'))
def _delete(browser, ctx, text):
    ctx["response"] = _click_delete(browser, _find(_page(browser), text))


@then("every note has its own Delete button")
def _every_button(ctx):
    items = ctx["page"].items
    assert len(items) == 3
    actions = set()
    for item in items:
        assert item["form"] is not None, f"{item['text']!r} has no Delete form"
        assert item["button"].strip() == "Delete"
        actions.add(item["form"]["action"])
    assert len(actions) == 3, "each note's Delete button must act on that note alone"


@then("I am taken back to the list")
def _back_to_list(browser, ctx):
    response = ctx["response"]
    assert response.status_code == 302
    assert response["Location"] == "/"
    ctx["page"] = _page(browser)


@then("I see no error")
def _no_error(ctx):
    assert ctx["response"].status_code < 400


@then(parsers.re(r'the list shows (?P<names>"[^"]+"(?: then "[^"]+")+)'))
def _shows_order(browser, names):
    expected = [n.strip('"') for n in names.split(" then ")]
    page = _page(browser)
    assert [t for t in page.texts] == expected


@then(parsers.parse('the list shows "{text}"'))
def _shows(browser, text):
    assert text in [t for t in _page(browser).texts]


@then(parsers.parse('the list does not show "{text}"'))
def _not_shows(browser, text):
    assert text not in _page(browser).texts
