"""The toolbar dropdown's panel, driven in headless Chrome."""

import re
from urllib.parse import parse_qs, urlsplit

import pytest
from django.urls import reverse
from playwright.sync_api import expect

pytestmark = pytest.mark.e2e

SETTLE = 400

CHOSEN_ITEMS = "document.querySelector('#tags-dropdown select').tomselect.items"
PADDING = """
(selector) => {
  const style = getComputedStyle(document.querySelector(selector));
  return [style.paddingTop, style.paddingBottom];
}
"""


@pytest.fixture
def sent(page):
    """The queries of the pages the browser asks for after the first, as they go."""
    queries = []

    def note(request):
        if request.is_navigation_request():
            queries.append(parse_qs(urlsplit(request.url).query))

    page.on("request", note)
    return queries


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
def toolbar(page, sent, submits, live_server):
    """Open the page of dropdowns, then forget the request that drew it."""

    def open_page(width=1280, **entries):
        page.set_viewport_size({"width": width, "height": 800})
        query = "&".join(f"{key}={value}" for key, value in entries.items())
        page.goto(f"{live_server.url}{reverse('toolbar-page')}?{query}")
        page.wait_for_load_state("load")
        page.wait_for_function(
            "[...document.querySelectorAll('select[data-tom-select]')]"
            ".every((select) => select.tomselect)"
        )
        sent.clear()
        submits.clear()
        return page

    return open_page


def panel(page, name):
    """Return the panel of the dropdown built from a field's name."""
    return page.locator(f"#{name}-dropdown")


def open_panel(page, name):
    """Press a dropdown's button and wait for its panel to open."""
    page.locator(f"#{name}-dropdown-button").click()
    expect(panel(page, name)).to_be_visible()
    return panel(page, name)


def hold_submits(page):
    """Stop forms leaving, so the page stays and what follows a send can be seen."""
    page.evaluate(
        "document.addEventListener('submit', (e) => e.preventDefault(), true)"
    )


def press(page, name, label):
    """Press one of a panel's two buttons."""
    panel(page, name).get_by_role("button", name=label, exact=True).click()


def quiet(page):
    """Wait out a send that must not happen, or must not happen a second time.

    A fixed wait is only right here: it asserts that nothing more is sent, so
    there is no event to wait for. A send that is expected is waited for with
    ``page.expect_navigation()`` around the press that causes it.
    """
    page.wait_for_timeout(SETTLE)
    page.wait_for_load_state("load")


class TestApply:
    def test_sends_every_filter_in_the_row(self, toolbar, sent):
        page = toolbar(state="live", bound="1")
        open_panel(page, "kind").locator("select").select_option("well")
        with page.expect_navigation():
            press(page, "kind", "Apply")
        assert len(sent) == 1
        assert sent[0]["kind"] == ["well"]
        assert sent[0]["state"] == ["live"]

    def test_sends_once_on_a_pointer_press(self, toolbar, sent, submits):
        page = toolbar()
        open_panel(page, "kind").locator("select").select_option("mine")
        with page.expect_navigation():
            press(page, "kind", "Apply")
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1

    @pytest.mark.parametrize("key", ["Enter", "Space"])
    def test_sends_once_on_a_key_press(self, toolbar, sent, submits, key):
        page = toolbar()
        open_panel(page, "kind").locator("select").select_option("mine")
        panel(page, "kind").get_by_role("button", name="Apply", exact=True).focus()
        with page.expect_navigation():
            page.keyboard.press(key)
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert sent[0]["kind"] == ["mine"]


