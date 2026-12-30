"""The markup the pack writes on a django-pint quantity field."""

from decimal import Decimal

import pytest
from crispy_forms.helper import FormHelper
from django import forms
from quantityfield.fields import (
    DecimalQuantityFormField,
    IntegerQuantityFormField,
)
from quantityfield.units import ureg

from demo.examples.third_party.pint import NamedUnitForm
from mvp_forms.modifiers import Choice, FormChoices
from tests.forms import QuantityForm

SOURCES = ["{{ form|crispy }}", "{% crispy form %}"]
POSTED = {"weight_0": "2.5", "weight_1": "pound"}


def parts_of(soup):
    return soup.find(id="id_weight_0"), soup.find(id="id_weight_1")


@pytest.mark.parametrize("source", SOURCES)
class TestTheQuantityField:
    def test_the_number_and_the_unit_are_drawn_as_one_join(self, draw, source):
        soup = draw(source, form=QuantityForm())

        number, unit = parts_of(soup)
        join = soup.select_one("div.join.w-full")

        assert (number.name, number["type"]) == ("input", "number")
        assert unit.name == "select"
        assert number.find_parent("div", class_="join") is join
        assert unit.find_parent("div", class_="join") is join
        assert {"join-item", "flex-1"} <= set(number["class"])
        assert {"join-item", "w-auto"} <= set(unit["class"])

    def test_the_size_stated_for_the_form_reaches_both_parts(self, draw, source):
        form = QuantityForm()
        form.helper.daisyui = FormChoices(size="lg")

        soup = draw(source, form=form)

        number, unit = parts_of(soup)
        assert "input-lg" in number["class"]
        assert "select-lg" in unit["class"]

    def test_a_field_in_error_is_drawn_in_error_on_both_parts(self, draw, source):
        soup = draw(source, form=QuantityForm({}))

        number, unit = parts_of(soup)
        assert "input-error" in number["class"]
        assert "select-error" in unit["class"]

    def test_a_posted_form_keeps_its_values(self, draw, source):
        soup = draw(source, form=QuantityForm(POSTED))

        number, unit = parts_of(soup)
        assert number["value"] == "2.5"
        assert unit.find("option", selected=True)["value"] == "pound"


class TestTheCleanedQuantity:
    def test_the_form_cleans_to_the_same_quantity_as_it_does_with_no_pack(self, draw):
        plain = QuantityForm(POSTED)
        drawn = QuantityForm(POSTED)

        draw("{% crispy form %}", form=drawn)

        assert plain.is_valid()
        assert drawn.is_valid()
        assert drawn.cleaned_data == plain.cleaned_data
        assert drawn.cleaned_data["weight"] == ureg.Quantity(2.5, "pound")


def form_of(field_class, **options):
    class OneQuantity(forms.Form):
        weight = field_class(
            base_units="kilogram", unit_choices=["kilogram", "gram", "pound"], **options
        )

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.helper = FormHelper(self)
            self.helper.form_tag = False

    return OneQuantity


@pytest.mark.parametrize("source", SOURCES)
class TestTheOtherQuantityFields:
    @pytest.mark.parametrize(
        "field_class", [IntegerQuantityFormField, DecimalQuantityFormField]
    )
    def test_the_number_and_the_unit_are_drawn_as_one_join(
        self, draw, source, field_class
    ):
        soup = draw(source, form=form_of(field_class)())

        number, unit = parts_of(soup)

        assert number.name == "input"
        assert unit.name == "select"
        assert number.find_parent("div", class_="join") is unit.find_parent(
            "div", class_="join"
        )
        assert "input" in number["class"]
        assert "select" in unit["class"]

    @pytest.mark.parametrize(
        "field_class", [IntegerQuantityFormField, DecimalQuantityFormField]
    )
    def test_the_size_stated_for_the_form_and_the_error_reach_both_parts(
        self, draw, source, field_class
    ):
        form = form_of(field_class)({})
        form.helper.daisyui = FormChoices(size="lg")

        number, unit = parts_of(draw(source, form=form))

        assert {"input-lg", "input-error"} <= set(number["class"])
        assert {"select-lg", "select-error"} <= set(unit["class"])

    @pytest.mark.parametrize(
        ("field_class", "posted"),
        [
            (IntegerQuantityFormField, "2"),
            (DecimalQuantityFormField, "2.5"),
        ],
    )
    def test_a_posted_form_cleans_to_a_quantity(
        self, draw, source, field_class, posted
    ):
        form = form_of(field_class)({"weight_0": posted, "weight_1": "gram"})

        draw(source, form=form)

        assert form.is_valid()
        assert form.cleaned_data["weight"] == ureg.Quantity(Decimal(posted), "gram")


@pytest.mark.parametrize("source", SOURCES)
class TestWhatIsStatedForOneQuantityField:
    @pytest.mark.parametrize(
        ("choice", "number_class", "unit_class"),
        [
            (Choice(size="xs"), "input-xs", "select-xs"),
            (Choice(color="primary"), "input-primary", "select-primary"),
            (Choice(variant="ghost"), "input-ghost", "select-ghost"),
        ],
        ids=["size", "colour", "variant"],
    )
    def test_it_reaches_both_parts(
        self, draw, source, choice, number_class, unit_class
    ):
        form = QuantityForm()
        form.helper.daisyui = FormChoices(fields={"weight": choice})

        number, unit = parts_of(draw(source, form=form))

        assert number_class in number["class"]
        assert unit_class in unit["class"]

    def test_a_size_for_the_field_wins_over_the_forms(self, draw, source):
        form = QuantityForm()
        form.helper.daisyui = FormChoices(
            size="lg", fields={"weight": Choice(size="xs")}
        )

        number, unit = parts_of(draw(source, form=form))

        assert "input-xs" in number["class"]
        assert "input-lg" not in number["class"]
        assert "select-xs" in unit["class"]
        assert "select-lg" not in unit["class"]


@pytest.mark.parametrize("source", SOURCES)
class TestTheNamesOfTheParts:
    def test_each_part_is_named_by_the_fields_label(self, draw, source):
        number, unit = parts_of(draw(source, form=QuantityForm()))

        assert number["aria-label"] == "Weight"
        assert unit["aria-label"] == "Weight"

    def test_names_given_through_the_layout_replace_the_label(self, draw, source):
        soup = draw("{% crispy form %}", form=NamedUnitForm())

        number, unit = parts_of(soup)

        assert number["aria-label"] == "Weight"
        assert unit["aria-label"] == "Weight unit"
