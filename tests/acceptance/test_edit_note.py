"""Acceptance tests for editing a note, driven through the pages as a person would."""

from html.parser import HTMLParser

import pytest
from django.test import Client
from pytest_bdd import given, parsers, scenarios, then, when

pytestmark = pytest.mark.django_db

scenarios("edit_note.feature")


class ListPage(HTMLParser):
    """Each <li>: its own text (links and buttons excluded), its links, its forms."""

    def __init__(self, html):
        super().__init__()
        self.items = []
        self._item = None
        self._link = None
        self._in_button = False
        self._in_ul = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "ul":
            self._in_ul = True
        elif tag == "li" and self._in_ul:
            self._item = {"text": "", "links": [], "form": None}
        elif self._item is None:
            return
        elif tag == "a":
            self._link = {"href": attrs.get("href"), "label": ""}
            self._item["links"].append(self._link)
        elif tag == "form":
            self._item["form"] = {"action": attrs.get("action"), "fields": {}}
        elif tag == "input" and self._item["form"] is not None and attrs.get("name"):
            self._item["form"]["fields"][attrs["name"]] = attrs.get("value", "")
        elif tag == "button":
            self._in_button = True

    def handle_endtag(self, tag):
        if tag == "ul":
            self._in_ul = False
        elif tag == "li" and self._item is not None:
            self._item["text"] = self._item["text"].strip()
            self.items.append(self._item)
            self._item = None
        elif tag == "a":
            self._link = None
        elif tag == "button":
            self._in_button = False

    def handle_data(self, data):
        if self._item is None:
            return
        if self._link is not None:
            self._link["label"] += data
        elif not self._in_button:
            self._item["text"] += data

    @property
    def texts(self):
        return [i["text"] for i in self.items]


class FormPage(HTMLParser):
    """The edit form: its text input, its links, and all visible text."""

    def __init__(self, html):
        super().__init__()
        self.action = None
        self.method = None
        self.fields = {}
        self.text_value = None
        self.links = []
        self.visible = ""
        self._link = None
        self._skip = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self.action, self.method = attrs.get("action"), attrs.get("method", "get")
        elif tag == "input" and attrs.get("name"):
            self.fields[attrs["name"]] = attrs.get("value", "")
            if attrs["name"] == "text":
                self.text_value = attrs.get("value", "")
        elif tag == "textarea" and attrs.get("name"):
            self.fields[attrs["name"]] = ""
            self._textarea = attrs["name"]
        elif tag == "a":
            self._link = {"href": attrs.get("href"), "label": ""}
            self.links.append(self._link)
        elif tag in ("title", "script", "style"):
            self._skip = True

    def handle_endtag(self, tag):
        if tag == "a":
            self._link = None
        elif tag in ("title", "script", "style"):
            self._skip = False

    def handle_data(self, data):
        if self._link is not None:
            self._link["label"] += data
        if not self._skip:
            self.visible += data


@pytest.fixture
def browser(db):
    # Enforce CSRF like a real browser, so the edit form must carry its token.
    return Client(enforce_csrf_checks=True)


@pytest.fixture
def ctx():
    return {}


def _page(browser):
    response = browser.get("/")
    assert response.status_code == 200
    return ListPage(response.content.decode())


def _add(browser, text):
    browser.get("/")
    token = browser.cookies["csrftoken"].value
    response = browser.post("/", {"text": text, "csrfmiddlewaretoken": token})
    assert response.status_code == 302


def _find(page, text):
    matches = [i for i in page.items if i["text"] == text]
    assert matches, f"note {text!r} not on the list: {page.texts}"
    return matches[0]


def _edit_link(item):
    links = [l for l in item["links"] if l["label"].strip() == "Edit"]
    assert len(links) == 1, f"no Edit link next to note {item['text']!r}"
    return links[0]["href"]


def _open_form(browser, ctx, url):
    response = browser.get(url)
    assert response.status_code == 200, f"edit form did not open ({response.status_code})"
    ctx["edit_url"] = url
    ctx["form"] = FormPage(response.content.decode())


