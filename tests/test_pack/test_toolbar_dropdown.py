"""The layout object that draws fields behind a button the person opens."""

import pytest
from crispy_forms.layout import Div, Field
from django import forms
from django.http import QueryDict
from django.template import Context, Template

from mvp_forms.layout import ToolbarDropdown, values_chosen
from mvp_forms.modifiers import Choice, FormChoices, InvalidChoice
from tests.forms import StructureForm, ToolbarForm

STYLESHEET = "toolbar-dropdown.css"


def draw_form(draw, *layout, data=None, initial=None, prefix=None, **options):
    form = ToolbarForm(data, initial=initial, prefix=prefix, layout=layout, **options)
    return draw("{% crispy form %}", form=form), form


def panels(soup):
    return soup.find_all(attrs={"popover": True})


def opener(soup, panel):
    return soup.find("button", attrs={"popovertarget": panel["id"]})


def stylesheet_links(soup):
    return soup.find_all("link", href=lambda href: href and STYLESHEET in href)


def bound_field(field, value):
    form = type("OneField", (forms.Form,), {"one": field})(initial={"one": value})
    return form["one"]


class TestWhatItDraws:
    def test_the_field_is_drawn_in_a_panel_the_button_opens(self, draw):
        soup, form = draw_form(draw, ToolbarDropdown("status"))

        (panel,) = panels(soup)
        button = opener(soup, panel)
        assert button["type"] == "button"
        assert panel.find("select", id="id_status") is not None
        assert button.find("span").get_text(strip=True) == form["status"].label

    def test_two_fields_with_a_label_make_one_button_and_one_panel(self, draw):
        soup, _ = draw_form(
            draw,
            ToolbarDropdown(Field("status"), "category", label="Narrow it"),
        )

        (panel,) = panels(soup)
        assert len(soup.find_all("button", attrs={"popovertarget": True})) == 1
        assert opener(soup, panel).find("span").get_text(strip=True) == "Narrow it"
        assert panel["aria-label"] == "Narrow it"
        assert panel.find("select", id="id_status") is not None
        assert panel.find("select", id="id_category") is not None

    def test_fields_inside_a_layout_object_it_holds_are_found(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown(Div("status", "category")))

        (panel,) = panels(soup)
        assert panel.find("select", id="id_status") is not None
        assert panel.find("select", id="id_category") is not None

    def test_labels_show_in_the_panel_when_the_form_hides_them(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown("status"), show_labels=False)

        (panel,) = panels(soup)
        assert panel.find("label", attrs={"for": "id_status"}) is not None

    def test_the_panel_ends_in_a_clear_button_and_a_submit_button(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown("status"))

        (panel,) = panels(soup)
        foot = panel.find_all("button")
        assert [button["type"] for button in foot] == ["button", "submit"]
        assert all(button.get_text(strip=True) for button in foot)

    def test_a_panel_of_several_fields_has_a_title_a_single_field_lacks(self, draw):
        several, _ = draw_form(draw, ToolbarDropdown("status", "category"))
        single, _ = draw_form(draw, ToolbarDropdown("status"))

        panel = panels(several)[0]
        title = panel.find("h2", id=f"{panel['id']}-title")
        assert title is not None
        assert title.get_text(strip=True)
        assert panels(single)[0].find("h2") is None

    def test_it_holds_nothing_the_form_lacks_and_draws_what_it_has(self, draw):
        soup, form = draw_form(draw, ToolbarDropdown("missing", "status"))

        (panel,) = panels(soup)
        assert (
            opener(soup, panel).find("span").get_text(strip=True)
            == form["status"].label
        )
        assert panel.find("select", id="id_status") is not None

    def test_a_dropdown_holding_none_of_the_forms_fields_draws_nothing(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown("missing"))

        assert panels(soup) == []
        assert soup.find("button", attrs={"popovertarget": True}) is None
        assert stylesheet_links(soup) == []


class TestApplyOnChange:
    def test_a_panel_listens_for_a_choice_only_when_asked_to(self, draw):
        soup, _ = draw_form(
            draw,
            ToolbarDropdown("status", apply_on_change=True),
            ToolbarDropdown("category"),
        )

        listening, plain = panels(soup)
        assert listening.has_attr("data-mvp-apply-on-change")
        assert not plain.has_attr("data-mvp-apply-on-change")

    def test_it_is_off_by_default(self):
        assert ToolbarDropdown("status").apply_on_change is False


