"""The layout object that draws fields in a toolbar row itself."""

import pytest
from crispy_forms.layout import Div, Field

from mvp_forms.layout import ToolbarDropdown, ToolbarInline, ToolbarItem
from mvp_forms.modifiers import Choice, FormChoices, InvalidChoice
from tests.forms import ToolbarInlineForm


def draw_form(draw, *layout, data=None, **options):
    form = ToolbarInlineForm(data, layout=layout, **options)
    return draw("{% crispy form %}", form=form), form


def row(soup):
    (element,) = soup.select(".mvp-toolbar-inline")
    return element


class TestWhatItDraws:
    def test_the_fields_are_drawn_in_one_row_in_order(self, draw):
        soup, _ = draw_form(draw, ToolbarInline("name", "status", "verified"))

        controls = row(soup).find_all(["input", "select"])
        assert [control["name"] for control in controls] == [
            "name",
            "status",
            "verified",
        ]

    def test_fields_inside_a_layout_object_it_holds_are_drawn(self, draw):
        soup, _ = draw_form(draw, ToolbarInline(Div("status", "name")))

        assert row(soup).find("select", id="id_status") is not None
        assert row(soup).find("input", id="id_name") is not None

    def test_no_label_is_drawn_above_a_field(self, draw):
        soup, _ = draw_form(draw, ToolbarInline("name", "status"))

        assert row(soup).find("label", attrs={"for": "id_name"}) is None
        assert row(soup).find("label", attrs={"for": "id_status"}) is None

    def test_the_label_stays_the_controls_accessible_name(self, draw):
        soup, form = draw_form(draw, ToolbarInline("name", "status"))

        assert row(soup).find(id="id_name")["aria-label"] == form["name"].label
        assert row(soup).find(id="id_status")["aria-label"] == form["status"].label

    def test_a_text_input_with_no_placeholder_shows_its_label_as_one(self, draw):
        soup, form = draw_form(draw, ToolbarInline("name"))

        assert row(soup).find(id="id_name")["placeholder"] == form["name"].label

    def test_a_checkbox_keeps_its_label_beside_it(self, draw):
        soup, form = draw_form(draw, ToolbarInline("verified"))

        label = row(soup).find("label", attrs={"for": "id_verified"})
        assert label is not None
        assert label.find("input", id="id_verified") is not None
        assert label.get_text(strip=True) == form["verified"].label

    def test_help_text_is_never_drawn(self, draw):
        soup, form = draw_form(draw, ToolbarInline("name", "depth"))

        assert form["name"].help_text not in row(soup).get_text()
        assert soup.find(id="id_name_helptext") is None
        assert not row(soup).find(id="id_name").has_attr("aria-describedby")

    def test_help_text_is_drawn_for_the_same_field_outside_the_row(self, draw):
        soup, form = draw_form(draw, "name")

        assert soup.find(id="id_name_helptext") is not None

    def test_it_draws_only_the_fields_the_form_has(self, draw):
        soup, _ = draw_form(draw, ToolbarInline("missing", "status"))

        assert [control["name"] for control in row(soup).find_all("select")] == [
            "status"
        ]

    def test_holding_none_of_the_forms_fields_draws_nothing(self, draw):
        soup, _ = draw_form(draw, ToolbarInline("missing"))

        assert soup.select(".mvp-toolbar-inline") == []

    def test_holding_no_field_raises_when_it_is_constructed(self):
        with pytest.raises(ValueError, match="field"):
            ToolbarInline()


class TestWhatIsInError:
    def test_a_field_in_error_is_marked_and_shows_its_message(self, draw):
        soup, form = draw_form(draw, ToolbarInline("depth"), data={"depth": "500"})

        control = row(soup).find(id="id_depth")
        assert control["aria-invalid"] == "true"
        assert "input-error" in control["class"]
        error = row(soup).find(id="id_depth_error")
        assert error.get_text(strip=True) == form.errors["depth"][0]

    def test_the_error_alone_describes_a_field_whose_help_is_hidden(self, draw):
        soup, _ = draw_form(draw, ToolbarInline("depth"), data={"depth": "500"})

        assert row(soup).find(id="id_depth")["aria-describedby"] == "id_depth_error"

    def test_a_valid_field_is_not_marked_invalid(self, draw):
        soup, _ = draw_form(draw, ToolbarInline("depth"), data={"depth": "50"})

        assert not row(soup).find(id="id_depth").has_attr("aria-invalid")


