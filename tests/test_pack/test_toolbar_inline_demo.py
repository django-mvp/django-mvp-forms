"""The toolbar row's demo: fields drawn in the row beside the dropdown buttons."""

from bs4 import BeautifulSoup

from demo.examples.layout_objects.toolbar_dropdown import SITES, filter_sites
from demo.examples.layout_objects.toolbar_inline import SiteInlineForm

EXAMPLE = "/examples/toolbar-inline/"
CHOSEN = "/examples/toolbar-inline-chosen/"
ERROR = "/examples/toolbar-inline-error/"


def draw(client, address):
    """Return the parsed page at an address, which must answer 200."""
    response = client.get(address)
    assert response.status_code == 200
    return BeautifulSoup(response.content, "html.parser")


def row(soup):
    (element,) = soup.select(".mvp-toolbar-inline")
    return element


class TestRoutes:
    def test_the_row_holds_the_status_and_the_toggle_beside_two_buttons(
        self, client, db
    ) -> None:
        soup = draw(client, EXAMPLE)

        assert len(soup.select("button.btn[popovertarget]")) == 2
        assert row(soup).find("select", attrs={"name": "status"}) is not None
        assert row(soup).find("input", attrs={"name": "deep_only"}) is not None
        assert soup.find(id="id_deep_only_helptext") is None
        assert not soup.select("[aria-invalid]")

    def test_the_chosen_route_sets_the_row_and_one_button(self, client, db) -> None:
        soup = draw(client, CHOSEN)

        assert row(soup).find("option", selected=True)["value"] == "published"
        assert row(soup).find("input", attrs={"name": "deep_only"}).has_attr("checked")
        assert len(soup.select("button.toolbar-dropdown-chosen")) == 1

    def test_a_status_the_form_lacks_marks_the_field_in_the_row(
        self, client, db
    ) -> None:
        soup = draw(client, ERROR)

        assert row(soup).find(id="id_status")["aria-invalid"] == "true"
        assert row(soup).find(id="id_status_error") is not None
        assert len(draw(client, ERROR).select("tbody tr")) == len(SITES)


class TestTheToggle:
    def test_it_keeps_only_the_sites_measured_below_two_kilometres(self) -> None:
        sites = filter_sites(SiteInlineForm({"deep_only": "on"}))

        assert sites
        assert all(site["depth"] > 2000 for site in sites)
        assert len(sites) < len(SITES)
