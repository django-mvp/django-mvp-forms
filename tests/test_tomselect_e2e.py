"""The script that starts Tom Select, run in Chrome against pages of the test project."""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import django_tomselect
import pytest
from django.urls import reverse
from playwright.sync_api import expect

from tests.urls import (
    DJANGO_TOMSELECT_URL,
    HTMX_URL,
    SLOW_IMAGE_URL,
    TOM_SELECT_URL,
)

pytestmark = pytest.mark.e2e

TOM_SELECT = Path(__file__).parent / "data" / "tom-select-2.5.2.complete.min.js"
DJANGO_TOMSELECT = (
    Path(django_tomselect.__file__).parent
    / "static"
    / "django_tomselect"
    / "js"
    / "django-tomselect.min.js"
)
HTMX = Path(__file__).parent / "data" / "htmx-2.0.10.min.js"
README = Path(__file__).parents[1] / "README.md"
# Marks the Tom Select a page loads itself, so a test can tell it from the
# package's copy.
PAGE_COPY = b"\nwindow.TomSelect.pageCopy = true;\n"
STARTED = "(id) => document.getElementById(id).tomselect !== undefined"
# Whether the select's control was built by the Tom Select the page holds now.
BUILT_BY_THE_PAGES_COPY = (
    "(id) => document.getElementById(id).tomselect instanceof window.TomSelect"
)
WRAPPERS = "document.querySelectorAll('.ts-wrapper').length"
SELECTS = "document.querySelectorAll('select[data-tom-select]').length"
ENTRIES = "Object.fromEntries(new FormData(document.getElementById('page')))"
OPTIONS_OF = "(id) => Object.keys(document.getElementById(id).tomselect.options)"
# A select a widget would draw, added on its own and then inside another element.
INSERT_SELECT = """
(id) => {
  const select = document.createElement("select");
  select.id = id;
  select.name = id;
  select.multiple = true;
  select.dataset.tomSelect = JSON.stringify({ placeholder: "Pick later" });
  select.add(new Option("Apple", "a"));
  select.add(new Option("Banana", "b"));
  return select;
}
"""
ADD_SELECT = INSERT_SELECT.replace(
    "return select;", 'document.getElementById("page").append(select);'
)
# The same select, its attribute holding a setting the script does not read.
ADD_CREATING_SELECT = ADD_SELECT.replace(
    '{ placeholder: "Pick later" }', '{ create: true, placeholder: "Pick later" }'
)
ADD_WRAPPED_SELECT = INSERT_SELECT.replace(
    "return select;",
    """const holder = document.createElement("div");
  holder.append(select);
  document.getElementById("page").append(holder);""",
)
# What the script of django-mvp does with a formset's empty form: replace the
# prefix in the markup of the template and insert the result.
ADD_ROW = """
(number) => {
  const markup = document.getElementById("line").innerHTML;
  document
    .getElementById("page")
    .insertAdjacentHTML("beforeend", markup.replaceAll("__prefix__", number));
}
"""
MOVE_FRUIT = """
window.held = document.getElementById("id_fruit").tomselect;
const holder = document.createElement("div");
document.getElementById("page").append(holder);
holder.append(document.getElementById("id_fruit"));
"""
# What a library swapping the form out does: the element that holds the select
# and its control leaves the page. Records whether the control was destroyed.
REMOVE_FRUIT = """
window.held = document.getElementById("id_fruit").tomselect;
window.destroyed = false;
window.held.on("destroy", () => { window.destroyed = true; });
window.removed = document.getElementById("id_fruit").closest("div");
window.removed.remove();
"""
PUT_FRUIT_BACK = 'document.getElementById("page").append(window.removed)'
# Records each event the script sends, and whether it carries the instance the
# select holds by then.
LISTEN = """
window.heard = [];
document.addEventListener("mvp-forms:tomselect", (event) =>
  window.heard.push({
    id: event.target.id,
    instance: event.detail.tomselect === event.target.tomselect,
    class: event.detail.tomselect instanceof window.TomSelect,
  }));
"""
# A listener that changes one control through a method of its instance.
ADD_AN_OPTION = """
document.addEventListener("mvp-forms:tomselect", (event) => {
  if (event.target.id === "id_fruit") {
    event.detail.tomselect.addOption({ value: "z", text: "Zed" });
  }
});
"""
HEARD_IDS = "window.heard.map((entry) => entry.id)"
SELECT_IDS = (
    "[...document.querySelectorAll('select[data-tom-select]')]"
    ".map((select) => select.id).sort()"
)
IN_TEMPLATE = "(selector) => document.getElementById('line').content.querySelectorAll(selector).length"


@pytest.fixture
def page_errors(page):
    """The errors the page raises, as they arrive."""
    errors = []
    page.on("pageerror", lambda error: errors.append(error))
    return errors


@pytest.fixture
def script_errors(page):
    """The errors the package's script reports to the console, as they arrive."""
    errors = []

    def record(message):
        if message.type == "error" and message.location["url"].endswith("tomselect.js"):
            errors.append(message.text)

    page.on("console", record)
    return errors


@pytest.fixture
def requests_made(page):
    """The requests the page makes for data, as they leave."""
    requests = []

    def record(request):
        if request.resource_type in {"fetch", "xhr"}:
            requests.append(request)

    page.on("request", record)
    return requests


@pytest.fixture
def choices_page(page, page_errors, live_server):
    """Open a page of the test project, with Tom Select answered from files."""
    page.route(
        TOM_SELECT_URL,
        lambda route: route.fulfill(
            body=TOM_SELECT.read_bytes() + PAGE_COPY, content_type="text/javascript"
        ),
    )
    page.route(
        f"**{DJANGO_TOMSELECT_URL}",
        lambda route: route.fulfill(
            path=DJANGO_TOMSELECT, content_type="text/javascript"
        ),
    )

    def open_page(name="choices-page", **initial):
        query = "&".join(f"{key}={value}" for key, value in initial.items())
        page.goto(f"{live_server.url}{reverse(name)}?{query}")
        page.wait_for_load_state("load")
        return page

    return open_page


@pytest.fixture
def boosted_page(choices_page, page):
    """Open the first of two boosted pages, with htmx answered from a file."""
    page.route(
        HTMX_URL,
        lambda route: route.fulfill(path=HTMX, content_type="text/javascript"),
    )
    return choices_page("boosted-list")


def follow_boosted_link(page):
    """Follow the link to the other page and wait until htmx has settled it."""
    page.evaluate(
        "() => { window.settled = new Promise((done) =>"
        " document.addEventListener('htmx:afterSettle', () => done(), { once: true })); }"
    )
    page.click("#other")
    page.evaluate("window.settled")
    page.wait_for_function("document.title === 'boosted-new'")


def choose(page, name, value):
    """Open the control of a single field and click the option with the value."""
    page.locator(f"#id_{name} + .ts-wrapper .ts-control").click()
    page.locator(f'#id_{name}-ts-dropdown .option[data-value="{value}"]').click()


