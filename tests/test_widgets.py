"""The mask and Tom Select widgets, and the blocks a pattern names, as written."""

import datetime
import json
import os
import re
import subprocess
import sys
import zoneinfo
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlencode

import pytest
from bs4 import BeautifulSoup
from django import forms
from django.contrib.auth.models import Group
from django.http import QueryDict
from django.utils import translation
from django.utils.dates import MONTHS
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy
from timezone_field import TimeZoneFormField

from mvp_forms import widgets
from mvp_forms.fields import LatitudeField, LongitudeField, PartialDateField, PointField
from mvp_forms.widgets import (
    CardSelect,
    CardSelectMultiple,
    CharactersLeft,
    CharactersLeftInput,
    CharactersLeftTextarea,
    ChipSelect,
    ChipSelectMultiple,
    CoordinateMaskInput,
    DateRangeInput,
    DateTimeRangeInput,
    DynamicMaskInput,
    EnumBlock,
    ImageInput,
    NumberMaskInput,
    PartialDateInput,
    PartialDateMaskInput,
    PartialDateSelect,
    PatternBlock,
    PatternMaskInput,
    PillSelect,
    PillSelectMultiple,
    PointInput,
    RangeBlock,
    RangeInput,
    RegexMaskInput,
    ScaleSelect,
    TimeZoneSelect,
    TomSelect,
    TomSelectMultiple,
)


def input_of(widget, value=None):
    """Return the input the widget draws."""
    return BeautifulSoup(widget.render("field", value), "html.parser").input


def written(widget, value=None):
    """Return the options the widget writes on the input it draws."""
    drawn = BeautifulSoup(widget.render("field", value), "html.parser")
    return json.loads(drawn.input["data-imask"])


class TestPatternMaskInput:
    def test_a_pattern_alone_writes_its_kind_and_the_pattern(self):
        assert written(PatternMaskInput("000-000")) == {
            "kind": "pattern",
            "mask": "000-000",
        }

    @pytest.mark.parametrize(
        ("stated", "name", "value"),
        [
            ({"lazy": False}, "lazy", False),
            ({"placeholder_char": "#"}, "placeholderChar", "#"),
            ({"overwrite": True}, "overwrite", True),
            ({"overwrite": "shift"}, "overwrite", "shift"),
            ({"eager": True}, "eager", True),
            ({"eager": "remove"}, "eager", "remove"),
            ({"display_char": "•"}, "displayChar", "•"),
        ],
    )
    def test_a_stated_option_is_written_under_imasks_name_and_nothing_else(
        self, stated, name, value
    ):
        assert written(PatternMaskInput("0000", **stated)) == {
            "kind": "pattern",
            "mask": "0000",
            name: value,
        }

    def test_a_definition_is_written_as_its_expression(self):
        widget = PatternMaskInput("S-00", definitions={"S": "[1-6]"})

        assert written(widget)["definitions"] == {"S": "[1-6]"}

    def test_a_placeholder_character_for_each_definition_is_written_on_it(self):
        widget = PatternMaskInput(
            "S-00", definitions={"S": "[1-6]"}, placeholder_char={"S": "s", "0": "#"}
        )

        written_options = written(widget)

        assert "placeholderChar" not in written_options
        assert written_options["definitions"] == {
            "S": {"mask": "[1-6]", "placeholderChar": "s"},
            "0": {"placeholderChar": "#"},
        }

    def test_a_built_in_definition_the_developer_redefined_keeps_the_expression(self):
        widget = PatternMaskInput(
            "00", definitions={"0": "[0-1]"}, placeholder_char={"0": "#"}
        )

        assert written(widget)["definitions"] == {
            "0": {"mask": "[0-1]", "placeholderChar": "#"}
        }

    def test_each_kind_of_block_is_written_under_its_name(self):
        widget = PatternMaskInput(
            "d-Q-L",
            blocks={
                "d": RangeBlock(
                    1, 31, max_length=2, autofix=True, placeholder_char="d"
                ),
                "Q": EnumBlock(["HD", "TV"], placeholder_char="q"),
                "L": PatternBlock("aa", repeat=2, placeholder_char="a"),
            },
        )

        assert written(widget)["blocks"] == {
            "d": {
                "kind": "range",
                "from": 1,
                "to": 31,
                "maxLength": 2,
                "autofix": True,
                "placeholderChar": "d",
            },
            "Q": {"kind": "enum", "enum": ["HD", "TV"], "placeholderChar": "q"},
            "L": {"kind": "pattern", "mask": "aa", "repeat": 2, "placeholderChar": "a"},
        }

    def test_a_block_writes_only_the_options_stated(self):
        widget = PatternMaskInput(
            "dQL",
            blocks={
                "d": RangeBlock(1, 31),
                "Q": EnumBlock(["HD"]),
                "L": PatternBlock("aa"),
            },
        )

        assert written(widget)["blocks"] == {
            "d": {"kind": "range", "from": 1, "to": 31},
            "Q": {"kind": "enum", "enum": ["HD"]},
            "L": {"kind": "pattern", "mask": "aa"},
        }

    @pytest.mark.parametrize(
        ("pattern", "option"),
        [
            pytest.param({"mask": ""}, "mask", id="empty pattern"),
            pytest.param({"mask": 5}, "mask", id="pattern that is not text"),
            pytest.param(
                {"definitions": {"ab": "[0-9]"}},
                "definitions",
                id="definition of two characters",
            ),
            pytest.param(
                {"definitions": {"S": 5}}, "definitions", id="definition not text"
            ),
            pytest.param({"placeholder_char": "ab"}, "placeholder_char", id="two"),
            pytest.param({"placeholder_char": ""}, "placeholder_char", id="none"),
            pytest.param({"placeholder_char": 5}, "placeholder_char", id="number"),
            pytest.param(
                {"placeholder_char": {"S": "#"}},
                "placeholder_char",
                id="mapping from a character no definition has",
            ),
            pytest.param(
                {"placeholder_char": {"0": "##"}},
                "placeholder_char",
                id="mapping to two characters",
            ),
            pytest.param({"lazy": "no"}, "lazy", id="lazy as text"),
            pytest.param({"lazy": 0}, "lazy", id="lazy as a number"),
            pytest.param({"display_char": "ab"}, "display_char", id="display two"),
            pytest.param({"display_char": ""}, "display_char", id="display none"),
            pytest.param(
                {"blocks": {"d": {"kind": "range", "from": 1, "to": 31}}},
                "blocks",
                id="block that is a dictionary",
            ),
            pytest.param({"blocks": [RangeBlock(1, 2)]}, "blocks", id="not a mapping"),
            pytest.param({"overwrite": "yes"}, "overwrite", id="overwrite"),
            pytest.param({"eager": "yes"}, "eager", id="eager"),
        ],
    )
    def test_a_value_that_cannot_be_right_is_refused_naming_the_option(
        self, pattern, option
    ):
        with pytest.raises(ValueError, match=option):
            PatternMaskInput(**{"mask": "0000", **pattern})

    def test_an_option_it_does_not_have_is_refused(self):
        with pytest.raises(TypeError, match="scale"):
            PatternMaskInput("0000", scale=2)

    def test_it_names_the_script_in_its_media(self):
        assert "mvp_forms/imask.js" in str(PatternMaskInput("0000").media)

    def test_the_developers_attrs_are_kept(self):
        widget = PatternMaskInput("0000", attrs={"class": "wide", "placeholder": "pin"})

        drawn = BeautifulSoup(widget.render("field", None), "html.parser").input

        assert drawn["class"] == ["wide"]
        assert drawn["placeholder"] == "pin"
        assert drawn["type"] == "text"

    def test_a_pattern_holding_a_quote_or_an_angle_bracket_stays_in_its_attribute(
        self,
    ):
        pattern = 'a"b<script>c</script>d&e'

        html = PatternMaskInput(pattern).render("field", None)

        assert "<script>" not in html
        assert written(PatternMaskInput(pattern))["mask"] == pattern

    def test_a_value_is_drawn_unchanged(self):
        drawn = BeautifulSoup(
            PatternMaskInput("0000").render("field", "12"), "html.parser"
        ).input

        assert drawn["value"] == "12"

    def test_what_a_form_posts_reaches_the_field_as_it_was_typed(self):
        widget = PatternMaskInput("+{49} 000")

        assert (
            widget.value_from_datadict({"phone": "+49 123"}, {}, "phone") == "+49 123"
        )


class TestRangeBlock:
    def test_a_lower_bound_above_the_upper_is_refused_naming_it(self):
        with pytest.raises(ValueError, match="minimum"):
            RangeBlock(31, 1)

    def test_an_option_it_does_not_have_is_refused(self):
        with pytest.raises(TypeError, match="repeat"):
            RangeBlock(1, 31, repeat=2)

    def test_a_placeholder_character_of_two_characters_is_refused_naming_it(self):
        with pytest.raises(ValueError, match="placeholder_char"):
            RangeBlock(1, 31, placeholder_char="dd")

    @pytest.mark.parametrize(
        ("arguments", "option"),
        [
            pytest.param((None, 3), "minimum", id="no minimum"),
            pytest.param((1, "3"), "maximum", id="maximum as text"),
            pytest.param((Decimal(1), 3), "minimum", id="a Decimal"),
            pytest.param((True, 3), "minimum", id="a boolean"),
        ],
    )
    def test_a_bound_that_is_not_a_whole_number_is_refused_naming_it(
        self, arguments, option
    ):
        with pytest.raises(ValueError, match=option):
            RangeBlock(*arguments)

    def test_a_length_that_is_not_a_whole_number_is_refused_naming_it(self):
        with pytest.raises(ValueError, match="max_length"):
            RangeBlock(1, 31, max_length="2")

    @pytest.mark.parametrize("autofix", [3, "yes", "Pad"])
    def test_an_autofix_that_is_not_true_false_or_pad_is_refused_naming_it(
        self, autofix
    ):
        with pytest.raises(ValueError, match="autofix"):
            RangeBlock(1, 5, autofix=autofix)

    @pytest.mark.parametrize("autofix", [True, False, "pad"])
    def test_an_autofix_imask_documents_is_written(self, autofix):
        assert RangeBlock(1, 5, autofix=autofix).options["autofix"] == autofix


class TestEnumBlock:
    @pytest.mark.parametrize(
        "values",
        [pytest.param("HD", id="text"), pytest.param(["HD", 4], id="a number in it")],
    )
    def test_values_that_are_not_a_list_of_text_are_refused_naming_the_option(
        self, values
    ):
        with pytest.raises(ValueError, match="values"):
            EnumBlock(values)

    def test_an_empty_list_is_refused_naming_the_option(self):
        with pytest.raises(ValueError, match="values"):
            EnumBlock([])

    def test_a_placeholder_character_of_two_characters_is_refused_naming_it(self):
        with pytest.raises(ValueError, match="placeholder_char"):
            EnumBlock(["HD"], placeholder_char="hh")


class TestPatternBlock:
    @pytest.mark.parametrize("mask", ["", 5])
    def test_a_pattern_that_is_empty_or_not_text_is_refused_naming_it(self, mask):
        with pytest.raises(ValueError, match="mask"):
            PatternBlock(mask)

    def test_a_placeholder_character_of_two_characters_is_refused_naming_it(self):
        with pytest.raises(ValueError, match="placeholder_char"):
            PatternBlock("aa", placeholder_char="aa")

    @pytest.mark.parametrize("repeat", [-1, 0, "x", 1.5, True])
    def test_a_repeat_that_is_not_a_whole_number_of_at_least_one_is_refused(
        self, repeat
    ):
        with pytest.raises(ValueError, match="repeat"):
            PatternBlock("0", repeat=repeat)


class TestRegexMaskInput:
    def test_an_expression_alone_writes_its_kind_and_the_source(self):
        assert written(RegexMaskInput(r"^\d{0,8}$")) == {
            "kind": "regex",
            "mask": r"^\d{0,8}$",
        }

    def test_the_flags_are_written_beside_the_source(self):
        assert written(RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i")) == {
            "kind": "regex",
            "mask": "^#[0-9a-f]{0,6}$",
            "flags": "i",
        }

    @pytest.mark.parametrize("flags", ["dgimsuy", "v", ""])
    def test_each_flag_javascript_has_is_accepted(self, flags):
        assert written(RegexMaskInput("^a*$", flags=flags))["flags"] == flags

    @pytest.mark.parametrize(
        ("regex", "option"),
        [
            pytest.param({"mask": ""}, "mask", id="empty expression"),
            pytest.param({"mask": 5}, "mask", id="expression that is not text"),
            pytest.param(
                {"mask": re.compile("^a*$")}, "mask", id="compiled python pattern"
            ),
            pytest.param({"mask": "^a*$", "flags": "x"}, "flags", id="unknown flag"),
            pytest.param({"mask": "^a*$", "flags": "iL"}, "flags", id="one in two"),
            pytest.param({"mask": "^a*$", "flags": 5}, "flags", id="flags a number"),
        ],
    )
    def test_a_value_that_cannot_be_right_is_refused_naming_the_option(
        self, regex, option
    ):
        with pytest.raises(ValueError, match=option):
            RegexMaskInput(**regex)

    def test_an_expression_python_would_refuse_is_written_unchanged(self):
        source = r"^(?<letter>\p{L})*$"

        assert written(RegexMaskInput(source, flags="u"))["mask"] == source

    def test_an_option_it_does_not_have_is_refused(self):
        with pytest.raises(TypeError, match="lazy"):
            RegexMaskInput("^a*$", lazy=False)

    def test_it_names_the_script_in_its_media(self):
        assert "mvp_forms/imask.js" in str(RegexMaskInput("^a*$").media)

    def test_the_developers_attrs_are_kept(self):
        widget = RegexMaskInput("^a*$", attrs={"placeholder": "name"})

        drawn = BeautifulSoup(widget.render("field", None), "html.parser").input

        assert drawn["placeholder"] == "name"
        assert drawn["type"] == "text"

    def test_what_a_form_posts_reaches_the_field_as_it_was_typed(self):
        widget = RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i")

        assert widget.value_from_datadict({"colour": "#A0b"}, {}, "colour") == "#A0b"