class TestApplyOnChange:
    def test_choosing_in_a_select_sends_once_and_closes_the_panel(
        self, toolbar, sent, submits
    ):
        page = toolbar()
        open_panel(page, "quick_kind")
        with page.expect_navigation():
            panel(page, "quick_kind").locator("select").select_option("mine")
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert sent[0]["quick_kind"] == ["mine"]
        expect(panel(page, "quick_kind")).to_be_hidden()

    def test_choosing_a_radio_sends_once(self, toolbar, sent, submits):
        page = toolbar()
        open_panel(page, "quick_state")
        with page.expect_navigation():
            panel(page, "quick_state").get_by_label("Live").check()
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert sent[0]["quick_state"] == ["live"]

    def test_choosing_in_a_single_tom_select_sends_once(self, toolbar, sent, submits):
        page = toolbar()
        open_panel(page, "quick_place")
        panel(page, "quick_place").locator(".ts-control").click()
        with page.expect_navigation():
            page.locator("#quick_place-dropdown .ts-dropdown .option").first.click()
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert sent[0]["quick_place"]

    def test_clearing_a_single_tom_select_sends_once(self, toolbar, sent, submits):
        page = toolbar(bound="1", quick_place="c001")
        select = page.locator("#quick_place-dropdown select")
        assert select.evaluate("(el) => el.tomselect.items.length") == 1
        open_panel(page, "quick_place")
        with page.expect_navigation():
            panel(page, "quick_place").locator(".clear-button").dispatch_event("click")
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert "quick_place" not in sent[0]

    def test_a_multiple_tom_select_keeps_apply(self, toolbar, sent, submits):
        page = toolbar()
        open_panel(page, "quick_tags")
        page.locator("#quick_tags-dropdown select").evaluate(
            "(el) => el.tomselect.addItem(el.tomselect.options"
            "[Object.keys(el.tomselect.options)[0]].value)"
        )
        quiet(page)
        assert sent == []
        assert submits == []
        expect(panel(page, "quick_tags")).to_be_visible()
        with page.expect_navigation():
            press(page, "quick_tags", "Apply")
        assert len(sent) == 1
        assert sent[0]["quick_tags"]

    def test_a_text_box_keeps_apply(self, toolbar, sent, submits):
        page = toolbar()
        open_panel(page, "quick_depth")
        field = panel(page, "quick_depth").locator("input[name=quick_depth]")
        field.fill("40")
        field.blur()
        quiet(page)
        assert sent == []
        assert submits == []
        expect(panel(page, "quick_depth")).to_be_visible()
        with page.expect_navigation():
            press(page, "quick_depth", "Apply")
        assert sent[0]["quick_depth"] == ["40"]

    def test_a_dropdown_not_asked_to_waits_for_apply(self, toolbar, sent):
        page = toolbar()
        open_panel(page, "kind").locator("select").select_option("mine")
        quiet(page)
        assert sent == []


class TestClosing:
    def test_escape_after_a_change_sends_once(self, toolbar, sent, submits):
        page = toolbar()
        open_panel(page, "kind").locator("select").select_option("well")
        with page.expect_navigation():
            page.keyboard.press("Escape")
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert sent[0]["kind"] == ["well"]

    def test_an_outside_press_after_a_change_sends_once(self, toolbar, sent):
        page = toolbar()
        open_panel(page, "state").get_by_label("Live").check()
        with page.expect_navigation():
            page.mouse.click(5, 400)
        assert len(sent) == 1
        assert sent[0]["state"] == ["live"]

    def test_closing_with_nothing_changed_sends_nothing(self, toolbar, sent):
        page = toolbar(kind="well", bound="1")
        open_panel(page, "kind")
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()
        quiet(page)
        assert sent == []

    def test_a_change_in_another_panel_while_open_sends_nothing(self, toolbar, sent):
        page = toolbar(kind="well", bound="1")
        open_panel(page, "kind")
        page.evaluate(
            "document.querySelector('#tags-dropdown select').tomselect.addItem('b')"
        )
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()
        quiet(page)
        assert sent == []

    def test_a_change_in_its_own_fields_sends_once_beside_another_panel_change(
        self, toolbar, sent
    ):
        page = toolbar(kind="well", bound="1")
        select = open_panel(page, "kind").locator("select")
        page.evaluate(
            "document.querySelector('#tags-dropdown select').tomselect.addItem('b')"
        )
        select.select_option("mine")
        with page.expect_navigation():
            page.keyboard.press("Escape")
        quiet(page)
        assert len(sent) == 1
        assert sent[0]["kind"] == ["mine"]

    def test_a_change_put_back_sends_nothing(self, toolbar, sent):
        page = toolbar()
        select = open_panel(page, "kind").locator("select")
        select.select_option("well")
        select.select_option("")
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()
        quiet(page)
        assert sent == []

    def test_a_change_in_a_chosen_list_is_sent(self, toolbar, sent):
        page = toolbar()
        open_panel(page, "tags").locator(".ts-dropdown [data-value=b]").click()
        with page.expect_navigation():
            page.keyboard.press("Escape")
        assert len(sent) == 1
        assert sent[0]["tags"] == ["b"]

    def test_opening_and_closing_in_one_step_sends_nothing(self, toolbar, sent):
        page = toolbar(kind="well", bound="1")
        page.evaluate(
            "() => { const el = document.querySelector('#kind-dropdown');"
            " el.showPopover(); el.hidePopover(); }"
        )
        quiet(page)
        assert sent == []

    def test_a_change_made_between_opening_and_closing_in_one_step_is_sent(
        self, toolbar, sent
    ):
        page = toolbar(kind="well", bound="1")
        with page.expect_navigation():
            page.evaluate(
                "() => { const el = document.querySelector('#kind-dropdown');"
                " el.showPopover(); el.querySelector('select').value = 'mine';"
                " el.hidePopover(); }"
            )
        quiet(page)
        assert len(sent) == 1
        assert sent[0]["kind"] == ["mine"]