class TestAControlForEachSelect:
    def test_each_select_a_widget_drew_has_a_control(self, choices_page):
        page = choices_page()

        names = ["id_fruit", "id_cities", "id_marked", "id_off"]

        assert [page.evaluate(STARTED, name) for name in names] == [True] * 4
        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS)

    def test_no_request_is_made_for_options(self, choices_page, requests_made):
        page = choices_page()
        choose(page, "fruit", "a")

        assert requests_made == []

    def test_a_select_a_widget_did_not_draw_gets_no_control(self, choices_page):
        page = choices_page()

        assert page.evaluate(STARTED, "id_plain") is False
        assert page.locator("#id_plain").is_visible()

    def test_a_select_django_tomselect_drew_is_left_alone(self, choices_page):
        page = choices_page("choices-page-foreign")

        assert page.evaluate(STARTED, "id_country") is False
        assert page.evaluate(STARTED, "id_fruit") is True

    def test_a_page_with_a_strict_policy_starts_the_control(
        self, choices_page, page_errors
    ):
        page = choices_page("choices-page-strict")

        assert page.evaluate(STARTED, "id_fruit") is True
        assert page_errors == []


class TestWhatTheControlHolds:
    def test_every_option_of_a_long_list_is_reachable_by_typing(self, choices_page):
        page = choices_page()
        field = page.locator("#id_cities-ts-control")

        field.click()
        field.press_sequentially("city")

        expect(page.locator("#id_cities-ts-dropdown .option")).to_have_count(120)

    def test_initial_values_are_held_when_the_control_starts(self, choices_page):
        page = choices_page(fruit="b")

        held = page.evaluate("document.getElementById('id_fruit').tomselect.items")

        assert held == ["b"]

    def test_a_label_holding_markup_is_shown_as_text(self, choices_page):
        page = choices_page()
        field = page.locator("#id_marked-ts-control")
        field.click()

        listed = page.locator("#id_marked-ts-dropdown .option")

        assert listed.inner_text() == "<b>Bold</b> & Tom"
        assert listed.locator("b").count() == 0
        listed.click()
        shown = page.locator("#id_marked + .ts-wrapper .item")
        assert shown.inner_text() == "<b>Bold</b> & Tom"
        assert shown.locator("b").count() == 0


class TestTheFormsFields:
    def test_two_chosen_values_are_sent_under_the_fields_name(self, choices_page):
        page = choices_page()
        choose(page, "fruit", "a")
        page.keyboard.press("Escape")
        choose(page, "fruit", "b")

        with page.expect_navigation():
            page.click("button[type=submit]")

        assert '"fruit": ["a", "b"]' in page.inner_text("body")

    def test_a_disabled_field_has_a_disabled_control(self, choices_page):
        page = choices_page()

        assert page.locator("#id_off-ts-control").is_disabled()

    def test_activating_the_label_moves_focus_into_the_control(self, choices_page):
        page = choices_page()

        page.click("label[for=id_fruit-ts-control]")

        assert page.evaluate("document.activeElement.id") == "id_fruit-ts-control"

    def test_the_element_that_takes_focus_names_the_help_text(self, choices_page):
        page = choices_page()

        described = page.locator("#id_fruit-ts-control").get_attribute(
            "aria-describedby"
        )

        assert "id_fruit_helptext" in described.split()

    def test_the_element_that_takes_focus_is_marked_required_and_invalid(
        self, choices_page
    ):
        page = choices_page()

        page.evaluate(
            ADD_SELECT.replace(
                "document.getElementById",
                'select.required = true; select.setAttribute("aria-invalid", "true");'
                " document.getElementById",
            ),
            "late",
        )
        control = page.locator("#late-ts-control")
        expect(control).to_have_attribute("aria-required", "true")
        expect(control).to_have_attribute("aria-invalid", "true")

    def test_a_select_that_is_neither_gives_its_input_neither(self, choices_page):
        page = choices_page()

        page.evaluate(ADD_SELECT, "late")

        control = page.locator("#late-ts-control")
        expect(control).not_to_have_attribute("aria-required", re.compile(".*"))
        expect(control).not_to_have_attribute("aria-invalid", re.compile(".*"))


class TestTheSingleWidget:
    def test_each_select_the_widget_drew_has_a_control(self, choices_page):
        page = choices_page()

        assert page.evaluate(STARTED, "id_single") is True
        assert page.evaluate(STARTED, "id_optional") is True

    def test_picking_an_option_sends_that_one_value(self, choices_page):
        page = choices_page()
        choose(page, "single", "b")

        with page.expect_navigation():
            page.click("button[type=submit]")

        assert '"single": ["b"]' in page.inner_text("body")

    def test_picking_another_option_replaces_the_first(self, choices_page):
        page = choices_page()
        choose(page, "single", "b")
        choose(page, "single", "c")

        with page.expect_navigation():
            page.click("button[type=submit]")

        assert '"single": ["c"]' in page.inner_text("body")

    def test_an_optional_field_is_returned_to_no_value_from_the_keyboard(
        self, choices_page
    ):
        page = choices_page(optional="a")
        assert page.evaluate(STARTED, "id_optional") is True
        assert page.evaluate("document.getElementById('id_optional').value") == "a"

        page.locator("#id_optional-ts-control").focus()
        page.keyboard.press("Backspace")
        page.keyboard.press("Escape")

        with page.expect_navigation():
            page.click("button[type=submit]")
        assert '"optional": [""]' in page.inner_text("body")


class TestTomSelectComesWithTheMedia:
    def test_a_page_with_nothing_but_the_forms_media_starts_every_control(
        self, page, live_server, choices_page, page_errors
    ):
        asked = []
        page.on("request", lambda request: asked.append(request.url))
        page = choices_page()

        names = ["id_fruit", "id_cities", "id_single", "id_optional"]
        assert [page.evaluate(STARTED, name) for name in names] == [True] * 4
        assert [url for url in asked if not url.startswith(live_server.url)] == []
        assert page_errors == []

    def test_a_tom_select_the_page_loaded_first_is_kept_and_starts_the_controls(
        self, choices_page, page_errors
    ):
        page = choices_page("choices-page-own-first")

        assert page.evaluate("window.TomSelect.pageCopy") is True
        assert page.evaluate(BUILT_BY_THE_PAGES_COPY, "id_fruit") is True
        assert page_errors == []

    def test_a_tom_select_the_page_loads_after_the_media_starts_the_controls(
        self, choices_page, page_errors
    ):
        page = choices_page("choices-page-own-after")

        assert page.evaluate("window.TomSelect.pageCopy") is True
        assert page.evaluate(BUILT_BY_THE_PAGES_COPY, "id_fruit") is True
        assert page_errors == []

    def test_a_deferred_tom_select_after_the_media_starts_the_controls(
        self, choices_page, page_errors
    ):
        page = choices_page("choices-page-own-deferred-after")

        assert page.evaluate("window.TomSelect.pageCopy") is True
        assert page.evaluate(BUILT_BY_THE_PAGES_COPY, "id_fruit") is True
        assert page_errors == []

    def test_django_tomselects_copy_is_kept_when_its_script_comes_first(
        self, choices_page, page_errors
    ):
        page = choices_page("choices-page-django-tomselect-first")

        # django-tomselect defines this plugin on its own copy of Tom Select.
        assert page.evaluate("'dropdown_footer' in window.TomSelect.plugins") is True
        assert page.evaluate(STARTED, "id_country") is True
        assert page.evaluate(BUILT_BY_THE_PAGES_COPY, "id_fruit") is True
        assert page_errors == []

    def test_django_tomselects_script_after_the_media_starts_the_control(
        self, choices_page, page_errors
    ):
        page = choices_page("choices-page-django-tomselect")

        assert page.evaluate("'dropdown_footer' in window.TomSelect.plugins") is True
        assert page.evaluate(BUILT_BY_THE_PAGES_COPY, "id_fruit") is True
        assert page_errors == []


