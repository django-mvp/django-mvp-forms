"""django-controlled-vocabularies' concept fields, drawn by the pack and run in Chrome.

The page loads daisyUI and django-tomselect's own files, and not the package's
stylesheet, as a project that installs both packages would.
"""

import pytest
from django.urls import reverse
from playwright.sync_api import expect

from tests.vocabularies import load_vocabularies

pytestmark = pytest.mark.e2e

SINGLE = ["rock", "keywords_0"]
CONTROLS = ["rock", "rocks", "keywords_0", "keywords_1"]
WRAPPER = "#id_{} + .ts-wrapper"
# Whether the middle of the first option is the option itself, so a click there
# picks it and lands on nothing drawn over it or clipped away.
FIRST_OPTION_IS_ON_TOP = """
(id) => {
  const option = document.querySelector(`#${id}-ts-dropdown .option`);
  const box = option.getBoundingClientRect();
  const found = document.elementFromPoint(
    box.left + box.width / 2, box.top + box.height / 2
  );
  return found !== null && option.contains(found);
}
"""
CARETS = """
(control) => [
  getComputedStyle(control.parentElement).backgroundImage !== "none",
  getComputedStyle(control).backgroundImage !== "none",
  !["none", "normal"].includes(getComputedStyle(control, "::after").content),
].filter(Boolean).length
"""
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


@pytest.fixture
def page_errors(page):
    """The errors the page raises, as they arrive."""
    errors = []
    page.on("pageerror", lambda error: errors.append(error))
    return errors


@pytest.fixture
def vocabularies_page(page, page_errors, live_server, transactional_db):
    """Open the page of concept fields, bound to a box in error when asked."""
    load_vocabularies()

    def open_page(query=""):
        page.goto(f"{live_server.url}{reverse('vocabularies-page')}{query}")
        page.wait_for_load_state("load")
        expect(page.locator(".ts-wrapper")).to_have_count(len(CONTROLS))
        return page

    return open_page


class TestTheList:
    @pytest.mark.parametrize("name", CONTROLS)
    def test_each_control_opens_a_list_whose_options_can_be_clicked(
        self, vocabularies_page, page_errors, name
    ):
        page = vocabularies_page()

        page.locator(f"{WRAPPER.format(name)} .ts-control").click()
        expect(page.locator(f"#id_{name}-ts-dropdown .option").first).to_be_visible()

        assert page.evaluate(FIRST_OPTION_IS_ON_TOP, f"id_{name}")
        page.locator(f"#id_{name}-ts-dropdown .option").first.click()
        assert page.locator(f"#id_{name}").evaluate("(select) => select.value")
        assert page_errors == []


class TestTheBox:
    @pytest.mark.parametrize("name", SINGLE)
    def test_a_control_that_takes_one_concept_draws_one_caret(
        self, vocabularies_page, name
    ):
        page = vocabularies_page()

        control = page.locator(f"{WRAPPER.format(name)} .ts-control")

        assert control.evaluate(CARETS) == 1

    def test_the_line_announcing_a_choice_is_hidden(self, vocabularies_page):
        page = vocabularies_page()
        page.locator(f"{WRAPPER.format('rock')} .ts-control").click()
        page.locator("#id_rock-ts-dropdown .option").first.click()

        status = page.locator("#rock_sr_status")

        expect(status).not_to_be_empty()
        assert status.evaluate("(line) => line.getBoundingClientRect().width") <= 1
        assert status.evaluate("(line) => getComputedStyle(line).clipPath") == (
            "inset(50%)"
        )

    def test_a_box_in_error_is_drawn_in_daisyuis_error_colour(
        self, vocabularies_page
    ):
        page = vocabularies_page("?invalid")
        error = page.evaluate(ERROR_COLOUR)

        failed = page.locator(WRAPPER.format("keywords_0"))
        passed = page.locator(WRAPPER.format("keywords_1"))

        assert failed.evaluate("(box) => getComputedStyle(box).borderTopColor") == error
        assert passed.evaluate("(box) => getComputedStyle(box).borderTopColor") != error
