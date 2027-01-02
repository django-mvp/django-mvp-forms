"""An automated accessibility check over the demo's examples, run in Chrome.

axe-core is injected into each example page Playwright opens. It comes from the
axe-playwright-python development dependency, so the package gains no runtime
dependency. Each test runs only the rules that decide what it names.
"""

import re
from pathlib import Path

import axe_playwright_python
import pytest

from demo.examples.urls import urlpatterns as example_urlpatterns

pytestmark = pytest.mark.e2e

AXE = Path(axe_playwright_python.__file__).parent / "axe.min.js"
EXAMPLES = sorted(f"/examples/{pattern.pattern}" for pattern in example_urlpatterns)
LABELLED = ["label", "select-name", "aria-input-field-name", "aria-toggle-field-name"]
NAMED = [*LABELLED, "input-button-name", "button-name", "aria-command-name"]
DESCRIBED = ["aria-valid-attr-value", "aria-valid-attr"]
UNIQUE = ["duplicate-id-aria"]
# Each draws a Tom Select control, which leaves the select it replaces with no
# name: https://github.com/django-mvp/django-mvp-forms/issues/383
UNNAMED_TOM_SELECT = {
    "/examples/accordion-list/",
    "/examples/countries/",
    "/examples/countries/first/",
    "/examples/timezone/",
    "/examples/tom-select/",
    "/examples/tom-select-beside/",
    "/examples/tom-select-counted/",
    "/examples/tom-select-open-list/",
    "/examples/tom-select-open-list-fill/",
    "/examples/tom-select-rows/",
}
# Every element holding an error is named by the aria-describedby of an element
# the error belongs to: a field's error by its input, a row's by its inputs.
UNOWNED_ERRORS = """
() => {
  const named = new Set();
  for (const element of document.querySelectorAll("[aria-describedby]")) {
    for (const id of element.getAttribute("aria-describedby").split(/\\s+/)) {
      named.add(id);
    }
  }
  return [...document.querySelectorAll("[id$='_error'], [id$='_errors']")]
    .map((element) => element.id)
    .filter((id) => !named.has(id));
}
"""


@pytest.fixture
def checked(page, live_server, transactional_db):
    """Open an example with no request leaving the test server, and run axe on it."""
    page.route(re.compile(r"^https://"), lambda route: route.abort())

    def check(address, rules, data=None):
        page.goto(f"{live_server.url}{address}", wait_until="load")
        if data is not None:
            page.locator("form [type=submit]").first.click()
            page.wait_for_load_state("load")
        page.add_script_tag(path=str(AXE))
        found = page.evaluate(
            "(rules) => axe.run(document, {runOnly: {type: 'rule', values: rules}})"
            ".then((result) => result.violations.map((violation) => ["
            "violation.id, violation.nodes.map((node) => node.target.join(' '))]))",
            rules,
        )
        return dict(found)

    return check


class TestStandardFields:
    def test_no_label_or_description_is_missing_and_no_id_is_repeated(
        self, checked
    ) -> None:
        for address in (
            "/examples/standard-fields/",
            "/examples/standard-fields-sent/",
        ):
            assert checked(address, [*LABELLED, *DESCRIBED, *UNIQUE]) == {}


def marked(address):
    """Return the example's address, marked as failing when issue 383 applies to it."""
    if address not in UNNAMED_TOM_SELECT:
        return address
    reason = "https://github.com/django-mvp/django-mvp-forms/issues/383"
    return pytest.param(address, marks=pytest.mark.xfail(reason=reason, strict=True))


class TestEveryExample:
    @pytest.mark.parametrize("address", [marked(address) for address in EXAMPLES])
    def test_every_input_and_button_is_named(self, checked, address) -> None:
        assert checked(address, NAMED) == {}


class TestFormsets:
    @pytest.mark.parametrize(
        "address",
        ["/examples/formset-stacked-errors/", "/examples/formset-table-errors/"],
    )
    def test_no_input_is_nameless_and_every_error_has_an_owner(
        self, checked, page, address
    ) -> None:
        assert checked(address, [*NAMED, *DESCRIBED]) == {}
        assert page.evaluate(UNOWNED_ERRORS) == []