class TestTheControlsStartBeforeTheImagesHaveLoaded:
    def test_a_page_still_waiting_for_an_image_has_its_controls(
        self, choices_page, page, live_server
    ):
        page.route(SLOW_IMAGE_URL, lambda route: None)

        page.goto(
            f"{live_server.url}{reverse('choices-page-slow-image')}",
            wait_until="domcontentloaded",
        )

        page.wait_for_function(STARTED, arg="id_fruit", timeout=5000)
        assert page.evaluate("document.readyState") == "interactive"


class TestAnAmdLoaderOnThePage:
    def test_the_page_is_warned_in_the_console_and_each_select_stays_stock(
        self, choices_page, page
    ):
        warnings = []
        page.on(
            "console",
            lambda message: (
                warnings.append(message.text) if message.type == "warning" else None
            ),
        )
        page.add_init_script(
            "window.define = Object.assign(function () {}, { amd: true });"
        )

        choices_page()

        assert page.evaluate("typeof window.TomSelect") == "undefined"
        assert page.evaluate(WRAPPERS) == 0
        assert len([text for text in warnings if "window.TomSelect" in text]) == 1


class TestAPageWithTheScriptAndNoTomSelect:
    def test_nothing_is_started_and_the_form_submits_the_stock_values(
        self, choices_page, page_errors, script_errors
    ):
        page = choices_page("choices-page-bare")
        page.select_option("#id_fruit", ["a", "b"])

        with page.expect_navigation():
            page.click("button[type=submit]")

        assert '"fruit": ["a", "b"]' in page.inner_text("body")
        assert page_errors == []
        assert script_errors == []


class TestOneControlForEachSelect:
    def test_every_select_has_one_control_when_the_script_is_on_the_page_three_times(
        self, choices_page, page_errors, script_errors
    ):
        page = choices_page("choices-page-copies")

        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS)
        assert page_errors == []
        assert script_errors == []


class TestASelectTomSelectRefuses:
    def test_it_is_left_as_it_is_and_the_next_is_still_started(
        self, choices_page, page_errors
    ):
        page = choices_page("choices-page-refused")

        assert page.locator("#id_refused + .ts-wrapper").count() == 0
        assert page.locator("#id_refused").is_visible()
        assert page.evaluate(STARTED, "id_fruit") is True
        assert page_errors == []


class TestTheSettings:
    def test_the_placeholder_is_the_controls_placeholder_while_it_is_empty(
        self, choices_page
    ):
        page = choices_page()

        multiple = page.locator("#id_placeheld-ts-control").get_attribute("placeholder")
        single = page.locator("#id_placeheld_single-ts-control").get_attribute(
            "placeholder"
        )

        assert multiple == "Pick fruit"
        assert single == "Pick one fruit"

    def test_the_clear_button_empties_a_control_holding_values(self, choices_page):
        page = choices_page(clearable="a")
        items = "document.getElementById('id_clearable').tomselect.items"
        assert page.evaluate(items) == ["a"]

        # Tom Select's stylesheet lets the button be pressed while the control is
        # hovered, as it is under a pointer on its way to the button.
        page.locator("#id_clearable + .ts-wrapper").hover()
        page.locator("#id_clearable + .ts-wrapper .clear-button").click()

        assert page.evaluate(items) == []

    def test_the_clear_button_empties_a_single_control(self, choices_page):
        page = choices_page(clearable_single="b")
        items = "document.getElementById('id_clearable_single').tomselect.items"
        assert page.evaluate(items) == ["b"]

        # Tom Select's stylesheet lets the button be pressed while the control is
        # hovered, as it is under a pointer on its way to the button.
        page.locator("#id_clearable_single + .ts-wrapper").hover()
        page.locator("#id_clearable_single + .ts-wrapper .clear-button").click()

        assert page.evaluate(items) == []

    def test_a_remove_button_removes_its_own_value_alone(self, choices_page):
        page = choices_page()
        choose(page, "removable", "a")
        page.keyboard.press("Escape")
        choose(page, "removable", "b")
        items = "document.getElementById('id_removable').tomselect.items"
        assert page.evaluate(items) == ["a", "b"]

        page.locator(
            '#id_removable + .ts-wrapper .item[data-value="a"] .remove'
        ).click()

        assert page.evaluate(items) == ["b"]

    def test_no_more_than_the_largest_number_of_values_can_be_chosen(
        self, choices_page
    ):
        page = choices_page()
        items = "document.getElementById('id_limited').tomselect.items"
        option = '#id_limited-ts-dropdown .option[data-value="{}"]'
        page.locator("#id_limited + .ts-wrapper .ts-control").click()
        page.locator(option.format("a")).click()
        page.locator(option.format("b")).click()

        assert page.evaluate(items) == ["a", "b"]
        expect(page.locator(option.format("c"))).not_to_be_visible()

        page.keyboard.press("Backspace")
        page.locator("#id_limited-ts-control").click()
        page.locator(option.format("c")).click()

        assert page.evaluate(items) == ["a", "c"]


class TestTheClearButtonWithTheStylesheet:
    @pytest.mark.parametrize(
        "name",
        [
            pytest.param("place", id="django-tomselect"),
            pytest.param("clearable", id="tom-select-widget"),
        ],
    )
    def test_tab_from_the_input_reaches_a_button_that_can_be_seen(
        self, choices_page, name
    ):
        page = choices_page("choices-page-styled")
        page.locator(f"#id_{name}-ts-control").focus()
        wrapper = page.locator(f"#id_{name} + .ts-wrapper")
        expect(wrapper).to_have_class(re.compile(r"\bfocus\b"))

        page.keyboard.press("Tab")

        button = wrapper.locator(".clear-button")
        expect(button).to_be_focused()
        expect(button).to_have_css("opacity", "1")
        expect(button).not_to_have_css("outline-style", "none")