class TestItsSize:
    def test_the_size_it_states_is_the_buttons(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown("status", size="sm"))

        assert "btn-sm" in opener(soup, panels(soup)[0])["class"]

    def test_the_size_of_a_choice_around_it_is_the_buttons(self, draw):
        soup, _ = draw_form(draw, Choice(ToolbarDropdown("status"), size="lg"))

        assert "btn-lg" in opener(soup, panels(soup)[0])["class"]

    def test_the_size_it_states_wins_over_a_choice_around_it(self, draw):
        soup, _ = draw_form(
            draw, Choice(ToolbarDropdown("status", size="xs"), size="lg")
        )

        classes = opener(soup, panels(soup)[0])["class"]
        assert "btn-xs" in classes
        assert "btn-lg" not in classes

    def test_the_size_stated_for_the_form_is_the_buttons(self, draw):
        form = ToolbarForm(layout=[ToolbarDropdown("status")])
        form.helper.daisyui = FormChoices(size="xl")

        soup = draw("{% crispy form %}", form=form)

        assert "btn-xl" in opener(soup, panels(soup)[0])["class"]

    def test_a_choice_inside_reaches_the_fields_in_the_panel(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown(Choice("status", size="lg")))

        select = panels(soup)[0].find("select", id="id_status")
        assert "select-lg" in select["class"]

    def test_a_size_daisyui_lacks_raises_when_it_is_constructed(self):
        with pytest.raises(InvalidChoice, match="giant"):
            ToolbarDropdown("status", size="giant")

    def test_a_size_daisyui_lacks_raises_when_it_is_drawn(self, draw):
        form = ToolbarForm(layout=[ToolbarDropdown("status")])
        form.helper.daisyui = FormChoices(size="giant")

        with pytest.raises(InvalidChoice, match="giant"):
            draw("{% crispy form %}", form=form)


class TestItsAlignment:
    def test_the_end_alignment_marks_the_panel(self, draw):
        start, _ = draw_form(draw, ToolbarDropdown("status"))
        end, _ = draw_form(draw, ToolbarDropdown("status", align="end"))

        assert panels(start)[0]["class"] != panels(end)[0]["class"]
        assert (
            panels(start)[0]["class"]
            == panels(draw_form(draw, ToolbarDropdown("status", align="start"))[0])[0][
                "class"
            ]
        )

    def test_another_alignment_raises_naming_it(self):
        with pytest.raises(ValueError, match="middle"):
            ToolbarDropdown("status", align="middle")

    def test_holding_no_field_raises_when_it_is_constructed(self):
        with pytest.raises(ValueError, match="field"):
            ToolbarDropdown()


class TestItsMarkup:
    def test_the_panel_takes_the_id_and_the_element_around_it_the_rest(self, draw):
        soup, _ = draw_form(
            draw,
            ToolbarDropdown(
                "status", css_id="narrow", css_class="extra", data_role="filter"
            ),
        )

        (panel,) = panels(soup)
        around = opener(soup, panel).parent
        assert panel["id"] == "narrow"
        assert "extra" in around["class"]
        assert around["data-role"] == "filter"
        assert panel.parent is around

    def test_the_panel_id_is_built_from_the_first_field(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown("category", "status"))

        assert panels(soup)[0]["id"] == "category-dropdown"

    def test_the_panel_id_carries_the_prefix_so_two_forms_never_share_one(self, draw):
        first, _ = draw_form(draw, ToolbarDropdown("status"), prefix="one")
        second, _ = draw_form(draw, ToolbarDropdown("status"), prefix="two")

        assert panels(first)[0]["id"] == "one-status-dropdown"
        assert panels(second)[0]["id"] == "two-status-dropdown"

    def test_the_button_names_the_panel_it_opens(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown("status"))

        (panel,) = panels(soup)
        assert opener(soup, panel)["id"] == f"{panel['id']}-button"

    def test_a_host_projects_template_at_its_path_draws_it(self, draw, replace):
        with replace(
            {"daisyui/layout/toolbar_dropdown.html": '<p id="host">{{ label }}</p>'}
        ):
            soup, _ = draw_form(draw, ToolbarDropdown("status"))

        assert soup.find(id="host") is not None
        assert panels(soup) == []

    def test_a_template_it_is_given_draws_it(self, draw, replace):
        with replace({"host/own.html": '<p id="own">{{ id }}</p>'}):
            soup, _ = draw_form(
                draw, ToolbarDropdown("status", template="host/own.html")
            )

        assert soup.find(id="own") is not None


