"""Tom Select controls.

A Tom Select widget writes its settings on the select as JSON in
``data-tom-select``, and its script starts a Tom Select control. Tom Select comes
with the widgets' media, from a copy the package ships.
"""

import copy
import json
from collections.abc import Iterable
from typing import Any

from django import forms
from django.forms.widgets import Script
from django.utils.functional import Promise
from django.utils.translation import gettext_lazy as _

from mvp_forms.options import Check
from mvp_forms.widgets.media import scripts

__all__ = [
    "TimeZoneSelect",
    "TomSelect",
    "TomSelectMultiple",
]

# The stylesheet that draws every Tom Select control as a daisyUI select.
TOM_SELECT_STYLESHEET = "mvp_forms/tomselect.css"


class TomSelect(forms.Select):
    """A single select the script turns into a Tom Select control.

    The select is drawn as Django draws it, holding every choice of its field.
    The attribute ``data-tom-select`` marks it for the script named in the
    media, and holds the settings stated as JSON. The media also names the copy
    of Tom Select the package ships, its stylesheet and the package's own, so a
    page that renders the form's media needs nothing else.
    """

    class Media:
        css = {
            "all": [
                "mvp_forms/vendor/tom-select/tom-select.min.css",
                TOM_SELECT_STYLESHEET,
            ]
        }
        js = [
            Script(
                "mvp_forms/vendor/tom-select/tom-select.complete.min.js", defer=True
            ),
            *scripts("tomselect.js"),
        ]

    def __init__(  # noqa: DOC502
        self,
        attrs: dict[str, Any] | None = None,
        choices: Iterable[Any] = (),
        *,
        placeholder: str | Promise | None = None,
        clear_button: bool | None = None,
        open_list: bool | str | None = None,
    ) -> None:
        """Keep the settings that were stated.

        Args:
            attrs: HTML attributes for the select.
            choices: The choices to draw as options.
            placeholder: Text shown while the control holds no value. A lazy
                translation is read when the select is drawn.
            clear_button: ``True`` to add a button that empties the control.
            open_list: ``True`` to keep the list of options open under the
                search box, at the height ``--open-list-height`` sets, or
                ``"fill"`` for a list that takes the room there is.

        Raises:
            ValueError: A setting holds a value that cannot be right. The
                message names the setting.
        """
        if placeholder is not None and not isinstance(placeholder, Promise):
            Check.text("placeholder", placeholder)
        if clear_button is not None:
            Check.one_of("clear_button", clear_button, (True, False))
        if open_list is not None:
            Check.one_of("open_list", open_list, (True, False, "fill"))
        super().__init__(attrs, choices)
        self.placeholder = placeholder
        self.clear_button = clear_button
        self.open_list = open_list

    def control_settings(self):
        """Return the settings that were stated, under Tom Select's own names."""
        settings = {}
        if self.placeholder is not None:
            settings["placeholder"] = str(self.placeholder)
        if self.clear_button:
            settings["plugins"] = ["clear_button"]
        return settings

    def build_attrs(self, base_attrs, extra_attrs=None):
        """Add the settings to the select's attributes."""
        attrs = super().build_attrs(base_attrs, extra_attrs)
        attrs["data-tom-select"] = json.dumps(self.control_settings())
        if self.open_list:
            attrs["data-open-list"] = "" if self.open_list is True else self.open_list
        return attrs