class TestNumberMaskInput:
    def test_a_number_alone_writes_only_its_kind(self):
        assert written(NumberMaskInput()) == {"kind": "number"}

    @pytest.mark.parametrize(
        ("stated", "name", "value"),
        [
            ({"scale": 0}, "scale", 0),
            ({"scale": 3}, "scale", 3),
            ({"thousands_separator": " "}, "thousandsSeparator", " "),
            ({"thousands_separator": ""}, "thousandsSeparator", ""),
            ({"radix": "."}, "radix", "."),
            ({"map_to_radix": [",", "."]}, "mapToRadix", [",", "."]),
            ({"pad_fractional_zeros": True}, "padFractionalZeros", True),
            ({"normalize_zeros": False}, "normalizeZeros", False),
            ({"autofix": True}, "autofix", True),
        ],
    )
    def test_a_stated_option_is_written_under_imasks_name_and_nothing_else(
        self, stated, name, value
    ):
        assert written(NumberMaskInput(**stated)) == {"kind": "number", name: value}

    @pytest.mark.parametrize(
        "bound", [5, -2.5, Decimal("10"), Decimal("0.25"), 0], ids=repr
    )
    @pytest.mark.parametrize("option", ["min_value", "max_value"])
    def test_a_bound_is_written_as_a_json_number_under_imasks_name(self, option, bound):
        name = option.removesuffix("_value")

        options = written(NumberMaskInput(**{option: bound}))

        assert options == {"kind": "number", name: float(bound)}
        assert type(options[name]) in (int, float)

    def test_every_option_is_written_at_once(self):
        widget = NumberMaskInput(
            scale=2,
            thousands_separator=".",
            radix=",",
            map_to_radix=["."],
            pad_fractional_zeros=True,
            normalize_zeros=False,
            min_value=0,
            max_value=Decimal("99.5"),
            autofix=True,
        )

        assert written(widget) == {
            "kind": "number",
            "scale": 2,
            "thousandsSeparator": ".",
            "radix": ",",
            "mapToRadix": ["."],
            "padFractionalZeros": True,
            "normalizeZeros": False,
            "min": 0,
            "max": 99.5,
            "autofix": True,
        }

    @pytest.mark.parametrize(
        ("number", "option"),
        [
            pytest.param({"scale": -1}, "scale", id="negative scale"),
            pytest.param({"scale": "2"}, "scale", id="scale not a number"),
            pytest.param({"scale": 1.5}, "scale", id="scale not whole"),
            pytest.param({"scale": True}, "scale", id="scale a boolean"),
            pytest.param({"autofix": "yes"}, "autofix", id="autofix as text"),
            pytest.param({"autofix": 1}, "autofix", id="autofix as a number"),
            pytest.param(
                {"pad_fractional_zeros": "x"}, "pad_fractional_zeros", id="pad"
            ),
            pytest.param({"normalize_zeros": "x"}, "normalize_zeros", id="normalise"),
            pytest.param(
                {"thousands_separator": "  "}, "thousands_separator", id="two spaces"
            ),
            pytest.param({"thousands_separator": 5}, "thousands_separator", id="digit"),
            pytest.param({"map_to_radix": "."}, "map_to_radix", id="marks as text"),
            pytest.param(
                {"map_to_radix": ["..", ","]}, "map_to_radix", id="a mark of two"
            ),
            pytest.param({"radix": ",,"}, "radix", id="radix of two characters"),
            pytest.param({"radix": ""}, "radix", id="radix of none"),
            pytest.param(
                {"thousands_separator": ","},
                "thousands_separator",
                id="separator is the default decimal mark",
            ),
            pytest.param(
                {"thousands_separator": ".", "radix": "."},
                "thousands_separator",
                id="separator is the stated decimal mark",
            ),
            pytest.param({"min_value": "5"}, "min_value", id="bound as text"),
            pytest.param({"max_value": "5"}, "max_value", id="upper bound as text"),
            pytest.param({"min_value": True}, "min_value", id="bound a boolean"),
            pytest.param({"max_value": float("nan")}, "max_value", id="not a number"),
            pytest.param({"max_value": float("inf")}, "max_value", id="infinite"),
            pytest.param(
                {"min_value": 10, "max_value": 5}, "min_value", id="bounds reversed"
            ),
            pytest.param(
                {"min_value": Decimal("1.5"), "max_value": 1},
                "min_value",
                id="decimal bound above the other",
            ),
        ],
    )
    def test_a_value_that_cannot_be_right_is_refused_naming_the_option(
        self, number, option
    ):
        with pytest.raises(ValueError, match=option):
            NumberMaskInput(**number)

    @pytest.mark.parametrize(
        "number",
        [
            {"thousands_separator": "."},
            {"thousands_separator": ",", "radix": "."},
            {"thousands_separator": ""},
            {"min_value": 5, "max_value": 5},
        ],
    )
    def test_a_value_that_can_be_right_is_accepted(self, number):
        NumberMaskInput(**number)

    def test_an_option_it_does_not_have_is_refused(self):
        with pytest.raises(TypeError, match="mask"):
            NumberMaskInput(mask="000")

    def test_imasks_own_names_for_a_bound_are_not_options(self):
        with pytest.raises(TypeError, match="min"):
            NumberMaskInput(min=0)

    def test_it_asks_a_touch_device_for_a_decimal_keypad(self):
        assert input_of(NumberMaskInput(scale=2))["inputmode"] == "decimal"
        assert input_of(NumberMaskInput())["inputmode"] == "decimal"

    def test_it_asks_for_a_numeric_keypad_where_there_are_no_decimal_places(self):
        assert input_of(NumberMaskInput(scale=0))["inputmode"] == "numeric"

    def test_an_inputmode_the_developer_states_is_kept(self):
        widget = NumberMaskInput(scale=0, attrs={"inputmode": "tel"})

        assert input_of(widget)["inputmode"] == "tel"

    def test_it_stays_a_text_input_with_the_developers_attrs(self):
        html = input_of(NumberMaskInput(attrs={"placeholder": "0,00"}))

        assert html["type"] == "text"
        assert html["placeholder"] == "0,00"

    def test_it_names_the_script_in_its_media(self):
        assert "mvp_forms/imask.js" in str(NumberMaskInput().media)


class TestWhatTheNumberFieldReceives:
    @pytest.mark.parametrize(
        ("options", "typed", "number"),
        [
            pytest.param(
                {"thousands_separator": " ", "radix": ","},
                "1 234 567,5",
                Decimal("1234567.5"),
                id="space and comma",
            ),
            pytest.param(
                {"thousands_separator": ".", "radix": ","},
                "1.234.567,5",
                Decimal("1234567.5"),
                id="full stop and comma",
            ),
            pytest.param(
                {"thousands_separator": ",", "radix": "."},
                "1,234,567.5",
                Decimal("1234567.5"),
                id="comma and full stop",
            ),
            pytest.param(
                {"thousands_separator": "'", "radix": "."},
                "1'234'567.5",
                Decimal("1234567.5"),
                id="apostrophe and full stop",
            ),
            pytest.param({}, "1234567,5", Decimal("1234567.5"), id="imasks defaults"),
            pytest.param(
                {"thousands_separator": " ", "radix": ","},
                "-1 234,5",
                Decimal("-1234.5"),
                id="negative",
            ),
            pytest.param(
                {"thousands_separator": " ", "radix": ","},
                "1 234",
                Decimal("1234"),
                id="no decimal places",
            ),
        ],
    )
    def test_a_decimal_field_receives_the_plain_number(self, options, typed, number):
        field = forms.DecimalField(widget=NumberMaskInput(**options))

        received = field.widget.value_from_datadict({"n": typed}, {}, "n")

        assert field.clean(received) == number

    def test_an_integer_field_receives_the_plain_number(self):
        field = forms.IntegerField(
            widget=NumberMaskInput(scale=0, thousands_separator=" ", radix=",")
        )

        received = field.widget.value_from_datadict({"n": "-12 345"}, {}, "n")

        assert field.clean(received) == -12345

    @pytest.mark.parametrize("typed", ["", None])
    def test_an_empty_value_stays_empty(self, typed):
        widget = NumberMaskInput(thousands_separator=" ", radix=",")

        received = widget.value_from_datadict({"n": typed}, {}, "n")

        assert received == typed

    def test_a_field_that_is_not_there_is_not_there(self):
        widget = NumberMaskInput(thousands_separator=" ", radix=",")

        assert widget.value_from_datadict({}, {}, "n") is None

    def test_a_number_that_is_not_text_is_left_as_it_was(self):
        widget = NumberMaskInput(thousands_separator=" ", radix=",")

        assert widget.value_from_datadict({"n": 5}, {}, "n") == 5

    @pytest.mark.parametrize(
        ("typed", "received"),
        [
            ("1.234,5", "1234.5"),
            ("1.234.567", "1234567"),
            ("1234,5", "1234.5"),
            ("-1.234", "-1234"),
            ("1234.5", "1234.5"),
            ("12.5", "12.5"),
            ("1.23,4", "1.23,4"),
        ],
    )
    def test_a_separator_is_dropped_only_where_it_groups_digits(self, typed, received):
        widget = NumberMaskInput(thousands_separator=".", radix=",")

        assert widget.value_from_datadict({"n": typed}, {}, "n") == received


class TestHowTheNumberFieldIsDrawn:
    @pytest.mark.parametrize(
        ("options", "value", "shown"),
        [
            pytest.param({"radix": ","}, Decimal("1234.5"), "1234,5", id="decimal"),
            pytest.param({"radix": ","}, "1234.5", "1234,5", id="text"),
            pytest.param({"radix": ","}, 1234.5, "1234,5", id="float"),
            pytest.param({"radix": ","}, 1234, "1234", id="int"),
            pytest.param({}, Decimal("1234.5"), "1234,5", id="imasks default mark"),
            pytest.param({"radix": "."}, Decimal("1234.5"), "1234.5", id="full stop"),
            pytest.param(
                {"radix": ",", "thousands_separator": "."},
                Decimal("1234567.5"),
                "1234567,5",
                id="separator stated and not written",
            ),
            pytest.param({"radix": ","}, Decimal("1E+3"), "1000", id="exponent"),
            pytest.param({"radix": ","}, Decimal("-0.50"), "-0,50", id="negative"),
        ],
    )
    @pytest.mark.parametrize("localised", [False, True], ids=["plain", "localised"])
    def test_a_value_is_written_with_the_decimal_mark_and_no_separator(
        self, options, value, shown, localised
    ):
        widget = NumberMaskInput(**options)
        widget.is_localized = localised

        with translation.override("de"):
            html = input_of(widget, value)

        assert html["value"] == shown

    @pytest.mark.parametrize("value", [None, ""])
    def test_an_empty_value_writes_no_value(self, value):
        html = input_of(NumberMaskInput(radix=","), value)

        assert "value" not in html.attrs

    @pytest.mark.parametrize(
        "options",
        [
            {"thousands_separator": " ", "radix": ","},
            {"thousands_separator": ".", "radix": ","},
            {"thousands_separator": ",", "radix": "."},
            {},
        ],
    )
    def test_what_is_drawn_reaches_the_field_as_the_same_number_without_imask(
        self, options
    ):
        field = forms.DecimalField(widget=NumberMaskInput(**options))
        html = input_of(field.widget, Decimal("1234.5"))

        received = field.widget.value_from_datadict({"n": html["value"]}, {}, "n")

        assert field.clean(received) == Decimal("1234.5")


