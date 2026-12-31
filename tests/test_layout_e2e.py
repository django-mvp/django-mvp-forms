"""Collapsible fieldsets, tabs, accordions, a modal and an alert, run in Chrome."""

import json

import pytest
from django.urls import reverse
from playwright.sync_api import expect

pytestmark = pytest.mark.e2e

OUTLINE = """
(selector) => {
  const style = getComputedStyle(document.querySelector(selector));
  return style.outlineStyle === "none" ? "none" : style.outlineWidth;
}
"""
GROUPS = ["group-a1", "group-a2", "group-b1"]
FOCUSED = "document.activeElement"


@pytest.fixture
def submits(page):
    """One entry for every submission of a form, counted across the page loads."""
    counted = []
    page.expose_function("noteSubmit", lambda: counted.append(1))
    page.add_init_script(
        "document.addEventListener('submit', () => window.noteSubmit(), true)"
    )
    return counted


@pytest.fixture
def layout(page, submits, live_server):
    """Open the page of layout objects, with every submission held back."""

    def open_page(query=""):
        page.goto(f"{live_server.url}{reverse('layout-page')}{query}")
        page.wait_for_load_state("load")
        return page

    return open_page


def toggle_of(page, fieldset_id):
    return page.locator(f"#{fieldset_id} > input[type=checkbox]")


def tab(page, name):
    return page.get_by_role("radio", name=name, exact=True)


def sent_by(page):
    """Submit the form and return the fields the server was sent."""
    with page.expect_navigation():
        page.get_by_role("button", name="Send").click()
    return json.loads(page.locator("body").inner_text())


class TestCollapsibleFieldset:
    def test_the_legend_opens_and_closes_a_closed_and_an_open_fieldset(self, layout):
        page = layout()
        expect(page.locator("#id_closed_field")).to_be_hidden()
        expect(page.locator("#id_open_field")).to_be_visible()

        page.locator("#closed legend label").click()
        page.locator("#open legend label").click()

        expect(page.locator("#id_closed_field")).to_be_visible()
        expect(page.locator("#id_open_field")).to_be_hidden()
        page.locator("#closed legend label").click()
        expect(page.locator("#id_closed_field")).to_be_hidden()

    def test_the_keyboard_reaches_each_checkbox_and_space_toggles_it(self, layout):
        page = layout()

        page.keyboard.press("Tab")
        assert page.evaluate(f"{FOCUSED}.id") == "closed-toggle"
        page.keyboard.press("Space")
        expect(page.locator("#id_closed_field")).to_be_visible()
        page.keyboard.press("Tab")
        page.keyboard.press("Tab")
        assert page.evaluate(f"{FOCUSED}.id") == "open-toggle"
        page.keyboard.press("Space")
        expect(page.locator("#id_open_field")).to_be_hidden()

    def test_the_legend_shows_a_focus_outline_when_its_checkbox_is_reached_by_key(
        self, layout
    ):
        page = layout()

        page.keyboard.press("Tab")

        assert page.evaluate(OUTLINE, "#closed legend") == "2px"

    def test_the_legend_shows_no_outline_when_the_pointer_opened_it(self, layout):
        page = layout()

        page.locator("#closed legend label").click()

        assert page.evaluate(OUTLINE, "#closed legend") == "none"