HOLDS_FORM_DATA = """
() => [...document.querySelectorAll('*')].filter(
  (el) => [...el.attributes].some((a) => a.value.includes('kind=well'))
).length
"""


class TestWhatTheDomHolds:
    def test_an_opened_panel_keeps_no_form_data_in_an_attribute(self, toolbar):
        page = toolbar(bound="1", kind="well")
        open_panel(page, "kind")
        assert page.evaluate(HOLDS_FORM_DATA) == 0


class TestAfterASend:
    CHOSEN = {"bound": "1", "kind": "well"}

    @pytest.mark.parametrize("label", ["Clear", "Apply"])
    def test_closing_the_panel_after_a_press_sends_nothing_more(
        self, toolbar, submits, label
    ):
        page = toolbar(**self.CHOSEN)
        hold_submits(page)
        select = open_panel(page, "kind").locator("select")
        select.select_option("mine")
        press(page, "kind", label)
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()
        quiet(page)
        assert len(submits) == 1

    def test_a_panel_opened_again_sends_what_changed_in_it(self, toolbar, submits):
        page = toolbar(**self.CHOSEN)
        hold_submits(page)
        open_panel(page, "kind")
        press(page, "kind", "Clear")
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()
        open_panel(page, "kind").locator("select").select_option("mine")
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()
        quiet(page)
        assert len(submits) == 2


class TestClear:
    CHOSEN = {"bound": "1", "kind": "well", "tags": "a", "state": "live"}

    def test_empties_its_own_fields_and_sends_once(self, toolbar, sent, submits):
        page = toolbar(**self.CHOSEN)
        open_panel(page, "kind")
        with page.expect_navigation():
            press(page, "kind", "Clear")
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert "kind" not in sent[0]
        assert sent[0]["tags"] == ["a"]
        assert sent[0]["state"] == ["live"]

    def test_empties_a_chosen_list(self, toolbar, sent):
        page = toolbar(**self.CHOSEN)
        open_panel(page, "tags")
        with page.expect_navigation():
            press(page, "tags", "Clear")
        assert len(sent) == 1
        assert "tags" not in sent[0]
        assert sent[0]["kind"] == ["well"]

    def test_unticks_radio_buttons(self, toolbar, sent):
        page = toolbar(**self.CHOSEN)
        open_panel(page, "state")
        with page.expect_navigation():
            press(page, "state", "Clear")
        assert len(sent) == 1
        assert "state" not in sent[0]
        assert sent[0]["kind"] == ["well"]

    def test_empties_every_part_of_a_range(self, toolbar, sent):
        page = toolbar(bound="1", depth_from="5", depth_to="9", kind="well")
        open_panel(page, "depth_from")
        with page.expect_navigation():
            press(page, "depth_from", "Clear")
        assert len(sent) == 1
        assert sent[0].get("depth_from", [""]) == [""]
        assert sent[0].get("depth_to", [""]) == [""]
        assert sent[0]["kind"] == ["well"]

    def test_keeps_a_hidden_field_in_its_panel(self, toolbar, sent):
        page = toolbar(**self.CHOSEN, depth_from="5", keep="7")
        open_panel(page, "depth_from")
        with page.expect_navigation():
            press(page, "depth_from", "Clear")
        assert len(sent) == 1
        assert sent[0]["keep"] == ["7"]
        assert sent[0].get("depth_from", [""]) == [""]

    def test_empties_the_chosen_list_on_screen_before_the_page_answers(self, toolbar):
        page = toolbar(**self.CHOSEN)
        hold_submits(page)
        open_panel(page, "tags")
        press(page, "tags", "Clear")
        page.wait_for_function(f"{CHOSEN_ITEMS}.length === 0")

    @pytest.mark.parametrize("key", ["Enter", "Space"])
    def test_sends_once_on_a_key_press(self, toolbar, sent, submits, key):
        page = toolbar(**self.CHOSEN)
        open_panel(page, "kind")
        panel(page, "kind").get_by_role("button", name="Clear", exact=True).focus()
        with page.expect_navigation():
            page.keyboard.press(key)
        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert "kind" not in sent[0]