class TestDynamicMaskInput:
    def test_each_masks_options_are_written_in_the_order_stated(self):
        widget = DynamicMaskInput(
            [PatternMaskInput("000-0000"), PatternMaskInput("(000) 000-0000")]
        )

        assert written(widget) == {
            "kind": "dynamic",
            "mask": [
                {"kind": "pattern", "mask": "000-0000"},
                {"kind": "pattern", "mask": "(000) 000-0000"},
            ],
        }

    def test_a_pattern_a_regular_expression_and_a_number_each_write_their_own(self):
        widget = DynamicMaskInput(
            [
                RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i"),
                NumberMaskInput(scale=0, max_value=999),
                PatternMaskInput(
                    "S-00", definitions={"S": "[1-6]"}, lazy=False, display_char="•"
                ),
            ]
        )

        assert written(widget)["mask"] == [
            {"kind": "regex", "mask": "^#[0-9a-f]{0,6}$", "flags": "i"},
            {"kind": "number", "scale": 0, "max": 999},
            {
                "kind": "pattern",
                "mask": "S-00",
                "definitions": {"S": "[1-6]"},
                "lazy": False,
                "displayChar": "•",
            },
        ]

    def test_a_tuple_of_masks_is_written_as_a_list(self):
        widget = DynamicMaskInput((PatternMaskInput("0"), PatternMaskInput("00")))

        assert written(widget)["mask"] == [
            {"kind": "pattern", "mask": "0"},
            {"kind": "pattern", "mask": "00"},
        ]

    @pytest.mark.parametrize(
        "masks",
        [
            pytest.param([], id="empty list"),
            pytest.param(PatternMaskInput("0"), id="a widget and not a list"),
            pytest.param("0000", id="text"),
            pytest.param(["0000"], id="a pattern as text"),
            pytest.param([RangeBlock(1, 2)], id="a block"),
            pytest.param([forms.TextInput()], id="a widget of Django's"),
            pytest.param(
                [PatternMaskInput("0"), DynamicMaskInput([PatternMaskInput("00")])],
                id="another list of masks",
            ),
            pytest.param([PatternMaskInput("0"), None], id="one that is not a widget"),
        ],
    )
    def test_a_list_that_cannot_be_right_is_refused_naming_the_option(self, masks):
        with pytest.raises(ValueError, match="masks"):
            DynamicMaskInput(masks)

    def test_an_option_it_does_not_have_is_refused(self):
        with pytest.raises(TypeError, match="lazy"):
            DynamicMaskInput([PatternMaskInput("0")], lazy=False)

    def test_it_names_the_script_in_its_media(self):
        assert "mvp_forms/imask.js" in str(
            DynamicMaskInput([PatternMaskInput("0")]).media
        )

    def test_the_developers_attrs_are_kept(self):
        widget = DynamicMaskInput(
            [PatternMaskInput("0")], attrs={"placeholder": "number"}
        )

        html = input_of(widget)

        assert html["placeholder"] == "number"
        assert html["type"] == "text"

    @pytest.mark.parametrize(
        "masks",
        [
            [PatternMaskInput("000-0000"), PatternMaskInput("(000) 000-0000")],
            [RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i")],
            [NumberMaskInput(thousands_separator=" ", radix=",")],
            [
                RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i"),
                NumberMaskInput(scale=0, thousands_separator=".", radix=","),
            ],
        ],
        ids=["patterns", "regular expression", "number", "expression and number"],
    )
    def test_what_a_form_posts_reaches_the_field_as_it_was_typed(self, masks):
        widget = DynamicMaskInput(masks)

        received = widget.value_from_datadict({"n": "1 234,5"}, {}, "n")

        assert received == "1 234,5"

    def test_a_value_is_drawn_unchanged_whatever_the_masks_in_the_list(self):
        widget = DynamicMaskInput([NumberMaskInput(radix=",")])

        assert input_of(widget, "1234.5")["value"] == "1234.5"


class TestPartialDateMaskInput:
    def test_it_writes_its_kind_and_the_highest_resolution_a_form_may_hold(self):
        assert written(PartialDateMaskInput()) == {
            "kind": "partial-date",
            "resolution": "day",
        }

    def test_it_asks_for_a_numeric_keypad(self):
        assert input_of(PartialDateMaskInput())["inputmode"] == "numeric"

    def test_an_inputmode_the_developer_states_is_kept(self):
        widget = PartialDateMaskInput(attrs={"inputmode": "text"})

        assert input_of(widget)["inputmode"] == "text"

    def test_the_developers_attrs_are_kept(self):
        widget = PartialDateMaskInput(attrs={"placeholder": "Born", "id": "born"})

        drawn = input_of(widget)

        assert drawn["placeholder"] == "Born"
        assert drawn["id"] == "born"
        assert drawn["type"] == "text"

    def test_an_option_it_does_not_have_is_refused(self):
        with pytest.raises(TypeError, match="max_resolution"):
            PartialDateMaskInput(max_resolution="month")

    @pytest.mark.parametrize(
        ("max_resolution", "shape"),
        [("year", "YYYY"), ("month", "YYYY-MM"), ("day", "YYYY-MM-DD")],
    )
    def test_it_shows_the_shape_of_the_date_its_field_accepts_as_a_placeholder(
        self, max_resolution, shape
    ):
        class Form(forms.Form):
            born = PartialDateField(
                max_resolution=max_resolution, widget=PartialDateMaskInput()
            )

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert soup.input["placeholder"] == shape

    def test_a_language_with_other_letters_has_them_shown_as_the_placeholder(
        self, monkeypatch
    ):
        monkeypatch.setitem(widgets.SHAPES, "day", "AAAA-MM-JJ")

        class Form(forms.Form):
            born = PartialDateField(widget=PartialDateMaskInput())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert soup.input["placeholder"] == "AAAA-MM-JJ"
        assert json.loads(soup.input["data-imask"])["letters"] == ["A", "M", "J"]

    def test_it_writes_no_letters_while_the_shape_is_spelled_with_y_m_and_d(self):
        assert "letters" not in written(PartialDateMaskInput())

    def test_a_field_that_is_not_a_partial_date_field_shows_a_full_date_placeholder(
        self,
    ):
        class Form(forms.Form):
            born = forms.CharField(widget=PartialDateMaskInput())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert soup.input["placeholder"] == "YYYY-MM-DD"

    def test_a_placeholder_the_developer_states_is_kept_at_every_resolution(self):
        class Form(forms.Form):
            born = PartialDateField(
                max_resolution="month",
                widget=PartialDateMaskInput(attrs={"placeholder": "Born"}),
            )

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert soup.input["placeholder"] == "Born"

    @pytest.mark.parametrize("resolution", ["year", "month", "day"])
    def test_it_writes_the_max_resolution_the_field_tells_it(self, resolution):
        class Form(forms.Form):
            born = PartialDateField(
                max_resolution=resolution, widget=PartialDateMaskInput()
            )

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert json.loads(soup.input["data-imask"]) == {
            "kind": "partial-date",
            "resolution": resolution,
        }

    def test_it_keeps_a_resolution_of_day_on_a_field_that_is_not_a_partial_date_field(
        self,
    ):
        class Form(forms.Form):
            born = forms.CharField(widget=PartialDateMaskInput())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert json.loads(soup.input["data-imask"])["resolution"] == "day"

    @pytest.mark.parametrize(
        ("limits", "expected"),
        [
            ({"min_value": "1998-03-15"}, {"min": "1998-03-15"}),
            ({"max_value": "2004-09"}, {"max": "2004-09"}),
            (
                {"min_value": "1998-03-15", "max_value": "2004-09"},
                {"min": "1998-03-15", "max": "2004-09"},
            ),
            ({"min_value": datetime.date(1998, 3, 5)}, {"min": "1998-03-05"}),
            ({"max_value": "2004-9"}, {"max": "2004-09"}),
            ({}, {}),
        ],
        ids=["earliest", "latest", "both", "a Python date", "padded", "neither"],
    )
    def test_it_writes_the_limits_the_field_tells_it_where_they_are_stated(
        self, limits, expected
    ):
        class Form(forms.Form):
            born = PartialDateField(widget=PartialDateMaskInput(), **limits)

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert json.loads(soup.input["data-imask"]) == {
            "kind": "partial-date",
            "resolution": "day",
            **expected,
        }

    def test_it_writes_no_limit_on_a_field_that_is_not_a_partial_date_field(self):
        class Form(forms.Form):
            born = forms.CharField(widget=PartialDateMaskInput())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        assert set(json.loads(soup.input["data-imask"])) == {"kind", "resolution"}

    @pytest.mark.parametrize("sent", ["1997-03-14", "2004-10", "1997"])
    def test_a_refused_date_outside_the_limits_is_drawn_as_it_was_sent(self, sent):
        class Form(forms.Form):
            born = PartialDateField(
                min_value="1998-03-15",
                max_value="2004-09",
                widget=PartialDateMaskInput(),
            )

        form = Form({"born": sent})
        soup = BeautifulSoup(str(form["born"]), "html.parser")

        assert not form.is_valid()
        assert soup.input["value"] == sent

    def test_it_names_the_script_in_its_media(self):
        assert "mvp_forms/imask.js" in str(PartialDateMaskInput().media)

    def test_it_draws_and_submits_text_on_a_field_that_is_not_a_partial_date_field(
        self,
    ):
        class Form(forms.Form):
            born = forms.CharField(widget=PartialDateMaskInput())

        form = Form(data={"born": "2021-03"})

        assert form.is_valid()
        assert form.cleaned_data["born"] == "2021-03"
        assert BeautifulSoup(str(form["born"]), "html.parser").input["type"] == "text"


class TestCoordinateMaskInput:
    def test_a_latitude_field_with_no_options_writes_the_bounds_of_a_latitude(self):
        class Form(forms.Form):
            where = LatitudeField()

        soup = BeautifulSoup(str(Form()["where"]), "html.parser")

        assert json.loads(soup.input["data-imask"]) == {
            "kind": "coordinate",
            "scale": 6,
            "radix": ".",
            "thousandsSeparator": "",
            "min": -90,
            "max": 90,
        }

    def test_a_longitude_field_with_no_options_writes_the_bounds_of_a_longitude(self):
        class Form(forms.Form):
            where = LongitudeField()

        soup = BeautifulSoup(str(Form()["where"]), "html.parser")

        options = json.loads(soup.input["data-imask"])

        assert (options["min"], options["max"]) == (-180, 180)

    def test_two_forms_of_one_class_each_draw_their_own_fields_values(self):
        class Form(forms.Form):
            where = LatitudeField()

        first, second = Form(), Form()
        first.fields["where"].min_value = Decimal(-10)
        second.fields["where"].min_value = Decimal(-20)

        drawn_first = BeautifulSoup(str(first["where"]), "html.parser").input
        drawn_second = BeautifulSoup(str(second["where"]), "html.parser").input

        assert json.loads(drawn_first["data-imask"])["min"] == -10
        assert json.loads(drawn_second["data-imask"])["min"] == -20

    def test_the_narrowed_bounds_and_decimal_places_are_written(self):
        class Form(forms.Form):
            north = LatitudeField(min_value=40, max_value=60, decimal_places=2)
            south = LatitudeField(min_value=Decimal("-60.5"), max_value=-40)
            whole = LongitudeField(decimal_places=0)

        form = Form()
        north, south, whole = (
            json.loads(
                BeautifulSoup(str(form[name]), "html.parser").input["data-imask"]
            )
            for name in ("north", "south", "whole")
        )

        assert (north["min"], north["max"], north["scale"]) == (40, 60, 2)
        assert (south["min"], south["max"], south["scale"]) == (-60.5, -40, 6)
        assert (whole["min"], whole["max"], whole["scale"]) == (-180, 180, 0)

    def test_it_is_the_default_widget_of_both_fields(self):
        assert isinstance(LatitudeField().widget, CoordinateMaskInput)
        assert isinstance(LongitudeField().widget, CoordinateMaskInput)

    def test_a_widget_the_developer_named_is_left_as_it_is(self):
        class Form(forms.Form):
            where = LatitudeField(widget=forms.TextInput)

        soup = BeautifulSoup(str(Form()["where"]), "html.parser")

        assert not soup.input.has_attr("data-imask")

    def test_on_a_field_that_is_not_a_coordinate_field_it_draws_with_no_bounds(self):
        class Form(forms.Form):
            where = forms.CharField(widget=CoordinateMaskInput())

        soup = BeautifulSoup(str(Form()["where"]), "html.parser")

        assert json.loads(soup.input["data-imask"]) == {
            "kind": "coordinate",
            "scale": 6,
            "radix": ".",
            "thousandsSeparator": "",
        }

    def test_it_draws_no_inputmode(self):
        assert not input_of(CoordinateMaskInput()).has_attr("inputmode")

    def test_an_inputmode_the_developer_states_is_kept(self):
        widget = CoordinateMaskInput(attrs={"inputmode": "text"})

        assert input_of(widget)["inputmode"] == "text"

    def test_the_input_is_a_text_input_with_no_step_min_or_max(self):
        class Form(forms.Form):
            where = LatitudeField()

        drawn_input = BeautifulSoup(str(Form()["where"]), "html.parser").input

        assert drawn_input["type"] == "text"
        for name in ("step", "min", "max"):
            assert not drawn_input.has_attr(name)

    def test_its_form_names_the_script_that_applies_the_mask(self):
        class Form(forms.Form):
            where = LatitudeField()

        assert "mvp_forms/imask.js" in str(Form().media)

    def test_a_form_with_no_coordinate_field_names_no_script_it_did_not_name(self):
        class Form(forms.Form):
            name = forms.CharField()

        assert "imask.js" not in str(Form().media)

    @pytest.mark.parametrize("language", ["en", "de", "fr"])
    def test_an_initial_value_is_drawn_with_a_full_stop(self, language):
        class Form(forms.Form):
            where = LatitudeField(initial=Decimal("51.5"))

        with translation.override(language):
            soup = BeautifulSoup(str(Form()["where"]), "html.parser")

        assert soup.input["value"] == "51.5"


def drawn(widget, value=None, name="born"):
    """Return the parts of a three-part widget, by the name each part submits."""
    soup = BeautifulSoup(widget.render(name, value), "html.parser")
    return {
        part: soup.find(attrs={"name": f"{name}_{part}"})
        for part in ("year", "month", "day")
    }


def chosen(part):
    """Return the value of the option a select shows as chosen, or None."""
    option = part.find("option", selected=True)
    return option["value"] if option else None


def cleaned(widget, **sent):
    """Return the form a field with this widget reads from the parts, validated."""

    class Form(forms.Form):
        born = PartialDateField(required=False, widget=widget)

    form = Form({f"born_{part}": value for part, value in sent.items()})
    form.is_valid()
    return form


class ThreePartWidget:
    """What both three-part widgets do alike, run once for each of them."""

    widget = None

    def test_its_parts_submit_under_names_ending_year_month_and_day(self):
        parts = drawn(self.widget())

        assert all(parts.values())

    def test_an_option_it_does_not_have_is_refused(self):
        with pytest.raises(TypeError, match="max_resolution"):
            self.widget(max_resolution="month")

    def test_it_names_the_script_in_its_media(self):
        assert "mvp_forms/partial-date.js" in str(self.widget().media)

    @pytest.mark.parametrize(
        ("sent", "expected"),
        [
            ({"year": "2021", "month": "", "day": ""}, "2021"),
            ({"year": "2021", "month": "03", "day": ""}, "2021-03"),
            ({"year": "2021", "month": "03", "day": "14"}, "2021-03-14"),
            ({"year": "2021", "month": "3", "day": "4"}, "2021-03-04"),
            ({"year": "", "month": "", "day": ""}, ""),
        ],
        ids=["year", "year and month", "all three", "unpadded", "nothing"],
    )
    def test_the_parts_reach_the_field_as_one_padded_iso_text(self, sent, expected):
        form = cleaned(self.widget(), **sent)

        assert form.is_valid()
        assert form.cleaned_data["born"] == expected

    @pytest.mark.parametrize(
        ("sent", "code"),
        [
            ({"year": "2021", "month": "", "day": "14"}, "no_month"),
            ({"year": "", "month": "03", "day": ""}, "no_year"),
            ({"year": "", "month": "03", "day": "14"}, "no_year"),
        ],
    )
    def test_a_gap_reaches_the_field_and_is_refused(self, sent, code):
        form = cleaned(self.widget(), **sent)

        assert form.has_error("born", code=code)

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            ("2021", ("2021", None, None)),
            ("2021-03", ("2021", "03", None)),
            ("2021-03-14", ("2021", "03", "14")),
            (datetime.date(2021, 3, 14), ("2021", "03", "14")),
            (None, (None, None, None)),
        ],
        ids=["year", "year and month", "text", "date", "nothing"],
    )
    def test_an_initial_value_fills_the_parts_it_has_and_leaves_the_rest(
        self, value, expected
    ):
        parts = drawn(self.widget(), value)

        year = parts["year"]
        shown = year.get("value") if year.name == "input" else chosen(year)
        assert (
            shown or None,
            chosen(parts["month"]) or None,
            chosen(parts["day"]) or None,
        ) == expected

    @pytest.mark.parametrize(
        ("sent", "expected"),
        [
            ({"year": "2021", "month": "02", "day": "30"}, ("2021", "02", "30")),
            ({"year": "2021", "month": "", "day": "14"}, ("2021", None, "14")),
            ({"year": "", "month": "03", "day": ""}, (None, "03", None)),
            ({"year": "2021", "month": "2", "day": "30"}, ("2021", "02", "30")),
        ],
        ids=[
            "30th of February",
            "day with no month",
            "month with no year",
            "unpadded parts",
        ],
    )
    def test_a_refused_submission_is_drawn_again_as_it_was_sent(self, sent, expected):
        form = cleaned(self.widget(), **sent)

        parts = drawn(self.widget(), form["born"].value())

        year = parts["year"]
        shown = year.get("value") if year.name == "input" else chosen(year)
        assert (
            shown or None,
            chosen(parts["month"]) or None,
            chosen(parts["day"]) or None,
        ) == expected

    @pytest.mark.parametrize(
        ("sent", "expected"),
        [
            ({"year": "20-21", "month": "03", "day": "14"}, ("20-21", "03", "14")),
            ({"year": "2021-03", "month": "", "day": ""}, ("2021-03", None, None)),
        ],
        ids=["hyphen inside the year", "month written into the year"],
    )
    def test_a_part_holding_a_hyphen_is_refused_and_drawn_again_as_it_was_sent(
        self, sent, expected
    ):
        form = cleaned(self.widget(), **sent)

        parts = drawn(self.widget(), form["born"].value())

        year = parts["year"]
        shown = year.get("value") if year.name == "input" else chosen(year)
        assert form.has_error("born", code="invalid")
        assert (
            shown or None,
            chosen(parts["month"]) or None,
            chosen(parts["day"]) or None,
        ) == expected

    def test_the_month_options_carry_the_names_of_the_active_language(self):
        widget = self.widget()

        with translation.override("de"):
            month = drawn(widget)["month"]
            names = {number: str(name) for number, name in MONTHS.items()}

        labels = {
            option["value"]: option.get_text()
            for option in month("option")
            if option["value"]
        }
        assert labels == {f"{number:02}": name for number, name in names.items()}
        assert names[1] != str(MONTHS[1])

    def test_the_developers_attrs_reach_every_part(self):
        widget = self.widget(attrs={"data-note": "kept", "title": "Born"})

        parts = drawn(widget)

        assert [part["data-note"] for part in parts.values()] == ["kept"] * 3
        assert [part["title"] for part in parts.values()] == ["Born"] * 3

    def test_each_part_says_which_part_it_is(self):
        parts = drawn(self.widget())

        assert {
            name: part["data-partial-date-part"] for name, part in parts.items()
        } == {
            "year": "year",
            "month": "month",
            "day": "day",
        }
        names = [part["aria-label"] for part in parts.values()]
        assert all(names)
        assert len(set(names)) == len(names)

    def test_the_parts_are_drawn_inside_one_element_that_marks_the_group(self):
        soup = BeautifulSoup(self.widget().render("born", None), "html.parser")

        group = soup.find(attrs={"data-partial-date": True})

        assert len(soup.find_all(attrs={"data-partial-date": True})) == 1
        assert len(group.find_all(attrs={"data-partial-date-part": True})) == 3

    @pytest.mark.parametrize(
        ("resolution", "expected"),
        [
            ("year", ["year"]),
            ("month", ["year", "month"]),
            ("day", ["year", "month", "day"]),
        ],
    )
    def test_it_draws_no_part_higher_than_the_max_resolution_the_field_tells_it(
        self, resolution, expected
    ):
        class Form(forms.Form):
            born = PartialDateField(max_resolution=resolution, widget=self.widget())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        parts = soup.find_all(attrs={"data-partial-date-part": True})
        assert [part["data-partial-date-part"] for part in parts] == expected

    def test_it_draws_every_part_on_a_field_that_is_not_a_partial_date_field(self):
        class Form(forms.Form):
            born = forms.CharField(widget=self.widget())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        parts = soup.find_all(attrs={"data-partial-date-part": True})
        assert [part["data-partial-date-part"] for part in parts] == [
            "year",
            "month",
            "day",
        ]

    @pytest.mark.parametrize(
        ("limits", "expected"),
        [
            ({"min_value": "1998-03-15"}, {"min": "1998-03-15"}),
            ({"max_value": "2004-09"}, {"max": "2004-09"}),
            (
                {"min_value": "1998-03-15", "max_value": "2004-09"},
                {"min": "1998-03-15", "max": "2004-09"},
            ),
            ({"min_value": datetime.date(1998, 3, 5)}, {"min": "1998-03-05"}),
            ({}, {}),
        ],
        ids=["earliest", "latest", "both", "a Python date", "neither"],
    )
    def test_the_group_carries_the_limits_the_field_tells_it_where_they_are_stated(
        self, limits, expected
    ):
        class Form(forms.Form):
            born = PartialDateField(widget=self.widget(), **limits)

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        group = soup.find(attrs={"data-partial-date": True})
        assert {
            "min": group.get("data-partial-date-min"),
            "max": group.get("data-partial-date-max"),
        } == {"min": None, "max": None, **expected}

    def test_the_group_carries_no_limit_on_a_field_that_is_not_a_partial_date_field(
        self,
    ):
        class Form(forms.Form):
            born = forms.CharField(widget=self.widget())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        group = soup.find(attrs={"data-partial-date": True})
        assert not group.has_attr("data-partial-date-min")
        assert not group.has_attr("data-partial-date-max")

    @pytest.mark.parametrize(
        ("sent", "code"),
        [
            ({"year": "1997", "month": "03", "day": "14"}, "min_value"),
            ({"year": "1998", "month": "03", "day": "14"}, "min_value"),
            ({"year": "2004", "month": "10", "day": ""}, "max_value"),
            ({"year": "2005", "month": "", "day": ""}, "max_value"),
        ],
    )
    def test_a_refused_date_outside_the_limits_is_drawn_as_it_was_sent(
        self, sent, code
    ):
        widget = self.widget()

        class Form(forms.Form):
            born = PartialDateField(
                min_value="1998-03-15", max_value="2004-09", widget=widget
            )

        form = Form({f"born_{part}": value for part, value in sent.items()})
        parts = drawn(widget, form["born"].value())

        year = parts["year"]
        shown = year.get("value") if year.name == "input" else chosen(year)
        assert form.has_error("born", code=code)
        assert (
            shown or None,
            chosen(parts["month"]) or None,
            chosen(parts["day"]) or None,
        ) == tuple(value or None for value in sent.values())

    def test_a_datetime_is_split_by_its_date_alone(self):
        parts = drawn(self.widget(), datetime.datetime(2021, 3, 14, 10, 30, 5))

        year = parts["year"]
        shown = year.get("value") if year.name == "input" else chosen(year)
        assert (shown, chosen(parts["month"]), chosen(parts["day"])) == (
            "2021",
            "03",
            "14",
        )

    def test_a_part_the_max_resolution_leaves_out_is_refused_if_it_is_sent_anyway(self):
        class Form(forms.Form):
            born = PartialDateField(max_resolution="month", widget=self.widget())

        form = Form({"born_year": "2021", "born_month": "03", "born_day": "14"})

        assert form.has_error("born", code="day_not_allowed")

    def test_only_the_year_is_required(self):
        class Form(forms.Form):
            born = PartialDateField(widget=self.widget())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        required = {
            part: soup.find(attrs={"data-partial-date-part": part}).has_attr("required")
            for part in ("year", "month", "day")
        }
        assert required == {"year": True, "month": False, "day": False}