class TestAListThatStaysOpen:
    # The element with the id is the list's content, inside the dropdown.
    LIST = "document.getElementById(id + '-ts-dropdown').closest('.ts-dropdown')"
    IS_SHOWN = f"(id) => getComputedStyle({LIST}).display"
    FOLLOWS_BOX = (
        "(id) => document.getElementById(id).nextElementSibling.nextElementSibling"
        f" === {LIST}"
    )

    @pytest.mark.parametrize(
        "name", ["id_listed", "id_listed_multiple", "id_listed_by_attribute"]
    )
    def test_the_list_is_shown_under_the_box_as_the_page_loads(
        self, choices_page, name
    ):
        page = choices_page()

        assert page.evaluate(self.IS_SHOWN, name) == "block"
        assert page.evaluate(self.FOLLOWS_BOX, name) is True
        assert page.evaluate("() => document.activeElement === document.body") is True

    def test_picking_an_option_leaves_the_list_where_it_is(self, choices_page):
        page = choices_page()
        page.locator('#id_listed-ts-dropdown .option[data-value="a"]').click()

        assert page.evaluate("() => document.getElementById('id_listed').value") == "a"
        assert page.evaluate(self.IS_SHOWN, "id_listed") == "block"

    def test_leaving_the_box_leaves_the_list_shown(self, choices_page):
        page = choices_page()
        page.locator("#id_listed + .ts-wrapper .ts-control").click()
        page.locator("#id_listed_multiple + .ts-wrapper .ts-control").click()

        assert page.evaluate(self.IS_SHOWN, "id_listed") == "block"
        assert page.evaluate(self.IS_SHOWN, "id_listed_multiple") == "block"

    def test_a_list_of_a_control_that_is_not_marked_floats_as_before(
        self, choices_page
    ):
        page = choices_page()

        assert page.evaluate(self.IS_SHOWN, "id_fruit") == "none"

    def test_the_list_leaves_the_page_with_its_control(self, choices_page):
        page = choices_page()

        page.evaluate("() => document.getElementById('id_listed').tomselect.destroy()")

        assert page.locator("#id_listed-ts-dropdown").count() == 0


class TestACountedControl:
    def test_it_is_started_with_both_of_its_plugins(self, choices_page, script_errors):
        page = choices_page()

        wrapper = page.locator("#id_counted + .ts-wrapper")

        assert page.evaluate(STARTED, "id_counted") is True
        expect(wrapper).to_have_class(re.compile(r"\bplugin-checkbox_options\b"))
        expect(wrapper).to_have_class(re.compile(r"\bplugin-dropdown_input\b"))
        assert script_errors == []

    def test_the_box_holding_its_values_carries_its_two_words(self, choices_page):
        page = choices_page()

        box = page.locator("#id_counted + .ts-wrapper .ts-control")

        assert box.get_attribute("data-none-text") == "None yet"
        assert box.get_attribute("data-count-text") == "chosen"

    def test_a_control_that_is_not_counted_carries_no_words(self, choices_page):
        page = choices_page()

        box = page.locator("#id_fruit + .ts-wrapper .ts-control")

        assert box.get_attribute("data-none-text") is None
        assert box.get_attribute("data-count-text") is None

    def test_two_chosen_values_are_sent_under_the_fields_name(self, choices_page):
        page = choices_page()
        page.locator("#id_counted + .ts-wrapper .ts-control").click()
        dropdown = page.locator("#id_counted-ts-dropdown")
        dropdown.locator('.option[data-value="a"]').click()
        dropdown.locator('.option[data-value="b"]').click()
        page.keyboard.press("Escape")

        with page.expect_navigation():
            page.click("button[type=submit]")

        assert '"counted": ["a", "b"]' in page.inner_text("body")


class TestGroupsAndUnavailableOptions:
    def test_an_option_is_listed_under_the_heading_of_its_group(self, choices_page):
        page = choices_page()
        page.locator("#id_grouped + .ts-wrapper .ts-control").click()
        expect(page.locator("#id_grouped-ts-dropdown .optgroup .option")).to_have_count(
            3
        )

        listed = page.locator("#id_grouped-ts-dropdown .optgroup").evaluate_all(
            """(groups) => groups.map((group) => [
                group.querySelector('.optgroup-header').textContent,
                [...group.querySelectorAll('.option')].map((o) => o.textContent),
            ])"""
        )

        assert listed == [["Fruit", ["Apple", "Banana"]], ["Vegetable", ["Carrot"]]]

    def test_an_option_drawn_disabled_is_listed_and_cannot_be_chosen(
        self, choices_page
    ):
        page = choices_page()
        items = "document.getElementById('id_unavailable').tomselect.items"
        page.locator("#id_unavailable + .ts-wrapper .ts-control").click()
        dropdown = page.locator("#id_unavailable-ts-dropdown")

        assert dropdown.locator('.option[data-value="b"]').inner_text() == "Banana"
        dropdown.locator('.option[data-value="b"]').click(force=True)

        assert page.evaluate(items) == []
        dropdown.locator('.option[data-value="a"]').click()
        assert page.evaluate(items) == ["a"]


class TestSelectsAddedAfterThePageLoads:
    def test_a_select_added_on_its_own_gets_one_control(
        self, choices_page, page_errors, script_errors
    ):
        page = choices_page()
        before = page.evaluate(WRAPPERS)

        page.evaluate(ADD_SELECT, "id_later")

        assert page.evaluate(STARTED, "id_later") is True
        assert page.evaluate(WRAPPERS) == before + 1
        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS)
        assert page_errors == []
        assert script_errors == []

    def test_a_select_added_inside_another_element_gets_one_control(
        self, choices_page, page_errors, script_errors
    ):
        page = choices_page()
        before = page.evaluate(WRAPPERS)

        page.evaluate(ADD_WRAPPED_SELECT, "id_later")

        assert page.evaluate(STARTED, "id_later") is True
        assert page.evaluate(WRAPPERS) == before + 1
        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS)
        assert page_errors == []
        assert script_errors == []

    def test_a_late_control_has_the_selects_settings_and_submits_its_value(
        self, choices_page
    ):
        page = choices_page()
        page.evaluate(ADD_SELECT, "id_later")

        placeholder = page.locator("#id_later-ts-control").get_attribute("placeholder")
        choose(page, "later", "b")
        page.keyboard.press("Escape")
        with page.expect_navigation():
            page.click("button[type=submit]")

        assert placeholder == "Pick later"
        assert '"id_later": ["b"]' in page.inner_text("body")

    def test_a_setting_the_script_does_not_read_is_left_off(self, choices_page):
        page = choices_page()
        page.evaluate(ADD_CREATING_SELECT, "id_later")

        settings = page.evaluate(
            "document.getElementById('id_later').tomselect.settings"
        )

        assert not settings["create"]
        assert settings["placeholder"] == "Pick later"

    def test_a_late_control_is_tied_to_the_help_text_of_its_select(self, choices_page):
        page = choices_page()
        page.evaluate(ADD_ROW, "2")

        described = page.locator("#id_form-2-fruit-ts-control").get_attribute(
            "aria-describedby"
        )

        assert "id_form-2-fruit_helptext" in described.split()