def _submit(browser, ctx, text):
    form = ctx["form"]
    fields = dict(form.fields)
    fields["text"] = text
    action = form.action or ctx["edit_url"]  # an empty action posts to the same page
    ctx["response"] = browser.post(action, fields)
    if ctx["response"].status_code == 200:
        ctx["form"] = FormPage(ctx["response"].content.decode())


def _names(s):
    return [p.strip().strip('"') for p in s.replace(" and ", ",").split(",") if p.strip()]


@given(parsers.re(r"the list shows the notes (?P<notes>.+)"))
def _given_notes(browser, notes):
    for name in _names(notes):  # added in order, so the list shows newest first
        _add(browser, name)


@when("I look at the list")
def _look(browser, ctx):
    ctx["page"] = _page(browser)


@when(parsers.parse('I follow the Edit link on "{text}"'))
def _follow_edit(browser, ctx, text):
    url = _edit_link(_find(_page(browser), text))
    _open_form(browser, ctx, url)


@when(parsers.parse('I change the text to "{text}" and save'))
def _change_and_save(browser, ctx, text):
    if text == "(spaces)":
        text = "   "  # whitespace only; table cells can't carry it
    _submit(browser, ctx, text)


@when(parsers.parse('I change the text to "{text}" without saving'))
def _change_only(ctx, text):
    ctx["typed"] = text  # typed into the form, never submitted


@when("I save without changing anything")
def _save_unchanged(browser, ctx):
    _submit(browser, ctx, ctx["form"].text_value)


@when("I choose Cancel")
def _cancel(browser, ctx):
    links = [l for l in ctx["form"].links if l["label"].strip() == "Cancel"]
    assert links, "the edit form has no Cancel link"
    response = browser.get(links[0]["href"])  # a link: a plain GET, nothing submitted
    assert response.status_code == 200
    ctx["page"] = ListPage(response.content.decode())


@when("that note is deleted in another tab")
def _delete_elsewhere(browser, ctx):
    other = Client(enforce_csrf_checks=True)
    other.get("/")
    # Find this note's delete form from the list, as another tab would.
    page = _page(other)
    victim = [i for i in page.items if i["text"] == "A"][0]
    token = other.cookies["csrftoken"].value
    other.post(victim["form"]["action"], {"csrfmiddlewaretoken": token})


@then("every note has its own Edit link")
def _every_edit_link(ctx):
    items = ctx["page"].items
    assert len(items) == 3
    urls = {_edit_link(i) for i in items}
    assert len(urls) == 3, "each note's Edit link must open that note alone"


@then(parsers.parse('the form shows "{text}" as the text'))
def _form_text(ctx, text):
    assert ctx["form"].text_value == text


@then("the form has a Cancel link to the list")
def _cancel_present(ctx):
    links = [l for l in ctx["form"].links if l["label"].strip() == "Cancel"]
    assert links, "the edit form has no Cancel link"
    assert links[0]["href"] == "/"


@then("I am taken back to the list")
def _back_to_list(ctx):
    response = ctx["response"]
    assert response.status_code == 302
    assert response["Location"] == "/"


@then(parsers.parse('I stay on the form and see "{message}"'))
def _stay_on_form(ctx, message):
    assert ctx["response"].status_code == 200
    assert message in ctx["form"].visible
    assert "text" in ctx["form"].fields


@then(parsers.parse('opening the edit form shows "not found"'))
def _get_404(browser, ctx):
    assert browser.get(ctx["edit_url"]).status_code == 404


@then(parsers.parse('saving the edit shows "not found"'))
def _post_404(browser, ctx):
    token = browser.cookies["csrftoken"].value
    response = browser.post(ctx["edit_url"], {"text": "late edit", "csrfmiddlewaretoken": token})
    assert response.status_code == 404


@then(parsers.re(r'the list shows (?P<names>"[^"]+"(?: then "[^"]+")+)'))
def _shows_order(browser, names):
    expected = [n.strip('"') for n in names.split(" then ")]
    assert _page(browser).texts == expected


@then(parsers.parse('the list shows "{text}"'))
def _shows(browser, text):
    assert text in _page(browser).texts


@then(parsers.parse('the list does not show "{text}"'))
def _not_shows(browser, text):
    assert text not in _page(browser).texts