class TestPartialDateInput(ThreePartWidget):
    widget = PartialDateInput

    def test_the_year_is_a_text_input_of_four_digits(self):
        year = drawn(PartialDateInput())["year"]

        assert year.name == "input"
        assert year["type"] == "text"
        assert year["maxlength"] == "4"

    def test_the_month_and_the_day_are_selects_of_twelve_and_of_31(self):
        parts = drawn(PartialDateInput())

        months = [option["value"] for option in parts["month"]("option")]
        days = [option["value"] for option in parts["day"]("option")]
        assert months == ["", *(f"{number:02}" for number in range(1, 13))]
        assert days == ["", *(f"{number:02}" for number in range(1, 32))]


class TestPartialDateSelect(ThreePartWidget):
    widget = PartialDateSelect

    def years(self, value=None):
        year = drawn(PartialDateSelect(), value)["year"]
        return [option["value"] for option in year("option") if option["value"]]

    def test_the_year_is_a_select(self):
        assert drawn(PartialDateSelect())["year"].name == "select"

    def test_the_years_run_from_this_year_back_a_hundred_latest_first(self):
        this_year = datetime.date.today().year

        assert self.years() == [
            f"{year:04}" for year in range(this_year, this_year - 101, -1)
        ]

    def test_a_held_year_that_is_not_on_the_list_is_still_an_option(self):
        parts = drawn(PartialDateSelect(), "1850-03")

        assert "1850" in self.years("1850-03")
        assert chosen(parts["year"]) == "1850"

    def test_a_year_on_the_list_is_chosen(self):
        parts = drawn(PartialDateSelect(), "2020")

        assert chosen(parts["year"]) == "2020"

    def test_the_years_run_from_the_latest_limits_year_down_to_the_earliests(self):
        class Form(forms.Form):
            born = PartialDateField(
                min_value="1998-03-15", max_value="2004-09", widget=PartialDateSelect()
            )

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        years = soup.find(attrs={"data-partial-date-part": "year"})("option")
        assert [option["value"] for option in years if option["value"]] == [
            f"{year}" for year in range(2004, 1997, -1)
        ]

    def test_with_no_earliest_date_the_years_reach_a_hundred_back_from_the_latest(
        self,
    ):
        class Form(forms.Form):
            born = PartialDateField(max_value="2004-09", widget=PartialDateSelect())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        years = soup.find(attrs={"data-partial-date-part": "year"})("option")
        assert [option["value"] for option in years if option["value"]] == [
            f"{year}" for year in range(2004, 1903, -1)
        ]

    def test_with_a_latest_date_in_the_first_hundred_years_the_years_stop_at_0001(
        self,
    ):
        class Form(forms.Form):
            born = PartialDateField(max_value="0050", widget=PartialDateSelect())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        years = soup.find(attrs={"data-partial-date-part": "year"})("option")
        values = [option["value"] for option in years if option["value"]]
        assert values == [f"{year:04}" for year in range(50, 0, -1)]

    def test_with_no_latest_date_the_years_start_this_year(self):
        this_year = datetime.date.today().year

        class Form(forms.Form):
            born = PartialDateField(min_value="1998", widget=PartialDateSelect())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        years = soup.find(attrs={"data-partial-date-part": "year"})("option")
        assert [option["value"] for option in years if option["value"]] == [
            f"{year}" for year in range(this_year, 1997, -1)
        ]

    def test_with_no_latest_date_and_an_earliest_in_the_future_the_years_run_a_hundred_on(
        self,
    ):
        first = datetime.date.today().year + 5

        class Form(forms.Form):
            born = PartialDateField(min_value=f"{first}-06", widget=PartialDateSelect())

        soup = BeautifulSoup(str(Form()["born"]), "html.parser")

        years = soup.find(attrs={"data-partial-date-part": "year"})("option")
        assert [option["value"] for option in years if option["value"]] == [
            f"{year}" for year in range(first + 100, first - 1, -1)
        ]

    def test_a_held_year_outside_the_limits_is_put_first_and_chosen(self):
        class Form(forms.Form):
            born = PartialDateField(
                min_value="1998", max_value="2004", widget=PartialDateSelect()
            )

        form = Form({"born_year": "1990", "born_month": "03"})
        soup = BeautifulSoup(str(form["born"]), "html.parser")

        year = soup.find(attrs={"data-partial-date-part": "year"})
        values = [option["value"] for option in year("option") if option["value"]]
        assert values == ["1990", *(f"{n}" for n in range(2004, 1997, -1))]
        assert chosen(year) == "1990"


FRUIT = [("a", "Apple"), ("b", "Banana"), ("c", "Cherry")]
# What a Tom Select widget's media names: the copy of Tom Select the package
# ships before the script that starts it, and Tom Select's stylesheet before
# the package's.
TOM_SELECT_JS = [
    "mvp_forms/vendor/tom-select/tom-select.complete.min.js",
    "mvp_forms/controls.js",
    "mvp_forms/tomselect.js",
]
TOM_SELECT_CSS = {
    "all": [
        "mvp_forms/vendor/tom-select/tom-select.min.css",
        "mvp_forms/tomselect.css",
    ]
}


def select_of(widget, value=None):
    """Return the select the widget draws."""
    return BeautifulSoup(widget.render("field", value), "html.parser").select_one(
        "select"
    )


def selected_values(select):
    """Return the values of the options the select holds as chosen."""
    return [option["value"] for option in select.find_all("option", selected=True)]


class TestTomSelectMultiple:
    def test_it_draws_a_multiple_select_holding_every_choice(self):
        select = select_of(TomSelectMultiple(choices=FRUIT))

        assert select.has_attr("multiple")
        assert [each["value"] for each in select.find_all("option")] == ["a", "b", "c"]

    def test_it_writes_no_setting_when_none_is_stated(self):
        select = select_of(TomSelectMultiple(choices=FRUIT))

        assert json.loads(select["data-tom-select"]) == {}

    def test_its_media_names_tom_select_before_the_script(self):
        media = TomSelectMultiple().media

        assert media._js == TOM_SELECT_JS
        assert media._css == TOM_SELECT_CSS

    def test_the_developers_attrs_are_kept_beside_the_attribute(self):
        widget = TomSelectMultiple(
            attrs={"class": "mine", "data-role": "picker"}, choices=FRUIT
        )

        select = select_of(widget)

        assert select["class"] == ["mine"]
        assert select["data-role"] == "picker"
        assert json.loads(select["data-tom-select"]) == {}

    def test_a_subclass_is_drawn_as_its_parent_is(self):
        class Teams(TomSelectMultiple):
            pass

        select = select_of(Teams(choices=FRUIT))

        assert json.loads(select["data-tom-select"]) == {}
        assert Teams().media._js == TOM_SELECT_JS

    def test_grouped_choices_are_drawn_as_option_groups(self):
        widget = TomSelectMultiple(
            choices=[("Fruit", FRUIT[:2]), ("Vegetable", [("d", "Dill")]), ("e", "Egg")]
        )

        select = select_of(widget)

        groups = {
            group["label"]: [each["value"] for each in group.find_all("option")]
            for group in select.find_all("optgroup")
        }
        assert groups == {"Fruit": ["a", "b"], "Vegetable": ["d"]}

    def test_initial_values_are_drawn_as_chosen(self):
        select = select_of(TomSelectMultiple(choices=FRUIT), ["a", "c"])

        assert selected_values(select) == ["a", "c"]


class TestWhatTheTomSelectMultipleFieldReceives:
    @staticmethod
    def fields(field_class, **kwargs):
        """Return the field with the stock widget and with the Tom Select one."""
        return (
            field_class(widget=forms.SelectMultiple, **kwargs),
            field_class(widget=TomSelectMultiple, **kwargs),
        )

    @staticmethod
    def received(field, entries):
        """Return what the field cleans the entries to, as its form would."""
        data = QueryDict(mutable=True)
        data.setlist("field", entries)
        return field.clean(field.widget.value_from_datadict(data, {}, "field"))

    @pytest.mark.parametrize(
        ("field_class", "kwargs", "entries"),
        [
            (forms.MultipleChoiceField, {"choices": FRUIT}, ["a", "c"]),
            (
                forms.TypedMultipleChoiceField,
                {"choices": [("1", "One"), ("2", "Two")], "coerce": int},
                ["1", "2"],
            ),
        ],
    )
    def test_a_field_cleans_what_it_cleans_from_a_stock_select(
        self, field_class, kwargs, entries
    ):
        stock, tom = self.fields(field_class, **kwargs)

        assert self.received(tom, entries) == self.received(stock, entries)

    @pytest.mark.django_db
    def test_a_model_field_cleans_to_the_same_objects(self):
        queryset = Group.objects.all()
        names = ["Editors", "Readers"]
        pks = [str(Group.objects.create(name=name).pk) for name in names]
        stock, tom = self.fields(forms.ModelMultipleChoiceField, queryset=queryset)

        assert list(self.received(tom, pks)) == list(self.received(stock, pks))
        assert len(self.received(tom, pks)) == 2

    @pytest.mark.parametrize(
        ("field_class", "kwargs"),
        [
            (forms.MultipleChoiceField, {"choices": FRUIT}),
            (
                forms.TypedMultipleChoiceField,
                {"choices": FRUIT, "coerce": str},
            ),
        ],
    )
    def test_a_value_not_among_the_choices_is_refused(self, field_class, kwargs):
        stock, tom = self.fields(field_class, **kwargs)

        with pytest.raises(forms.ValidationError) as refused:
            self.received(tom, ["nowhere"])

        with pytest.raises(forms.ValidationError) as refused_stock:
            self.received(stock, ["nowhere"])
        assert refused.value.code == refused_stock.value.code == "invalid_choice"

    @pytest.mark.django_db
    def test_a_model_value_not_among_the_choices_is_refused(self):
        stock, tom = self.fields(
            forms.ModelMultipleChoiceField, queryset=Group.objects.all()
        )

        with pytest.raises(forms.ValidationError) as refused:
            self.received(tom, ["999"])

        with pytest.raises(forms.ValidationError) as refused_stock:
            self.received(stock, ["999"])
        assert refused.value.code == refused_stock.value.code == "invalid_choice"


class TestTomSelect:
    def test_it_draws_a_single_select_holding_every_choice(self):
        select = select_of(TomSelect(choices=FRUIT))

        assert not select.has_attr("multiple")
        assert [each["value"] for each in select.find_all("option")] == ["a", "b", "c"]

    def test_it_writes_no_setting_when_none_is_stated(self):
        select = select_of(TomSelect(choices=FRUIT))

        assert json.loads(select["data-tom-select"]) == {}

    def test_its_media_names_tom_select_before_the_script(self):
        media = TomSelect().media

        assert media._js == TOM_SELECT_JS
        assert media._css == TOM_SELECT_CSS

    def test_the_developers_attrs_are_kept_beside_the_attribute(self):
        widget = TomSelect(
            attrs={"class": "mine", "data-role": "picker"}, choices=FRUIT
        )

        select = select_of(widget)

        assert select["class"] == ["mine"]
        assert select["data-role"] == "picker"
        assert json.loads(select["data-tom-select"]) == {}

    def test_a_subclass_is_drawn_as_its_parent_is(self):
        class Teams(TomSelect):
            pass

        select = select_of(Teams(choices=FRUIT))

        assert json.loads(select["data-tom-select"]) == {}
        assert Teams().media._js == TOM_SELECT_JS

    def test_grouped_choices_are_drawn_as_option_groups(self):
        widget = TomSelect(
            choices=[("Fruit", FRUIT[:2]), ("Vegetable", [("d", "Dill")]), ("e", "Egg")]
        )

        select = select_of(widget)

        groups = {
            group["label"]: [each["value"] for each in group.find_all("option")]
            for group in select.find_all("optgroup")
        }
        assert groups == {"Fruit": ["a", "b"], "Vegetable": ["d"]}

    def test_the_initial_value_is_drawn_as_chosen(self):
        select = select_of(TomSelect(choices=FRUIT), "b")

        assert selected_values(select) == ["b"]

    def test_the_empty_choice_is_drawn_as_an_option(self):
        select = select_of(TomSelect(choices=[("", "None"), *FRUIT]))

        assert [each["value"] for each in select.find_all("option")] == [
            "",
            "a",
            "b",
            "c",
        ]