class TestTabs:
    def test_a_tab_shows_its_fields_and_hides_the_others(self, layout):
        page = layout()
        expect(page.locator("#id_tab_a1")).to_be_visible()
        expect(page.locator("#id_tab_a2")).to_be_hidden()

        tab(page, "Two").click()

        expect(page.locator("#id_tab_a2")).to_be_visible()
        expect(page.locator("#id_tab_a1")).to_be_hidden()

    def test_a_second_holder_on_the_page_is_left_alone(self, layout):
        page = layout()

        tab(page, "Two").click()

        expect(tab(page, "Other")).to_be_checked()
        expect(page.locator("#id_tab_b1")).to_be_visible()

    def test_tab_reaches_the_tabs_and_the_arrow_keys_move_between_them(self, layout):
        page = layout()
        page.locator("#id_open_field").focus()

        page.keyboard.press("Tab")
        assert page.evaluate(f"{FOCUSED}.getAttribute('aria-label')") == "One"
        page.keyboard.press("ArrowRight")

        expect(tab(page, "Two")).to_be_checked()
        expect(page.locator("#id_tab_a2")).to_be_visible()
        expect(page.locator("#id_tab_a1")).to_be_hidden()
        page.keyboard.press("ArrowLeft")
        expect(tab(page, "One")).to_be_checked()
        expect(page.locator("#id_tab_a1")).to_be_visible()

    def test_a_submit_sends_every_tabs_fields_and_no_radio(self, layout):
        page = layout()
        radios = page.evaluate(
            "[...document.querySelectorAll('input[type=radio].tab')]"
            ".map((radio) => radio.name)"
        )
        assert len(radios) == 3
        page.evaluate(
            "['tab_a1', 'tab_a2', 'tab_b1'].forEach((name) => {"
            "document.getElementById('id_' + name).value = name;})"
        )

        sent = sent_by(page)

        assert {name: sent[name] for name in ("tab_a1", "tab_a2", "tab_b1")} == {
            "tab_a1": "tab_a1",
            "tab_a2": "tab_a2",
            "tab_b1": "tab_b1",
        }
        assert not set(radios) & set(sent)


class TestAccordion:
    def test_opening_a_group_leaves_every_other_group_as_it_was(self, layout):
        page = layout()
        opened = "(id) => document.getElementById(id).open"
        before = {name: page.evaluate(opened, name) for name in GROUPS}
        assert (before["group-a1"], before["group-a2"]) == (True, False)

        page.locator("#group-a2 summary").click()

        expect(page.locator("#group-a2")).to_have_js_property("open", True)
        after = {name: page.evaluate(opened, name) for name in GROUPS}
        assert after == {**before, "group-a2": True}

    def test_a_submit_sends_the_fields_of_every_group(self, layout):
        page = layout()
        page.evaluate(
            "['group_a1', 'group_a2', 'group_b1'].forEach((name) => {"
            "document.getElementById('id_' + name).value = name;})"
        )

        sent = sent_by(page)

        assert [sent[name] for name in ("group_a1", "group_a2", "group_b1")] == [
            "group_a1",
            "group_a2",
            "group_b1",
        ]


class TestModal:
    @pytest.mark.parametrize("how", ["button", "Escape"])
    def test_it_closes_without_submitting_and_keeps_what_was_typed(
        self, layout, submits, how
    ):
        page = layout()
        page.locator("#id_typed").fill("kept")
        page.evaluate("document.getElementById('box').showModal()")
        page.locator("#id_modal_field").fill("abc")

        if how == "button":
            page.locator("#box").get_by_role("button", name="Close").click()
        else:
            page.keyboard.press("Escape")

        expect(page.locator("#box")).to_have_js_property("open", False)
        expect(page.locator("#id_typed")).to_have_value("kept")
        expect(page.locator("#id_modal_field")).to_have_value("abc")
        assert submits == []

    def test_one_drawn_open_for_an_error_takes_the_focus(self, layout):
        page = layout("?invalid")

        expect(page.locator("#box")).to_have_js_property("open", True)
        inside = "document.getElementById('box').contains(document.activeElement)"
        assert page.evaluate(inside)

    def test_one_drawn_open_for_an_error_closes_in_a_browser_without_commands(
        self, page, layout, submits
    ):
        # The browser forgets command buttons: the button's own command is
        # cancelled, and the script sees no support for them.
        page.add_init_script(
            "delete HTMLButtonElement.prototype.command;"
            "document.addEventListener('click', (event) => {"
            "  if (event.target.closest('[commandfor]')) event.preventDefault();"
            "}, true);"
        )
        page = layout("?invalid")
        expect(page.locator("#box")).to_have_js_property("open", True)

        page.locator("#box").get_by_role("button", name="Close").click()

        expect(page.locator("#box")).to_have_js_property("open", False)
        assert submits == []


class TestAlert:
    def test_dismissing_it_removes_it_without_submitting_or_reloading(
        self, layout, submits
    ):
        page = layout()
        page.locator("#id_typed").fill("kept")
        expect(page.locator("#notice")).to_be_visible()

        page.locator("#notice").get_by_role("button", name="Dismiss").click()

        expect(page.locator("#notice")).to_have_count(0)
        expect(page.locator("#id_typed")).to_have_value("kept")
        assert submits == []
