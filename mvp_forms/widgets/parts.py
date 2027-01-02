"""Widgets that draw one value as several inputs: a point, a range and a date."""

import datetime
import re
from decimal import Decimal, InvalidOperation
from typing import Any

from django import forms
from django.utils.dates import MONTHS
from django.utils.functional import Promise
from django.utils.translation import gettext_lazy as _

from mvp_forms.options import Check
from mvp_forms.widgets.masks import CoordinateMaskInput
from mvp_forms.widgets.media import scripts

__all__ = [
    "DateRangeInput",
    "DateTimeRangeInput",
    "PartialDateInput",
    "PartialDateSelect",
    "PointInput",
    "RangeInput",
]


class FramedParts:
    """What the widgets that draw their parts in frames share.

    The frame is the daisyUI ``input``, so the size, colour, variant and error
    state the pack gives a part belong on it, not on the input inside. Each part
    is drawn in its frame under its name, by ``mvp_forms/widgets/framed_parts.html``.
    """

    def frame_parts(self, context: dict[str, Any]) -> dict[str, Any]:
        """Move each part's classes onto its frame and name the frame.

        Args:
            context: The context of the widget, as ``MultiWidget`` makes it.

        Returns:
            The same context, each part holding ``frame_class`` and ``frame_name``.
        """
        for part in context["widget"]["subwidgets"]:
            part["frame_class"] = part["attrs"].pop("class", "")
            part["frame_name"] = part["attrs"].get("aria-label", "")
        return context


class PointInput(FramedParts, forms.MultiWidget):
    """A latitude and a longitude as two masked inputs that make one point.

    Each input is drawn inside its own daisyUI ``input`` frame, a ``<label>``
    that shows the half's name before it. The point field states each half's
    bounds and the decimal places on the parts it is given.
    """

    template_name = "mvp_forms/widgets/point.html"
    number = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?"
    well_known_text = re.compile(
        rf"\s*(?:SRID\s*=\s*(\d+)\s*;\s*)?POINT\s*\(\s*({number})\s+({number})\s*\)\s*",
        re.IGNORECASE,
    )

    def __init__(self, attrs: dict[str, Any] | None = None) -> None:
        """Build the latitude and the longitude parts.

        Args:
            attrs: HTML attributes for both parts.
        """
        parts = [
            CoordinateMaskInput({"aria-label": _("Latitude")}),
            CoordinateMaskInput({"aria-label": _("Longitude")}),
        ]
        super().__init__(parts, attrs)

    def get_context(self, name, value, attrs):
        """Move each part's classes onto the frame drawn around it."""
        return self.frame_parts(super().get_context(name, value, attrs))

    def decompress(self, value: Any) -> list[Any]:
        """Split a point into its latitude and longitude.

        Args:
            value: An object with ``x`` and ``y`` such as a GEOS point, WKT
                text, or a pair of ``(latitude, longitude)``.

        Returns:
            The latitude and the longitude as ``Decimal`` numbers, or two
            ``None`` for an empty value.

        Raises:
            ValueError: The point is in a spatial reference other than 4326, has
                a height, or is not a two-dimensional point.
        """
        if value is None or (isinstance(value, str) and not value.strip()):
            return [None, None]
        if isinstance(value, str):
            found = self.well_known_text.fullmatch(value)
            if not found:
                raise ValueError(
                    f"{value!r} is not a two-dimensional WKT point, such as "
                    "'SRID=4326;POINT(-0.1278 51.5074)'."
                )
            srid, longitude, latitude = found.groups()
            self.check_srid(int(srid) if srid else None)
        elif isinstance(value, list | tuple):
            if len(value) != 2:
                raise ValueError(
                    f"A pair holds a latitude and a longitude, not {value!r}."
                )
            latitude, longitude = value
        elif hasattr(value, "x") and hasattr(value, "y"):
            self.check_srid(getattr(value, "srid", None))
            if getattr(value, "z", None) is not None:
                raise ValueError(
                    "The point has a height, which the form has no input for."
                )
            latitude, longitude = value.y, value.x
        else:
            raise ValueError(f"{value!r} is not a point.")
        try:
            return [Decimal(str(latitude)), Decimal(str(longitude))]
        except InvalidOperation:
            raise ValueError(
                f"A point holds a latitude and a longitude, not {value!r}."
            ) from None

    @staticmethod
    def check_srid(srid: int | None) -> None:
        """Refuse a spatial reference whose numbers are not degrees of WGS84.

        Args:
            srid: The point's spatial reference identifier, or ``None``.

        Raises:
            ValueError: The identifier is neither ``None`` nor 4326.
        """
        if srid not in (None, 4326):
            raise ValueError(
                f"The point is in spatial reference {srid}, which is not "
                "latitude and longitude in degrees. Convert it to 4326 first."
            )