class TestWhatTheTomSelectFieldReceives:
    @staticmethod
    def fields(field_class, **kwargs):
        """Return the field with the stock widget and with the Tom Select one."""
        return (
            field_class(widget=forms.Select, **kwargs),
            field_class(widget=TomSelect, **kwargs),
        )

    @staticmethod
    def received(field, entry):
        """Return what the field cleans the entry to, as its form would."""
        data = QueryDict(mutable=True)
        data["field"] = entry
        return field.clean(field.widget.value_from_datadict(data, {}, "field"))

    @pytest.mark.parametrize(
        ("field_class", "kwargs", "entry"),
        [
            (forms.ChoiceField, {"choices": FRUIT}, "b"),
            (
                forms.TypedChoiceField,
                {"choices": [("1", "One"), ("2", "Two")], "coerce": int},
                "2",
            ),
            (
                forms.ChoiceField,
                {"choices": [("", "None"), *FRUIT], "required": False},
                "",
            ),
            (
                forms.TypedChoiceField,
                {
                    "choices": [("", "None"), ("1", "One")],
                    "coerce": int,
                    "required": False,
                    "empty_value": None,
                },
                "",
            ),
        ],
    )
    def test_a_field_cleans_what_it_cleans_from_a_stock_select(
        self, field_class, kwargs, entry
    ):
        stock, tom = self.fields(field_class, **kwargs)

        assert self.received(tom, entry) == self.received(stock, entry)

    @pytest.mark.django_db
    def test_a_model_field_cleans_to_the_same_object(self):
        pk = str(Group.objects.create(name="Editors").pk)
        stock, tom = self.fields(forms.ModelChoiceField, queryset=Group.objects.all())

        assert self.received(tom, pk) == self.received(stock, pk)
        assert self.received(tom, pk).name == "Editors"

    @pytest.mark.django_db
    def test_a_model_field_that_is_optional_cleans_the_empty_entry_to_none(self):
        stock, tom = self.fields(
            forms.ModelChoiceField, queryset=Group.objects.all(), required=False
        )

        assert self.received(tom, "") is None
        assert self.received(stock, "") is None

    @pytest.mark.parametrize(
        ("field_class", "kwargs"),
        [
            (forms.ChoiceField, {"choices": FRUIT}),
            (forms.TypedChoiceField, {"choices": FRUIT, "coerce": str}),
        ],
    )
    def test_a_value_not_among_the_choices_is_refused(self, field_class, kwargs):
        stock, tom = self.fields(field_class, **kwargs)

        with pytest.raises(forms.ValidationError) as refused:
            self.received(tom, "nowhere")

        with pytest.raises(forms.ValidationError) as refused_stock:
            self.received(stock, "nowhere")
        assert refused.value.code == refused_stock.value.code == "invalid_choice"

    @pytest.mark.django_db
    def test_a_model_value_not_among_the_choices_is_refused(self):
        stock, tom = self.fields(forms.ModelChoiceField, queryset=Group.objects.all())

        with pytest.raises(forms.ValidationError) as refused:
            self.received(tom, "999")

        with pytest.raises(forms.ValidationError) as refused_stock:
            self.received(stock, "999")
        assert refused.value.code == refused_stock.value.code == "invalid_choice"

    def test_a_required_field_refuses_the_empty_entry(self):
        stock, tom = self.fields(forms.ChoiceField, choices=[("", "None"), *FRUIT])

        with pytest.raises(forms.ValidationError) as refused:
            self.received(tom, "")

        with pytest.raises(forms.ValidationError) as refused_stock:
            self.received(stock, "")
        assert refused.value.code == refused_stock.value.code == "required"


def settings_of(widget):
    """Return the settings the widget writes on the select it draws."""
    return json.loads(select_of(widget)["data-tom-select"])


class TestTheSettingsOfBothWidgets:
    @pytest.fixture(params=[TomSelect, TomSelectMultiple])
    def widget_class(self, request):
        return request.param

    def test_a_placeholder_is_written_under_tom_selects_name(self, widget_class):
        widget = widget_class(choices=FRUIT, placeholder="Pick one")

        assert settings_of(widget) == {"placeholder": "Pick one"}

    def test_the_clear_button_is_written_as_a_plugin(self, widget_class):
        widget = widget_class(choices=FRUIT, clear_button=True)

        assert settings_of(widget) == {"plugins": ["clear_button"]}

    def test_a_clear_button_that_is_not_wanted_is_not_written(self, widget_class):
        widget = widget_class(choices=FRUIT, clear_button=False)

        assert settings_of(widget) == {}

    def test_no_setting_is_written_for_one_that_is_not_stated(self, widget_class):
        widget = widget_class(choices=FRUIT, placeholder="Pick one")

        assert "plugins" not in settings_of(widget)

    def test_the_settings_are_written_beside_the_developers_attrs(self, widget_class):
        widget = widget_class(
            attrs={"class": "mine"}, choices=FRUIT, placeholder="Pick one"
        )

        select = select_of(widget)

        assert select["class"] == ["mine"]
        assert json.loads(select["data-tom-select"]) == {"placeholder": "Pick one"}

    def test_the_settings_are_taken_by_name_only(self, widget_class):
        with pytest.raises(TypeError):
            widget_class(None, FRUIT, "Pick one")

    def test_a_lazy_placeholder_is_written_in_the_language_active_when_drawn(
        self, widget_class
    ):
        lazy = gettext_lazy("This field is required.")
        widget = widget_class(choices=FRUIT, placeholder=lazy)

        with translation.override("en"):
            english = settings_of(widget)["placeholder"]
            in_english = str(lazy)
        with translation.override("de"):
            german = settings_of(widget)["placeholder"]
            in_german = str(lazy)

        assert in_english != in_german
        assert (english, german) == (in_english, in_german)

    @pytest.mark.parametrize("value", ["", 3, b"bytes", ["a"]])
    def test_a_placeholder_that_is_not_text_or_is_empty_is_refused(
        self, widget_class, value
    ):
        with pytest.raises(ValueError, match="placeholder"):
            widget_class(placeholder=value)

    @pytest.mark.parametrize("value", [1, 0, "yes"])
    def test_a_clear_button_that_is_not_true_or_false_is_refused(
        self, widget_class, value
    ):
        with pytest.raises(ValueError, match="clear_button"):
            widget_class(clear_button=value)


class TestTheOpenListOfBothWidgets:
    @pytest.fixture(params=[TomSelect, TomSelectMultiple])
    def widget_class(self, request):
        return request.param

    def test_an_open_list_is_written_as_a_bare_attribute(self, widget_class):
        widget = widget_class(choices=FRUIT, open_list=True)

        select = select_of(widget)

        assert select["data-open-list"] == ""

    def test_a_list_that_fills_is_written_as_fill(self, widget_class):
        widget = widget_class(choices=FRUIT, open_list="fill")

        assert select_of(widget)["data-open-list"] == "fill"

    @pytest.mark.parametrize("stated", [None, False])
    def test_no_attribute_is_written_for_a_list_that_is_not_open(
        self, widget_class, stated
    ):
        widget = widget_class(choices=FRUIT, open_list=stated)

        assert not select_of(widget).has_attr("data-open-list")

    def test_the_attribute_is_not_a_setting_of_the_control(self, widget_class):
        widget = widget_class(choices=FRUIT, open_list=True)

        assert settings_of(widget) == {}

    def test_an_attribute_the_developer_wrote_is_kept_when_no_option_is_stated(
        self, widget_class
    ):
        widget = widget_class(choices=FRUIT, attrs={"data-open-list": "fill"})

        assert select_of(widget)["data-open-list"] == "fill"

    @pytest.mark.parametrize("value", [1, 0, "open", ""])
    def test_an_open_list_that_is_not_true_false_or_fill_is_refused(
        self, widget_class, value
    ):
        with pytest.raises(ValueError, match="open_list"):
            widget_class(open_list=value)


class TestTheSettingsOfTomSelectMultiple:
    def test_the_remove_button_is_written_as_a_plugin(self):
        widget = TomSelectMultiple(choices=FRUIT, remove_button=True)

        assert settings_of(widget) == {"plugins": ["remove_button"]}

    def test_both_buttons_are_written_as_plugins(self):
        widget = TomSelectMultiple(choices=FRUIT, clear_button=True, remove_button=True)

        assert settings_of(widget) == {"plugins": ["clear_button", "remove_button"]}

    def test_the_largest_number_of_values_is_written_as_max_items(self):
        widget = TomSelectMultiple(choices=FRUIT, max_items=3)

        assert settings_of(widget) == {"maxItems": 3}

    def test_every_setting_is_written_together(self):
        widget = TomSelectMultiple(
            choices=FRUIT,
            placeholder="Pick some",
            clear_button=True,
            remove_button=True,
            max_items=2,
        )

        assert settings_of(widget) == {
            "placeholder": "Pick some",
            "maxItems": 2,
            "plugins": ["clear_button", "remove_button"],
        }

    @pytest.mark.parametrize("value", [1, 0, "yes"])
    def test_a_remove_button_that_is_not_true_or_false_is_refused(self, value):
        with pytest.raises(ValueError, match="remove_button"):
            TomSelectMultiple(remove_button=value)

    @pytest.mark.parametrize("value", [True, False, 2.0, "2", 0, -1])
    def test_a_largest_number_that_is_not_a_whole_number_above_zero_is_refused(
        self, value
    ):
        with pytest.raises(ValueError, match="max_items"):
            TomSelectMultiple(max_items=value)

    def test_a_largest_number_of_one_is_accepted_and_the_field_still_gets_a_list(
        self,
    ):
        field = forms.MultipleChoiceField(
            choices=FRUIT, widget=TomSelectMultiple(max_items=1)
        )
        data = QueryDict(mutable=True)
        data.setlist("field", ["b"])

        assert settings_of(field.widget) == {"maxItems": 1}
        assert field.clean(field.widget.value_from_datadict(data, {}, "field")) == ["b"]


class TestACountedTomSelectMultiple:
    def test_it_turns_on_the_checkbox_and_search_box_plugins(self):
        widget = TomSelectMultiple(choices=FRUIT, counted=True)

        assert settings_of(widget) == {
            "plugins": ["checkbox_options", "dropdown_input"]
        }

    def test_its_plugins_follow_the_clear_button(self):
        widget = TomSelectMultiple(choices=FRUIT, clear_button=True, counted=True)

        assert settings_of(widget)["plugins"] == [
            "clear_button",
            "checkbox_options",
            "dropdown_input",
        ]

    def test_it_writes_the_two_words_it_is_given_on_the_select(self):
        widget = TomSelectMultiple(
            choices=FRUIT, counted=True, none_text="None yet", count_text="chosen"
        )

        select = select_of(widget)

        assert (select["data-none-text"], select["data-count-text"]) == (
            "None yet",
            "chosen",
        )

    def test_it_writes_both_words_when_none_is_stated(self):
        select = select_of(TomSelectMultiple(choices=FRUIT, counted=True))

        assert select["data-none-text"]
        assert select["data-count-text"]

    def test_a_lazy_word_is_written_in_the_language_active_when_drawn(self):
        lazy = gettext_lazy("This field is required.")
        widget = TomSelectMultiple(choices=FRUIT, counted=True, count_text=lazy)

        with translation.override("en"):
            english = select_of(widget)["data-count-text"]
            in_english = str(lazy)
        with translation.override("de"):
            german = select_of(widget)["data-count-text"]
            in_german = str(lazy)

        assert in_english != in_german
        assert (english, german) == (in_english, in_german)

    @pytest.mark.parametrize("counted", [None, False])
    def test_a_widget_that_is_not_counted_writes_no_words(self, counted):
        select = select_of(TomSelectMultiple(choices=FRUIT, counted=counted))

        assert not select.has_attr("data-none-text")
        assert not select.has_attr("data-count-text")
        assert "plugins" not in json.loads(select["data-tom-select"])

    @pytest.mark.parametrize("value", [1, 0, "yes"])
    def test_counted_that_is_not_true_or_false_is_refused(self, value):
        with pytest.raises(ValueError, match="counted"):
            TomSelectMultiple(counted=value)

    @pytest.mark.parametrize("name", ["none_text", "count_text"])
    @pytest.mark.parametrize("value", ["", 3, ["a"]])
    def test_a_word_that_is_not_text_or_is_empty_is_refused(self, name, value):
        with pytest.raises(ValueError, match=name):
            TomSelectMultiple(counted=True, **{name: value})

    @pytest.mark.parametrize("name", ["none_text", "count_text"])
    def test_a_word_for_a_control_that_is_not_counted_is_refused(self, name):
        with pytest.raises(ValueError, match=name):
            TomSelectMultiple(**{name: "chosen"})

    def test_a_remove_button_on_a_counted_control_is_refused(self):
        with pytest.raises(ValueError, match="remove_button"):
            TomSelectMultiple(counted=True, remove_button=True)


class TestTheSettingsOfTomSelect:
    @pytest.mark.parametrize(
        "name", ["remove_button", "max_items", "counted", "none_text", "count_text"]
    )
    def test_a_setting_only_the_multiple_widget_has_is_refused(self, name):
        with pytest.raises(TypeError, match=name):
            TomSelect(**{name: True})


class Marker:
    """Plays the GEOS point a GeoDjango model holds."""

    def __init__(self, x, y, srid=4326, z=None):
        self.x = x
        self.y = y
        self.srid = srid
        self.z = z


class TestTimeZoneSelect:
    @staticmethod
    def groups(select):
        """Return each option group's label with the values it holds."""
        return {
            group["label"]: [each["value"] for each in group.find_all("option")]
            for group in select.find_all("optgroup")
        }

    def test_it_groups_the_timezone_fields_choices_by_region(self):
        field = TimeZoneFormField(widget=TimeZoneSelect)

        groups = self.groups(select_of(field.widget))

        assert "Europe/Berlin" in groups["Europe"]
        assert "America/Argentina/Buenos_Aires" in groups["America"]
        assert "Europe/Berlin" not in groups["America"]

    def test_regions_are_in_alphabetical_order_with_other_last(self):
        field = TimeZoneFormField(widget=TimeZoneSelect)

        labels = list(self.groups(select_of(field.widget)))

        assert labels[-1] == "Other"
        assert labels[:-1] == sorted(labels[:-1])

    def test_a_name_with_no_region_is_listed_under_other(self):
        field = TimeZoneFormField(widget=TimeZoneSelect)

        groups = self.groups(select_of(field.widget))

        assert "UTC" in groups["Other"]

    def test_every_choice_is_drawn_once(self):
        field = TimeZoneFormField(widget=TimeZoneSelect)

        drawn = [each["value"] for each in select_of(field.widget).find_all("option")]

        assert sorted(drawn) == sorted(str(value) for value, _ in field.choices)

    def test_each_option_keeps_the_label_the_field_gave_it(self):
        field = TimeZoneFormField(
            widget=TimeZoneSelect, choices_display="WITH_GMT_OFFSET"
        )
        labels = {str(value): label for value, label in field.choices}

        option = select_of(field.widget).find("option", value="Asia/Kolkata")

        assert option.text == labels["Asia/Kolkata"]
        assert option.find_parent("optgroup")["label"] == "Asia"

    def test_the_empty_choice_is_drawn_first_outside_every_group(self):
        widget = TimeZoneSelect(
            choices=[("", "No timezone"), ("Europe/Paris", "Europe/Paris")]
        )

        first = select_of(widget).find("option")

        assert first["value"] == ""
        assert first.find_parent("optgroup") is None

    def test_choices_already_in_groups_are_drawn_as_they_are(self):
        widget = TimeZoneSelect(
            choices=[("Home", [("Europe/Berlin", "Berlin")]), ("UTC", "UTC")]
        )

        select = select_of(widget)

        assert self.groups(select) == {"Home": ["Europe/Berlin"]}
        assert select.find("option", value="UTC").find_parent("optgroup") is None

    def test_a_timezone_object_is_drawn_as_chosen(self):
        field = TimeZoneFormField(widget=TimeZoneSelect)

        select = select_of(field.widget, zoneinfo.ZoneInfo("Europe/Berlin"))

        assert selected_values(select) == ["Europe/Berlin"]

    def test_it_is_a_tom_select_control_with_the_settings_stated(self):
        widget = TimeZoneSelect(placeholder="Pick a timezone", choices=[("UTC", "UTC")])

        select = select_of(widget)

        assert json.loads(select["data-tom-select"]) == {
            "placeholder": "Pick a timezone"
        }
        assert widget.media._js == TOM_SELECT_JS
        assert widget.media._css == TOM_SELECT_CSS

    def test_the_field_cleans_the_chosen_name_to_a_timezone(self):
        class PlaceForm(forms.Form):
            timezone = TimeZoneFormField(widget=TimeZoneSelect)

        form = PlaceForm(data={"timezone": "Asia/Tokyo"})

        assert form.is_valid()
        assert form.cleaned_data["timezone"] == zoneinfo.ZoneInfo("Asia/Tokyo")

    def test_the_field_rejects_a_name_that_is_no_timezone(self):
        class PlaceForm(forms.Form):
            timezone = TimeZoneFormField(widget=TimeZoneSelect)

        form = PlaceForm(data={"timezone": "Europe/Atlantis"})

        assert not form.is_valid()

    def test_it_draws_without_django_timezone_field_installed(self):
        # A fresh interpreter in which django-timezone-field cannot be imported
        # once the project has started, as in a project that has not installed
        # it. The demo's own shell, django-mvp, needs it while it starts.
        script = (
            "import sys, zoneinfo\n"
            "import django\n"
            "django.setup()\n"
            "sys.modules['timezone_field'] = None\n"
            "from django import forms\n"
            "from mvp_forms.widgets import TimeZoneSelect\n"
            "names = sorted(zoneinfo.available_timezones())\n"
            "field = forms.ChoiceField(\n"
            "    choices=[(name, name) for name in names], widget=TimeZoneSelect\n"
            ")\n"
            "html = field.widget.render('timezone', 'Europe/Berlin')\n"
            "assert '<optgroup label=\"Europe\">' in html\n"
            "assert 'selected' in html\n"
        )

        result = subprocess.run(  # noqa: S603 - runs this interpreter on a fixed script
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            check=False,
            cwd=Path(__file__).resolve().parent.parent,
            env={**os.environ, "DJANGO_SETTINGS_MODULE": "tests.settings"},
        )

        assert result.returncode == 0, result.stderr