class TestWhatIsSet:
    def test_a_value_chosen_sets_the_button(self, draw):
        soup, _ = draw_form(
            draw, ToolbarDropdown("status"), data=QueryDict("status=draft")
        )

        button = opener(soup, panels(soup)[0])
        assert "mvp-toolbar-dropdown-chosen" in button["class"]
        assert "toolbar-dropdown-chosen" in button["class"]
        assert "btn-active" in button["class"]
        assert button.parent.find(class_="status-primary") is not None

    def test_nothing_chosen_leaves_the_button_unmarked(self, draw):
        soup, _ = draw_form(draw, ToolbarDropdown("status"), data=QueryDict("status="))

        button = opener(soup, panels(soup)[0])
        assert "mvp-toolbar-dropdown-chosen" not in button["class"]
        assert "toolbar-dropdown-chosen" not in button["class"]
        assert "btn-active" not in button["class"]
        assert button.parent.find(class_="indicator-item") is None
        assert button.find(class_="sr-only") is None

    def test_the_value_an_unbound_form_draws_with_sets_it(self, draw):
        soup, _ = draw_form(
            draw, ToolbarDropdown("status"), initial={"status": "draft"}
        )

        assert "toolbar-dropdown-chosen" in opener(soup, panels(soup)[0])["class"]

    @pytest.mark.parametrize(
        "query, count", [("category=mines", 1), ("category=mines&category=wells", 2)]
    )
    def test_the_words_read_to_a_screen_reader_name_how_many_are_chosen(
        self, draw, query, count
    ):
        soup, _ = draw_form(draw, ToolbarDropdown("category"), data=QueryDict(query))

        words = opener(soup, panels(soup)[0]).find(class_="sr-only")
        assert str(count) in words.get_text()

    def test_the_count_adds_up_across_the_fields_it_holds(self, draw):
        soup, _ = draw_form(
            draw,
            ToolbarDropdown("status", "category"),
            data=QueryDict("status=draft&category=mines&category=wells"),
        )

        words = opener(soup, panels(soup)[0]).find(class_="sr-only")
        assert "3" in words.get_text()

    def test_an_error_has_words_for_a_screen_reader_and_no_count(self, draw):
        soup, _ = draw_form(
            draw,
            ToolbarDropdown("depth"),
            data=QueryDict("depth=900"),
        )

        words = opener(soup, panels(soup)[0]).find(class_="sr-only")
        assert words.get_text(strip=True)
        assert not any(character.isdigit() for character in words.get_text())


class TestWhatIsInError:
    def draw_in_error(self, draw, *layout):
        return draw_form(draw, *layout, data=QueryDict("depth=900&status=draft"))

    def test_a_field_in_error_marks_the_button_and_the_dot(self, draw):
        soup, _ = self.draw_in_error(draw, ToolbarDropdown("depth"))

        button = opener(soup, panels(soup)[0])
        assert "btn-error" in button["class"]
        assert button["aria-invalid"] == "true"
        assert button.parent.find(class_="status-error") is not None

    def test_the_error_state_never_shows_the_set_state(self, draw):
        soup, _ = self.draw_in_error(draw, ToolbarDropdown("depth", "status"))

        button = opener(soup, panels(soup)[0])
        assert "mvp-toolbar-dropdown-chosen" not in button["class"]
        assert "toolbar-dropdown-chosen" not in button["class"]
        assert "btn-active" not in button["class"]
        assert button.parent.find(class_="status-primary") is None

    def test_a_dropdown_with_no_error_is_not_marked_invalid(self, draw):
        soup, _ = self.draw_in_error(draw, ToolbarDropdown("status"))

        button = opener(soup, panels(soup)[0])
        assert not button.has_attr("aria-invalid")
        assert "btn-error" not in button["class"]