class TestOutsideAForm:
    def test_clear_empties_the_fields_and_raises_no_error(self, page, live_server):
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(f"{live_server.url}{reverse('toolbar-component-page')}")
        select = open_panel(page, "kind").locator("select")
        assert select.input_value() == "well"
        press(page, "kind", "Clear")
        assert select.input_value() == ""
        assert errors == []


INSIDE = """
(args) => {
  const [selector, within, x, y] = args;
  const box = document.querySelector(selector).getBoundingClientRect();
  const x0 = box.left + x * box.width;
  const hit = document.elementFromPoint(x0, box.top + y * box.height);
  return hit !== null && hit.closest(within) !== null;
}
"""


def reaches(page, selector, within, x=0.5, y=0.5):
    """Whether a point of an element, as a fraction of its box, is hit by a press."""
    return page.evaluate(INSIDE, [selector, within, x, y])


def box(page, selector):
    """Return the position and size of the first element a selector finds."""
    return page.locator(selector).first.bounding_box()


class TestPlacement:
    def test_a_phone_gets_a_sheet_across_the_foot_in_front(self, toolbar):
        page = toolbar(width=390)
        open_panel(page, "kind")
        sheet = box(page, "#kind-dropdown")
        assert sheet["x"] == 0
        assert sheet["width"] == 390
        assert sheet["y"] + sheet["height"] == 800
        assert reaches(page, "#kind-dropdown", "#kind-dropdown", 0.5, 0.5)

    def test_a_desktop_panel_hangs_under_its_button(self, toolbar):
        page = toolbar(width=1280)
        open_panel(page, "kind")
        button = box(page, "#kind-dropdown-button")
        hung = box(page, "#kind-dropdown")
        assert hung["y"] >= button["y"] + button["height"]
        assert abs(hung["x"] - button["x"]) < 2
        assert hung["width"] < 1280


class TestSheetRoom:
    def test_a_short_screen_keeps_the_foot_of_a_tall_panel_in_reach(self, toolbar):
        page = toolbar(width=390)
        page.set_viewport_size({"width": 390, "height": 260})
        open_panel(page, "tags")
        page.locator("#tags-dropdown .ts-control").click()
        assert reaches(
            page, "#tags-dropdown .mvp-toolbar-dropdown-foot", "#tags-dropdown"
        )
        foot = box(page, "#tags-dropdown .mvp-toolbar-dropdown-foot")
        assert foot["y"] + foot["height"] <= 260

    def test_an_end_aligned_panel_hangs_from_the_end_of_its_button(self, toolbar):
        page = toolbar(width=1280)
        open_panel(page, "depth_from")
        button = box(page, "#depth_from-dropdown-button")
        hung = box(page, "#depth_from-dropdown")
        assert abs((hung["x"] + hung["width"]) - (button["x"] + button["width"])) < 2

    @pytest.mark.parametrize("name", ["kind", "tags", "state", "place", "depth_from"])
    def test_a_panel_stays_on_the_screen_at_the_narrowest_desktop_width(
        self, toolbar, name
    ):
        page = toolbar(width=640)
        page.add_style_tag(content="form { margin-left: 380px; }")
        open_panel(page, name)
        hung = box(page, f"#{name}-dropdown")
        assert hung["x"] >= 0
        assert hung["x"] + hung["width"] <= 640

    def test_a_panel_with_no_room_below_its_button_opens_above_it(self, toolbar):
        page = toolbar(width=1280)
        page.set_viewport_size({"width": 1280, "height": 400})
        page.add_style_tag(content="form { margin-top: 300px; }")
        open_panel(page, "state")
        button = box(page, "#state-dropdown-button")
        hung = box(page, "#state-dropdown")
        assert hung["y"] + hung["height"] <= button["y"] + 1