class TestPointInputAttrs:
    def drawn(self, **attrs):
        html = PointInput(attrs=attrs).render("place", None, attrs={"id": "id_place"})
        return BeautifulSoup(html, "html.parser").find_all("input")

    def test_the_attrs_reach_both_inputs(self):
        latitude, longitude = self.drawn(**{"data-role": "spot"})

        assert latitude["data-role"] == "spot"
        assert longitude["data-role"] == "spot"

    def test_each_part_keeps_its_own_name_for_a_reader_without_attrs_to_say_otherwise(
        self,
    ):
        latitude, longitude = self.drawn(**{"data-role": "spot"})

        assert latitude["aria-label"] != longitude["aria-label"]
        assert latitude["aria-label"]
        assert longitude["aria-label"]

    def test_a_name_the_developer_states_replaces_each_parts_own(self):
        latitude, longitude = self.drawn(**{"aria-label": "Spot"})

        assert latitude["aria-label"] == "Spot"
        assert longitude["aria-label"] == "Spot"


class TestPointInput:
    @pytest.mark.parametrize(
        "value",
        [
            Marker(-0.1278, 51.5074),
            Marker(-0.1278, 51.5074, srid=None),
            "POINT(-0.1278 51.5074)",
            "SRID=4326;POINT(-0.1278 51.5074)",
            "srid=4326; point ( -0.1278   51.5074 )",
            (51.5074, -0.1278),
            [51.5074, -0.1278],
        ],
    )
    def test_decompress_reads_a_point_as_latitude_then_longitude(self, value):
        assert PointInput().decompress(value) == [
            Decimal("51.5074"),
            Decimal("-0.1278"),
        ]

    @pytest.mark.parametrize("value", [None, "", "  "])
    def test_decompress_reads_nothing_as_two_empty_halves(self, value):
        assert PointInput().decompress(value) == [None, None]

    def test_decompress_keeps_each_digit_a_float_is_written_with(self):
        assert PointInput().decompress(Marker(0.00005, 51.50740123)) == [
            Decimal("51.50740123"),
            Decimal("0.00005"),
        ]

    @pytest.mark.parametrize(
        ("value", "named"),
        [
            (Marker(1, 2, srid=3857), "3857"),
            ("SRID=3857;POINT(1 2)", "3857"),
            (Marker(1, 2, z=12.0), "height"),
            ("POINT Z (1 2 3)", "two-dimensional"),
            ("POINT(1 2 3)", "two-dimensional"),
            ("POINT EMPTY", "two-dimensional"),
            ("LINESTRING(1 2, 3 4)", "two-dimensional"),
            ("not a point", "two-dimensional"),
            ((1, 2, 3), "pair"),
            ((51.5, None), "latitude and a longitude"),
            (("51.5", ""), "latitude and a longitude"),
        ],
    )
    def test_decompress_refuses_a_point_the_form_cannot_show(self, value, named):
        with pytest.raises(ValueError, match=named):
            PointInput().decompress(value)

    def test_it_has_a_masked_part_for_each_half(self):
        widget = PointInput()

        assert [type(part) for part in widget.widgets] == [CoordinateMaskInput] * 2

    def test_it_names_the_script_in_its_media(self):
        assert "mvp_forms/imask.js" in str(PointInput().media)

    def test_the_parts_carry_a_label_for_a_screen_reader_each(self):
        class Form(forms.Form):
            place = PointField()

        soup = BeautifulSoup(str(Form()["place"]), "html.parser")
        latitude, longitude = soup.find_all("input")

        assert latitude["aria-label"] != longitude["aria-label"]
        assert latitude["name"] == "place_0"
        assert longitude["name"] == "place_1"

    def test_each_part_is_told_its_own_halfs_bounds_and_places(self):
        class Form(forms.Form):
            place = PointField(
                min_latitude=40,
                max_latitude=60,
                min_longitude=-10.5,
                max_longitude=10,
                decimal_places=2,
            )

        soup = BeautifulSoup(str(Form()["place"]), "html.parser")
        latitude, longitude = (
            json.loads(each["data-imask"]) for each in soup.find_all("input")
        )

        assert (latitude["min"], latitude["max"], latitude["scale"]) == (40, 60, 2)
        assert (longitude["min"], longitude["max"], longitude["scale"]) == (
            -10.5,
            10,
            2,
        )

    def test_the_parts_are_drawn_holding_the_initial_point(self):
        class Form(forms.Form):
            place = PointField()

        form = Form(initial={"place": Marker(-0.1278, 51.5074)})
        soup = BeautifulSoup(str(form["place"]), "html.parser")
        latitude, longitude = soup.find_all("input")

        assert latitude["value"] == "51.5074"
        assert longitude["value"] == "-0.1278"

    def test_a_point_it_cannot_show_raises_when_the_form_is_drawn(self):
        class Form(forms.Form):
            place = PointField()

        form = Form(initial={"place": Marker(1, 2, srid=3857)})

        with pytest.raises(ValueError, match="3857"):
            str(form["place"])


class StoredImage:
    """A stored file as a model hands it to a form: a name and an address."""

    def __init__(self, name):
        self.name = name
        self.url = f"/media/{name}"

    def __str__(self):
        return self.name


def image_input_of(widget, value=None, **attrs):
    """Return the group an image input draws."""
    html = widget.render("photo", value, attrs={"id": "id_photo", **attrs})
    return BeautifulSoup(html, "html.parser").find(attrs={"data-image-input": True})


class TestRangeInput:
    @pytest.mark.parametrize(
        ("value", "ends"),
        [
            (None, [None, None]),
            ((10, 20), [10, 20]),
            ([10, None], [10, None]),
            (slice(10, 20), [10, 20]),
            (slice(None, 20), [None, 20]),
        ],
    )
    def test_decompress_reads_a_pair_a_slice_or_nothing(self, value, ends):
        assert RangeInput().decompress(value) == ends

    @pytest.mark.parametrize(
        ("widget", "kind"),
        [
            (RangeInput(), "number"),
            (DateRangeInput(), "date"),
            (DateTimeRangeInput(), "datetime-local"),
        ],
    )
    def test_it_draws_two_inputs_of_its_kind(self, widget, kind):
        soup = BeautifulSoup(widget.render("span", None), "html.parser")

        low, high = soup.find_all("input")

        assert (low["type"], high["type"]) == (kind, kind)
        assert (low["name"], high["name"]) == ("span_0", "span_1")

    @pytest.mark.parametrize(
        ("widget", "value", "written"),
        [
            (DateRangeInput(), slice(datetime.date(2024, 3, 1), None), "2024-03-01"),
            (
                DateTimeRangeInput(),
                slice(datetime.datetime(2024, 3, 1, 9, 30), None),
                "2024-03-01T09:30",
            ),
        ],
    )
    def test_a_date_is_written_as_its_input_reads_it(self, widget, value, written):
        soup = BeautifulSoup(widget.render("span", value), "html.parser")

        low, high = soup.find_all("input")

        assert low["value"] == written
        assert not high.has_attr("value")

    def test_each_end_is_named_and_the_names_differ(self):
        soup = BeautifulSoup(RangeInput().render("span", None), "html.parser")

        low, high = soup.find_all("input")

        assert low["aria-label"]
        assert low["aria-label"] != high["aria-label"]

    def test_a_compact_range_offers_each_ends_name_as_its_placeholder(self):
        soup = BeautifulSoup(
            RangeInput(compact=True).render("span", None), "html.parser"
        )

        for part in soup.find_all("input"):
            assert part["placeholder"] == part["aria-label"]

    def test_a_compact_range_writes_its_separator_hidden_from_a_screen_reader(self):
        soup = BeautifulSoup(
            DateRangeInput(compact=True, separator="to").render("span", None),
            "html.parser",
        )

        separator = soup.find(attrs={"aria-hidden": "true"})

        assert separator.get_text(strip=True) == "to"
        assert separator.find_previous("input")["name"] == "span_0"
        assert separator.find_next("input")["name"] == "span_1"

    def test_a_lazy_separator_is_read_when_the_field_is_drawn(self):
        widget = RangeInput(compact=True, separator=gettext_lazy("to"))

        with translation.override("en"):
            soup = BeautifulSoup(widget.render("span", None), "html.parser")

        assert soup.find(attrs={"aria-hidden": "true"}).get_text(strip=True) == "to"

    @pytest.mark.parametrize(
        ("settings", "named"),
        [
            ({"joined": "yes"}, "joined"),
            ({"compact": 1}, "compact"),
            ({"joined": True, "compact": True}, "joined or compact"),
            ({"separator": "to"}, "separator"),
            ({"compact": True, "separator": ""}, "separator"),
            ({"compact": True, "separator": 3}, "separator"),
        ],
    )
    def test_a_setting_it_cannot_take_is_refused(self, settings, named):
        with pytest.raises(ValueError, match=named):
            RangeInput(**settings)


class TestImageInput:
    def test_a_stored_image_is_the_thumbnails_source(self):
        group = image_input_of(ImageInput(), StoredImage("people/ada.jpg"))

        assert group.find("img", attrs={"data-image-input-preview": True})["src"] == (
            "/media/people/ada.jpg"
        )
        assert group["data-image-input-stored"] == "/media/people/ada.jpg"

    def test_with_nothing_stored_the_thumbnail_has_no_source(self):
        group = image_input_of(ImageInput())

        preview = group.find("img", attrs={"data-image-input-preview": True})

        assert not preview.has_attr("src")
        assert not group.has_attr("data-image-input-stored")

    def test_the_file_input_is_drawn_with_its_name_and_attributes(self):
        group = image_input_of(ImageInput(attrs={"accept": "image/png"}))

        file_input = group.find("input", attrs={"type": "file"})

        assert file_input["name"] == "photo"
        assert file_input["id"] == "id_photo"
        assert file_input["accept"] == "image/png"

    def test_an_optional_field_holding_an_image_offers_the_removal_checkbox(self):
        widget = ImageInput()
        widget.is_required = False

        group = image_input_of(widget, StoredImage("ada.jpg"))

        checkbox = group.find("input", attrs={"data-image-input-remove": True})
        assert checkbox["name"] == "photo-clear"
        assert checkbox["type"] == "checkbox"

    def test_a_required_field_holding_an_image_offers_no_removal_checkbox(self):
        widget = ImageInput()
        widget.is_required = True

        group = image_input_of(widget, StoredImage("ada.jpg"))

        assert group.find("input", attrs={"type": "checkbox"}) is None

    def test_a_field_holding_nothing_offers_no_removal_checkbox(self):
        group = image_input_of(ImageInput())

        assert group.find("input", attrs={"type": "checkbox"}) is None

    def test_its_media_names_its_script(self):
        assert ImageInput().media._js == [
            "mvp_forms/controls.js",
            "mvp_forms/image-input.js",
        ]

    def test_the_file_name_is_not_shown_unless_asked_for(self):
        group = image_input_of(ImageInput(), StoredImage("people/ada.jpg"))

        assert group.find("a") is None

    def test_show_file_name_links_the_file_by_its_name_without_folders(self):
        group = image_input_of(
            ImageInput(show_file_name=True), StoredImage("people/2025/ada.jpg")
        )

        link = group.find("a")
        assert link["href"] == "/media/people/2025/ada.jpg"
        assert link.get_text() == "ada.jpg"

    def test_a_file_name_holding_markup_is_shown_as_text(self):
        group = image_input_of(
            ImageInput(show_file_name=True), StoredImage("<b>x&y.jpg")
        )

        assert group.find("b") is None
        assert group.find("a").get_text() == "<b>x&y.jpg"

    def test_the_file_input_is_drawn_and_no_picker_button_by_default(self):
        group = image_input_of(ImageInput())

        assert group.find(attrs={"data-image-input-open": True}) is None
        assert not group.has_attr("data-image-input-picker")

    def test_without_the_input_the_thumbnail_is_a_button_the_script_reveals(self):
        group = image_input_of(ImageInput(show_input=False))

        button = group.find(attrs={"data-image-input-open": True})

        assert button.name == "button"
        assert button["type"] == "button"
        assert button.has_attr("hidden")
        assert group.find("input", attrs={"type": "file"}) is not None

    def test_the_picker_button_is_disabled_with_a_disabled_field(self):
        group = image_input_of(ImageInput(show_input=False), disabled=True)

        assert group.find(attrs={"data-image-input-open": True}).has_attr("disabled")

    def test_a_square_thumbnail_six_rem_high_by_default(self):
        frame = image_input_of(ImageInput()).find(
            attrs={"data-image-input-frame": True}
        )

        assert frame["data-height"] == "6"
        assert frame["data-ratio"] == "1"
        assert not frame.has_attr("style")

    def test_aspect_ratio_and_height_are_written_on_the_thumbnail_for_the_script(self):
        frame = image_input_of(ImageInput(aspect_ratio=2.5, height=8)).find(
            attrs={"data-image-input-frame": True}
        )

        assert frame["data-height"] == "8"
        assert frame["data-ratio"] == "2.5"

    def test_a_ratio_is_written_with_a_point_under_any_language(self):
        with translation.override("de"):
            frame = image_input_of(ImageInput(aspect_ratio=2.5, height=1.5)).find(
                attrs={"data-image-input-frame": True}
            )

        assert frame["data-ratio"] == "2.5"
        assert frame["data-height"] == "1.5"

    def test_a_stated_ratio_fills_the_thumbnail_and_none_shows_the_whole_image(self):
        filled = image_input_of(ImageInput(aspect_ratio=3), StoredImage("a.jpg"))
        whole = image_input_of(ImageInput(), StoredImage("a.jpg"))

        assert "object-cover" in filled.find("img")["class"]
        assert "object-contain" in whole.find("img")["class"]

    def test_a_mask_puts_daisyuis_mask_classes_on_the_thumbnail(self):
        frame = image_input_of(ImageInput(mask="squircle")).find(
            attrs={"data-image-input-frame": True}
        )

        assert {"mask", "mask-squircle"} <= set(frame["class"])

    def test_without_a_mask_the_thumbnail_has_no_mask_class(self):
        frame = image_input_of(ImageInput()).find(
            attrs={"data-image-input-frame": True}
        )

        assert not any(name.startswith("mask") for name in frame["class"])

    @pytest.mark.parametrize(
        ("option", "value"),
        [
            ("aspect_ratio", 0),
            ("aspect_ratio", -1),
            ("aspect_ratio", "16/9"),
            ("aspect_ratio", True),
            ("height", 0),
            ("height", "6rem"),
            ("height", False),
            ("align", "centre"),
            ("show_input", "no"),
            ("show_file_name", 1),
            ("horizontal", None),
            ("mask", ""),
            ("mask", 3),
        ],
    )
    def test_a_value_an_option_cannot_take_raises_naming_it(self, option, value):
        with pytest.raises(ValueError, match=option):
            ImageInput(**{option: value})

    def test_the_script_hooks_are_drawn(self):
        group = image_input_of(ImageInput(), StoredImage("a.jpg"))

        for hook in ("frame", "preview", "empty", "status", "revert", "actions"):
            assert group.find(attrs={f"data-image-input-{hook}": True}) is not None

    @pytest.mark.parametrize(
        ("options", "drawn", "absent"),
        [
            ({}, {"flex-col", "items-start"}, {"flex-row", "flex-wrap"}),
            (
                {"horizontal": True},
                {"flex-row", "flex-wrap", "items-center"},
                {"flex-col"},
            ),
            (
                {"horizontal": True, "align": "top"},
                {"flex-row", "flex-wrap", "items-start"},
                {"flex-col", "items-center", "items-end"},
            ),
            (
                {"horizontal": True, "align": "bottom"},
                {"flex-row", "flex-wrap", "items-end"},
                {"flex-col", "items-center", "items-start"},
            ),
        ],
        ids=["stacked", "horizontal", "top", "bottom"],
    )
    def test_the_thumbnail_sits_above_or_beside_the_rest(self, options, drawn, absent):
        group = image_input_of(ImageInput(**options))

        classes = set(group["class"])
        assert drawn <= classes
        assert not absent & classes

    def test_align_is_ignored_while_the_thumbnail_sits_above_the_rest(self):
        group = image_input_of(ImageInput(align="bottom"))

        assert {"flex-col", "items-start"} <= set(group["class"])
        assert "items-end" not in group["class"]


