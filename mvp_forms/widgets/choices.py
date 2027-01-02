"""The scale, pill, chip and card widgets.

They draw the choices of a radio or checkbox group as large toggles.
"""

import html
from collections.abc import Iterable, Mapping
from typing import Any

from django import forms
from django.utils.functional import Promise
from django.utils.html import strip_tags
from django.utils.safestring import SafeData
from django.utils.translation import gettext

from mvp_forms.options import Check
from mvp_forms.widgets.media import scripts

__all__ = [
    "CardChoices",
    "CardSelect",
    "CardSelectMultiple",
    "ChipSelect",
    "ChipSelectMultiple",
    "ChoiceLayout",
    "FoldedChoices",
    "PillSelect",
    "PillSelectMultiple",
    "ScaleSelect",
]


class ChoiceLayout:
    """What the scale, pill, chip and card widgets share.

    The widgets draw each choice as an input that is a toggle rather than a
    radio or checkbox mark. A subclass names the classes its inputs carry and
    the component the pack resolves its size and colour from. The mixin goes
    before ``RadioSelect`` or ``CheckboxSelectMultiple``.

    The context gains ``options``, the choices in the field's order with the
    names of groups left out, and ``clearing``, the choice whose value is the
    empty string, for a single-choice widget. It is drawn after the others as
    the way to clear the field, and a multiple widget draws it as any other.

    Attributes:
        choice_component: ``"choice-button"``, or ``"choice-card"`` for cards.
        input_classes: The classes each input carries, before the developer's.
        clearing_classes: The classes the clearing choice carries after those.
    """

    choice_component = "choice-button"
    input_classes = ""
    clearing_classes = ""

    def create_option(
        self, name, value, label, selected, index, subindex=None, attrs=None
    ):
        """Name the option by its label and give it the layout's classes."""
        option = super().create_option(
            name, value, label, selected, index, subindex, attrs
        )
        option_attrs = option["attrs"]
        option_attrs["class"] = " ".join(
            filter(None, [self.input_classes, option_attrs.get("class")])
        )
        if self.choice_component != "choice-card":
            # A card's label holds its description, which names the input too.
            option_attrs["aria-label"] = self.plain_text(label)
        return option

    @staticmethod
    def plain_text(label: object) -> str:
        """Return a label as the plain text a person reads.

        Args:
            label: A choice's label, marked safe or not.

        Returns:
            The label with its tags dropped and its entities read when it is
            marked safe, and as it is otherwise.
        """
        if isinstance(label, SafeData):
            return html.unescape(strip_tags(str(label)))
        return str(label)

    def get_context(self, name, value, attrs):
        """Add the flat list of options and the clearing choice."""
        context = super().get_context(name, value, attrs)
        widget = context["widget"]
        options = [option for group in widget.pop("optgroups") for option in group[1]]
        for position, option in enumerate(options):
            option["position"] = position
        clearing = None
        if not self.allow_multiple_selected:
            for position, option in enumerate(options):
                if str(option["value"]) == "":
                    clearing = options.pop(position)
                    del clearing["position"]
                    clearing["attrs"]["class"] = " ".join(
                        filter(
                            None, [clearing["attrs"]["class"], self.clearing_classes]
                        )
                    )
                    break
        widget["options"] = options
        widget["clearing"] = clearing
        return context


