"""Drawing a bound field's input and a button as daisyUI.

``FieldInput`` and ``DrawnButton`` answer the questions the pack's templates ask
about one field or one button: which classes, which attributes, whether the
label floats, whether the input joins its neighbours. The tags in
``mvp_forms.templatetags.daisyui`` build them and hand them to the templates.
"""

import copy
import re
from collections.abc import Callable
from html import unescape
from typing import Any, cast

from django import forms
from django.forms.boundfield import BoundField
from django.forms.widgets import ChoiceWidget
from django.templatetags.static import static
from django.utils.html import escape, strip_tags
from django.utils.safestring import SafeData, SafeString
from django.utils.translation import gettext_lazy

from mvp_forms.layout import InvalidMember
from mvp_forms.modifiers import INHERIT, Choice, FormChoices, InvalidChoice, Modifiers
from mvp_forms.widgets import TOM_SELECT_STYLESHEET, ChoiceLayout, RangeInput, TomSelect

__all__ = [
    "DrawnButton",
    "FieldInput",
]

# What names the two inputs of a split date and time, in the order they are drawn.
SPLIT_DATE_TIME_PARTS = (gettext_lazy("Date"), gettext_lazy("Time"))


# The class UneditableField writes onto the widget it wraps.
UNEDITABLE_CLASS = "uneditable-input"

UPSTREAM_ONLY_CLASSES = frozenset(
    {
        "btn-inverse",
        "ctrlHolder",
        "blockLabel",
        "error",
        "tab-pane",
        "active",
        "alert-block",
        UNEDITABLE_CLASS,
    }
)


def without_upstream_classes(value: str | None) -> str:
    """Return a class string without the names written for other template packs.

    Repeated names are dropped and the order of the rest is kept.

    Args:
        value: The class string django-crispy-forms wrote, or None.

    Returns:
        The class string, empty when nothing is left.
    """
    names = (
        name for name in (value or "").split() if name not in UPSTREAM_ONLY_CLASSES
    )
    return " ".join(dict.fromkeys(names))