class TestValuesChosen:
    @pytest.mark.parametrize(
        "field, value, count",
        [
            (forms.ChoiceField(choices=[("", "Any"), ("a", "A")]), "", 0),
            (forms.ChoiceField(choices=[("", "Any"), ("a", "A")]), "a", 1),
            (forms.MultipleChoiceField(choices=[("a", "A"), ("b", "B")]), [], 0),
            (
                forms.MultipleChoiceField(choices=[("a", "A"), ("b", "B")]),
                ["a", "b"],
                2,
            ),
            (forms.MultipleChoiceField(choices=[("a", "A"), ("b", "B")]), ["a", ""], 1),
            (forms.MultipleChoiceField(choices=[("mines", "M")]), "mines", 1),
            (forms.MultipleChoiceField(choices=[("mines", "M")]), "", 0),
            (forms.SplitDateTimeField(), ["", ""], 0),
            (forms.SplitDateTimeField(), ["2026-01-01", ""], 1),
            (forms.SplitDateTimeField(), ["", "10:00"], 1),
            (forms.SplitDateTimeField(), ["2026-01-01", "10:00"], 1),
            (forms.IntegerField(), slice(None, None), 0),
            (forms.IntegerField(), slice(None, 5), 1),
            (forms.IntegerField(), slice(3, None), 1),
            (forms.IntegerField(), slice(3, 5), 1),
            (forms.BooleanField(), False, 0),
            (forms.BooleanField(), True, 1),
            (forms.NullBooleanField(), False, 1),
            (forms.NullBooleanField(), True, 1),
            (forms.NullBooleanField(), None, 0),
            (forms.IntegerField(), 0, 1),
            (forms.CharField(), "", 0),
            (forms.CharField(), None, 0),
            (forms.CharField(), "text", 1),
        ],
    )
    def test_it_counts_each_kind_of_value_once_as_the_form_will_send_it(
        self, field, value, count
    ):
        assert values_chosen(bound_field(field, value)) == count

    def test_a_value_from_the_request_counts_as_one_from_the_initial_value_does(self):
        form = ToolbarForm(QueryDict("category=mines&category=wells&depth=0"))

        assert values_chosen(form["category"]) == 2
        assert values_chosen(form["depth"]) == 1


class TestTheStylesheet:
    def test_two_dropdowns_on_one_page_write_one_link_after_the_first(self, draw):
        soup, _ = draw_form(
            draw, ToolbarDropdown("status"), ToolbarDropdown("category")
        )

        (link,) = stylesheet_links(soup)
        first, second = panels(soup)
        assert link.find_previous(attrs={"popover": True}) is first
        assert link.find_next(attrs={"popover": True}) is second

    def test_two_forms_in_one_render_write_one_link(self, draw):
        soup = draw(
            "{% crispy one %}{% crispy two %}",
            one=ToolbarForm(layout=[ToolbarDropdown("status")], prefix="one"),
            two=ToolbarForm(layout=[ToolbarDropdown("status")], prefix="two"),
        )

        assert len(panels(soup)) == 2
        assert len(stylesheet_links(soup)) == 1

    def test_templates_rendered_inside_the_page_share_one_link(self, parse):
        inner = Template("{% load crispy_forms_tags %}{% crispy form %}")
        context = Context(
            {"form": ToolbarForm(layout=[ToolbarDropdown("status")]), "csrf_token": "x"}
        )

        with context.render_context.push_state(Template("")):
            html = inner.render(context) + inner.render(context)

        soup = parse(html)
        assert len(panels(soup)) == 2
        assert len(stylesheet_links(soup)) == 1

    def test_each_render_of_a_page_writes_its_own_link(self, draw):
        first, _ = draw_form(draw, ToolbarDropdown("status"))
        second, _ = draw_form(draw, ToolbarDropdown("status"))

        assert len(stylesheet_links(first)) == len(stylesheet_links(second)) == 1

    def test_a_page_with_no_dropdown_gets_no_link(self, draw):
        soup = draw("{% crispy form %}", form=StructureForm(layout=["first"]))

        assert stylesheet_links(soup) == []
        assert panels(soup) == []