class FoldedChoices(ChoiceLayout):
    """Chip and card widgets: some choices on show, the rest behind a button.

    A choice is folded when ``show`` is set, its value is not in it and it is
    not chosen. The clearing choice of a single-choice widget is never folded.
    When no choice would stay on show, none is folded. Every choice is drawn in
    the one row or grid, a folded one marked ``data-choice-folded``, followed
    by a hidden "More options" button. The script hides the marked choices and
    shows the button, and the button shows them again in place. Without the
    script every choice is on show and the button stays hidden. The context
    gains ``shown``, ``folded`` and ``fold_label``, the developer's words for
    the button or the package's own. Each option gains ``folded``. The widget's
    media names the script.
    """

    class Media:
        js = scripts("choice-fold.js")

    def __init__(  # noqa: DOC502
        self,
        attrs: dict[str, Any] | None = None,
        choices: Iterable[Any] = (),
        *,
        show: Iterable[Any] | None = None,
        fold_label: str | Promise = "",
        **settings: Any,
    ) -> None:
        """Keep the settings that were stated.

        Args:
            attrs: HTML attributes for each input.
            choices: The choices to draw.
            show: The values of the choices that stay on show, or ``None`` for
                every choice. It is read as text, so a model's primary key matches,
                and a value the field does not offer is passed over. Set it on a
                form's own copy of the widget in its ``__init__`` to follow the
                person using the form.
            fold_label: The words for the button that shows the folded choices.
                Empty for the package's own words.
            **settings: Settings of the widget's own, passed on.

        Raises:
            ValueError: ``show`` is not a collection of values, or ``fold_label``
                is not text. The message names the setting.
        """
        if show is not None:
            Check.values("show", show)
        Check.of_type("fold_label", fold_label, (str, Promise), "text")
        super().__init__(attrs, choices, **settings)  # type: ignore[call-arg]
        self.show = None if show is None else {str(each) for each in show}
        self.fold_label = fold_label

    def values_on_show(self):  # noqa: DOC502
        """Return the values that stay on show, read as text.

        Returns:
            A set of text, or ``None`` when every choice is on show.

        Raises:
            ValueError: ``show`` was replaced by something that is not a
                collection of values.
        """
        if self.show is None:
            return None
        Check.values("show", self.show)
        return {str(each) for each in self.show}

    def get_context(self, name, value, attrs):
        """Split the options into those on show and those in the fold."""
        context = super().get_context(name, value, attrs)
        widget = context["widget"]
        on_show = self.values_on_show()
        shown, folded = [], []
        for option in widget["options"]:
            hidden = (
                on_show is not None
                and str(option["value"]) not in on_show
                and not option["selected"]
            )
            (folded if hidden else shown).append(option)
        if not shown:
            shown, folded = folded, []
        for option in folded:
            option["folded"] = True
        widget["shown"] = shown
        widget["folded"] = folded
        widget["fold_label"] = self.fold_label or gettext("More options")
        return context

    def __deepcopy__(self, memo):
        """Copy the values on show too, so a form's copy changes that form alone."""
        copied = super().__deepcopy__(memo)
        copied.show = None if self.show is None else set(self.show)
        return copied


class CardChoices(FoldedChoices):
    """Card widgets: a description, an icon and a short line for each choice.

    Each option gains ``description``, ``icon`` and ``meta``, found by its value
    read as text, and the context gains ``columns`` and ``mark``. A text that
    is not marked safe is escaped when drawn. An icon is drawn as the markup
    given, so the developer marks it safe.

    Attributes:
        edge_classes: The classes of a chosen card's edge and tint when the
            pack states no colour.
    """

    choice_component = "choice-card"
    edge_classes = "has-checked:border-primary has-checked:bg-primary/10"

    def __init__(  # noqa: DOC502
        self,
        attrs: dict[str, Any] | None = None,
        choices: Iterable[Any] = (),
        *,
        descriptions: Mapping[Any, Any] | None = None,
        icons: Mapping[Any, Any] | None = None,
        meta: Mapping[Any, Any] | None = None,
        columns: int = 2,
        mark: str = "end",
        **settings: Any,
    ) -> None:
        """Keep the settings that were stated.

        Args:
            attrs: HTML attributes for each input.
            choices: The choices to draw.
            descriptions: A mapping from a choice's value to the softer text
                drawn under its label.
            icons: A mapping from a choice's value to the markup of its icon.
            meta: A mapping from a choice's value to the short line drawn above
                its label.
            columns: The number of cards across on a wide screen: 1, 2 or 3. One
                card sits across on a narrow screen.
            mark: The side of the card the radio or checkbox mark is drawn on:
                ``"end"``, after the text, or ``"start"``, before the text,
                with the icon moved after it.
            **settings: Settings of ``FoldedChoices``, passed on: ``show`` and
                ``fold_label``.

        Raises:
            ValueError: A mapping is not a mapping, ``columns`` is not 1, 2 or 3,
                or ``mark`` is not ``"start"`` or ``"end"``. The message names
                the setting.
        """
        for setting, mapping in (
            ("descriptions", descriptions),
            ("icons", icons),
            ("meta", meta),
        ):
            if mapping is not None:
                Check.of_type(setting, mapping, Mapping, "a mapping")
        Check.one_of("columns", columns, (1, 2, 3))
        Check.one_of("mark", mark, ("start", "end"))
        super().__init__(attrs, choices, **settings)
        self.descriptions = descriptions
        self.icons = icons
        self.meta = meta
        self.columns = columns
        self.mark = mark

    def __deepcopy__(self, memo):
        """Copy the mappings too, so a form's copy changes that form alone."""
        copied = super().__deepcopy__(memo)
        for setting in ("descriptions", "icons", "meta"):
            mapping = getattr(self, setting)
            setattr(copied, setting, None if mapping is None else dict(mapping))
        return copied

    @staticmethod
    def extra_of(mapping: Mapping[Any, Any] | None, value: object) -> Any:
        """Return what a mapping holds for a choice's value, read as text.

        Args:
            mapping: The mapping stated, or ``None``.
            value: The choice's value.

        Returns:
            What the mapping holds for the value, or ``None``.
        """
        if not mapping:
            return None
        wanted = str(value)
        for key, extra in mapping.items():
            if str(key) == wanted:
                return extra
        return None

    def create_option(
        self, name, value, label, selected, index, subindex=None, attrs=None
    ):
        """Add the description, icon and short line given for the value."""
        option = super().create_option(
            name, value, label, selected, index, subindex, attrs
        )
        option["description"] = self.extra_of(self.descriptions, value)
        option["icon"] = self.extra_of(self.icons, value)
        option["meta"] = self.extra_of(self.meta, value)
        return option

    def get_context(self, name, value, attrs):
        """Add the number of cards across and the side of the mark."""
        context = super().get_context(name, value, attrs)
        context["widget"]["columns"] = self.columns
        context["widget"]["mark"] = self.mark
        context["widget"]["choice_class"] = self.edge_classes
        return context