class TestAFormsetRow:
    def test_a_row_made_from_the_empty_form_holds_one_working_control(
        self, choices_page, page_errors, script_errors
    ):
        page = choices_page()
        before = page.evaluate(WRAPPERS)

        page.evaluate(ADD_ROW, "2")

        assert page.evaluate(STARTED, "id_form-2-fruit") is True
        assert page.evaluate(WRAPPERS) == before + 1
        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS)
        assert page.evaluate(OPTIONS_OF, "id_form-2-fruit") == ["a", "b"]
        placeholder = page.locator("#id_form-2-fruit-ts-control").get_attribute(
            "placeholder"
        )
        assert placeholder == "Pick fruit"
        assert page_errors == []
        assert script_errors == []

    def test_a_value_chosen_in_the_row_is_sent_under_the_name_of_the_row(
        self, choices_page
    ):
        page = choices_page()
        page.evaluate(ADD_ROW, "2")
        choose(page, "form-2-fruit", "a")
        page.keyboard.press("Escape")

        with page.expect_navigation():
            page.click("button[type=submit]")

        assert '"form-2-fruit": ["a"]' in page.inner_text("body")

    def test_the_select_inside_the_template_is_never_started(self, choices_page):
        page = choices_page()
        page.evaluate(ADD_ROW, "2")

        assert page.evaluate(IN_TEMPLATE, "select[data-tom-select]") == 1
        assert page.evaluate(IN_TEMPLATE, ".ts-wrapper") == 0
        started = (
            "document.getElementById('line').content.querySelector('select').tomselect"
        )
        assert page.evaluate(started) is None

    def test_a_row_has_one_control_when_the_script_is_on_the_page_three_times(
        self, choices_page, page_errors, script_errors
    ):
        page = choices_page("choices-page-copies")

        page.evaluate(ADD_ROW, "2")

        assert page.evaluate(STARTED, "id_form-2-fruit") is True
        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS)
        assert page_errors == []
        assert script_errors == []


class TestAMovedSelect:
    def test_it_keeps_its_one_control(self, choices_page, page_errors, script_errors):
        page = choices_page()
        before = page.evaluate(WRAPPERS)

        page.evaluate(MOVE_FRUIT)

        assert page.evaluate(
            "document.getElementById('id_fruit').tomselect === window.held"
        )
        assert page.evaluate(WRAPPERS) == before
        assert page_errors == []
        assert script_errors == []

    def test_its_control_is_not_destroyed(self, choices_page):
        page = choices_page()
        page.evaluate(
            'document.getElementById("id_fruit").tomselect.on('
            '"destroy", () => { window.destroyed = true; })'
        )

        page.evaluate(MOVE_FRUIT)
        page.evaluate("new Promise((done) => setTimeout(done))")

        assert page.evaluate("window.destroyed === undefined")


class TestARemovedSelect:
    def test_its_control_is_destroyed(self, choices_page, page_errors, script_errors):
        page = choices_page()

        page.evaluate(REMOVE_FRUIT)

        page.wait_for_function("window.destroyed")
        assert page.evaluate("window.removed.querySelector('select').tomselect") is None
        assert page_errors == []
        assert script_errors == []

    def test_one_put_back_gets_a_new_control(self, choices_page, page_errors):
        page = choices_page()
        page.evaluate(REMOVE_FRUIT)
        page.wait_for_function("window.destroyed")

        page.evaluate(PUT_FRUIT_BACK)

        assert page.evaluate(STARTED, "id_fruit") is True
        assert page.evaluate(
            "document.getElementById('id_fruit').tomselect !== window.held"
        )
        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS)
        assert page_errors == []


class TestAPageReachedThroughABoostedLink:
    def test_its_select_stays_hidden_behind_a_visible_control(
        self, boosted_page, page_errors, script_errors
    ):
        page = boosted_page

        follow_boosted_link(page)

        classes = page.locator("#id_tags").get_attribute("class").split()
        assert "ts-hidden-accessible" in classes
        expect(page.locator("#id_tags + .ts-wrapper .ts-control")).to_be_visible()
        assert page_errors == []
        assert script_errors == []

    def test_its_select_has_one_control_and_the_old_one_is_gone(self, boosted_page):
        page = boosted_page
        page.evaluate(
            "window.held = document.getElementById('id_tags').tomselect;"
            " window.held.on('destroy', () => { window.destroyed = true; })"
        )

        follow_boosted_link(page)

        assert page.evaluate(STARTED, "id_tags") is True
        assert page.evaluate(
            "document.getElementById('id_tags').tomselect !== window.held"
        )
        assert page.evaluate("window.destroyed") is True
        assert page.evaluate(WRAPPERS) == page.evaluate(SELECTS) == 1


class TestAControlInAModal:
    def test_it_is_started_while_the_modal_is_closed(self, choices_page):
        page = choices_page()

        assert page.evaluate(STARTED, "id_nearby") is True

    def test_it_works_when_the_modal_is_opened(self, choices_page):
        page = choices_page()
        page.evaluate("document.getElementById('nearby-dialog').showModal()")

        choose(page, "nearby", "b")

        items = "document.getElementById('id_nearby').tomselect.items"
        assert page.evaluate(items) == ["b"]


class TestTheEvent:
    def test_each_select_sends_it_once_with_the_instance_it_holds(
        self, page, choices_page
    ):
        page.add_init_script(LISTEN)
        page = choices_page()

        heard = page.evaluate("window.heard")

        assert sorted(entry["id"] for entry in heard) == page.evaluate(SELECT_IDS)
        assert all(entry["instance"] and entry["class"] for entry in heard)

    def test_it_is_sent_once_when_the_script_is_on_the_page_three_times(
        self, page, choices_page
    ):
        page.add_init_script(LISTEN)
        page = choices_page("choices-page-copies")

        heard = page.evaluate("window.heard")

        assert sorted(entry["id"] for entry in heard) == page.evaluate(SELECT_IDS)

    def test_it_is_sent_from_a_select_added_later(self, page, choices_page):
        page.add_init_script(LISTEN)
        page = choices_page()
        before = page.evaluate("window.heard.length")

        page.evaluate(ADD_SELECT, "id_later")

        heard = page.evaluate("window.heard")
        assert [entry["id"] for entry in heard[before:]] == ["id_later"]
        assert heard[-1]["instance"] and heard[-1]["class"]

    def test_it_is_sent_from_the_select_of_a_row_added_later(self, page, choices_page):
        page.add_init_script(LISTEN)
        page = choices_page()
        before = page.evaluate("window.heard.length")

        page.evaluate(ADD_ROW, "2")

        heard = page.evaluate("window.heard")
        assert [entry["id"] for entry in heard[before:]] == ["id_form-2-fruit"]

    def test_it_is_not_sent_again_for_a_select_that_is_moved(self, page, choices_page):
        page.add_init_script(LISTEN)
        page = choices_page()
        before = page.evaluate("window.heard.length")

        page.evaluate(MOVE_FRUIT)

        assert page.evaluate("window.heard.length") == before

    def test_it_is_not_sent_for_a_select_tom_select_refused(self, page, choices_page):
        page.add_init_script(LISTEN)
        page = choices_page("choices-page-refused")

        heard = page.evaluate(HEARD_IDS)

        assert "id_refused" not in heard
        assert "id_fruit" in heard

    def test_a_listener_that_calls_a_method_of_the_instance_changes_the_control(
        self, page, choices_page
    ):
        page.add_init_script(ADD_AN_OPTION)
        page = choices_page()

        assert page.evaluate(OPTIONS_OF, "id_fruit") == ["a", "b", "z"]
        choose(page, "fruit", "z")
        items = "document.getElementById('id_fruit').tomselect.items"
        assert page.evaluate(items) == ["z"]

    def test_the_readmes_listener_changes_the_control_it_names(
        self, page, choices_page
    ):
        widgets = re.search(
            r"^### Tom Select widgets$(.*?)^### ", README.read_text(), re.M | re.S
        ).group(1)
        section = re.search(r"^#### The event$(.*?)^#", widgets, re.M | re.S).group(1)
        source = re.search(r"```js\n(.*?)```", section, re.S).group(1)
        source = source.replace("id_topics", "id_fruit").replace("geology", "a")
        page.add_init_script(source)
        page = choices_page()

        items = "document.getElementById('id_fruit').tomselect.items"
        assert page.evaluate(items) == ["a"]