class RangeInput(FramedParts, forms.MultiWidget):
    """A low and a high number, drawn as one field.

    By default each end is drawn inside its own daisyUI ``input`` frame, a
    ``<label>`` that shows the end's name before it. ``joined`` draws the two
    frames as one daisyUI join, and ``compact`` draws both ends in one frame.
    Either end may be left empty. The value is a pair, or a ``slice`` as
    django-filter's range fields give it.
    """

    template_name = "mvp_forms/widgets/range.html"
    ends = (_("Min"), _("Max"))

    def __init__(
        self,
        attrs: dict[str, Any] | None = None,
        *,
        joined: bool | None = None,
        compact: bool | None = None,
        separator: str | Promise | None = None,
    ) -> None:
        """Build the two ends.

        Args:
            attrs: HTML attributes for both ends.
            joined: ``True`` to draw the two ends as one daisyUI join, in one
                row at every width.
            compact: ``True`` to draw both ends in one input frame, with the
                separator between them and the ends' names as placeholders.
            separator: The text between the ends of a compact range. A lazy
                translation is read when the field is drawn. An en dash by
                default.

        Raises:
            ValueError: A setting holds a value that cannot be right, or two
                settings cannot be used together. The message names them.
        """
        for option, setting in (("joined", joined), ("compact", compact)):
            if setting is not None:
                Check.one_of(option, setting, (True, False))
        if joined and compact:
            raise ValueError("A range is either joined or compact, not both.")
        if separator is not None:
            if not compact:
                raise ValueError("separator is used only with compact=True.")
            if not isinstance(separator, Promise):
                Check.text("separator", separator)
        super().__init__([self.end({"aria-label": name}) for name in self.ends], attrs)
        self.joined = bool(joined)
        self.compact = bool(compact)
        self.separator = "\u2013" if separator is None else separator

    def end(self, attrs):
        """Return the input for one end."""
        return forms.NumberInput(attrs)

    def get_context(self, name, value, attrs):
        """Move each end's classes onto the frame drawn around it."""
        context = super().get_context(name, value, attrs)
        context["widget"]["joined"] = self.joined
        context["widget"]["compact"] = self.compact
        context["widget"]["separator"] = str(self.separator)
        self.frame_parts(context)
        for part in context["widget"]["subwidgets"]:
            if self.compact:
                part["attrs"].setdefault("placeholder", part["frame_name"])
            if self.joined or self.compact:
                # A pair in one row may leave an input narrower than a browser
                # would draw it on its own.
                part["attrs"]["class"] = "w-full min-w-0"
        return context

    def decompress(self, value: Any) -> list[Any]:
        """Split a range into its low and its high end.

        Args:
            value: A pair, a ``slice``, or ``None``.

        Returns:
            The two ends, either of which may be ``None``.
        """
        if value is None:
            return [None, None]
        if isinstance(value, slice):
            return [value.start, value.stop]
        low, high = value
        return [low, high]


class DateRangeInput(RangeInput):
    """A from date and a to date, drawn side by side as one field."""

    ends = (_("From"), _("To"))

    def end(self, attrs):
        """Return a date input for one end."""
        return forms.DateInput({"type": "date", **attrs}, format="%Y-%m-%d")


class DateTimeRangeInput(RangeInput):
    """A from date and time and a to date and time, drawn as one field."""

    ends = (_("From"), _("To"))

    def end(self, attrs):
        """Return a date and time input for one end."""
        return forms.DateTimeInput(
            {"type": "datetime-local", **attrs}, format="%Y-%m-%dT%H:%M"
        )


