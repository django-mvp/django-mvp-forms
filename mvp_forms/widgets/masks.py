"""Input masks: IMask patterns, numbers, dates and the blocks a pattern names.

Each mask widget writes its options on the input as JSON in ``data-imask``, and
the script named in its media hands them to IMask. The host project loads IMask.
"""

import json
import re
from collections.abc import Mapping
from decimal import Decimal
from typing import Any

from django import forms
from django.utils.translation import gettext_lazy as _

from mvp_forms.options import Check
from mvp_forms.widgets.media import scripts

__all__ = [
    "CoordinateMaskInput",
    "DynamicMaskInput",
    "EnumBlock",
    "NumberMaskInput",
    "PartialDateMaskInput",
    "PatternBlock",
    "PatternMaskInput",
    "RangeBlock",
    "RegexMaskInput",
]


class MaskBlock:
    """What the blocks of a pattern have in common: a kind and the options stated."""

    kind = ""

    def __init__(self, options: Mapping[str, Any]) -> None:
        """Keep the options that were stated and drop the rest.

        Args:
            options: The block's options, by IMask's own names.
        """
        self.options = {
            name: value for name, value in options.items() if value is not None
        }

    def mask_options(self):
        """Return what the script reads: the kind of block and its options."""
        return {"kind": self.kind, **self.options}


class RangeBlock(MaskBlock):
    """A block that takes a whole number between two bounds."""

    kind = "range"

    def __init__(
        self,
        minimum: int,
        maximum: int,
        *,
        max_length: int | None = None,
        autofix: bool | str | None = None,
        placeholder_char: str | None = None,
    ) -> None:
        """State the bounds and how the block behaves.

        Args:
            minimum: The smallest number the block takes.
            maximum: The largest number the block takes.
            max_length: The number of digits the block holds.
            autofix: ``True`` corrects a number outside the bounds to the nearest
                one, and ``"pad"`` also pads a short number with zeros.
            placeholder_char: The character shown in each open position.

        Raises:
            ValueError: A bound or the length is not a whole number, the minimum
                is above the maximum, ``autofix`` is not ``True``, ``False`` or
                ``"pad"``, or the placeholder character is not one character.
        """
        Check.whole_number("minimum", minimum)
        Check.whole_number("maximum", maximum)
        if max_length is not None:
            Check.whole_number("max_length", max_length)
        if minimum > maximum:
            raise ValueError(
                f"minimum must not be above maximum, not {minimum!r} and {maximum!r}."
            )
        if placeholder_char is not None:
            Check.character("placeholder_char", placeholder_char)
        if autofix is not None:
            Check.one_of("autofix", autofix, (True, False, "pad"))
        super().__init__(
            {
                "from": minimum,
                "to": maximum,
                "maxLength": max_length,
                "autofix": autofix,
                "placeholderChar": placeholder_char,
            }
        )


class EnumBlock(MaskBlock):
    """A block that takes one of a list of values."""

    kind = "enum"

    def __init__(
        self, values: list[str], *, placeholder_char: str | None = None
    ) -> None:
        """State the values the block takes.

        Args:
            values: The values, as text.
            placeholder_char: The character shown in each open position.

        Raises:
            ValueError: The values are not a list of text, there are none, or
                the placeholder character is not one character.
        """
        Check.of_type("values", values, list | tuple, "a list of text")
        if not values:
            raise ValueError("values must hold at least one value.")
        for each in values:
            Check.of_type("values", each, str, f"a list of text, not holding {each!r}")
        if placeholder_char is not None:
            Check.character("placeholder_char", placeholder_char)
        super().__init__({"enum": list(values), "placeholderChar": placeholder_char})


class PatternBlock(MaskBlock):
    """A block that is a pattern of its own, and may be repeated."""

    kind = "pattern"

    def __init__(
        self,
        mask: str,
        *,
        repeat: int | None = None,
        placeholder_char: str | None = None,
    ) -> None:
        """State the pattern and how often it is repeated.

        Args:
            mask: The pattern, in IMask's pattern text.
            repeat: How many times the pattern is repeated.
            placeholder_char: The character shown in each open position.

        Raises:
            ValueError: The pattern is empty or not text, ``repeat`` is not a
                whole number of at least one, or the placeholder character is
                not one character.
        """
        Check.text("mask", mask)
        if repeat is not None:
            Check.whole_number("repeat", repeat)
            if repeat < 1:
                raise ValueError(f"repeat must be at least one, not {repeat!r}.")
        if placeholder_char is not None:
            Check.character("placeholder_char", placeholder_char)
        super().__init__(
            {"mask": mask, "repeat": repeat, "placeholderChar": placeholder_char}
        )