class TestAPressOnThePaddingOfTheBox:
    # daisyUI pads the wrapper of a control, which holds no handler of its own.
    PADDING = ".ts-wrapper { padding: 8px 28px 8px 12px; }"

    @pytest.mark.parametrize("name", ["single", "fruit"])
    @pytest.mark.parametrize("edge", ["left", "right", "top"])
    def test_it_opens_the_control(self, choices_page, name, edge):
        page = choices_page()
        page.add_style_tag(content=self.PADDING)
        wrapper = page.locator(f"#id_{name} + .ts-wrapper")
        box = wrapper.bounding_box()
        x, y = {
            "left": (5, box["height"] / 2),
            "right": (box["width"] - 5, box["height"] / 2),
            "top": (box["width"] / 2, 3),
        }[edge]

        wrapper.click(position={"x": x, "y": y})

        expect(wrapper).to_have_class(re.compile(r"\bdropdown-active\b"))

    def test_a_second_press_closes_it(self, choices_page):
        page = choices_page()
        page.add_style_tag(content=self.PADDING)
        wrapper = page.locator("#id_single + .ts-wrapper")
        edge = {"x": wrapper.bounding_box()["width"] - 5, "y": 10}
        wrapper.click(position=edge)

        wrapper.click(position=edge)

        expect(wrapper).not_to_have_class(re.compile(r"\bdropdown-active\b"))


class TestAControlWithNoLabelAboveIt:
    @pytest.mark.parametrize("name", ["single", "counted"])
    def test_pressing_the_label_in_its_frame_opens_it(self, choices_page, name):
        page = choices_page("unlabelled")

        page.locator(f"#div_id_{name} .select > .label").click()

        expect(page.locator(f"#id_{name} + .ts-wrapper")).to_have_class(
            re.compile(r"\bdropdown-active\b")
        )

    def test_picking_options_keeps_it_open_and_chooses_them(self, choices_page):
        page = choices_page("unlabelled")
        page.locator("#div_id_counted .select > .label").click()
        dropdown = page.locator("#id_counted-ts-dropdown")

        dropdown.locator('.option[data-value="a"]').click()
        dropdown.locator('.option[data-value="b"]').click()

        expect(page.locator("#id_counted + .ts-wrapper")).to_have_class(
            re.compile(r"\bdropdown-active\b")
        )
        assert page.evaluate(
            "[...document.getElementById('id_counted').selectedOptions]"
            ".map((option) => option.value)"
        ) == ["a", "b"]

    @pytest.mark.parametrize("name", ["single", "counted"])
    def test_the_input_that_takes_focus_is_named_by_the_label(self, choices_page, name):
        page = choices_page("unlabelled")

        named = page.evaluate(
            "(id) => document.getElementById(id).tomselect.control_input"
            ".getAttribute('aria-label')",
            f"id_{name}",
        )

        assert named == page.locator(f"#id_{name}").get_attribute("aria-label")


# The value of the first option drawn across the box of the field after the group.
OVER_THE_NEXT_FIELD = """
() => {
  const field = document.getElementById("id_note").getBoundingClientRect();
  const options = document.querySelectorAll("#id_fruit-ts-dropdown .option");
  const over = [...options].find((option) => {
    const box = option.getBoundingClientRect();
    return box.top < field.bottom && box.bottom > field.top;
  });
  return over ? over.dataset.value : null;
}
"""


class TestAControlInAnAccordionGroup:
    def test_an_option_over_the_field_after_the_group_can_be_clicked(
        self, page, live_server
    ):
        page.goto(f"{live_server.url}{reverse('accordion-page')}")
        page.locator("#id_fruit + .ts-wrapper .ts-control").click()
        expect(page.locator("#id_fruit-ts-dropdown .option").last).to_be_visible()
        value = page.evaluate(OVER_THE_NEXT_FIELD)
        assert value

        page.locator(f'#id_fruit-ts-dropdown .option[data-value="{value}"]').click(
            timeout=3000
        )

        expect(
            page.locator(f'#id_fruit + .ts-wrapper .item[data-value="{value}"]')
        ).to_have_count(1)


@pytest.fixture
def daisyui_page(page, page_errors, live_server):
    """Open the page that links daisyUI and the package's stylesheet."""

    def open_page(query=""):
        page.goto(f"{live_server.url}{reverse('choices-page-daisyui')}{query}")
        page.wait_for_load_state("load")
        page.wait_for_function("document.querySelectorAll('.ts-wrapper').length >= 9")
        return page

    return open_page


TOP_OPTION_IS_ON_TOP = """
(id) => {
  const options = document.querySelectorAll(`#${id}-ts-dropdown .option`);
  const option = options[options.length - 1];
  const box = option.getBoundingClientRect();
  const found = document.elementFromPoint(
    box.left + box.width / 2, box.top + box.height / 2
  );
  return found !== null && option.contains(found);
}
"""
BOX_HEIGHT = (
    "(selector) => document.querySelector(selector).getBoundingClientRect().height"
)
HEIGHT = "(node) => node.getBoundingClientRect().height"
BORDER = "(node) => getComputedStyle(node).borderTopColor"
TRANSPARENT = "(node) => getComputedStyle(node).backgroundColor"
ERROR_COLOUR = """
() => {
  const probe = document.createElement("div");
  probe.style.color = "var(--color-error)";
  document.body.append(probe);
  const colour = getComputedStyle(probe).color;
  probe.remove();
  return colour;
}
"""
AFTER_CONTENT = "(box) => getComputedStyle(box, '::after').content"


