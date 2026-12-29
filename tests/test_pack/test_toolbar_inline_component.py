"""The component that draws fields in a toolbar row for bound fields in a template."""

import pytest
from django.template import Context, Template
from django_cotton.compiler_regex import CottonCompiler

from mvp_forms.layout import ToolbarInline
from mvp_forms.modifiers import InvalidChoice
from tests.forms import ToolbarInlineForm


def drawn_component(parse, source, **context):
    template = Template(CottonCompiler().process(source))
    return parse(template.render(Context(context)))


def row(soup):
    (element,) = soup.select(".mvp-toolbar-inline")
    return element


def layout_row(draw, *names, **options):
    form = ToolbarInlineForm(layout=[ToolbarInline(*names, **options)])
    return row(draw("{% crispy form %}", form=form))


class TestMarkup:
    def test_one_field_draws_what_the_layout_object_draws(self, parse, draw):
        soup = drawn_component(
            parse, '<c-toolbar-inline :field="form.name" />', form=ToolbarInlineForm()
        )

        assert str(row(soup)) == str(layout_row(draw, "name"))

    def test_several_fields_draw_in_one_row_in_order(self, parse, draw):
        form = ToolbarInlineForm()
        soup = drawn_component(
            parse,
            '<c-toolbar-inline :fields="fields" />',
            fields=[form["status"], form["verified"]],
        )

        assert str(row(soup)) == str(layout_row(draw, "status", "verified"))

    def test_size_and_id_take_effect(self, parse, draw):
        soup = drawn_component(
            parse,
            '<c-toolbar-inline :field="form.name" size="sm" id="quick" />',
            form=ToolbarInlineForm(),
        )

        assert row(soup)["id"] == "quick"
        assert str(row(soup)) == str(
            layout_row(draw, "name", size="sm", css_id="quick")
        )

    def test_the_component_adds_no_form(self, parse):
        soup = drawn_component(
            parse, '<c-toolbar-inline :field="form.name" />', form=ToolbarInlineForm()
        )

        assert soup.find("form") is None
        assert soup.find("input", attrs={"name": "csrfmiddlewaretoken"}) is None


class TestRefusals:
    def test_a_size_daisyui_does_not_have_raises_naming_it(self, parse):
        with pytest.raises(InvalidChoice, match="huge"):
            drawn_component(
                parse,
                '<c-toolbar-inline :field="form.name" size="huge" />',
                form=ToolbarInlineForm(),
            )

    @pytest.mark.parametrize(
        "source",
        [
            "<c-toolbar-inline />",
            '<c-toolbar-inline :field="form.fields.name" />',
            '<c-toolbar-inline :fields="empty" />',
        ],
    )
    def test_no_bound_field_raises_saying_what_the_component_needs(self, parse, source):
        with pytest.raises(ValueError, match="<c-toolbar-inline> needs"):
            drawn_component(parse, source, form=ToolbarInlineForm(), empty=[])

    def test_fields_of_two_forms_raise_saying_what_the_component_needs(self, parse):
        first, second = ToolbarInlineForm(), ToolbarInlineForm(prefix="other")

        with pytest.raises(ValueError, match="one form"):
            drawn_component(
                parse,
                '<c-toolbar-inline :fields="fields" />',
                fields=[first["status"], second["status"]],
            )
