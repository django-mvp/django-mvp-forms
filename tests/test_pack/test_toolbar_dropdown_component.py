"""The component that draws a toolbar dropdown for bound fields in a plain template."""

import pytest
from django.template import Context, Template
from django_cotton.compiler_regex import CottonCompiler

from mvp_forms.layout import ToolbarDropdown
from mvp_forms.modifiers import InvalidChoice
from tests.forms import ToolbarForm

STYLESHEET = "toolbar-dropdown.css"


def drawn_component(parse, source, **context):
    template = Template(CottonCompiler().process(source))
    return parse(template.render(Context(context)))


def dropdown_element(soup):
    (panel,) = soup.find_all(attrs={"popover": True})
    return panel.find_parent(
        attrs={"class": lambda value: value and "indicator" in value}
    )


def layout_dropdown(draw, *names, **options):
    form = ToolbarForm(layout=[ToolbarDropdown(*names, **options)])
    soup = draw("{% crispy form %}", form=form)
    return dropdown_element(soup)


class TestMarkup:
    def test_one_field_draws_what_the_layout_object_draws(self, parse, draw):
        form = ToolbarForm()
        soup = drawn_component(
            parse, '<c-toolbar-dropdown :field="form.status" />', form=form
        )

        assert str(dropdown_element(soup)) == str(layout_dropdown(draw, "status"))

    def test_two_fields_with_a_label_make_one_button_and_one_panel(self, parse, draw):
        form = ToolbarForm()
        soup = drawn_component(
            parse,
            '<c-toolbar-dropdown :fields="fields" label="Narrow it" />',
            fields=[form["status"], form["category"]],
        )

        (panel,) = soup.find_all(attrs={"popover": True})
        assert len(soup.find_all("button", attrs={"popovertarget": True})) == 1
        assert panel["aria-label"] == "Narrow it"
        assert panel.find("select", id="id_status") is not None
        assert panel.find("select", id="id_category") is not None
        assert str(dropdown_element(soup)) == str(
            layout_dropdown(draw, "status", "category", label="Narrow it")
        )

    def test_the_component_adds_no_form(self, parse):
        soup = drawn_component(
            parse,
            '<c-toolbar-dropdown :field="form.status" />',
            form=ToolbarForm(),
        )

        assert soup.find("form") is None
        assert soup.find("input", attrs={"name": "csrfmiddlewaretoken"}) is None

    def test_size_align_and_id_take_effect(self, parse, draw):
        form = ToolbarForm()
        soup = drawn_component(
            parse,
            '<c-toolbar-dropdown :field="form.status" size="sm" align="end"'
            ' id="narrow" />',
            form=form,
        )

        (panel,) = soup.find_all(attrs={"popover": True})
        assert panel["id"] == "narrow"
        assert str(dropdown_element(soup)) == str(
            layout_dropdown(draw, "status", size="sm", align="end", css_id="narrow")
        )

    def test_apply_on_change_draws_what_the_layout_object_draws(self, parse, draw):
        form = ToolbarForm()
        soup = drawn_component(
            parse,
            '<c-toolbar-dropdown :field="form.status" :apply_on_change="True" />',
            form=form,
        )

        assert str(dropdown_element(soup)) == str(
            layout_dropdown(draw, "status", apply_on_change=True)
        )

    def test_the_component_does_not_apply_on_change_unless_asked(self, parse):
        soup = drawn_component(
            parse,
            '<c-toolbar-dropdown :field="form.status" />',
            form=ToolbarForm(),
        )

        (panel,) = soup.find_all(attrs={"popover": True})
        assert not panel.has_attr("data-mvp-apply-on-change")


class TestApplyOnChangeAsText:
    @pytest.mark.parametrize(("text", "applies"), [("true", True), ("False", False)])
    def test_a_text_is_read_as_the_word_it_spells(self, parse, text, applies):
        soup = drawn_component(
            parse,
            f'<c-toolbar-dropdown :field="form.status" apply_on_change="{text}" />',
            form=ToolbarForm(),
        )

        (panel,) = soup.find_all(attrs={"popover": True})
        assert panel.has_attr("data-mvp-apply-on-change") is applies

    def test_any_other_text_is_refused(self, parse):
        with pytest.raises(ValueError, match="maybe"):
            drawn_component(
                parse,
                '<c-toolbar-dropdown :field="form.status" apply_on_change="maybe" />',
                form=ToolbarForm(),
            )


class TestRefusals:
    def test_a_size_daisyui_does_not_have_raises_naming_it(self, parse):
        with pytest.raises(InvalidChoice, match="huge"):
            drawn_component(
                parse,
                '<c-toolbar-dropdown :field="form.status" size="huge" />',
                form=ToolbarForm(),
            )

    def test_an_alignment_other_than_start_or_end_raises(self, parse):
        with pytest.raises(ValueError, match="'middle'"):
            drawn_component(
                parse,
                '<c-toolbar-dropdown :field="form.status" align="middle" />',
                form=ToolbarForm(),
            )

    @pytest.mark.parametrize(
        "source",
        [
            "<c-toolbar-dropdown />",
            '<c-toolbar-dropdown :field="form.fields.status" />',
            '<c-toolbar-dropdown :fields="empty" />',
        ],
    )
    def test_no_bound_field_raises_saying_what_the_component_needs(self, parse, source):
        with pytest.raises(ValueError, match="bound field"):
            drawn_component(parse, source, form=ToolbarForm(), empty=[])

    def test_fields_of_two_forms_raise_saying_what_the_component_needs(self, parse):
        first, second = ToolbarForm(), ToolbarForm(prefix="other")

        with pytest.raises(ValueError, match="one form"):
            drawn_component(
                parse,
                '<c-toolbar-dropdown :fields="fields" />',
                fields=[first["status"], second["status"]],
            )


class TestStylesheet:
    def test_two_components_on_one_page_write_one_stylesheet_link(self, parse):
        form = ToolbarForm()
        soup = drawn_component(
            parse,
            '<c-toolbar-dropdown :field="form.status" />'
            '<c-toolbar-dropdown :field="form.category" />',
            form=form,
        )

        assert len(soup.find_all(attrs={"popover": True})) == 2
        links = soup.find_all("link", href=lambda href: href and STYLESHEET in href)
        assert len(links) == 1
