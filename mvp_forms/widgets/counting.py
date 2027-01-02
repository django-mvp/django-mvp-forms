"""The widgets that count the characters left in a text field."""

import json
from typing import Any

from django import forms
from django.utils.text import normalize_newlines
from django.utils.translation import ngettext

from mvp_forms.options import Check
from mvp_forms.widgets.media import scripts

__all__ = [
    "CharactersLeft",
    "CharactersLeftInput",
    "CharactersLeftTextarea",
]


class CharactersLeft:
    """A mixin for a text widget that shows the characters left under it.

    The limit is the field's ``max_length``, which Django writes on the control
    as ``maxlength``. The widget writes the line's words and, when it states
    one, the number of characters left from which the line appears on the
    control, and the script named in its media draws the line. The line says
    "n characters remaining", with a minus before the number for a value over
    the limit.
    """

    class Media:
        js = scripts("characters-left.js")

    #: Counts above this are written with the words of 100 + count % 100.
    WORDS_UP_TO = 199

    def __init__(
        self, attrs: dict[str, Any] | None = None, *, show_from: int | None = None
    ) -> None:
        """State from how many characters left the line appears.

        Args:
            attrs: The control's attributes. They may not hold ``maxlength``.
            show_from: The number of characters left at which the line appears.
                Without one the line is shown from the start.

        Raises:
            ValueError: ``show_from`` is not a whole number above zero, or
                ``attrs`` holds ``maxlength``.
        """
        if show_from is not None:
            Check.whole_number("show_from", show_from)
            if show_from < 1:
                raise ValueError(f"show_from must be above zero, not {show_from!r}.")
        if attrs and "maxlength" in attrs:
            raise ValueError(
                "maxlength is the limit of the field and is not stated on the "
                "widget. Give the field a max_length."
            )
        super().__init__(attrs)  # type: ignore[call-arg]
        self.show_from = show_from

    def get_context(
        self, name: str, value: Any, attrs: dict[str, Any] | None
    ) -> dict[str, Any]:
        """Write the words, and the number the line appears from, on the control.

        Raises:
            ValueError: The control has no ``maxlength``, because its field has
                no ``max_length``.

        Args:
            name: The field's name.
            value: The value to draw.
            attrs: The control's attributes.

        Returns:
            The widget's context, with the words and the number the line appears from.
        """
        context: dict[str, Any] = super().get_context(  # type: ignore[misc]
            name, value, attrs
        )
        written = context["widget"]["attrs"]
        if written.get("maxlength") in (None, ""):
            raise ValueError(
                f"The field {name} has no max_length, so there is no limit "
                "to count the characters left against."
            )
        limit = int(written["maxlength"])
        words = [
            ngettext("%(n)s character remaining", "%(n)s characters remaining", n)
            % {"n": n}
            for n in range(min(limit, self.WORDS_UP_TO) + 1)
        ]
        if self.show_from is not None:
            written["data-characters-left-from"] = self.show_from
        written["data-characters-left-words"] = json.dumps(words)
        return context

    def value_from_datadict(self, data: Any, files: Any, name: str) -> str | None:
        r"""Return the submitted text with every line break as ``\n``.

        The browser counts a line break as one character, so the field has to
        count it as one too, or a text the line says fits is refused.

        Args:
            data: The submitted data.
            files: The submitted files.
            name: The field's name.

        Returns:
            The submitted text with every line break as ``\n``, or None.
        """
        value = super().value_from_datadict(data, files, name)  # type: ignore[misc]
        return None if value is None else normalize_newlines(value)


class CharactersLeftInput(CharactersLeft, forms.TextInput):
    """A text input with the number of characters left shown under it."""


class CharactersLeftTextarea(CharactersLeft, forms.Textarea):
    """A textarea with the number of characters left shown under it."""