class FieldInput:
    """Draw one bound field's widget for one render.

    The pack's class is passed to ``BoundField.as_widget``, which merges it over
    the widget's own attributes for that render only, so the widget is never
    changed. A widget the pack has a template for is drawn from a copy of it with
    that template, for the same reason. The parts of a multi-widget are classed
    and named on a deep copy of it, each by its own kind.

    Args:
        field: The bound field whose widget is drawn.
        show_labels: Whether the form draws labels. Without them the input is
            named by an ``aria-label``.
        show_errors: Whether the form draws errors. Without them the input has
            no error modifier and no description naming the error element.
        choices: The form's statement of size, colour, variant and label, if any.
        placed: The ``Choice`` of a layout around the field, if any. It wins
            over the form's statement for this field, and the field's entry in
            ``choices.fields`` stands between the two.
        wrapper_class: A class for the frame's outer element.
        prepended: Text drawn before the input, as markup.
        appended: Text drawn after the input, as markup.
        inline: Whether a group of choices is drawn along a line, wrapping when it
            does not fit, and not one under another.
        join: The ``FieldWithButtons`` whose buttons are joined to the input, if
            any. Its buttons were drawn by django-crispy-forms before the field.
            This is one field with buttons, and ``member`` is one field among
            several in a ``Join``.
        disabled: Whether the input is drawn disabled, whatever the form field
            says. The form field and its widget are not changed.
        unlabelled: Whether the field is drawn with no visible label, named by an
            ``aria-label`` and, on a text input or a textarea, offering the label
            as its placeholder. A single checkbox keeps its label.
        member: Whether the input is a member of a ``Join``. It is drawn with
            no label, named by an ``aria-label``, as an item of the join, and a
            floating label passes it over. A hidden field is not a member and is
            drawn as it is.
        show_help: Whether the field's help text is drawn. Without it the input
            has no description naming the help text.
        row_errors: The id of the element holding the form-wide errors of the
            table row the field is drawn in, if any. The input is described by
            it too, since a screen reader announces no description on a row.

    Raises:
        InvalidChoice: A size, colour, variant or label stated for the form or
            the field is not one daisyUI has, or the field states one its input
            has no modifier for. A drawing the field states is not one of the
            drawings its widget takes: a boolean field's three, ``"rating"``
            for a select or a radio group that holds one choice, ``"range"``
            for a number input, and none for any other widget. A label the
            field states is for a field that cannot float: only a lone input,
            textarea or select can, with no attached text, joined buttons or
            inline drawing, and never a member of a ``Join``. The form's
            statement passes such a field over.
        InvalidMember: A member that is not hidden is not drawn as a lone input
            or select: any other widget, a rating, a range, a group of choices
            or a multi-widget.
    """

    components: dict[type[forms.Widget], str] = {
        forms.TextInput: "input",
        forms.EmailInput: "input",
        forms.URLInput: "input",
        forms.NumberInput: "input",
        forms.PasswordInput: "input",
        forms.SearchInput: "input",
        forms.TelInput: "input",
        forms.ColorInput: "input",
        forms.Textarea: "textarea",
        forms.CheckboxInput: "checkbox",
        forms.CheckboxSelectMultiple: "checkbox",
        forms.RadioSelect: "radio",
        forms.Select: "select",
        forms.SelectDateWidget: "select",
        forms.FileInput: "file-input",
    }
    # Makes an input fill its field, unless the developer's own class holds a
    # width. See docs/adr/0007-inputs-fill-their-container.md.
    width = "w-full"
    # A member of a join shares the group's width with the others: an input
    # takes what is left and a select its own width.
    member_widths: dict[str, str] = {"input": "flex-1", "select": "w-auto"}
    # The parts of a multi-widget drawn through Django's own template, joined.
    joined_parts_template = "daisyui/widgets/joined_parts.html"
    # A checkbox, a radio, a toggle and a rating are fixed-size and never widened.
    fixed_size: set[str] = {"checkbox", "radio", "toggle", "rating"}
    templates: dict[type[forms.Widget], str] = {
        forms.CheckboxSelectMultiple: "daisyui/widgets/group.html",
        forms.RadioSelect: "daisyui/widgets/group.html",
        forms.SelectDateWidget: "daisyui/widgets/select_date.html",
        forms.ClearableFileInput: "daisyui/widgets/clearable_file_input.html",
    }
    inline_templates: dict[type[forms.Widget], str] = {
        forms.CheckboxSelectMultiple: "daisyui/widgets/inline_group.html",
        forms.RadioSelect: "daisyui/widgets/inline_group.html",
    }
    # The removal checkbox of a held file takes the size and the colour. A
    # checkbox has no variant.
    removal_kinds = ("size", "color")
    # What a boolean field's widget takes, by name, in the order the drawings are
    # listed in an error.
    boolean_drawings = ("checkbox", "toggle", "switch")
    # The widgets that hold one choice, each with the Django class whose
    # templates they must still name to be drawn as a rating.
    single_choice_widgets: tuple[type[ChoiceWidget], ...] = (
        forms.Select,
        forms.RadioSelect,
    )
    rating_template = "daisyui/widgets/rating.html"
    # daisyUI draws every child of a rating as a star, and hides the input that
    # clears it.
    star_classes = ("mask", "mask-star-2")
    clearing_class = "rating-hidden"
    # Written out, not built from the component's name, so a host project's
    # Tailwind build finds them when it scans this module.
    error_modifiers: dict[str, str] = {
        "input": "input-error",
        "textarea": "textarea-error",
        "select": "select-error",
        "checkbox": "checkbox-error",
        "toggle": "toggle-error",
        "radio": "radio-error",
        "file-input": "file-input-error",
        "rating": "bg-error",
        "range": "range-error",
    }

    def __init__(  # noqa: DOC503
        self,
        field: BoundField,
        show_labels: bool = True,
        show_errors: bool = True,
        choices: FormChoices | None = None,
        placed: Choice | None = None,
        *,
        wrapper_class: str = "",
        prepended: str | None = None,
        appended: str | None = None,
        inline: bool = False,
        join: Any = None,
        disabled: bool = False,
        unlabelled: bool = False,
        member: bool = False,
        show_help: bool = True,
        row_errors: str = "",
    ) -> None:
        self.field = field
        self.row_errors = row_errors if show_errors else ""
        self.show_help = show_help
        self.choices = choices or FormChoices()
        self.own = self.own_choice(self.choices, placed)
        # A hidden field is drawn as it is, so nothing stated reaches it.
        self.drawing = None if field.is_hidden else self.resolve_drawing(self.own)
        self.member = member
        if self.is_member and not self.can_join:
            raise InvalidMember(field.name)
        self.unlabelled = unlabelled
        self.show_labels = show_labels and not (
            (unlabelled or self.is_member) and not self.is_single_checkbox
        )
        self.show_errors = show_errors
        self.wrapper_class = wrapper_class
        self.prepended = prepended
        self.appended = appended
        self.inline = inline
        self.join = join
        self.disabled = disabled
        self.floats = self.resolve_label(self.own, self.choices)
        # A multi-widget's parts state their own choices, so the field
        # resolves none.
        self.modifiers = (
            []
            if field.is_hidden or self.is_multi_widget
            else self.resolve_modifiers(
                self.choices, self.own, self.component, self.own_kinds
            )
        )
        self.mark_modifiers = (
            self.resolve_modifiers(
                self.choices, self.own, self.mark_component, ("size", "color")
            )
            if self.mark_component
            else []
        )
        self.removal_modifiers = (
            self.resolve_modifiers(
                self.choices, self.own, "checkbox", self.removal_kinds
            )
            if self.component == "file-input"
            else []
        )
        # A select has no placeholder, so with no label above it the label is
        # shown inside its frame.
        if self.names_itself_inside:
            self.prepended = escape(self.label_text)

    def own_choice(self, choices: FormChoices, placed: Choice | None) -> Choice:
        """Return what is stated for this field alone.

        Args:
            choices: The form's statement.
            placed: The ``Choice`` of a layout around the field, or None.

        Returns:
            The layout's choice merged over the one named for the field on the
            form, whichever of the two there is, or an empty choice.
        """
        named = choices.fields.get(self.field.name)
        if placed is None:
            return Choice() if named is None else named
        return placed if named is None else placed.over(named)

    def drawings_of(self, widget: forms.Widget) -> tuple[str, ...]:
        """Return the names of the drawings a widget takes.

        Args:
            widget: The field's widget.

        Returns:
            The three drawings of a boolean field for a checkbox. ``"rating"``
            for a select or a radio group that holds one choice, is not a
            null-boolean select, and still names its Django class's own
            template and option template. ``"range"`` for a number input.
            Nothing for any other widget.
        """
        if isinstance(widget, forms.CheckboxInput):
            return self.boolean_drawings
        if isinstance(widget, forms.NumberInput):
            return ("range",)
        for widget_class in self.single_choice_widgets:
            if (
                isinstance(widget, widget_class)
                and not widget.allow_multiple_selected
                and not isinstance(widget, forms.NullBooleanSelect)
                and all(
                    getattr(widget, attr) == getattr(widget_class, attr)
                    for attr in ("template_name", "option_template_name")
                )
            ):
                return ("rating",)
        return ()

    def resolve_drawing(self, own: Choice) -> str | None:
        """Return the name of the drawing stated for the field, or None.

        Resolved before the modifiers, because the component they are for
        depends on it, and when the input is built, so a mistake is raised from
        the tag and not from inside a template's ``{% if %}``.

        Args:
            own: What is stated for this field alone.

        Returns:
            The drawing's name, or None when none is stated.

        Raises:
            InvalidChoice: See the class.
        """
        drawing = own.drawing
        if drawing is None or drawing is INHERIT:
            return None
        allowed = self.drawings_of(self.field.field.widget)
        if drawing not in allowed:
            raise InvalidChoice("drawing", drawing, allowed, self.field.name)
        return str(drawing)

    def resolve_label(self, own: Choice, choices: FormChoices) -> bool:
        """Return whether a floating label is in force for the field.

        Resolved when the input is built, so a mistake is raised from the tag
        and not from inside a template's ``{% if %}``. The field's own statement
        wins over the form's, and None is the ordinary label.

        Args:
            own: What is stated for this field alone.
            choices: The form's statement.

        Returns:
            True when the label is stated and the field can float. False when
            nothing is stated, when the statement is None, for a hidden field,
            and when the form's statement is passed over a field that cannot
            float.

        Raises:
            InvalidChoice: See the class.
        """
        if self.field.is_hidden:
            return False
        stated_here = own.label is not INHERIT
        value = own.label if stated_here else choices.label
        if value is None:
            return False
        blamed = self.field.name if stated_here else None
        if value not in Modifiers.labels:
            raise InvalidChoice("label", value, tuple(Modifiers.labels), blamed)
        if not self.can_float:
            if stated_here:
                raise InvalidChoice("label", value, (), blamed)
            return False
        return True

    def resolve_modifiers(  # noqa: DOC502
        self,
        choices: FormChoices,
        own: Choice,
        component: str | None,
        kinds: tuple[str, ...] = ("size", "color", "variant"),
    ) -> list[str]:
        """Return the daisyUI class of each choice that applies to a component.

        Resolved when the input is built, so a mistake is raised from the tag
        and not from inside a template's ``{% if %}``, which would swallow it.

        Args:
            choices: The form's statement.
            own: What is stated for this field alone.
            component: The component the classes are for: the field's own, or
                the checkbox that removes a held file.
            kinds: Which of size, colour and variant to resolve.

        Returns:
            The classes for the kinds asked for, in that order, for each one
            that resolves to a class.

        Raises:
            InvalidChoice: See the class.
        """
        stated = {
            "size": choices.size,
            "color": choices.color,
            "variant": choices.variant,
        }
        resolved = (
            Modifiers.resolve(
                kind,
                component,
                own=getattr(own, kind),
                form=stated[kind],
                target=self.field.name,
                in_error=self.is_in_error,
            )
            for kind in kinds
        )
        return [modifier for modifier in resolved if modifier]

    @property
    def can_float(self) -> bool:
        """Whether the field is a lone input, textarea or select.

        One with attached text, joined buttons or an inline drawing has its
        own frame, and a group or a multi-widget is several inputs.

        Returns:
            True for a lone input, textarea or select.
        """
        return (
            self.component in {"input", "textarea", "select"}
            and not self.is_group
            and not self.is_multi_widget
            and not self.has_attached_text
            and not self.is_joined
            and not self.unlabelled
            and not self.is_member
        )

    @property
    def can_join(self) -> bool:
        """Whether the field is a lone input or select, which a ``Join`` can hold."""
        return (
            self.component in self.member_widths
            and not self.is_group
            and not self.is_multi_widget
        )

    @property
    def is_member(self) -> bool:
        """Whether the field is drawn as a member of a ``Join``.

        This is about a field among several in a group. ``is_joined`` is about
        the buttons joined to one field. A hidden field is never a member.

        Returns:
            True when the field is drawn as a member of a ``Join``.
        """
        return self.member and not self.field.is_hidden

    @property
    def is_floating(self) -> bool:
        """Whether the label is drawn as daisyUI's floating label.

        Not with the form's labels off, where the input is named by an
        ``aria-label``, nor for a disabled field, which keeps its ordinary
        label, nor for a field with no label text.

        Returns:
            True when the label is drawn as daisyUI's floating label.
        """
        return (
            self.floats
            and self.show_labels
            and bool(self.field.label)
            and not self.is_disabled
        )

    @property
    def is_disabled(self) -> bool:
        """Whether the input is disabled: by the option, the field or its widget."""
        return (
            self.disabled
            or self.field.field.disabled
            # Django writes every attribute that is not False, an empty one too.
            or self.field.field.widget.attrs.get("disabled", False) is not False
        )

    @property
    def is_in_error(self) -> bool:
        """Whether the field is drawn as in error."""
        return self.show_errors and bool(self.field.errors)

    @property
    def component(self) -> str | None:
        """The daisyUI class for the field's widget, or None when it has none.

        A drawing stated for the field decides it.

        Returns:
            The daisyUI class of the field's component, such as ``input`` or
            ``select``, or None.
        """
        if self.drawing:
            return Modifiers.drawings[self.drawing]
        return self.component_of(self.field.field.widget)

    def component_of(self, widget: forms.Widget) -> str | None:
        """Return the daisyUI class for a widget, or None when it has none.

        Args:
            widget: The field's widget, or one part of a multi-widget.

        Returns:
            The component the widget is drawn as. A choice widget of the
            package names its own.
        """
        if isinstance(widget, ChoiceLayout):
            return widget.choice_component
        for widget_class, component in self.components.items():
            if isinstance(widget, widget_class):
                return component
        return None

    @property
    def is_choice_layout(self) -> bool:
        """Whether the field's widget is one of the package's choice widgets."""
        return isinstance(self.field.field.widget, ChoiceLayout)

    @property
    def own_kinds(self) -> tuple[str, ...]:
        """The kinds the field's own component resolves.

        A card has no size of its own: its size is its mark's.

        Returns:
            The kinds of modifier the component resolves, such as ``size`` and
            ``color``.
        """
        if self.component == "choice-card":
            return ("color", "variant")
        return ("size", "color", "variant")

    @property
    def mark_component(self) -> str | None:
        """The component of a card's mark, a radio or a checkbox, or None."""
        if self.component != "choice-card":
            return None
        return (
            "checkbox" if self.field.field.widget.allow_multiple_selected else "radio"
        )

    @property
    def template_name(self) -> str | None:
        """The pack's template for the field's widget, or None when it has none.

        A widget that names a template of its own, or an option template of its
        own, is drawn by that template, so the pack's applies only while the
        widget has its class's templates.

        Returns:
            The path of the pack's template for the widget, or None.
        """
        widget = self.field.field.widget
        templates = {**self.templates, **(self.inline_templates if self.inline else {})}
        for widget_class, name in templates.items():
            if isinstance(widget, widget_class) and all(
                getattr(widget, attr, None) == getattr(widget_class, attr, None)
                for attr in ("template_name", "option_template_name")
            ):
                return name
        return None

    @property
    def widget(self) -> forms.Widget:
        """The widget to draw: the field's own, or one made for this render.

        A widget the pack has a template for is a copy that names it. A file
        input is a copy whose context carries what the pack resolved for it. A
        rating is a radio group and a range is a copy whose input type is
        ``range``.

        Returns:
            The widget to draw, which is never the field's own when the pack changed it.
        """
        widget: forms.Widget = self.field.field.widget
        if isinstance(widget, ChoiceLayout):
            return self.choice_widget(widget)
        if self.drawing == "rating" and isinstance(widget, ChoiceWidget):
            return self.rating_widget(widget)
        if self.drawing == "range" and isinstance(widget, forms.NumberInput):
            drawn = copy.copy(widget)
            drawn.input_type = "range"
            return drawn
        if self.component == "file-input":
            widget = copy.copy(widget)
            if self.template_name:
                widget.template_name = self.template_name
            self.add_to_context(widget, self.add_file_context)
        elif self.template_name:
            widget = copy.copy(widget)
            widget.template_name = self.template_name
        elif isinstance(widget, forms.MultiWidget):
            widget = copy.deepcopy(widget)
            joined = self.joins_parts(widget)
            if joined:
                widget.template_name = self.joined_parts_template
            for index, part in enumerate(widget.widgets):
                self.decorate_part(widget, index, part, joined=joined)
            if isinstance(widget, RangeInput):
                self.add_to_context(widget, self.add_range_context)
        return widget

    @staticmethod
    def add_to_context(
        widget: forms.Widget, add: Callable[[dict[str, Any]], None]
    ) -> None:
        """Make a copy of a widget add what the pack resolved to its own context.

        Only the widget's own context reaches its template, so what the pack
        resolved for it is added there, on the copy that is drawn. The field's
        own widget is not changed.

        Args:
            widget: The copy of the field's widget.
            add: Called with the widget's part of the context each time it is
                made, to add to it.
        """
        get_context = widget.get_context

        def with_resolved(*args: Any, **kwargs: Any) -> dict:
            context = get_context(*args, **kwargs)
            add(context["widget"])
            return context

        widget.get_context = with_resolved  # type: ignore[method-assign]

    def add_range_context(self, widget: dict[str, Any]) -> None:
        """Tell a range whether a label is drawn.

        A range drawn with no label above it shows the label inside its first
        frame, which only its own template can do. It sets ``label`` and
        ``unlabelled``.

        Args:
            widget: The range's part of the context.
        """
        widget["label"] = self.label_text
        widget["unlabelled"] = not self.show_labels
        if not self.show_labels:
            # The label takes the first frame, so each end's name moves into
            # its input as the placeholder.
            for part in widget["subwidgets"]:
                part["attrs"].setdefault("placeholder", part["frame_name"])

    def joins_parts(self, widget: forms.MultiWidget) -> bool:
        """Whether a multi-widget's parts are drawn as one daisyUI join.

        Only a widget drawn through Django's own multi-widget template, which
        lays its parts one after another, is joined. A widget with a template
        of its own arranges its parts itself. Every visible part must be drawn
        as an input or a select, the two components a join squares.

        Args:
            widget: The copy of the multi-widget.

        Returns:
            True when the parts are drawn in one join.
        """
        if widget.template_name != forms.MultiWidget.template_name:
            return False
        visible = [part for part in widget.widgets if not part.is_hidden]
        return bool(visible) and all(
            self.component_of(part) in self.member_widths for part in visible
        )

    def choice_widget(self, widget: ChoiceLayout) -> forms.Widget:
        """Return the copy of a choice widget that is drawn for this render.

        Args:
            widget: The field's scale, pill, chip or card widget.

        Returns:
            A copy whose context carries what the pack resolved. The field's
            own widget is not changed.
        """
        drawn = cast(forms.Widget, copy.copy(widget))
        self.add_to_context(drawn, self.add_choice_context)
        return drawn

    def add_choice_context(self, widget: dict[str, Any]) -> None:
        """Give a choice widget what the pack resolved.

        The widget names its own inputs, so only the resolved classes are
        added: to each input, the clearing choice's too, and as ``choice_class``
        for the card's label, which is not an input.

        Args:
            widget: The choice widget's part of the context.
        """
        options = [*widget["options"]]
        if widget["clearing"]:
            options.append(widget["clearing"])
        for option in options:
            attrs = option["attrs"]
            attrs["class"] = " ".join(
                filter(None, [attrs.get("class"), *self.choice_input_classes])
            )
        if self.choice_label_classes:
            widget["choice_class"] = " ".join(self.choice_label_classes)

    @property
    def choice_colors(self) -> list[str]:
        """The colour classes of the field's component: the form's or the error's."""
        if self.is_in_error:
            return [Modifiers.colors[str(self.component)]["error"]]
        return self.resolve_modifiers(
            self.choices, self.own, self.component, ("color",)
        )

    @property
    def choice_input_classes(self) -> list[str]:
        """The classes each input of a choice widget takes, after its own.

        A button takes its size and its colour. A card's input is its mark,
        which takes the size and the colour of a radio or a checkbox. A field
        in error takes the error colour and no other.

        Returns:
            The class names for each input, in order.
        """
        if not self.mark_component:
            sizes = self.resolve_modifiers(
                self.choices, self.own, self.component, ("size",)
            )
            return [*sizes, *self.choice_colors]
        marks = [*self.mark_modifiers]
        if self.is_in_error:
            marks.append(self.error_modifiers[self.mark_component])
        return marks

    @property
    def choice_label_classes(self) -> list[str]:
        """The classes a card's label takes, its edge and tint. None for a button."""
        return self.choice_colors if self.mark_component else []

    def rating_widget(self, widget: ChoiceWidget) -> forms.RadioSelect:
        """Return the widget a rating is drawn through, made for this render.

        A radio group is drawn through a copy of itself. A select is drawn
        through a radio group built from its attributes and choices, because a
        select gives its options none of its attributes and a rating is radio
        inputs. The field's own widget is not changed.

        Args:
            widget: The field's widget, a select or a radio group.

        Returns:
            A radio group that names the rating template and whose context
            holds what the template needs.
        """
        if isinstance(widget, forms.RadioSelect):
            drawn = copy.copy(widget)
        else:
            drawn = forms.RadioSelect(attrs=widget.attrs, choices=widget.choices)
            drawn.is_required = widget.is_required
            drawn.is_localized = widget.is_localized
        drawn.template_name = self.rating_template
        self.add_to_context(drawn, self.add_rating_context)
        return drawn

    def add_rating_context(self, widget: dict[str, Any]) -> None:
        """Give a rating the wrapper's class and its inputs.

        It sets ``rating_class`` and ``inputs``. ``inputs`` holds the clearing
        input first, whatever its place among the choices, and then the stars in
        the field's order, each with its class and its name.

        Args:
            widget: The rating's part of the context.
        """
        options = [option for optgroup in widget["optgroups"] for option in optgroup[1]]
        clearing = [option for option in options if option["value"] == ""]
        stars = [option for option in options if option["value"] != ""]
        star_classes = [*self.star_classes, *self.star_modifiers]
        for option in clearing:
            self.name_input(option, [self.clearing_class])
        for option in stars:
            self.name_input(option, star_classes)
        widget["rating_class"] = self.rating_class
        widget["inputs"] = clearing + stars

    def name_input(self, option: dict, classes: list[str]) -> None:
        """Class and name one input of a rating, for this render.

        Args:
            option: The option's context, which is changed.
            classes: The pack's classes for the input, after the developer's own.
        """
        attrs = option["attrs"]
        attrs["class"] = " ".join(dict.fromkeys([*self.own_classes, *classes]))
        attrs.setdefault("aria-label", self.plain_text(option["label"]))

    @property
    def rating_class(self) -> str:
        """The classes of the element that is the rating: the component and the size."""
        sizes = self.resolve_modifiers(
            self.choices, self.own, self.component, ("size",)
        )
        return " ".join([str(self.component), *sizes])

    @property
    def star_modifiers(self) -> list[str]:
        """The classes a star takes besides its shape: the colour, or the error's.

        A field in error takes the error colour and not the chosen one.

        Returns:
            The class names for each star, in order.
        """
        colors = self.resolve_modifiers(
            self.choices, self.own, self.component, ("color",)
        )
        if self.is_in_error:
            colors.append(self.error_modifiers["rating"])
        return colors

    def decorate_part(
        self,
        widget: forms.MultiWidget,
        index: int,
        part: forms.Widget,
        *,
        joined: bool = False,
    ) -> None:
        """Class and name one part of a copy of a multi-widget, for this render.

        A hidden part is left as it is. Any class or name the part already has
        is kept.

        Args:
            widget: The copy of the multi-widget that holds the part.
            index: The part's place in the widget.
            part: The part, which is changed.
            joined: Whether the widget's parts are drawn in a join, which gives
                each part ``join-item`` and a member's width in place of
                ``w-full``.
        """
        if part.is_hidden:
            return
        component = self.component_of(part)
        if component:
            own = self.own_names(part)
            modifiers = self.resolve_modifiers(self.choices, self.own, component)
            classes = self.classes_for(component, own, modifiers)
            if joined:
                # A joined part takes a member's width, as in a Join.
                classes = [
                    self.member_widths[component] if name == self.width else name
                    for name in classes
                ]
                classes.insert(1 + len(modifiers), "join-item")
            part.attrs["class"] = " ".join(dict.fromkeys(own + classes))
        if isinstance(widget, forms.SplitDateTimeWidget):
            name = str(SPLIT_DATE_TIME_PARTS[index])
        else:
            name = self.label_text if self.field.label else ""
        if name and "aria-label" not in part.attrs:
            part.attrs["aria-label"] = name

    def add_file_context(self, widget: dict[str, Any]) -> None:
        """Give a file input the classes of its removal checkbox and its label.

        An image input writes the label as its thumbnail's alternative text. It
        sets ``removal_class`` and ``label``.

        Args:
            widget: The file input's part of the context.
        """
        widget["removal_class"] = " ".join(self.removal_modifiers)
        widget["label"] = self.label_text

    @property
    def is_group(self) -> bool:
        """Whether the field is several inputs that share one label.

        A rating is one, whatever widget it is drawn from.

        Returns:
            True when the field is several inputs that share one label.
        """
        return self.drawing == "rating" or self.field.use_fieldset

    @property
    def is_multi_widget(self) -> bool:
        """Whether the field's widget is several widgets, each drawn on its own."""
        return isinstance(self.field.field.widget, forms.MultiWidget)

    @property
    def is_single_checkbox(self) -> bool:
        """Whether the field is one checkbox, which sits inside its own label.

        A toggle and a switch are one too.

        Returns:
            True when the field is one checkbox, toggle or switch.
        """
        return self.component in {"checkbox", "toggle"} and not self.is_group

    @property
    def own_classes(self) -> list[str]:
        """The class names the widget already carries, but one daisyUI lacks.

        Only the class ``UneditableField`` writes onto the widget is dropped. Any
        other name is the developer's and is kept.

        Returns:
            The widget's own class names, without the one ``UneditableField`` wrote.
        """
        return self.own_names(self.field.field.widget)

    def own_names(self, widget: forms.Widget) -> list[str]:
        """Return the class names a widget already carries, but one daisyUI lacks.

        Args:
            widget: The field's widget, or one part of a multi-widget.

        Returns:
            The names in its ``class`` attribute, in order, without the class
            ``UneditableField`` writes.
        """
        names = str(widget.attrs.get("class", "")).split()
        return [name for name in names if name != UNEDITABLE_CLASS]

    @property
    def is_joined(self) -> bool:
        """Whether the field is drawn with buttons joined to it."""
        return bool(self.join)

    @property
    def pack_classes(self) -> list[str]:
        """The component, the choices, a width, the error. Empty with no component."""
        return self.classes_for(self.component, self.own_classes, self.modifiers)

    def classes_for(
        self, component: str | None, own: list[str], modifiers: list[str]
    ) -> list[str]:
        """Return the pack's classes for one input: the field's or one part's.

        Args:
            component: The component the input is drawn as.
            own: The class names the input already carries.
            modifiers: The classes of the choices that apply to the component.

        Returns:
            The component, the choices, ``join-item`` when the field is joined
            and is not a group or is a member, a width unless the component is
            fixed-size or an own class is a width, and the error modifier. The
            width is the member's own when the field is a member. Empty with no
            component.
        """
        classes: list[str] = []
        if component:
            classes.append(component)
            classes.extend(modifiers)
            if (self.is_joined and not self.is_group) or self.is_member:
                classes.append("join-item")
            if component not in self.fixed_size and not any(
                name.startswith("w-") for name in own
            ):
                classes.append(
                    self.member_widths[component] if self.is_member else self.width
                )
            if self.is_in_error:
                classes.append(self.error_modifiers[component])
        return classes

    @property
    def css_class(self) -> str:
        """The widget's own classes, the component, the choices, a width, the error."""
        return " ".join(dict.fromkeys(self.own_classes + self.pack_classes))

    @property
    def has_attached_text(self) -> bool:
        """Whether text is drawn beside an input or a select that can hold it.

        A group is several inputs, so it never holds attached text.

        Returns:
            True when text is drawn before or after the input.
        """
        return (
            bool(self.prepended or self.appended)
            and self.component in {"input", "select"}
            and not self.is_group
        )

    @property
    def names_itself_inside(self) -> bool:
        """Whether a select with no label above it shows its label in its frame.

        A select has no placeholder to hold its label, so in a form that draws
        no labels it would show only its value.

        Returns:
            True when the select's frame shows its label.
        """
        return (
            not self.show_labels
            and not self.is_member
            and not self.is_joined
            and self.component == "select"
            and not self.is_group
            and not (self.prepended or self.appended)
            and bool(self.field.label)
        )

    @property
    def attached_tag(self) -> str:
        """The element that holds attached text: a label, or a div for Tom Select.

        A click anywhere in a label is passed to the select it holds, which Tom
        Select has hidden, so a click in its list would leave the control.

        Returns:
            ``label`` or ``div``.
        """
        widget = self.field.field.widget
        script = isinstance(widget, TomSelect) or self.is_django_tomselect(widget)
        return "div" if script else "label"

    @staticmethod
    def is_django_tomselect(widget: forms.Widget) -> bool:
        """Whether a widget is django-tomselect's, or a subclass of one.

        Read from the modules of its classes, since the package never imports
        django-tomselect.

        Args:
            widget: The widget to look at.

        Returns:
            True when the widget's class, or one it inherits from, is
            django-tomselect's.
        """
        return any(
            kind.__module__.startswith("django_tomselect")
            for kind in type(widget).__mro__
        )

    @property
    def stylesheet(self) -> str:
        """The link to the Tom Select stylesheet, or an empty string.

        A django-tomselect widget, or a multi-widget with one among its parts,
        brings one. The package's own Tom Select widgets name the stylesheet in
        their media, so they bring none.

        Returns:
            A ``<link>`` element for the stylesheet, or an empty string.
        """
        widget = self.field.field.widget
        parts = widget.widgets if isinstance(widget, forms.MultiWidget) else [widget]
        if not any(self.is_django_tomselect(part) for part in parts):
            return ""
        return f'<link rel="stylesheet" href="{escape(static(TOM_SELECT_STYLESHEET))}">'

    @property
    def attached_class(self) -> str:
        """The pack's classes as one string, for the element holding attached text."""
        return " ".join(self.pack_classes)

    @property
    def attrs(self) -> dict[str, str | bool]:
        """The attributes the pack adds to the widget for this render."""
        attrs: dict[str, str | bool] = {}
        if self.component and self.has_attached_text:
            attrs["class"] = " ".join(self.own_classes) or False
        elif self.component and self.drawing != "rating" and not self.is_choice_layout:
            attrs["class"] = self.css_class
        if self.drawing == "switch":
            attrs["role"] = "switch"
        if self.disabled:
            attrs["disabled"] = True
        if self.requires_placeholder:
            attrs["placeholder"] = self.placeholder_text
        if self.requires_aria_required:
            attrs["aria-required"] = "true"
        if self.requires_aria_label:
            attrs["aria-label"] = self.label_text
        if self.hides_error_element and self.description:
            attrs["aria-describedby"] = self.description
        if self.hides_help and self.error_description:
            attrs["aria-describedby"] = self.error_description
        if (
            self.row_errors
            and not self.is_group
            and "aria-describedby" not in self.field.field.widget.attrs
        ):
            attrs["aria-describedby"] = " ".join(
                part
                for part in (self.description, self.error_description, self.row_errors)
                if part
            )
        return attrs

    @property
    def hides_help(self) -> bool:
        """Whether the field has help text that this render does not draw."""
        return not self.show_help and bool(self.field.help_text)

    @property
    def error_description(self) -> str:
        """The id of the error element, or an empty string when none is drawn."""
        if self.show_errors and self.field.errors and self.field.auto_id:
            return f"{self.field.auto_id}_error"
        return ""

    @property
    def label_text(self) -> str:
        """The label as plain text, for an attribute that is escaped once.

        A label marked safe is markup, so its tags are dropped and its entities
        read as characters. Any other label is shown as written.

        Returns:
            The label as text.
        """
        return self.plain_text(self.field.label)

    @staticmethod
    def plain_text(text: Any) -> str:
        """Return a label or a choice's label as plain text, for an attribute.

        Args:
            text: A label, which is markup when it is marked safe.

        Returns:
            The text with its tags dropped and its entities read as characters
            when it is marked safe, and as written otherwise.
        """
        # A lazy label says whether it is safe only once it is read.
        plain = str(text)
        if isinstance(plain, SafeData):
            return unescape(strip_tags(str(plain))).strip()
        return plain

    @property
    def placeholder_text(self) -> str:
        """The label as the placeholder, with the required marker when it floats.

        daisyUI hides a floating label while its field is empty and hides the
        placeholder once the label has floated, so the marker shows in the
        placeholder until then and is never drawn twice.

        Returns:
            The text to write as the placeholder.
        """
        if self.is_floating and self.field.field.required:
            return f"{self.label_text} *"
        return self.label_text

    @property
    def requires_placeholder(self) -> bool:
        """Whether the label is the placeholder of an unlabelled or floating field."""
        return (
            (self.unlabelled or self.is_floating)
            and self.component in {"input", "textarea"}
            and not self.is_group
            and "placeholder" not in self.field.field.widget.attrs
            and bool(self.field.label)
        )

    @property
    def requires_aria_required(self) -> bool:
        """Whether the requirement must reach assistive technology by ARIA.

        Django writes ``required`` itself unless the form turns it off, and a
        grouped widget copies its attributes onto every option.

        Returns:
            True when ``aria-required`` is written.
        """
        return (
            self.field.field.required
            and not self.field.form.use_required_attribute
            and not self.is_group
        )

    @property
    def announces_required(self) -> bool:
        """Whether a group says it is required in words only assistive technology reads.

        The required marker is hidden from assistive technology, which hears
        ``required`` on an input instead. Django writes none on the options of a
        checkbox group, nor on any group when the form turns it off, so the
        group's legend says it.

        Returns:
            True when the field is a required group whose options carry no
            ``required``.
        """
        field = self.field
        if not (self.is_group and field.field.required):
            return False
        # The widget drawn decides, since a rating draws a select as radios.
        options_carry_required = field.form.use_required_attribute and (
            self.widget.use_required_attribute(field.initial)
        )
        return not options_carry_required

    @property
    def requires_aria_label(self) -> bool:
        """Whether the input needs a name of its own because no label is drawn."""
        widget = self.field.field.widget
        return (
            not self.show_labels
            and bool(self.field.label)
            and "aria-label" not in widget.attrs
            and not self.is_group
        )

    @property
    def hides_invalid(self) -> bool:
        """Whether Django would mark the input invalid for errors not drawn."""
        return not self.show_errors and bool(self.field.errors)

    @property
    def hides_error_element(self) -> bool:
        """Whether Django would describe the input by an error element not drawn."""
        widget = self.field.field.widget
        return (
            not self.show_errors
            and bool(self.field.errors)
            and "aria-describedby" not in widget.attrs
            and not self.is_group
        )

    @property
    def description(self) -> str:
        """The id of the help text, or an empty string when none is drawn."""
        if self.show_help and self.field.help_text and self.field.auto_id:
            return f"{self.field.auto_id}_helptext"
        return ""

    @property
    def group_description(self) -> str:
        """The ids a group's fieldset is described by, or an empty string.

        Names the help text, then the error element, for whichever is drawn,
        then the form-wide errors of the table row the group is drawn in.

        Returns:
            The space-separated ids, or an empty string.
        """
        ids = (self.description, self.error_description, self.row_errors)
        return " ".join(part for part in ids if part)

    @property
    def is_select_rating(self) -> bool:
        """Whether a select is drawn as a rating, which is a group to the frame."""
        return self.drawing == "rating" and not self.field.use_fieldset

    def render(self) -> SafeString:
        """Return the widget drawn with the pack's attributes.

        With errors off, a field with errors is not announced as invalid, since
        nothing on the page says why, and when it has no help text its
        description names nothing. ``as_widget`` can express neither, so the
        widget is rendered from the attributes Django would have built. A select
        drawn as a rating is rendered the same way, because Django would describe
        each star, and the fieldset carries the description.

        A django-tomselect control is followed by the link to the Tom Select
        stylesheet, after what django-tomselect draws, so a join's first and last
        members are still its own.

        Returns:
            The widget's markup.
        """
        if (
            self.hides_invalid
            or (self.hides_help and not self.error_description)
            or self.is_select_rating
        ):
            widget = self.widget
            attrs = self.field.build_widget_attrs(self.attrs, widget)
            if self.is_select_rating or "aria-describedby" not in self.attrs:
                attrs.pop("aria-describedby", None)
            if self.hides_invalid:
                attrs.pop("aria-invalid", None)
            if self.field.auto_id and "id" not in widget.attrs:
                attrs.setdefault("id", self.field.auto_id)
            drawn = widget.render(
                name=self.field.html_name,
                value=self.field.value(),
                attrs=attrs,
                renderer=self.field.form.renderer,
            )
        else:
            drawn = self.field.as_widget(widget=self.widget, attrs=self.attrs)
        return SafeString(drawn + self.stylesheet)