class MaskInput(forms.TextInput):
    """A text input whose mask options are written on it for the script."""

    kind = ""

    class Media:
        js = scripts("imask.js")

    def __init__(self, attrs: dict[str, Any] | None = None, **options: Any) -> None:
        """Keep the options that were stated and drop the rest.

        Args:
            attrs: HTML attributes for the input.
            **options: The mask's options, by IMask's own names.
        """
        super().__init__(attrs)
        self.options = {
            name: value for name, value in options.items() if value is not None
        }

    def mask_options(self):
        """Return what the script reads: the kind of mask and its options."""
        return {"kind": self.kind, **self.options}

    def build_attrs(self, base_attrs, extra_attrs=None):
        """Add the options to the input's attributes."""
        attrs = super().build_attrs(base_attrs, extra_attrs)
        attrs["data-imask"] = json.dumps(self.mask_options())
        return attrs


class PatternMaskInput(MaskInput):
    """A mask written as IMask's pattern text."""

    kind = "pattern"
    built_in_definitions = ("0", "a", "*")

    def __init__(  # noqa: DOC502
        self,
        mask: str,
        attrs: dict[str, Any] | None = None,
        *,
        definitions: Mapping[str, str] | None = None,
        blocks: Mapping[str, MaskBlock] | None = None,
        lazy: bool | None = None,
        placeholder_char: str | Mapping[str, str] | None = None,
        overwrite: bool | str | None = None,
        eager: bool | str | None = None,
        display_char: bool | None = None,
    ) -> None:
        """State the pattern and its options.

        Args:
            mask: The pattern, in IMask's pattern text.
            attrs: HTML attributes for the input.
            definitions: A character and the regular expression it stands for,
                written in JavaScript's dialect.
            blocks: A name and the block it stands for, each a ``RangeBlock``,
                an ``EnumBlock`` or a ``PatternBlock``.
            lazy: ``False`` shows the placeholder always.
            placeholder_char: The character shown in each open position, or a
                mapping from a definition's character to the character shown
                for it.
            overwrite: ``True`` has typing replace what is there, and
                ``"shift"`` has it replace and shift the rest.
            eager: ``True`` fills fixed characters in ahead of the cursor, and
                ``"append"`` or ``"remove"`` does so in one direction only.
            display_char: The character shown in place of what was typed.

        Raises:
            ValueError: An option holds a value that cannot be right. The
                message names the option.
        """
        Check.text("mask", mask)
        if placeholder_char is not None and not isinstance(placeholder_char, Mapping):
            Check.character("placeholder_char", placeholder_char)
        if display_char is not None:
            Check.character("display_char", display_char)
        if lazy is not None:
            Check.one_of("lazy", lazy, (True, False))
        if overwrite is not None:
            Check.one_of("overwrite", overwrite, (True, False, "shift"))
        if eager is not None:
            Check.one_of("eager", eager, (True, False, "append", "remove"))
        super().__init__(
            attrs,
            mask=mask,
            definitions=self.write_definitions(definitions, placeholder_char),
            blocks=self.write_blocks(blocks),
            lazy=lazy,
            placeholderChar=(
                None if isinstance(placeholder_char, Mapping) else placeholder_char
            ),
            overwrite=overwrite,
            eager=eager,
            displayChar=display_char,
        )

    def write_definitions(
        self,
        definitions: Mapping[str, str] | None,
        placeholder_char: Any,
    ) -> dict[str, Any] | None:
        """Return the definitions as the script reads them.

        Args:
            definitions: The developer's definitions, or ``None``.
            placeholder_char: A mapping from a definition's character to the
                character shown for it, or anything else.

        Returns:
            A mapping from a character to its expression, or to an object with
            the expression and the placeholder character where one is stated,
            or ``None`` when no definition is.

        Raises:
            ValueError: A definition is not one character and text, or a
                placeholder character is stated for a character no definition
                has.
        """
        written: dict[str, Any] = {}
        for char, source in (definitions or {}).items():
            Check.character("definitions", char)
            Check.of_type("definitions", source, str, "an expression as text")
            written[char] = source
        if isinstance(placeholder_char, Mapping):
            for char, shown in placeholder_char.items():
                if char not in written and char not in self.built_in_definitions:
                    raise ValueError(
                        f"placeholder_char names {char!r}, which is not a definition."
                    )
                Check.character("placeholder_char", shown)
                known = written.get(char)
                written[char] = {
                    **({"mask": known} if known is not None else {}),
                    "placeholderChar": shown,
                }
        return written or None

    def write_blocks(  # noqa: DOC502
        self, blocks: Mapping[str, MaskBlock] | None
    ) -> dict[str, Any] | None:
        """Return the blocks as the script reads them.

        Args:
            blocks: A mapping from a name to a block, or ``None``.

        Returns:
            A mapping from a name to the block's options, or ``None``.

        Raises:
            ValueError: ``blocks`` is not a mapping, or holds a name that is not
                text or something that is not one of the three block classes.
        """
        if blocks is None:
            return None
        Check.of_type("blocks", blocks, Mapping, "a mapping from a name to a block")
        for name, block in blocks.items():
            Check.text("blocks", name)
            Check.of_type(
                "blocks",
                block,
                (RangeBlock, EnumBlock, PatternBlock),
                f"a RangeBlock, an EnumBlock or a PatternBlock, for {name!r}",
            )
        return {name: block.mask_options() for name, block in blocks.items()}