class TestOpenList:
    def test_an_open_list_needs_no_room_below_and_a_floating_list_does(self, toolbar):
        page = toolbar(width=390)
        open_panel(page, "tags")
        stays = page.evaluate(PADDING, "#tags-dropdown .mvp-toolbar-dropdown-body")
        page.keyboard.press("Escape")
        open_panel(page, "place").locator(".ts-control").click()
        expect(page.locator("#place-dropdown .ts-dropdown")).to_be_visible()
        floats = page.evaluate(PADDING, "#place-dropdown .mvp-toolbar-dropdown-body")
        assert stays[0] == stays[1]
        assert floats[0] != floats[1]

    @pytest.mark.parametrize("width", [390, 1280])
    def test_a_list_that_stays_open_is_not_cut_off(self, toolbar, width):
        page = toolbar(width=width)
        open_panel(page, "tags")
        assert reaches(page, "#tags-dropdown .ts-dropdown", ".ts-dropdown", 0.5, 0.9)

    @pytest.mark.parametrize("width", [390, 1280])
    def test_a_list_that_floats_is_not_cut_off(self, toolbar, width):
        page = toolbar(width=width)
        open_panel(page, "place").locator(".ts-control").click()
        expect(page.locator("#place-dropdown .ts-dropdown")).to_be_visible()
        assert reaches(page, "#place-dropdown .ts-dropdown", ".ts-dropdown", 0.5, 0.9)


class TestKeyboard:
    @pytest.mark.parametrize("key", ["Enter", "Space"])
    def test_a_key_opens_the_panel_and_escape_closes_it(self, toolbar, key):
        page = toolbar()
        page.locator("#kind-dropdown-button").focus()
        page.keyboard.press(key)
        expect(panel(page, "kind")).to_be_visible()
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()

    def test_tab_reaches_the_field_then_clear_then_apply(self, toolbar):
        page = toolbar()
        page.locator("#kind-dropdown-button").focus()
        page.keyboard.press("Enter")
        names = []
        for _ in range(3):
            page.keyboard.press("Tab")
            names.append(
                page.evaluate(
                    "document.activeElement.tagName + ':' + "
                    "(document.activeElement.textContent.trim() || '')"
                ).split(":")[0:2]
            )
        assert [name[0] for name in names] == ["SELECT", "BUTTON", "BUTTON"]
        assert [name[1] for name in names][1:] == ["Clear", "Apply"]


class TestMarks:
    def test_a_set_filter_is_marked_on_load(self, toolbar):
        page = toolbar(bound="1", kind="well")
        button = page.locator("#kind-dropdown-button")
        expect(button).to_have_class(re.compile(r"\btoolbar-dropdown-chosen\b"))
        expect(page.locator("#state-dropdown-button")).not_to_have_class(
            re.compile(r"toolbar-dropdown-chosen")
        )

    def test_a_filter_in_error_is_marked_on_load(self, toolbar):
        page = toolbar(bound="1", depth_from="abc")
        expect(page.locator("#depth_from-dropdown-button")).to_have_attribute(
            "aria-invalid", "true"
        )
        expect(page.locator("#kind-dropdown-button")).not_to_have_attribute(
            "aria-invalid", "true"
        )

    def test_the_button_keeps_its_width_with_a_value_chosen(self, toolbar):
        page = toolbar(bound="1")
        empty = box(page, "#kind-dropdown-button")["width"]
        page = toolbar(bound="1", kind="well")
        chosen = box(page, "#kind-dropdown-button")["width"]
        assert empty == chosen


class TestStrictScriptPolicy:
    @pytest.fixture
    def strict(self, page):
        """Serve the toolbar page with a policy that forbids inline handlers."""

        def forbid(route):
            response = route.fetch()
            headers = {
                **response.headers,
                "content-security-policy": "script-src-attr 'none'",
            }
            route.fulfill(response=response, headers=headers)

        page.route(re.compile(r"/toolbar-page/"), forbid)

    def test_the_panel_opens_and_closes_and_apply_sends_once(
        self, strict, toolbar, sent, submits
    ):
        page = toolbar()
        open_panel(page, "kind").locator("select").select_option("well")
        page.keyboard.press("Escape")
        expect(panel(page, "kind")).to_be_hidden()

        open_panel(page, "kind")
        with page.expect_navigation():
            press(page, "kind", "Apply")

        quiet(page)
        assert len(sent) == 1
        assert len(submits) == 1
        assert sent[0]["kind"] == ["well"]


class TestBackButton:
    def test_a_filter_applied_is_still_set_after_going_back_to_the_page(
        self, toolbar, live_server
    ):
        page = toolbar()
        open_panel(page, "kind").locator("select").select_option("well")
        with page.expect_navigation():
            press(page, "kind", "Apply")
        page.goto(f"{live_server.url}{reverse('toolbar-component-page')}")

        page.go_back()

        expect(page.locator("#kind-dropdown-button")).to_have_class(
            re.compile(r"\btoolbar-dropdown-chosen\b")
        )
        expect(panel(page, "kind").locator("select")).to_have_value("well")