class PartialDateInput(forms.MultiWidget):
    """A year, a month and a day as three parts that make one ISO value.

    The year is typed. The partial date field states its max_resolution and
    the earliest and latest dates on the widget it is given.
    """

    template_name = "mvp_forms/widgets/partial_date.html"
    max_resolution = "day"
    min_value = None
    max_value = None

    class Media:
        js = scripts("partial-date.js")

    def __init__(self, attrs: dict[str, Any] | None = None) -> None:
        """Build the parts.

        Args:
            attrs: HTML attributes for every part.
        """
        parts = {
            "year": self.year_part(),
            "month": forms.Select(
                {
                    "class": "join-item w-auto",
                    "aria-label": _("Month"),
                    "data-partial-date-part": "month",
                },
                choices=[
                    ("", _("Month")),
                    *((f"{number:02}", name) for number, name in MONTHS.items()),
                ],
            ),
            "day": forms.Select(
                {
                    "class": "join-item w-auto",
                    "aria-label": _("Day"),
                    "data-partial-date-part": "day",
                },
                choices=[
                    ("", _("Day")),
                    *((f"{number:02}", str(number)) for number in range(1, 32)),
                ],
            ),
        }
        super().__init__(parts, attrs)

    def year_part(self):
        """Return the part the year is entered in."""
        return forms.TextInput(
            {
                "class": "join-item w-24",
                "inputmode": "numeric",
                "maxlength": 4,
                "pattern": "[0-9]{4}",
                "placeholder": _("Year"),
                "aria-label": _("Year"),
                "data-partial-date-part": "year",
            }
        )

    def decompress(self, value):
        """Split ISO text, a Python date or the date of a datetime into its parts."""
        if not value:
            return ["", "", ""]
        if isinstance(value, datetime.datetime):
            value = value.date()
        if hasattr(value, "isoformat"):
            value = value.isoformat()
        year, *rest = [*str(value).split("-"), "", ""][:3]
        return [year, *(part.zfill(2) if part else "" for part in rest)]

    def value_from_datadict(self, data: Any, files: Any, name: str) -> Any:
        """Join what the parts hold, dropping empty parts from the right.

        A part holding a hyphen would be read as two, so the parts are returned
        as sent and the field refuses them.

        Args:
            data: The submitted data.
            files: The submitted files.
            name: The field's name.

        Returns:
            The parts joined by hyphens, or the parts as sent when one holds a hyphen.
        """
        parts = super().value_from_datadict(data, files, name)
        if any("-" in (part or "") for part in parts):
            return parts
        return "-".join((part or "").strip() for part in parts).rstrip("-")

    def get_context(self, name, value, attrs):
        """Draw the parts down to the max_resolution, with only the year required."""
        context = super().get_context(name, value, attrs)
        widget = context["widget"]
        names = ("year", "month", "day")
        widget["subwidgets"] = widget["subwidgets"][
            : names.index(self.max_resolution) + 1
        ]
        for part in widget["subwidgets"][1:]:
            part["attrs"].pop("required", None)
        widget["min_value"] = self.min_value
        widget["max_value"] = self.max_value
        return context


class PartialDateSelect(PartialDateInput):
    """A year, a month and a day as three selects that make one ISO value.

    The years on offer run from the field's earliest date to its latest. Where
    one is not stated, they reach a hundred years back from this year.
    """

    def year_part(self):
        """Return a select, whose years are listed when it is drawn."""
        return forms.Select(
            {
                "class": "join-item w-auto",
                "aria-label": _("Year"),
                "data-partial-date-part": "year",
            }
        )

    def years(self, held):
        """Return the years on offer, latest first, with the one held."""
        today = datetime.date.today().year
        last = int(self.max_value[:4]) if self.max_value else None
        first = int(self.min_value[:4]) if self.min_value else None
        if last is None:
            last = today if first is None or first <= today else first + 100
        if first is None:
            first = max(last - 100, 1)
        years = [f"{year:04}" for year in range(last, first - 1, -1)]
        if held and held not in years:
            years.insert(0, held)
        return years

    def get_context(self, name, value, attrs):
        """List the years before the parts are drawn."""
        held = value[0] if isinstance(value, list) else self.decompress(value)[0]
        self.widgets[0].choices = [
            ("", _("Year")),
            *((year, year) for year in self.years(held)),
        ]
        return super().get_context(name, value, attrs)