class RegexMaskInput(MaskInput):
    """A mask that accepts a character only while the value still matches."""

    kind = "regex"
    javascript_flags = "dgimsuvy"

    def __init__(
        self,
        mask: str,
        attrs: dict[str, Any] | None = None,
        *,
        flags: str | None = None,
    ) -> None:
        """State the expression and its flags.

        Python never compiles the expression. IMask runs it in the browser, in
        JavaScript's dialect.

        Args:
            mask: The expression, as text, in JavaScript's dialect.
            attrs: HTML attributes for the input.
            flags: The expression's flags, such as ``"i"``.

        Raises:
            ValueError: The expression is empty or not text, or a flag is one
                JavaScript does not have. The message names the option.
        """
        Check.text("mask", mask)
        if flags is not None:
            Check.of_type("flags", flags, str, "text")
            for flag in flags:
                if flag not in self.javascript_flags:
                    raise ValueError(
                        f"flags holds {flag!r}, which is not one of "
                        f"{self.javascript_flags!r}."
                    )
        super().__init__(attrs, mask=mask, flags=flags)


class NumberMaskInput(MaskInput):
    """A mask that formats a number, and hands the field a plain one."""

    kind = "number"
    default_radix = ","

    def __init__(
        self,
        attrs: dict[str, Any] | None = None,
        *,
        scale: int | None = None,
        thousands_separator: str | None = None,
        radix: str | None = None,
        map_to_radix: list[str] | None = None,
        pad_fractional_zeros: bool | None = None,
        normalize_zeros: bool | None = None,
        min_value: float | Decimal | None = None,
        max_value: float | Decimal | None = None,
        autofix: bool | str | None = None,
    ) -> None:
        """State how the number is shown and bounded.

        Where the thousands separator and the decimal mark are not stated they
        are IMask's own: no separator, and a comma.

        Args:
            attrs: HTML attributes for the input. An ``inputmode`` stated here
                replaces the one the widget chooses.
            scale: The number of decimal places.
            thousands_separator: The character between groups of three digits,
                or an empty string for none.
            radix: The decimal mark.
            map_to_radix: A list of other characters to read as the decimal
                mark.
            pad_fractional_zeros: Pad the decimal places with zeros.
            normalize_zeros: Trim needless zeros.
            min_value: The smallest value, an ``int``, a ``float`` or a
                ``Decimal``.
            max_value: The largest value, of the same kinds.
            autofix: ``True`` corrects a value outside the bounds to the nearest
                one, and ``"pad"`` also pads a short value with zeros.

        Raises:
            ValueError: An option holds a value that cannot be right. The
                message names the option.
        """
        if scale is not None:
            Check.whole_number("scale", scale)
            if scale < 0:
                raise ValueError(f"scale must not be negative, not {scale!r}.")
        for option, value in (
            ("pad_fractional_zeros", pad_fractional_zeros),
            ("normalize_zeros", normalize_zeros),
        ):
            if value is not None:
                Check.one_of(option, value, (True, False))
        if autofix is not None:
            Check.one_of("autofix", autofix, (True, False, "pad"))
        if radix is not None:
            Check.character("radix", radix)
        if thousands_separator is not None:
            Check.separator("thousands_separator", thousands_separator)
            if thousands_separator == (radix or self.default_radix):
                raise ValueError(
                    "thousands_separator must not be the decimal mark, "
                    f"{radix or self.default_radix!r}."
                )
        if map_to_radix is not None:
            Check.of_type("map_to_radix", map_to_radix, list | tuple, "a list")
            for each in map_to_radix:
                Check.character("map_to_radix", each)
        for option, bound in (("min_value", min_value), ("max_value", max_value)):
            if bound is not None:
                Check.number(option, bound)
        if min_value is not None and max_value is not None and min_value > max_value:
            raise ValueError(
                "min_value must not be above max_value, "
                f"not {min_value!r} and {max_value!r}."
            )
        self.thousands_separator = thousands_separator or ""
        self.radix = radix or self.default_radix
        groups = (
            rf"\d{{1,3}}(?:{re.escape(self.thousands_separator)}\d{{3}})+|"
            if self.thousands_separator
            else ""
        )
        self.grouped = re.compile(
            rf"[+-]?(?:{groups}\d*)(?:{re.escape(self.radix)}\d*)?"
        )
        super().__init__(
            {"inputmode": "numeric" if scale == 0 else "decimal", **(attrs or {})},
            scale=scale,
            thousandsSeparator=thousands_separator,
            radix=radix,
            mapToRadix=None if map_to_radix is None else list(map_to_radix),
            padFractionalZeros=pad_fractional_zeros,
            normalizeZeros=normalize_zeros,
            min=self.write_bound(min_value),
            max=self.write_bound(max_value),
            autofix=autofix,
        )

    @staticmethod
    def write_bound(bound: float | Decimal | None) -> float | None:
        """Return a bound as a number JSON can write.

        Args:
            bound: An ``int``, a ``float``, a ``Decimal`` or ``None``.

        Returns:
            The bound, with a ``Decimal`` as a ``float``.
        """
        return float(bound) if isinstance(bound, Decimal) else bound

    def value_from_datadict(self, data: Any, files: Any, name: str) -> Any:
        """Return the number with no thousands separator and a full stop.

        The separator is dropped only from digits it groups by threes. Text that
        is not written as the widget's options write a number is returned as it
        was typed, as it is when the person types it without IMask running, for
        the field to read or refuse as it is.

        Args:
            data: The submitted data.
            files: The submitted files.
            name: The field's name.

        Returns:
            The number as text with a full stop for its decimal mark, or the
            text as it was typed.
        """
        value = super().value_from_datadict(data, files, name)
        if not value or not isinstance(value, str):
            return value
        if not self.grouped.fullmatch(value):
            return value
        return value.replace(self.thousands_separator, "").replace(self.radix, ".")

    def format_value(self, value: Any) -> str | None:
        """Write the number with the decimal mark and no thousands separator.

        The number is not localised, since the widget's own options say how it
        is written. IMask adds the separators, and without IMask the text reads
        back as the same number.

        Args:
            value: The value to draw.

        Returns:
            The number as text with the widget's decimal mark, or None when it is empty.
        """
        if value is None or value == "":
            return None
        if isinstance(value, Decimal | float):
            value = format(Decimal(str(value)), "f")
        return str(value).replace(".", self.radix)


