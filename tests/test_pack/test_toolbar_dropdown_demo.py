"""The toolbar dropdown's demo: the three routes and the list the filters narrow."""

import re

import pytest
from bs4 import BeautifulSoup

from demo.examples.layout_objects.toolbar_dropdown import (
    SITES,
    SiteToolbarForm,
    filter_sites,
)

EXAMPLE = "/examples/toolbar-dropdown/"
CHOSEN = "/examples/toolbar-dropdown-chosen/"
COMPONENT = "/examples/toolbar-dropdown-component/"
ERROR = "/examples/toolbar-dropdown-error/"


def draw(client, address):
    """Return the parsed page at an address, which must answer 200."""
    response = client.get(address)
    assert response.status_code == 200
    return BeautifulSoup(response.content, "html.parser")


def numbers(element):
    """Return the runs of digits an element's text holds, in order."""
    return re.findall(r"\d+", element.get_text())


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

    def test_the_list_holds_a_row_for_every_site_the_filters_let_through(
        self, client, db
    ) -> None:
        assert len(draw(client, EXAMPLE).select("tbody tr")) == len(SITES)
        assert len(draw(client, EXAMPLE + "?status=draft").select("tbody tr")) == 3
        assert len(draw(client, ERROR).select("tbody tr")) == len(SITES)

    def test_the_component_page_draws_three_buttons_and_a_count_of_the_sites(
        self, client, db
    ) -> None:
        soup = draw(client, COMPONENT)
        narrowed = draw(client, COMPONENT + "?status=draft")

        assert len(soup.select("button.btn[popovertarget]")) == 3
        total = str(len(SITES))
        assert numbers(soup.select_one("[role=status]")) == [total, total]
        assert not soup.select("button.toolbar-dropdown-chosen")
        assert len(narrowed.select("button.toolbar-dropdown-chosen")) == 1
        assert numbers(narrowed.select_one("[role=status]")) == ["3", total]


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

    @pytest.mark.parametrize(
        "data, count",
        [
            ({"q": "probe"}, 4),
            ({"depth_0": "4445"}, 3),
            ({"depth_1": "120"}, 2),
            ({"depth_0": "100", "depth_1": "300"}, 3),
            ({"measured_after": "2024-12-01"}, 5),
            ({"measured_before": "2021-09-14"}, 2),
        ],
    )
    def test_each_filter_narrows_the_list_alone_and_keeps_its_own_limit(
        self, data, count
    ) -> None:
        form = SiteToolbarForm(data)

        assert len(filter_sites(form)) == count

    def test_a_range_that_starts_and_ends_on_one_day_is_valid(self) -> None:
        form = SiteToolbarForm(
            {"measured_after": "2024-01-01", "measured_before": "2024-01-01"}
        )

        assert form.is_valid()

    def test_a_bound_form_keeps_the_sites_in_name_order(self) -> None:
        sites = filter_sites(SiteToolbarForm({"status": "published"}))

        assert [s["name"] for s in sites] == sorted(s["name"] for s in sites)
        assert len(sites) > 1

    def test_an_invalid_form_lets_every_site_through(self) -> None:
        form = SiteToolbarForm(
            {"measured_after": "2025-01-01", "measured_before": "2024-01-01"}
        )

        assert len(filter_sites(form)) == len(SITES)
