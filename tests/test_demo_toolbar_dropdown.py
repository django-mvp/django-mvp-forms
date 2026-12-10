"""The toolbar dropdown's demo: the three routes and the list the filters narrow."""

from bs4 import BeautifulSoup

from demo.examples.layout_objects.toolbar_dropdown import (
    SITES,
    SiteToolbarForm,
    filter_sites,
)

EXAMPLE = "/examples/toolbar-dropdown/"
CHOSEN = "/examples/toolbar-dropdown-chosen/"
ERROR = "/examples/toolbar-dropdown-error/"


def draw(client, address):
    """Return the parsed page at an address, which must answer 200."""
    response = client.get(address)
    assert response.status_code == 200
    return BeautifulSoup(response.content, "html.parser")


class TestRoutes:
    def test_nothing_chosen_marks_no_button(self, client, db) -> None:
        soup = draw(client, EXAMPLE)

        assert len(soup.select("button.btn[popovertarget]")) == 5
        assert not soup.select(".toolbar-dropdown-chosen")
        assert not soup.select("[aria-invalid]")

    def test_four_filters_chosen_mark_four_buttons(self, client, db) -> None:
        soup = draw(client, CHOSEN)

        assert len(soup.select("button.toolbar-dropdown-chosen")) == 4
        assert not soup.select("[aria-invalid]")

    def test_a_range_ending_before_it_starts_marks_its_button(self, client, db) -> None:
        soup = draw(client, ERROR)

        marked = soup.select("button[aria-invalid=true]")
        assert len(marked) == 1
        assert not soup.select("button.toolbar-dropdown-chosen")

    def test_the_query_string_wins_over_the_preset(self, client, db) -> None:
        soup = draw(client, CHOSEN + "?status=draft")

        assert len(soup.select("button.toolbar-dropdown-chosen")) == 1


class TestFilterSites:
    def test_an_unbound_form_lets_every_site_through_by_name(self) -> None:
        sites = filter_sites(SiteToolbarForm())

        assert len(sites) == len(SITES)
        assert [s["name"] for s in sites] == sorted(s["name"] for s in sites)

    def test_every_filter_narrows_the_list(self) -> None:
        form = SiteToolbarForm(
            {
                "category": ["wells"],
                "country": "DE",
                "status": "published",
                "measured_after": "2022-01-01",
            }
        )

        assert [s["name"] for s in filter_sites(form)] == ["Groß Schönebeck E"]

    def test_an_invalid_form_lets_every_site_through(self) -> None:
        form = SiteToolbarForm(
            {"measured_after": "2025-01-01", "measured_before": "2024-01-01"}
        )

        assert len(filter_sites(form)) == len(SITES)