class CoordinateMaskInput(NumberMaskInput):
    """A decimal degree, typed with a full stop and an optional minus sign.

    The latitude and longitude fields state the number of decimal places and the
    bounds on the widget they are given. The bounds are checked by the script
    and never handed to IMask, which would change a value outside them.
    """

    kind = "coordinate"
    scale = 6
    min_value = None
    max_value = None

    def __init__(self, attrs: dict[str, Any] | None = None) -> None:
        """Draw no ``inputmode``, unless ``attrs`` states one.

        The decimal keypad of a phone has no minus key, and offers a comma where
        the language's decimal mark is a comma.

        Args:
            attrs: HTML attributes for the input.
        """
        super().__init__(attrs, radix=".", thousands_separator="")
        if "inputmode" not in (attrs or {}):
            del self.attrs["inputmode"]

    def mask_options(self):
        """Return the kind of mask, its decimal places and the field's bounds."""
        bounds = {
            "min": self.write_bound(self.min_value),
            "max": self.write_bound(self.max_value),
        }
        return {
            "kind": self.kind,
            "scale": self.scale,
            **self.options,
            **{name: bound for name, bound in bounds.items() if bound is not None},
        }


class DynamicMaskInput(MaskInput):
    """A list of masks, from which IMask applies the one that fits best."""

    kind = "dynamic"

    def __init__(
        self, masks: list[MaskInput], attrs: dict[str, Any] | None = None
    ) -> None:
        """State the masks, in order.

        IMask applies the mask that takes the most of what has been typed, and
        the earlier one where two take the same. Only each mask's options are
        used. Its ``attrs`` and the way it writes a number are not.

        Args:
            masks: A list of ``PatternMaskInput``, ``RegexMaskInput`` and
                ``NumberMaskInput`` widgets.
            attrs: HTML attributes for the input.

        Raises:
            ValueError: The list is empty, is not a list, or holds something
                other than one of the three widgets. The message names the
                option.
        """
        Check.of_type("masks", masks, list | tuple, "a list of mask widgets")
        if not masks:
            raise ValueError("masks must hold at least one mask.")
        for each in masks:
            Check.of_type(
                "masks",
                each,
                (PatternMaskInput, RegexMaskInput, NumberMaskInput),
                "a PatternMaskInput, a RegexMaskInput or a NumberMaskInput, "
                f"for each mask in the list, not {each!r}",
            )
        super().__init__(attrs, mask=[each.mask_options() for each in masks])