class ScaleSelect(ChoiceLayout, forms.RadioSelect):
    """A single choice drawn as one row of segments, such as a 1 to 5 scale.

    The words for the two ends are drawn under the row. The first and last
    segments are named by their own label and by the words at their end. The
    choice whose value is the empty string is drawn after the row, to clear the
    field.

    """

    template_name = "mvp_forms/widgets/scale.html"
    input_classes = "btn join-item flex-1 h-12"

    def __init__(  # noqa: DOC502
        self,
        attrs: dict[str, Any] | None = None,
        choices: Iterable[Any] = (),
        *,
        low: str | Promise = "",
        high: str | Promise = "",
    ) -> None:
        """Keep the words for the ends.

        Args:
            attrs: HTML attributes for each input.
            choices: The choices to draw.
            low: The words under the first segment.
            high: The words under the last segment.

        Raises:
            ValueError: ``low`` or ``high`` is not text. The message names it.
        """
        Check.of_type("low", low, (str, Promise), "text")
        Check.of_type("high", high, (str, Promise), "text")
        super().__init__(attrs, choices)
        self.low = low
        self.high = high

    def get_context(self, name, value, attrs):
        """Name the first and last segments by the words at their end."""
        context = super().get_context(name, value, attrs)
        widget = context["widget"]
        base = widget["attrs"].get("id", "")
        widget["low"] = self.low
        widget["high"] = self.high
        widget["low_id"] = f"{base}_low" if base and self.low else ""
        widget["high_id"] = f"{base}_high" if base and self.high else ""
        options = widget["options"]
        if options:
            for option, end_id in (
                (options[0], widget["low_id"]),
                (options[-1], widget["high_id"]),
            ):
                if end_id:
                    option_attrs = option["attrs"]
                    named_by = option_attrs.get("aria-labelledby") or option_attrs["id"]
                    option_attrs["aria-labelledby"] = f"{named_by} {end_id}"
        return context


class PillSelect(ChoiceLayout, forms.RadioSelect):
    """A single choice drawn as a wrapping row of rounded toggles.

    The choice whose value is the empty string is drawn last, to clear the
    field.

    Args:
        attrs: HTML attributes for each input.
        choices: The choices to draw.
    """

    template_name = "mvp_forms/widgets/pills.html"
    input_classes = "btn rounded-full h-11"


class PillSelectMultiple(ChoiceLayout, forms.CheckboxSelectMultiple):
    """Several choices drawn as a wrapping row of rounded toggles.

    A chosen pill shows a tick before its label. The choice whose value is the
    empty string is drawn as any other.

    Args:
        attrs: HTML attributes for each input.
        choices: The choices to draw.
    """

    template_name = "mvp_forms/widgets/pills.html"
    input_classes = "btn rounded-full h-11 checked:before:content-['✓']"


class ChipSelect(FoldedChoices, forms.RadioSelect):
    """A single choice drawn as large toggles that show a long label in full.

    The choices not named in ``show`` are drawn in a fold. See
    ``FoldedChoices`` for the settings.
    """

    template_name = "mvp_forms/widgets/chips.html"
    input_classes = "btn rounded-3xl h-auto min-h-12 whitespace-normal"
    clearing_classes = "btn-dash text-base-content/90"


class ChipSelectMultiple(FoldedChoices, forms.CheckboxSelectMultiple):
    """Several choices drawn as large toggles that show a long label in full.

    The choices not named in ``show`` are drawn in a fold. See
    ``FoldedChoices`` for the settings.
    """

    template_name = "mvp_forms/widgets/chips.html"
    input_classes = "btn rounded-3xl h-auto min-h-12 whitespace-normal"


class CardSelect(CardChoices, forms.RadioSelect):
    """A single choice drawn as cards with an icon, a description and a mark.

    See ``CardChoices`` for the settings.
    """

    template_name = "mvp_forms/widgets/cards.html"
    input_classes = "radio shrink-0"


class CardSelectMultiple(CardChoices, forms.CheckboxSelectMultiple):
    """Several choices drawn as cards with an icon, a description and a mark.

    See ``CardChoices`` for the settings.
    """

    template_name = "mvp_forms/widgets/cards.html"
    input_classes = "checkbox shrink-0"