class TestItsSize:
    def test_the_size_it_states_is_the_fields(self, draw):
        soup, _ = draw_form(draw, ToolbarInline("name", "status", size="sm"))

        assert "input-sm" in row(soup).find(id="id_name")["class"]
        assert "select-sm" in row(soup).find(id="id_status").parent["class"]

    def test_the_size_of_a_choice_around_it_is_the_fields(self, draw):
        soup, _ = draw_form(draw, Choice(ToolbarInline("name"), size="lg"))

        assert "input-lg" in row(soup).find(id="id_name")["class"]

    def test_the_size_stated_for_the_form_is_the_fields(self, draw):
        form = ToolbarInlineForm(layout=[ToolbarInline("name")])
        form.helper.daisyui = FormChoices(size="xl")

        soup = draw("{% crispy form %}", form=form)

        assert "input-xl" in row(soup).find(id="id_name")["class"]

    def test_a_row_sized_like_a_dropdown_beside_it_shares_its_size(self, draw):
        soup, _ = draw_form(
            draw,
            Choice(ToolbarDropdown("category"), ToolbarInline("name"), size="sm"),
        )

        assert "btn-sm" in soup.find("button", attrs={"popovertarget": True})["class"]
        assert "input-sm" in row(soup).find(id="id_name")["class"]

    def test_a_size_daisyui_lacks_raises_when_it_is_constructed(self):
        with pytest.raises(InvalidChoice, match="giant"):
            ToolbarInline("status", size="giant")


class TestItsMarkup:
    def test_the_row_takes_the_id_the_classes_and_the_attributes(self, draw):
        soup, _ = draw_form(
            draw,
            ToolbarInline(
                "status", css_id="quick", css_class="ms-auto", data_role="filters"
            ),
        )

        element = row(soup)
        assert element["id"] == "quick"
        assert "ms-auto" in element["class"]
        assert element["data-role"] == "filters"

    def test_a_wrapper_class_a_field_states_is_kept(self, draw):
        soup, _ = draw_form(draw, ToolbarInline(Field("name", wrapper_class="grow")))

        assert "grow" in row(soup).find(id="div_id_name")["class"]

    def test_a_host_projects_template_at_its_path_draws_it(self, draw, replace):
        with replace({"daisyui/layout/toolbar_inline.html": '<p id="host"></p>'}):
            soup, _ = draw_form(draw, ToolbarInline("status"))

        assert soup.find(id="host") is not None
        assert soup.select(".mvp-toolbar-inline") == []

    def test_a_template_it_is_given_draws_it(self, draw, replace):
        with replace({"host/own.html": '<p id="own">{{ id }}</p>'}):
            soup, _ = draw_form(draw, ToolbarInline("status", template="host/own.html"))

        assert soup.find(id="own") is not None


class TestTheFieldsItHolds:
    @pytest.mark.parametrize("kind", [ToolbarDropdown, ToolbarInline])
    def test_both_toolbar_objects_name_the_fields_they_hold_in_order(self, kind):
        form = ToolbarInlineForm()

        item = kind(Div("status", Field("name")), "missing", "verified")

        assert isinstance(item, ToolbarItem)
        assert item.held_names(form) == ["status", "name", "verified"]

    def test_a_page_reads_which_fields_a_layout_puts_in_the_toolbar(self):
        form = ToolbarInlineForm(
            layout=[
                Div("name"),
                ToolbarDropdown("category"),
                ToolbarInline("status", "verified"),
            ]
        )

        toolbar = set()
        for item in form.helper.layout:
            if isinstance(item, ToolbarItem):
                toolbar.update(item.held_names(form))

        assert toolbar == {"category", "status", "verified"}
        assert set(form.fields) - toolbar == {"period", "depth", "name"}