SINGLE_CHOICE_WIDGETS = [ScaleSelect, PillSelect, ChipSelect, CardSelect]
MULTIPLE_CHOICE_WIDGETS = [PillSelectMultiple, ChipSelectMultiple, CardSelectMultiple]
FOLDING_WIDGETS = [ChipSelect, ChipSelectMultiple, CardSelect, CardSelectMultiple]
CARD_WIDGETS = [CardSelect, CardSelectMultiple]
LETTERS = [("a", "Alpha"), ("b", "Beta"), ("c", "Gamma")]


def options_of(widget, value=None, name="field"):
    """Return the context the widget draws, with its id as a form gives it."""
    return widget.get_context(name, value, {"id": f"id_{name}"})["widget"]


def values_of(options):
    return [option["value"] for option in options]


class TestChoiceWidgetSettings:
    @pytest.mark.parametrize("widget_class", SINGLE_CHOICE_WIDGETS)
    def test_a_single_choice_widget_is_a_radio_select(self, widget_class):
        assert issubclass(widget_class, forms.RadioSelect)

    @pytest.mark.parametrize("widget_class", MULTIPLE_CHOICE_WIDGETS)
    def test_a_multiple_widget_is_a_checkbox_select_multiple(self, widget_class):
        assert issubclass(widget_class, forms.CheckboxSelectMultiple)

    @pytest.mark.parametrize(
        ("widget_class", "setting"),
        [
            (ScaleSelect, "show"),
            (PillSelect, "show"),
            (PillSelectMultiple, "fold_label"),
            (ChipSelect, "columns"),
            (ChipSelectMultiple, "descriptions"),
            (CardSelect, "colour"),
            (PillSelect, "low"),
        ],
    )
    def test_a_setting_the_widget_does_not_have_raises_naming_it(
        self, widget_class, setting
    ):
        with pytest.raises(TypeError, match=setting):
            widget_class(**{setting: "x"})

    @pytest.mark.parametrize(
        ("widget_class", "setting", "value"),
        [
            *[
                (widget, "columns", value)
                for widget in CARD_WIDGETS
                for value in (0, 4, "2", True, None)
            ],
            *[
                (widget, "show", value)
                for widget in FOLDING_WIDGETS
                for value in ("abc", 5, b"ab")
            ],
            *[
                (widget, "mark", value)
                for widget in CARD_WIDGETS
                for value in ("middle", "", "START", 1, None)
            ],
            *[(widget, "descriptions", ["a"]) for widget in CARD_WIDGETS],
            *[(widget, "icons", "a") for widget in CARD_WIDGETS],
            *[(widget, "meta", ("a",)) for widget in CARD_WIDGETS],
            (ScaleSelect, "low", 3),
            (ScaleSelect, "high", ["x"]),
            *[(widget, "fold_label", 3) for widget in FOLDING_WIDGETS],
        ],
    )
    def test_a_value_a_setting_cannot_take_raises_naming_it(
        self, widget_class, setting, value
    ):
        with pytest.raises(ValueError, match=setting):
            widget_class(**{setting: value})

    def test_settings_are_taken_by_name_only(self):
        with pytest.raises(TypeError):
            ScaleSelect({}, (), "low")

    def test_the_card_settings_are_kept_as_given(self):
        widget = CardSelect(
            descriptions={"a": "x"}, icons={"a": "i"}, meta={"a": "m"}, columns=3
        )

        assert widget.descriptions == {"a": "x"}
        assert widget.icons == {"a": "i"}
        assert widget.meta == {"a": "m"}
        assert widget.columns == 3

    @pytest.mark.parametrize("widget_class", CARD_WIDGETS)
    def test_a_card_widget_has_its_mark_at_the_end_when_none_is_given(
        self, widget_class
    ):
        assert widget_class().mark == "end"

    @pytest.mark.parametrize("widget_class", CARD_WIDGETS)
    @pytest.mark.parametrize("mark", ["start", "end"])
    def test_the_mark_is_kept_as_given_and_is_in_the_context(self, widget_class, mark):
        widget = widget_class(mark=mark, choices=LETTERS)

        assert widget.mark == mark
        assert options_of(widget)["mark"] == mark

    def test_a_card_widget_has_two_columns_when_none_are_given(self):
        assert CardSelect().columns == 2


class TestChoiceWidgetOptions:
    @pytest.mark.parametrize(
        "widget_class", SINGLE_CHOICE_WIDGETS + MULTIPLE_CHOICE_WIDGETS
    )
    def test_the_choices_come_in_the_fields_order(self, widget_class):
        widget = widget_class(choices=LETTERS)

        assert values_of(options_of(widget)["options"]) == ["a", "b", "c"]

    @pytest.mark.parametrize(
        "widget_class", SINGLE_CHOICE_WIDGETS + MULTIPLE_CHOICE_WIDGETS
    )
    def test_grouped_choices_are_flattened_in_the_fields_order(self, widget_class):
        widget = widget_class(
            choices=[
                ("a", "Alpha"),
                ("Group", [("b", "Beta"), ("c", "Gamma")]),
                ("d", "Delta"),
            ]
        )

        context = options_of(widget)

        assert values_of(context["options"]) == ["a", "b", "c", "d"]
        assert "Group" not in str(context)

    @pytest.mark.parametrize("widget_class", SINGLE_CHOICE_WIDGETS)
    def test_a_single_widget_gives_the_empty_choice_as_clearing(self, widget_class):
        widget = widget_class(choices=[("", "None"), *LETTERS])

        context = options_of(widget)

        assert values_of(context["options"]) == ["a", "b", "c"]
        assert context["clearing"]["value"] == ""

    @pytest.mark.parametrize("widget_class", SINGLE_CHOICE_WIDGETS)
    def test_a_single_widget_without_an_empty_choice_has_no_clearing(
        self, widget_class
    ):
        assert options_of(widget_class(choices=LETTERS))["clearing"] is None

    @pytest.mark.parametrize("widget_class", MULTIPLE_CHOICE_WIDGETS)
    def test_a_multiple_widget_keeps_the_empty_choice_among_the_others(
        self, widget_class
    ):
        widget = widget_class(choices=[("a", "Alpha"), ("", "None"), ("b", "Beta")])

        context = options_of(widget)

        assert values_of(context["options"]) == ["a", "", "b"]
        assert context["clearing"] is None

    @pytest.mark.parametrize("widget_class", SINGLE_CHOICE_WIDGETS)
    def test_a_single_value_is_selected_for_a_bound_value(self, widget_class):
        widget = widget_class(choices=LETTERS)

        options = options_of(widget, "b")["options"]

        assert [option["selected"] for option in options] == [False, True, False]

    @pytest.mark.parametrize("widget_class", MULTIPLE_CHOICE_WIDGETS)
    def test_every_value_of_a_multiple_widget_is_selected(self, widget_class):
        widget = widget_class(choices=LETTERS)

        options = options_of(widget, ["a", "c"])["options"]

        assert [option["selected"] for option in options] == [True, False, True]

    def test_the_empty_choice_is_selected_when_the_value_is_empty(self):
        widget = PillSelect(choices=[("", "None"), *LETTERS])

        assert options_of(widget, "")["clearing"]["selected"] is True

    @pytest.mark.parametrize(
        "widget_class",
        [
            widget_class
            for widget_class in SINGLE_CHOICE_WIDGETS + MULTIPLE_CHOICE_WIDGETS
            if widget_class not in CARD_WIDGETS
        ],
    )
    def test_each_option_is_named_by_its_label_alone(self, widget_class):
        widget = widget_class(choices=LETTERS)

        options = options_of(widget)["options"]

        assert [option["attrs"]["aria-label"] for option in options] == [
            "Alpha",
            "Beta",
            "Gamma",
        ]

    def test_a_label_marked_safe_is_named_as_plain_text(self):
        label = mark_safe("<b>Fish</b> &amp; chips")
        widget = PillSelect(choices=[("a", label)])

        option = options_of(widget)["options"][0]

        assert option["attrs"]["aria-label"] == "Fish & chips"

    def test_a_label_not_marked_safe_is_named_as_it_is(self):
        widget = PillSelect(choices=[("a", "R&D <b>")])

        option = options_of(widget)["options"][0]

        assert option["attrs"]["aria-label"] == "R&D <b>"

    def test_the_layouts_classes_come_before_the_developers(self):
        widget = PillSelect(attrs={"class": "mine"}, choices=LETTERS)

        classes = options_of(widget)["options"][0]["attrs"]["class"].split()

        assert classes[:-1] == widget.input_classes.split()
        assert classes[-1] == "mine"

    def test_the_layouts_classes_stand_alone_without_the_developers(self):
        widget = PillSelect(choices=LETTERS)

        classes = options_of(widget)["options"][0]["attrs"]["class"]

        assert classes == widget.input_classes

    @pytest.mark.parametrize(
        "widget_class", SINGLE_CHOICE_WIDGETS + MULTIPLE_CHOICE_WIDGETS
    )
    def test_the_widget_writes_the_name_and_values_a_radio_group_does(
        self, widget_class
    ):
        base = (
            forms.RadioSelect
            if widget_class in SINGLE_CHOICE_WIDGETS
            else forms.CheckboxSelectMultiple
        )
        ours = options_of(widget_class(choices=LETTERS))["options"]
        theirs = [
            option
            for group in options_of(base(choices=LETTERS))["optgroups"]
            for option in group[1]
        ]

        assert [(o["name"], o["value"], o["type"]) for o in ours] == [
            (o["name"], o["value"], o["type"]) for o in theirs
        ]


class TestScaleSelectContext:
    def test_the_first_and_last_inputs_are_named_with_their_end_words(self):
        widget = ScaleSelect(choices=LETTERS, low="Never", high="Always")

        context = options_of(widget)
        first, middle, last = context["options"]

        assert first["attrs"]["aria-labelledby"].split() == [
            first["attrs"]["id"],
            context["low_id"],
        ]
        assert "aria-labelledby" not in middle["attrs"]
        assert last["attrs"]["aria-labelledby"].split() == [
            last["attrs"]["id"],
            context["high_id"],
        ]

    def test_an_end_given_no_words_names_nothing_more(self):
        widget = ScaleSelect(choices=LETTERS, high="Always")

        context = options_of(widget)
        first, last = context["options"][0], context["options"][-1]

        assert "aria-labelledby" not in first["attrs"]
        assert context["low"] == ""
        assert context["high"] == "Always"
        assert last["attrs"]["aria-labelledby"]

    def test_a_scale_of_one_choice_is_named_by_both_ends(self):
        widget = ScaleSelect(choices=[("a", "Alpha")], low="Never", high="Always")

        context = options_of(widget)

        assert context["options"][0]["attrs"]["aria-labelledby"].split() == [
            context["options"][0]["attrs"]["id"],
            context["low_id"],
            context["high_id"],
        ]

    def test_the_clearing_choice_is_not_an_end_of_the_scale(self):
        widget = ScaleSelect(
            choices=[("", "None"), *LETTERS], low="Never", high="Always"
        )

        context = options_of(widget)

        assert "aria-labelledby" not in context["clearing"]["attrs"]
        assert context["options"][-1]["value"] == "c"
        assert context["options"][-1]["attrs"]["aria-labelledby"]

    def test_a_scale_with_no_id_names_nothing_through_the_ends(self):
        widget = ScaleSelect(choices=LETTERS, low="Never", high="Always")

        context = widget.get_context("field", None, {})["widget"]

        assert all("aria-labelledby" not in o["attrs"] for o in context["options"])


