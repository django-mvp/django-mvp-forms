"""A masked input, drawn as the pack draws a text input and through each renderer."""

import json

import pytest
from crispy_forms.helper import FormHelper
from django import forms

from mvp_forms.modifiers import Choice, FormChoices
from mvp_forms.widgets import (
    CharactersLeftInput,
    DynamicMaskInput,
    NumberMaskInput,
    PatternMaskInput,
    RangeInput,
    ScaleSelect,
)
from tests.forms import MaskedForm, MaskedLineFormSet, PairField

SOURCES = [
    "{{ form|crispy }}",
    "{% crispy form %}",
    "{{ form.phone|as_crispy_field }}",
    "{{ form.as_div }}",
]
FORM_WIDE = SOURCES[:2]
PHONE = {"kind": "pattern", "mask": "+{49} 000 0000000"}


def options_of(soup, name):
    return json.loads(soup.find(id=f"id_{name}")["data-imask"])


def options_of_first(soup):
    return json.loads(soup.find("input", attrs={"data-imask": True})["data-imask"])


class TestMaskedInputs:
    @pytest.mark.parametrize("source", SOURCES)
    def test_the_options_are_drawn_whichever_way_the_form_is_rendered(
        self, draw, source
    ):
        soup = draw(source, form=MaskedForm())

        assert options_of(soup, "phone") == PHONE

    @pytest.mark.parametrize("source", FORM_WIDE)
    def test_each_field_carries_its_own_options(self, draw, source):
        soup = draw(source, form=MaskedForm())

        assert options_of(soup, "postcode") == {
            "kind": "pattern",
            "mask": "00000",
            "lazy": False,
            "placeholderChar": "#",
        }

    @pytest.mark.parametrize("source", FORM_WIDE)
    def test_it_is_drawn_as_a_daisyui_text_input(self, draw, source):
        soup = draw(source, form=MaskedForm())

        drawn = soup.find(id="id_phone")

        assert drawn.name == "input"
        assert drawn["type"] == "text"
        assert "input" in drawn["class"]

    @pytest.mark.parametrize("source", FORM_WIDE)
    @pytest.mark.parametrize(
        ("kind", "value", "added"),
        [
            ("size", "lg", "input-lg"),
            ("color", "primary", "input-primary"),
            ("variant", "ghost", "input-ghost"),
        ],
    )
    def test_it_takes_the_size_colour_and_variant_stated_for_the_form(
        self, draw, source, kind, value, added
    ):
        form = MaskedForm()
        form.helper.daisyui = FormChoices(**{kind: value})

        soup = draw(source, form=form)

        assert added in soup.find(id="id_phone")["class"]

    @pytest.mark.parametrize("source", SOURCES)
    def test_the_developers_attrs_are_kept(self, draw, source):
        soup = draw(source, form=MaskedForm())

        assert soup.find(id="id_phone")["placeholder"] == "Phone"

    @pytest.mark.parametrize("source", FORM_WIDE)
    def test_the_empty_form_of_a_formset_carries_the_same_options(self, draw, source):
        formset = MaskedLineFormSet()

        row = draw(source, form=formset.forms[0])
        template = draw(source, form=formset.empty_form)

        assert options_of_first(template) == options_of_first(row)


class TestWhatIsStatedForOneMaskedField:
    @pytest.mark.parametrize("source", FORM_WIDE)
    @pytest.mark.parametrize(
        ("choice", "added"),
        [
            (Choice(size="lg"), "input-lg"),
            (Choice(color="primary"), "input-primary"),
            (Choice(variant="ghost"), "input-ghost"),
        ],
        ids=["size", "colour", "variant"],
    )
    def test_it_reaches_that_input_and_no_other(self, draw, source, choice, added):
        form = MaskedForm()
        form.helper.daisyui = FormChoices(fields={"phone": choice})

        soup = draw(source, form=form)

        assert added in soup.find(id="id_phone")["class"]
        assert added not in soup.find(id="id_postcode")["class"]


class TestTheScriptOfAMaskedForm:
    @pytest.mark.parametrize("source", FORM_WIDE)
    def test_a_form_with_no_mask_widget_does_not_load_the_script(self, draw, source):
        class Plain(forms.Form):
            name = forms.CharField(max_length=20, widget=CharactersLeftInput)
            depth = PairField(forms.IntegerField, RangeInput())
            kind = forms.ChoiceField(choices=[("a", "A")], widget=ScaleSelect)

            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.helper = FormHelper(self)
                self.helper.form_tag = False

        form = Plain()

        assert "mvp_forms/imask.js" not in str(form.media)
        assert "mvp_forms/imask.js" not in str(draw(source, form=form))

    def test_a_form_with_a_mask_widget_loads_it(self, draw):
        assert "mvp_forms/imask.js" in str(draw("{% crispy form %}", form=MaskedForm()))


class TestAMaskListedInADynamicMask:
    def test_only_its_options_are_used_and_none_of_its_attrs(self, draw):
        class Dynamic(forms.Form):
            code = forms.CharField(
                widget=DynamicMaskInput(
                    [
                        PatternMaskInput("0", attrs={"placeholder": "inner"}),
                        NumberMaskInput(scale=0),
                    ]
                )
            )

        soup = draw("{{ form }}", form=Dynamic())

        control = soup.find(id="id_code")
        assert not control.has_attr("placeholder")
        assert not control.has_attr("inputmode")
        assert json.loads(control["data-imask"])["mask"][0] == {
            "kind": "pattern",
            "mask": "0",
        }