class TestControlsInPanels:
    def test_a_control_in_a_tab_works_once_the_tab_is_open(self, daisyui_page):
        page = daisyui_page()

        page.get_by_label("Second", exact=True).check()
        choose_from_the_control(page, "tabbed", "b")

        items = "document.getElementById('id_tabbed').tomselect.items"
        assert page.evaluate(items) == ["b"]

    def test_a_dropdown_at_the_foot_of_a_modal_box_can_be_clicked(self, daisyui_page):
        page = daisyui_page()
        page.evaluate("document.getElementById('low-dialog').showModal()")
        page.locator("#id_low + .ts-wrapper .ts-control").click()
        dropdown = page.locator("#id_low-ts-dropdown")
        expect(dropdown.locator(".option").last).to_be_visible()

        assert page.evaluate(TOP_OPTION_IS_ON_TOP, "id_low") is True
        dropdown.locator(".option").last.click()

        assert page.evaluate("document.getElementById('id_low').value") == "gg"


def choose_from_the_control(page, name, value):
    """Open the control of a multiple field and click the option with the value."""
    page.locator(f"#id_{name} + .ts-wrapper .ts-control").click()
    page.locator(f'#id_{name}-ts-dropdown .option[data-value="{value}"]').click()


class TestACountedControlWithTheStylesheet:
    def test_it_shows_its_words_and_hides_its_tags_but_keeps_the_values(
        self, daisyui_page
    ):
        page = daisyui_page()
        box = page.locator("#id_counted + .ts-wrapper .ts-control")

        assert box.evaluate(AFTER_CONTENT) == '"None yet"'

        page.locator("#id_counted + .ts-wrapper .ts-control").click()
        dropdown = page.locator("#id_counted-ts-dropdown")
        dropdown.locator('.option[data-value="a"]').click()
        dropdown.locator('.option[data-value="b"]').click()

        assert box.evaluate(AFTER_CONTENT) == 'counter(counted) " chosen"'
        for item in box.locator(".item").all():
            assert item.evaluate("(tag) => tag.getBoundingClientRect().width") <= 1
            assert item.evaluate("(tag) => getComputedStyle(tag).display") != "none"
            assert item.evaluate("(tag) => getComputedStyle(tag).counterIncrement") == (
                "counted 1"
            )
        assert box.locator(".item").count() == 2
        ticks = dropdown.locator(".option.selected input")
        assert ticks.count() == 2
        assert ticks.first.evaluate(
            "(tick) => getComputedStyle(tick, '::before').content"
        ) not in ("none", "normal")


class TestAnOpenListWithTheStylesheet:
    LIST = "#id_{}-ts-dropdown"

    def test_it_is_14rem_high_or_as_high_as_the_property_gives(self, daisyui_page):
        page = daisyui_page()

        plain = page.locator("#listed-box .ts-dropdown").evaluate(HEIGHT)
        own = page.locator("#own-height .ts-dropdown").evaluate(HEIGHT)

        assert plain == 224
        assert own == 160

    def test_one_that_fills_takes_the_room_and_never_less_than_8rem(self, daisyui_page):
        page = daisyui_page()

        tall = page.locator("#tall .ts-dropdown").evaluate(HEIGHT)
        short = page.locator("#short .ts-dropdown").evaluate(HEIGHT)

        assert tall > 224
        assert short == 128

    def test_a_search_box_is_emptied_by_a_pick(self, daisyui_page):
        page = daisyui_page()
        search = page.locator("#id_listed-ts-control")
        search.fill("ban")
        page.locator("#listed-box .ts-dropdown .option").first.click()

        expect(search).to_have_value("")

    def test_a_list_of_a_field_in_error_is_framed_in_the_error_colour(
        self, daisyui_page
    ):
        page = daisyui_page("?invalid")
        error = page.evaluate(ERROR_COLOUR)

        failing = page.locator("#failing .ts-dropdown").evaluate(BORDER)
        fine = page.locator("#listed-box .ts-dropdown").evaluate(BORDER)

        assert failing == error
        assert fine != error

    def test_no_arrow_or_keyboard_mark_is_drawn_while_the_box_lacks_focus(
        self, daisyui_page
    ):
        page = daisyui_page()
        wrapper = page.locator("#listed-box .ts-wrapper")
        option = page.locator("#listed-box .ts-dropdown .option.active").first

        assert wrapper.evaluate("(box) => getComputedStyle(box).backgroundImage") == (
            "none"
        )
        assert option.evaluate(TRANSPARENT) == "rgba(0, 0, 0, 0)"


class TestTheSearchAndTheFirstChoice:
    def test_typing_carr_offers_only_carrot_under_vegetable(self, daisyui_page):
        page = daisyui_page()
        page.locator("#id_searched + .ts-wrapper .ts-control").click()

        page.locator("#id_searched-ts-control").fill("carr")

        dropdown = page.locator("#id_searched-ts-dropdown")
        expect(dropdown.locator(".option")).to_have_text(["Carrot"])
        expect(dropdown.locator(".optgroup-header")).to_have_text(["Vegetable"])

    def test_a_required_field_with_no_empty_choice_starts_holding_the_first(
        self, daisyui_page
    ):
        page = daisyui_page()

        items = "document.getElementById('id_first').tomselect.items"

        assert page.evaluate(items) == ["a"]

    def test_a_field_with_no_choices_starts_an_empty_control(self, daisyui_page):
        page = daisyui_page()

        control = "document.getElementById('id_none').tomselect"

        assert page.evaluate(f"{control}.items.length") == 0
        assert page.evaluate(f"Object.keys({control}.options).length") == 0


COUNTRIES = [
    {"value": name, "label": name}
    for name in ("Australia", "Brazil", "Canada", "Denmark", "Egypt", "France")
]
GROUPED_RESULTS = [
    {"value": "fr", "label": "French", "optgroup": "Europe"},
    {"value": "de", "label": "German", "optgroup": "Europe"},
    {"value": "hi", "label": "Hindi", "optgroup": "Asia"},
    {"value": "eo", "label": "Esperanto"},
]
SECOND_PAGE = [{"value": "es", "label": "Spanish", "optgroup": "Europe"}]


def results(rows, page=1, more=False):
    return {
        "results": rows,
        "page": page,
        "has_more": more,
        "next_page": page + 1 if more else None,
        "total_pages": page + 1 if more else page,
    }


@pytest.fixture
def django_tomselect_page(page, page_errors, live_server):
    """Open the page of django-tomselect controls, with htmx answered from a file."""
    page.route(
        HTMX_URL,
        lambda route: route.fulfill(path=HTMX, content_type="text/javascript"),
    )
    page.route(
        "**/autocomplete/countries/**",
        lambda route: route.fulfill(json=results(COUNTRIES)),
    )

    def open_page(name="django-tomselect"):
        page.goto(f"{live_server.url}{reverse(name)}")
        page.wait_for_load_state("load")
        expect(page.locator(".ts-wrapper").first).to_be_visible()
        return page

    return open_page


def open_control(page, name):
    page.locator(f"#id_{name} + .ts-wrapper .ts-control").click()
    return page.locator(f"#id_{name}-ts-dropdown")