# The shape of a date a person types, shown in the empty input. Each letter
# stands for a digit. The comments before each string go to the translator.
SHAPES = {
    # Translators: the shape of a year typed as digits. Y stands for a digit of
    # the year. Translate the three shapes with one letter for each of the year,
    # the month and the day, and the same hyphens.
    "year": _("YYYY"),
    # Translators: the shape of a year and a month. M stands for a digit of the month.
    "month": _("YYYY-MM"),
    # Translators: the shape of a full date. D stands for a digit of the day.
    "day": _("YYYY-MM-DD"),
}


LETTERS = ["Y", "M", "D"]


class PartialDateMaskInput(MaskInput):
    """One text input masked as a year, a year and month, or a full date.

    The partial date field states its max_resolution and the earliest and
    latest dates on the widget it is given.
    """

    kind = "partial-date"
    max_resolution = "day"
    min_value = None
    max_value = None

    def __init__(self, attrs: dict[str, Any] | None = None) -> None:
        """Ask a touch device for a numeric keypad.

        Args:
            attrs: HTML attributes for the input.
        """
        super().__init__({"inputmode": "numeric", **(attrs or {})})

    def mask_options(self):
        """Return the kind of mask and what the field accepts."""
        limits = {"min": self.min_value, "max": self.max_value}
        return {
            "kind": self.kind,
            "resolution": self.max_resolution,
            **{name: value for name, value in limits.items() if value},
            **self.write_letters(),
        }

    @staticmethod
    def write_letters():
        """Return the letters the shape is spelled with, when they are not Y, M, D.

        The mask shows them in the positions a person has not filled in.
        """
        parts = str(SHAPES["day"]).split("-")
        letters = [part[:1] for part in parts]
        if len(letters) != len(LETTERS) or not all(letters) or letters == LETTERS:
            return {}
        return {"letters": letters}

    def build_attrs(self, base_attrs, extra_attrs=None):
        """Show the shape of the date the field accepts, unless attrs state one."""
        attrs = super().build_attrs(base_attrs, extra_attrs)
        attrs.setdefault("placeholder", str(SHAPES[self.max_resolution]))
        return attrs