class DrawnButton:
    """Draw one button for one render, with the choices that apply to it.

    A ``Submit``, ``Reset`` or ``Button`` is an ``<input>`` whose classes are
    ``css_class``. A ``StrictButton`` is a ``<button>`` whose attributes are
    ``flat_attrs``. A hidden input is not a button and takes nothing.

    Args:
        button: The layout object, or the object given to ``add_input``.
        choices: The form's statement of size, colour and variant, if any.
        placed: The ``Choice`` of a layout around the button, if any. It wins
            over the form's statement for this button.
        joined: Whether the button is drawn in a ``Join``, which adds
            ``join-item`` to its classes.

    Raises:
        InvalidChoice: A size, colour or variant stated for the form or the
            button is not one daisyUI has, or the layout around the button
            states a drawing or a label, which a button has none of.
    """

    # The colour django-crispy-forms gives a Submit when none is chosen.
    default_color = "btn-primary"
    class_attribute = re.compile(r'( class=")([^"]*)(")')

    def __init__(  # noqa: DOC502
        self,
        button: Any,
        choices: FormChoices | None = None,
        placed: Choice | None = None,
        joined: bool = False,
    ) -> None:
        self.button = button
        # The classes the pack adds: the choices', then join-item in a Join.
        self.modifiers = self.resolve_modifiers(choices or FormChoices(), placed)
        if joined:
            self.modifiers.append("join-item")

    def resolve_modifiers(
        self, choices: FormChoices, placed: Choice | None
    ) -> list[str]:
        """Return the daisyUI class of each choice that applies to the button.

        Resolved when the button is built, so a mistake is raised from the tag
        and not from inside a template's ``{% if %}``, which would swallow it.

        Args:
            choices: The form's statement.
            placed: The ``Choice`` of a layout around the button, or None.

        Returns:
            The classes for size, colour and variant, in that order, for each
            one that resolves to a class. None of them for a hidden input.

        Raises:
            InvalidChoice: See the class.
        """
        if getattr(self.button, "input_type", "") == "hidden":
            return []
        own = Choice() if placed is None else placed
        if own.drawing is not None and own.drawing is not INHERIT:
            raise InvalidChoice("drawing", own.drawing, (), self.target)
        if own.label is not None and own.label is not INHERIT:
            raise InvalidChoice("label", own.label, (), self.target)
        stated = {
            "size": choices.size,
            "color": choices.button_color,
            "variant": choices.button_variant,
        }
        resolved = (
            Modifiers.resolve(
                kind,
                Modifiers.button,
                own=getattr(own, kind),
                form=form,
                target=self.target,
            )
            for kind, form in stated.items()
        )
        return [modifier for modifier in resolved if modifier]

    @property
    def target(self) -> str:
        """What an error names: the button's name, or a ``StrictButton``'s content."""
        name = getattr(self.button, "name", None)
        return str(name if name is not None else self.button.content)

    @property
    def has_color(self) -> bool:
        """Whether a colour class resolved for the button."""
        return any(
            modifier in Modifiers.colors[Modifiers.button].values()
            for modifier in self.modifiers
        )

    @property
    def css_class(self) -> str:
        """The classes of an ``<input>`` button: its own, then the pack's.

        The colour a ``Submit`` is given by default is left out when a colour
        resolved, so that one colour is written. The same class given by the
        developer as ``css_class`` is kept.

        Returns:
            The class string, empty when there is none.
        """
        names = self.button.field_classes.split()
        if (
            self.has_color
            and self.default_color in names
            and self.default_color in type(self.button).field_classes.split()
        ):
            names.remove(self.default_color)
        kept = without_upstream_classes(" ".join(names)).split()
        return " ".join(dict.fromkeys([*kept, *self.modifiers]))

    @property
    def flat_attrs(self) -> str:
        """The attributes of a ``StrictButton``, with the pack's in its classes.

        The string is returned as django-crispy-forms wrote it when the pack
        adds no class. Otherwise they are added inside the ``class`` attribute,
        found by its leading space so that an attribute whose name ends in
        ``class`` is left alone.

        Returns:
            The attributes as one string, each after a space.
        """
        attrs: str = self.button.flat_attrs
        if not self.modifiers:
            return attrs

        def add(found: re.Match[str]) -> str:
            names = [*found.group(2).split(), *self.modifiers]
            return f"{found.group(1)}{' '.join(dict.fromkeys(names))}{found.group(3)}"

        return SafeString(self.class_attribute.sub(add, attrs, count=1))