class TestTagging:
    def test_a_new_value_is_offered_first_and_becomes_a_tag(
        self, django_tomselect_page
    ):
        page = django_tomselect_page()
        dropdown = open_control(page, "tags")
        page.locator("#id_tags-ts-control").fill("an")
        expect(dropdown.locator(".option").first).to_be_visible()

        first = dropdown.locator(":scope > *").first
        assert "create" in first.get_attribute("class")
        assert first.evaluate("(line) => getComputedStyle(line).borderBottomWidth") != (
            "0px"
        )
        first.click()

        item = page.locator("#id_tags + .ts-wrapper .item")
        expect(item).to_have_text(re.compile("an"))
        assert item.get_attribute("class") == "item"

    def test_tags_wrap_and_grow_the_control(self, django_tomselect_page):
        page = django_tomselect_page()
        wrapper = page.locator("#id_tags + .ts-wrapper")
        before = wrapper.bounding_box()
        dropdown = open_control(page, "tags")

        for name in ("Australia", "Brazil", "Canada", "Denmark", "Egypt"):
            dropdown.locator(f'.option[data-value="{name}"]').click()

        page.locator("#id_tags-ts-control").fill("x" * 80)
        dropdown.locator(".create").click()

        after = wrapper.bounding_box()
        assert after["height"] > before["height"]


def answer_languages(route, request=None, *, more=False):
    query = parse_qs(urlparse(route.request.url).query)
    term = query.get("q", [""])[0]
    number = int(query.get("p", ["1"])[0])
    if term == "plain":
        rows = [{"value": "a", "label": "Alpha"}, {"value": "b", "label": "Beta"}]
        route.fulfill(json=results(rows))
    elif term == "ger":
        route.fulfill(json=results(GROUPED_RESULTS[1:2]))
    elif number == 2:
        route.fulfill(json=results(SECOND_PAGE, page=2))
    else:
        route.fulfill(json=results(GROUPED_RESULTS, more=more))


class TestGroupedResults:
    def test_options_are_listed_under_the_heading_they_name(
        self, django_tomselect_page, page
    ):
        page.route("**/autocomplete/languages/**", answer_languages)
        django_tomselect_page()
        dropdown = open_control(page, "grouped")
        expect(dropdown.locator(".option").first).to_be_visible()

        headings = dropdown.locator(".optgroup-header")
        assert headings.all_text_contents() == ["Europe", "Asia"]
        europe = dropdown.locator(".optgroup", has=page.get_by_text("Europe"))
        assert europe.locator(".option").all_inner_texts() == ["French", "German"]
        ungrouped = dropdown.locator(":scope > .option")
        assert ungrouped.all_inner_texts() == ["Esperanto"]

        headings.first.click()
        items = "document.getElementById('id_grouped').tomselect.items"
        assert page.evaluate(items) == []

    def test_a_search_lists_only_the_groups_with_a_match(
        self, django_tomselect_page, page
    ):
        page.route("**/autocomplete/languages/**", answer_languages)
        django_tomselect_page()
        open_control(page, "grouped")

        page.locator("#id_grouped-ts-control").fill("ger")

        dropdown = page.locator("#id_grouped-ts-dropdown")
        expect(dropdown.locator(".option")).to_have_text(["German"])
        expect(dropdown.locator(".optgroup-header")).to_have_text(["Europe"])

    def test_a_later_page_joins_the_groups_already_listed(
        self, django_tomselect_page, page
    ):
        page.route(
            "**/autocomplete/languages/**",
            lambda route: answer_languages(route, more=True),
        )
        django_tomselect_page()
        dropdown = open_control(page, "grouped")
        expect(dropdown.locator(".option").first).to_be_visible()

        dropdown.evaluate("(list) => { list.scrollTop = list.scrollHeight; }")

        europe = dropdown.locator(".optgroup", has=page.get_by_text("Europe"))
        expect(europe.locator(".option")).to_have_text(["French", "German", "Spanish"])
        assert dropdown.locator(".optgroup-header").count() == 2

    def test_results_with_no_group_give_a_plain_list(self, django_tomselect_page, page):
        page.route("**/autocomplete/languages/**", answer_languages)
        django_tomselect_page()
        open_control(page, "grouped")

        page.locator("#id_grouped-ts-control").fill("plain")

        dropdown = page.locator("#id_grouped-ts-dropdown")
        expect(dropdown.locator(".option")).to_have_text(["Alpha", "Beta"])
        assert dropdown.locator(".optgroup, .optgroup-header").count() == 0


class TestWhileOptionsAreFetched:
    def test_the_wrapper_shows_the_ring_and_not_daisyuis_loading_mask(
        self, django_tomselect_page, page
    ):
        held = []
        page.route("**/autocomplete/keywords/**", lambda route: held.append(route))
        django_tomselect_page()

        open_control(page, "slow")
        with page.expect_request("**/autocomplete/keywords/**"):
            page.locator("#id_slow-ts-control").fill("a")
        wrapper = page.locator("#id_slow + .ts-wrapper")

        expect(wrapper).to_have_class(re.compile(r"\bloading\b"))
        assert wrapper.evaluate(
            "(box) => getComputedStyle(box, '::before').animationName"
        ) == ("mvp-forms-tomselect-spin")
        mask = wrapper.evaluate("(box) => getComputedStyle(box).maskImage")
        assert mask == "none"
        expect(wrapper).to_have_class(re.compile(r"\bloading\b"))
        held[0].fulfill(json=results(COUNTRIES))
        expect(wrapper).not_to_have_class(re.compile(r"\bloading\b"))


class TestAFormHtmxSwapsIn:
    def test_each_swap_gives_one_control_for_each_field_with_the_stylesheet(
        self, django_tomselect_page, page
    ):
        django_tomselect_page()
        expect(page.locator(".ts-wrapper")).to_have_count(3)

        page.click("#swap")
        expect(page.locator("#swapped .ts-wrapper")).to_have_count(3)
        page.click("#swap")
        expect(page.locator("#swapped .ts-wrapper")).to_have_count(6)

        assert page.locator("#swapped select").count() == 6
        assert (
            page.locator("#swapped link[href$='mvp_forms/tomselect.css']").count() >= 2
        )
        wrapper = page.locator("#id_p1-tags + .ts-wrapper")
        assert wrapper.evaluate("(box) => getComputedStyle(box).minHeight") != "0px"


class TestATimeZoneControl:
    def test_typing_buenos_finds_the_zone_under_america_and_it_is_submitted(
        self, choices_page, page
    ):
        choices_page()
        page.locator("#id_zone + .ts-wrapper .ts-control").click()

        page.locator("#id_zone-ts-control").fill("buenos")

        dropdown = page.locator("#id_zone-ts-dropdown")
        expect(dropdown.locator(".option")).to_have_text(
            ["America/Argentina/Buenos Aires"]
        )
        expect(dropdown.locator(".optgroup-header")).to_have_text(["America"])
        dropdown.locator(".option").click()
        with page.expect_navigation():
            page.click("button[type=submit]")

        assert '"zone": ["America/Argentina/Buenos_Aires"]' in page.inner_text("body")