class TomSelectMultiple(TomSelect, forms.SelectMultiple):
    """A multiple select the script turns into a Tom Select control.

    It takes what ``TomSelect`` takes, and a button on each chosen value, the
    largest number of values that may be chosen, and a counted control: one that
    shows how many values are chosen in place of the values themselves, ticks
    each chosen option in its list and has its search box in the list.
    """

    def __init__(
        self,
        attrs: dict[str, Any] | None = None,
        choices: Iterable[Any] = (),
        *,
        placeholder: str | Promise | None = None,
        clear_button: bool | None = None,
        remove_button: bool | None = None,
        max_items: int | None = None,
        counted: bool | None = None,
        none_text: str | Promise | None = None,
        count_text: str | Promise | None = None,
        open_list: bool | str | None = None,
    ) -> None:
        """Keep the settings that were stated.

        Args:
            attrs: HTML attributes for the select.
            choices: The choices to draw as options.
            placeholder: Text shown while the control holds no value. A lazy
                translation is read when the select is drawn.
            clear_button: ``True`` to add a button that empties the control.
            remove_button: ``True`` to add a button to each chosen value.
            max_items: The largest number of values that may be chosen, a whole
                number above zero. ``1`` makes Tom Select draw the control as a
                single one, while the field still receives a list.
            counted: ``True`` to show a count in place of the chosen values.
            none_text: What a counted control shows while it holds no value.
            count_text: What a counted control shows after the number of values
                it holds.
            open_list: ``True`` to keep the list of options open under the
                search box, at the height ``--open-list-height`` sets, or
                ``"fill"`` for a list that takes the room there is.

        Raises:
            ValueError: A setting holds a value that cannot be right. The
                message names the setting.
        """
        if remove_button is not None:
            Check.one_of("remove_button", remove_button, (True, False))
        if max_items is not None:
            Check.whole_number("max_items", max_items)
            if max_items < 1:
                raise ValueError(f"max_items must be above zero, not {max_items!r}.")
        if counted is not None:
            Check.one_of("counted", counted, (True, False))
        if counted and remove_button:
            raise ValueError(
                "remove_button has no effect on a counted control, whose chosen "
                "values are not shown."
            )
        for option, text in (("none_text", none_text), ("count_text", count_text)):
            if text is None:
                continue
            if not counted:
                raise ValueError(f"{option} is used only with counted=True.")
            if not isinstance(text, Promise):
                Check.text(option, text)
        super().__init__(
            attrs,
            choices,
            placeholder=placeholder,
            clear_button=clear_button,
            open_list=open_list,
        )
        self.remove_button = remove_button
        self.max_items = max_items
        self.counted = counted
        self.none_text = _("Nothing selected") if none_text is None else none_text
        self.count_text = _("selected") if count_text is None else count_text

    def control_settings(self):
        """Return the settings that were stated, under Tom Select's own names."""
        settings = super().control_settings()
        if self.remove_button:
            settings.setdefault("plugins", []).append("remove_button")
        if self.max_items is not None:
            settings["maxItems"] = self.max_items
        if self.counted:
            settings.setdefault("plugins", []).extend(
                ["checkbox_options", "dropdown_input"]
            )
        return settings

    def build_attrs(self, base_attrs, extra_attrs=None):
        """Add the words of a counted control, which the stylesheet draws."""
        attrs = super().build_attrs(base_attrs, extra_attrs)
        if self.counted:
            attrs["data-none-text"] = str(self.none_text)
            attrs["data-count-text"] = str(self.count_text)
        return attrs


class TimeZoneSelect(TomSelect):
    """A Tom Select control for a timezone, its options grouped by region.

    Made for django-timezone-field's ``TimeZoneFormField``, which keeps its
    choices, validation and cleaning. It draws any single choice field whose
    values are IANA names: each option goes under a heading for the part of its
    value before the first slash, ``Europe`` for ``Europe/Berlin``, with the
    regions in alphabetical order. A name with no region, such as ``UTC``, goes
    under "Other", last. The empty choice stays first, outside every group, and
    each option keeps the label its field gave it. Choices already written in
    groups are drawn as they are.
    """

    def optgroups(self, name, value, attrs=None):
        """Return the option groups of the choices grouped by region."""
        grouped = copy.copy(self)
        grouped.choices = self.choices_by_region()
        return super(TimeZoneSelect, grouped).optgroups(name, value, attrs)

    def choices_by_region(self):
        """Return the widget's choices with each timezone under its region."""
        choices = list(self.choices)
        if any(isinstance(choice[1], (list, tuple)) for choice in choices):
            return choices
        ungrouped, regions, other = [], {}, []
        for value, label in choices:
            timezone = "" if value is None else str(value)
            if not timezone:
                ungrouped.append((value, label))
            elif "/" in timezone:
                region = timezone.split("/", 1)[0]
                regions.setdefault(region, []).append((value, label))
            else:
                other.append((value, label))
        grouped = [*ungrouped, *sorted(regions.items())]
        if other:
            grouped.append((_("Other"), other))
        return grouped