class TestFoldedChoicesContext:
    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_every_choice_is_on_show_when_none_are_named(self, widget_class):
        context = options_of(widget_class(choices=LETTERS))

        assert values_of(context["shown"]) == ["a", "b", "c"]
        assert context["folded"] == []

    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_the_choices_not_named_are_folded(self, widget_class):
        context = options_of(widget_class(show={"b"}, choices=LETTERS))

        assert values_of(context["shown"]) == ["b"]
        assert values_of(context["folded"]) == ["a", "c"]

    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_a_chosen_choice_is_always_on_show(self, widget_class):
        value = ["c"] if widget_class in MULTIPLE_CHOICE_WIDGETS else "c"
        widget = widget_class(show={"a"}, choices=LETTERS)

        context = options_of(widget, value)

        assert values_of(context["shown"]) == ["a", "c"]
        assert values_of(context["folded"]) == ["b"]

    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_nothing_is_folded_when_no_choice_would_stay_on_show(self, widget_class):
        context = options_of(widget_class(show=[], choices=LETTERS))

        assert values_of(context["shown"]) == ["a", "b", "c"]
        assert context["folded"] == []

    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_a_fold_that_would_hold_nothing_is_not_drawn(self, widget_class):
        context = options_of(widget_class(show={"a", "b", "c"}, choices=LETTERS))

        assert context["folded"] == []

    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_a_value_the_field_does_not_offer_is_passed_over(self, widget_class):
        widget = widget_class(show={"a", "zzz"}, choices=LETTERS)

        context = options_of(widget)

        assert values_of(context["shown"]) == ["a"]
        assert values_of(context["folded"]) == ["b", "c"]

    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_the_values_on_show_are_read_as_text(self, widget_class):
        widget = widget_class(show=[1], choices=[(1, "One"), (2, "Two")])

        context = options_of(widget)

        assert values_of(context["shown"]) == [1]
        assert values_of(context["folded"]) == [2]

    def test_the_empty_choice_of_a_single_widget_is_never_folded(self):
        widget = ChipSelect(show={"a"}, choices=[("", "None"), *LETTERS])

        context = options_of(widget, "a")

        assert context["clearing"]["value"] == ""
        assert context["clearing"]["selected"] is False
        assert values_of(context["folded"]) == ["b", "c"]

    def test_the_fold_is_drawn_in_the_fields_order_by_index(self):
        widget = ChipSelect(show={"a"}, choices=LETTERS)

        context = options_of(widget)

        assert [o["position"] for o in context["shown"]] == [0]
        assert [o["position"] for o in context["folded"]] == [1, 2]

    def test_the_developers_words_for_the_fold_are_given_as_they_are(self):
        widget = ChipSelect(show={"a"}, fold_label="Others", choices=LETTERS)

        context = options_of(widget)

        assert context["fold_label"] == "Others"

    def test_the_clearing_choice_carries_the_clearing_classes_after_the_layouts(self):
        class Clearing(ChipSelect):
            clearing_classes = "clear-me"

        context = options_of(Clearing(choices=[("", "None"), *LETTERS]))

        clearing = context["clearing"]["attrs"]["class"].split()
        assert clearing[-1] == "clear-me"
        assert clearing[: len(ChipSelect.input_classes.split())] == (
            ChipSelect.input_classes.split()
        )
        assert all("clear-me" not in o["attrs"]["class"] for o in context["options"])

    def test_setting_the_values_on_show_changes_one_forms_widget_alone(self):
        class LettersForm(forms.Form):
            letter = forms.ChoiceField(choices=LETTERS, widget=ChipSelect(show={"a"}))

        first = LettersForm()
        second = LettersForm()
        first.fields["letter"].widget.show = {"b"}

        first_shown = options_of(first.fields["letter"].widget)["shown"]
        second_shown = options_of(second.fields["letter"].widget)["shown"]

        assert values_of(first_shown) == ["b"]
        assert values_of(second_shown) == ["a"]
        assert LettersForm.base_fields["letter"].widget.show == {"a"}

    @pytest.mark.parametrize("widget_class", FOLDING_WIDGETS)
    def test_changing_the_values_on_show_in_place_changes_one_form_alone(
        self, widget_class
    ):
        class LettersForm(forms.Form):
            letter = forms.MultipleChoiceField(
                choices=LETTERS, widget=widget_class(show={"a"})
            )

        first = LettersForm()
        second = LettersForm()
        first.fields["letter"].widget.show.add("b")

        assert second.fields["letter"].widget.show == {"a"}
        assert LettersForm.base_fields["letter"].widget.show == {"a"}

    @pytest.mark.parametrize("widget_class", CARD_WIDGETS)
    def test_changing_the_extras_in_place_changes_one_form_alone(self, widget_class):
        class LettersForm(forms.Form):
            letter = forms.MultipleChoiceField(
                choices=LETTERS,
                widget=widget_class(
                    descriptions={"a": "One"}, icons={"a": "x"}, meta={"a": "y"}
                ),
            )

        first = LettersForm()
        second = LettersForm()
        widget = first.fields["letter"].widget
        widget.descriptions["b"] = "Two"
        widget.icons["b"] = "z"
        widget.meta["b"] = "w"

        other = second.fields["letter"].widget
        assert (other.descriptions, other.icons, other.meta) == (
            {"a": "One"},
            {"a": "x"},
            {"a": "y"},
        )

    @pytest.mark.parametrize("widget_class", CARD_WIDGETS)
    def test_a_card_option_has_no_aria_label_of_its_own(self, widget_class):
        options = options_of(widget_class(choices=LETTERS))["options"]

        assert all("aria-label" not in option["attrs"] for option in options)

    def test_the_set_given_is_not_changed_by_drawing(self):
        given = {"a"}
        widget = ChipSelectMultiple(show=given, choices=LETTERS)

        options_of(widget, ["c"])

        assert given == {"a"}
        assert widget.show == {"a"}

    def test_a_value_on_show_that_is_not_a_collection_raises_when_drawn(self):
        widget = ChipSelect(choices=LETTERS)
        widget.show = "abc"

        with pytest.raises(ValueError, match="show"):
            options_of(widget)


class TestCardChoicesContext:
    def test_each_option_carries_the_extras_given_for_its_value(self):
        widget = CardSelect(
            descriptions={"a": "About a"},
            icons={"b": mark_safe("<svg></svg>")},
            meta={"a": "Short", "c": "Line"},
            choices=LETTERS,
        )

        first, second, third = options_of(widget)["options"]

        assert (first["description"], first["icon"], first["meta"]) == (
            "About a",
            None,
            "Short",
        )
        assert (second["description"], second["icon"], second["meta"]) == (
            None,
            mark_safe("<svg></svg>"),
            None,
        )
        assert (third["description"], third["icon"], third["meta"]) == (
            None,
            None,
            "Line",
        )

    def test_extras_are_found_by_the_value_read_as_text(self):
        widget = CardSelectMultiple(
            descriptions={1: "One", "2": "Two"}, choices=[(1, "A"), (2, "B")]
        )

        first, second = options_of(widget)["options"]

        assert (first["description"], second["description"]) == ("One", "Two")

    def test_extras_keyed_by_a_value_the_field_does_not_offer_are_passed_over(self):
        widget = CardSelect(
            descriptions={"zzz": "x"},
            icons={"zzz": "x"},
            meta={"zzz": "x"},
            choices=LETTERS,
        )

        options = options_of(widget)["options"]

        assert all(
            (o["description"], o["icon"], o["meta"]) == (None, None, None)
            for o in options
        )

    def test_the_clearing_choice_carries_its_extras_too(self):
        widget = CardSelect(descriptions={"": "Nothing"}, choices=[("", "None")])

        assert options_of(widget)["clearing"]["description"] == "Nothing"

    def test_the_columns_are_in_the_context(self):
        assert options_of(CardSelect(columns=3, choices=LETTERS))["columns"] == 3
        assert options_of(CardSelect(choices=LETTERS))["columns"] == 2

    @pytest.mark.django_db
    def test_a_model_choice_is_matched_by_its_primary_key(self):
        groups = [Group.objects.create(name=name) for name in ("One", "Two", "Three")]
        field = forms.ModelMultipleChoiceField(
            queryset=Group.objects.order_by("pk"),
            widget=CardSelectMultiple(
                show={groups[1].pk},
                descriptions={groups[2].pk: "Third"},
            ),
        )

        context = options_of(field.widget, [str(groups[0].pk)])

        assert [o["value"].value for o in context["shown"]] == [
            groups[0].pk,
            groups[1].pk,
        ]
        assert [o["value"].value for o in context["folded"]] == [groups[2].pk]
        assert context["options"][2]["description"] == "Third"


class TestChoiceWidgetsCleanData:
    SUBMISSIONS = [{}, {"field": "a"}, {"field": "c"}, {"field": "zzz"}, {"field": ""}]

    @pytest.mark.parametrize("widget_class", SINGLE_CHOICE_WIDGETS)
    @pytest.mark.parametrize("submission", SUBMISSIONS)
    @pytest.mark.parametrize("required", [True, False])
    def test_a_single_choice_cleans_as_a_radio_group_does(
        self, widget_class, submission, required
    ):
        def clean(widget):
            form_class = type(
                "ChoiceForm",
                (forms.Form,),
                {
                    "field": forms.ChoiceField(
                        choices=LETTERS, widget=widget, required=required
                    )
                },
            )
            form = form_class(QueryDict(urlencode(submission)))
            return form.is_valid(), form.cleaned_data, form.errors.as_data()

        assert clean(widget_class()) == clean(forms.RadioSelect())

    @pytest.mark.parametrize("widget_class", MULTIPLE_CHOICE_WIDGETS)
    @pytest.mark.parametrize(
        "submission",
        [[], ["a"], ["a", "c"], ["zzz"], ["a", "zzz"]],
    )
    @pytest.mark.parametrize("required", [True, False])
    def test_a_multiple_choice_cleans_as_a_checkbox_group_does(
        self, widget_class, submission, required
    ):
        def clean(widget):
            form_class = type(
                "ChoiceForm",
                (forms.Form,),
                {
                    "field": forms.MultipleChoiceField(
                        choices=LETTERS, widget=widget, required=required
                    )
                },
            )
            form = form_class(QueryDict("&".join(f"field={v}" for v in submission)))
            return form.is_valid(), form.cleaned_data, form.errors.as_data()

        assert clean(widget_class()) == clean(forms.CheckboxSelectMultiple())

    @pytest.mark.django_db
    def test_a_model_choice_cleans_as_a_radio_group_does(self):
        group = Group.objects.create(name="One")

        def clean(widget):
            class ModelForm(forms.Form):
                field = forms.ModelChoiceField(
                    queryset=Group.objects.all(), widget=widget
                )

            form = ModelForm(QueryDict(f"field={group.pk}"))
            return form.is_valid(), form.cleaned_data

        assert clean(CardSelect()) == clean(forms.RadioSelect())


SCRIPT = "mvp_forms/characters-left.js"
LIMITED_WIDGETS = [CharactersLeftInput, CharactersLeftTextarea]


def limited(widget, **attrs):
    """Return the control a widget draws with a limit of ten characters."""
    html = widget.render("title", "", attrs={"maxlength": 10, **attrs})
    return BeautifulSoup(html, "html.parser").find(["input", "textarea"])


def russian_plurals(monkeypatch):
    """Make ``ngettext`` choose among the three forms Russian has."""

    def ngettext(singular, plural, n):
        form = 0 if n % 10 == 1 and n % 100 != 11 else 1
        if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
            form = 2
        return f"{singular} {form}"

    monkeypatch.setattr("mvp_forms.widgets.counting.ngettext", ngettext)


class TestCharactersLeft:
    def test_a_textarea_built_on_the_mixin_reads_line_breaks_as_one_character(self):
        class OwnTextarea(CharactersLeft, forms.Textarea):
            pass

        class Form(forms.Form):
            text = forms.CharField(max_length=5, widget=OwnTextarea)

        form = Form(QueryDict("text=ab%0D%0Acd"))

        assert form.is_valid()
        assert form.cleaned_data["text"] == "ab\ncd"

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_the_number_a_developer_states_is_written(self, widget):
        control = limited(widget(show_from=3))

        assert control["data-characters-left-from"] == "3"

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    @pytest.mark.parametrize("value", [0, -1, 2.5, "8", True])
    def test_a_number_that_is_not_a_whole_number_above_zero_raises_naming_it(
        self, widget, value
    ):
        with pytest.raises(ValueError, match="show_from"):
            widget(show_from=value)

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_a_limit_stated_on_the_widget_raises_naming_it(self, widget):
        with pytest.raises(ValueError, match="maxlength"):
            widget(attrs={"maxlength": 5})

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_a_field_with_no_limit_raises_naming_the_field(self, widget):
        with pytest.raises(ValueError, match="title"):
            widget().render("title", "")

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_a_field_with_a_max_length_is_drawn_with_it_as_the_limit(self, widget):
        class Form(forms.Form):
            title = forms.CharField(max_length=40, widget=widget)

        drawn = BeautifulSoup(str(Form()["title"]), "html.parser")
        control = drawn.find(["input", "textarea"])

        assert control["maxlength"] == "40"
        assert "data-characters-left-words" in control.attrs

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_the_words_hold_one_entry_for_each_count_up_to_the_limit(self, widget):
        html = widget().render("title", "", attrs={"maxlength": 3})
        control = BeautifulSoup(html, "html.parser").find(["input", "textarea"])

        words = json.loads(control["data-characters-left-words"])

        assert [entry.split()[0] for entry in words] == ["0", "1", "2", "3"]

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_the_words_follow_the_plural_forms_of_the_language(
        self, widget, monkeypatch
    ):
        russian_plurals(monkeypatch)

        html = widget().render("title", "", attrs={"maxlength": 5})
        control = BeautifulSoup(html, "html.parser").find(["input", "textarea"])

        words = json.loads(control["data-characters-left-words"])

        assert [entry.rsplit(" ", 1)[1] for entry in words] == [
            "1",
            "0",
            "2",
            "2",
            "2",
            "1",
        ]

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_the_media_names_the_script_once(self, widget):
        assert str(widget().media).count(SCRIPT) == 1

    def test_a_form_with_none_of_the_widgets_names_no_script(self):
        class Form(forms.Form):
            title = forms.CharField(max_length=40)

        assert SCRIPT not in str(Form().media)

    @pytest.mark.parametrize("widget", LIMITED_WIDGETS)
    def test_a_subclass_writes_the_attributes_of_its_parent(self, widget):
        class Subclass(widget):
            pass

        control = limited(Subclass(show_from=4))

        assert control["data-characters-left-from"] == "4"
        assert str(Subclass().media).count(SCRIPT) == 1


class TestCharactersLeftTextarea:
    def test_line_breaks_are_read_as_one_character(self):
        widget = CharactersLeftTextarea()

        data = {"text": "ab\r\ncd\ref"}

        assert widget.value_from_datadict(data, {}, "text") == "ab\ncd\nef"

    def test_a_missing_value_stays_missing(self):
        assert CharactersLeftTextarea().value_from_datadict({}, {}, "text") is None

    def test_text_with_line_breaks_to_the_limit_is_valid_and_cleans_with_newlines(
        self,
    ):
        class Form(forms.Form):
            text = forms.CharField(max_length=5, widget=CharactersLeftTextarea)

        form = Form(QueryDict("text=ab%0D%0Acd"))

        assert form.is_valid()
        assert form.cleaned_data["text"] == "ab\ncd"

    def test_text_over_the_limit_is_refused_with_max_length(self):
        class Form(forms.Form):
            text = forms.CharField(max_length=5, widget=CharactersLeftTextarea)

        form = Form(QueryDict("text=ab%0D%0Acde"))

        assert form.errors["text"].as_data()[0].code == "max_length"


class TestCharactersLeftInput:
    def test_it_does_not_change_the_text_it_receives(self):
        widget = CharactersLeftInput()

        assert widget.value_from_datadict({"text": "ab\ncd"}, {}, "text") == "ab\ncd"


class TestTheScriptsAWidgetNames:
    @pytest.mark.parametrize(
        "widget",
        [
            PatternMaskInput("0"),
            PartialDateInput(),
            ImageInput(),
            ChipSelect(),
            CharactersLeftInput(),
            TomSelect(),
        ],
        ids=lambda widget: type(widget).__name__,
    )
    def test_each_is_deferred_and_follows_the_shared_start_up(self, widget):
        scripts = widget.media.render_js()

        assert all(" defer" in script for script in scripts)
        shared = [i for i, script in enumerate(scripts) if "controls.js" in script]
        assert len(shared) == 1
        assert shared[0] == len(scripts) - 2

    def test_a_form_of_several_widgets_names_the_shared_start_up_once(self):
        class Form(forms.Form):
            number = forms.CharField(widget=PatternMaskInput("0"))
            born = PartialDateField(widget=PartialDateInput())
            fruit = forms.ChoiceField(choices=FRUIT, widget=TomSelect)

        scripts = Form().media.render_js()

        assert len([script for script in scripts if "controls.js" in script]) == 1
