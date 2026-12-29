"""The pack's tags and filters, which draw inputs and buttons as daisyUI."""

import copy
import re
import secrets
from collections.abc import Callable
from html import unescape
from typing import Any, cast

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from crispy_forms.utils import TEMPLATE_PACK
from django import forms, template
from django.forms.boundfield import BoundField
from django.forms.formsets import BaseFormSet
from django.forms.widgets import ChoiceWidget
from django.template import Context, Template
from django.template.loader import render_to_string
from django.templatetags.static import static
from django.utils.html import escape, strip_tags
from django.utils.safestring import SafeData, SafeString
from django.utils.translation import gettext_lazy

from mvp_forms.choices import (
    INHERIT,
    Choice,
    FormChoices,
    FormsetPanel,
    InvalidChoice,
    Modifiers,
    StackedForms,
    TablePanel,
    write_size,
)
from mvp_forms.deprecation import host_template, retiring_layout_object
from mvp_forms.layout import InvalidMember, Join, ToolbarDropdown, ToolbarInline
from mvp_forms.widgets import (
    TOM_SELECT_STYLESHEET,
    ChoiceLayout,
    RangeInput,
    TomSelect,
)

register = template.Library()

DATE_PARTS = {
    "_year": gettext_lazy("Year"),
    "_month": gettext_lazy("Month"),
    "_day": gettext_lazy("Day"),
}
# What names the two inputs of a split date and time, in the order they are drawn.
SPLIT_DATE_TIME_PARTS = (gettext_lazy("Date"), gettext_lazy("Time"))
# The class UneditableField writes onto the widget it wraps.
UNEDITABLE_CLASS = "uneditable-input"
# Class names django-crispy-forms writes for other template packs. daisyUI does
# not define them, so a button or a group is drawn without them.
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
# Written by layout/tab-pane.html in place of a group name; daisyui_tab_group
# swaps it for the name one tab holder's radios share.
TAB_GROUP_PLACEHOLDER = 'name="daisyui-tab-group"'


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
        show_help: Whether the field's help text is drawn. Without it the input
            has no description naming the help text.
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

    def __init__(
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
    ) -> None:
        self.field = field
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

    def resolve_modifiers(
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
        """
        return self.member and not self.field.is_hidden

    @property
    def is_floating(self) -> bool:
        """Whether the label is drawn as daisyUI's floating label.

        Not with the form's labels off, where the input is named by an
        ``aria-label``, nor for a disabled field, which keeps its ordinary
        label, nor for a field with no label text.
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
            widget.get_context = self.file_context(  # type: ignore[method-assign]
                widget.get_context
            )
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
                widget.get_context = self.range_context(  # type: ignore[method-assign]
                    widget.get_context
                )
        return widget

    def range_context(self, get_context: Callable[..., dict]) -> Callable[..., dict]:
        """Wrap a range's context so that it knows whether a label is drawn.

        A range drawn with no label above it shows the label inside its first
        frame, which only its own template can do.

        Args:
            get_context: The copy's own ``get_context``.

        Returns:
            A function that returns the same context with ``label`` and
            ``unlabelled`` set.
        """

        def with_label(*args: Any, **kwargs: Any) -> dict:
            context = get_context(*args, **kwargs)
            context["widget"]["label"] = self.label_text
            context["widget"]["unlabelled"] = not self.show_labels
            if not self.show_labels:
                # The label takes the first frame, so each end's name moves into
                # its input as the placeholder.
                for part in context["widget"]["subwidgets"]:
                    part["attrs"].setdefault("placeholder", part["frame_name"])
            return context

        return with_label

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
        drawn.get_context = self.choice_context(  # type: ignore[method-assign]
            drawn.get_context
        )
        return drawn

    def choice_context(self, get_context: Callable[..., dict]) -> Callable[..., dict]:
        """Wrap a choice widget's context so that it carries what the pack resolved.

        The widget names its own inputs, so only the resolved classes are
        added: to each input, the clearing choice's too, and as
        ``choice_class`` for the card's label, which is not an input.

        Args:
            get_context: The copy's own ``get_context``.

        Returns:
            A function that returns the same context with the size, the colour
            and the error written.
        """

        def with_choices(*args: Any, **kwargs: Any) -> dict:
            context = get_context(*args, **kwargs)
            widget = context["widget"]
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
            return context

        return with_choices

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
        context = self.rating_context(drawn.get_context)
        drawn.get_context = context  # type: ignore[method-assign]
        return drawn

    def rating_context(self, get_context: Callable[..., dict]) -> Callable[..., dict]:
        """Wrap a rating widget's context so that it carries what the pack resolved.

        Only the widget's own context reaches its template, so the wrapper's class
        and the inputs, each with its class and its name, are added there, on the
        copy of the widget that is drawn.

        Args:
            get_context: The copy's own ``get_context``.

        Returns:
            A function that returns the same context with ``rating_class`` and
            ``inputs`` set. ``inputs`` holds the clearing input first, whatever
            its place among the choices, and then the stars in the field's order.
        """

        def with_rating(*args: Any, **kwargs: Any) -> dict:
            context = get_context(*args, **kwargs)
            widget = context["widget"]
            options = [
                option for optgroup in widget["optgroups"] for option in optgroup[1]
            ]
            clearing = [option for option in options if option["value"] == ""]
            stars = [option for option in options if option["value"] != ""]
            star_classes = [*self.star_classes, *self.star_modifiers]
            for option in clearing:
                self.name_input(option, [self.clearing_class])
            for option in stars:
                self.name_input(option, star_classes)
            widget["rating_class"] = self.rating_class
            widget["inputs"] = clearing + stars
            return context

        return with_rating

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

    def file_context(self, get_context: Callable[..., dict]) -> Callable[..., dict]:
        """Wrap a file input's context so that it carries what the pack resolved.

        Only the widget's own context reaches its template, so the classes the
        pack resolved for the checkbox that removes a held file, and the field's
        label as plain text, are added there, on the copy of the widget that is
        drawn. An image input writes the label as its thumbnail's alternative
        text.

        Args:
            get_context: The copy's own ``get_context``.

        Returns:
            A function that returns the same context with ``removal_class`` and
            ``label`` set.
        """

        def with_resolved(*args: Any, **kwargs: Any) -> dict:
            context = get_context(*args, **kwargs)
            context["widget"]["removal_class"] = " ".join(self.removal_modifiers)
            context["widget"]["label"] = self.label_text
            return context

        return with_resolved

    @property
    def is_group(self) -> bool:
        """Whether the field is several inputs that share one label.

        A rating is one, whatever widget it is drawn from.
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
        """
        return self.component in {"checkbox", "toggle"} and not self.is_group

    @property
    def own_classes(self) -> list[str]:
        """The class names the widget already carries, but one daisyUI lacks.

        Only the class ``UneditableField`` writes onto the widget is dropped. Any
        other name is the developer's and is kept.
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
        """
        widget = self.field.field.widget
        script = isinstance(widget, TomSelect) or self.is_django_tomselect(widget)
        return "div" if script else "label"

    @staticmethod
    def is_django_tomselect(widget: forms.Widget) -> bool:
        """Whether a widget is django-tomselect's, or a subclass of one.

        Read from the modules of its classes, since the package never imports
        django-tomselect.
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
        """
        return (
            self.field.field.required
            and not self.field.form.use_required_attribute
            and not self.is_group
        )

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

        Names the help text, then the error element, for whichever is drawn.
        """
        ids = [self.description] if self.description else []
        if self.error_description:
            ids.append(self.error_description)
        return " ".join(ids)

    @property
    def is_select_rating(self) -> bool:
        """Whether a select is drawn as a rating, which is a group to the frame."""
        return self.drawing == "rating" and not self.field.use_fieldset

    def render(self) -> SafeString:
        """Return the widget drawn with the pack's attributes.

        With errors off, a field with errors and no help text has nothing for
        its description to name, which ``as_widget`` cannot express, so the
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
            (self.hides_error_element and not self.description)
            or (self.hides_help and not self.error_description)
            or self.is_select_rating
        ):
            widget = self.widget
            attrs = self.field.build_widget_attrs(self.attrs, widget)
            attrs.pop("aria-describedby", None)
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

    def __init__(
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
        """
        names = self.button.field_classes.split()
        if (
            self.has_color
            and self.default_color in names
            and self.default_color in type(self.button).field_classes.split()
        ):
            names.remove(self.default_color)
        kept = daisyui_classes(" ".join(names)).split()
        return " ".join(dict.fromkeys([*kept, *self.modifiers]))

    @property
    def flat_attrs(self) -> str:
        """The attributes of a ``StrictButton``, with the pack's in its classes.

        The string is returned as django-crispy-forms wrote it when the pack
        adds no class. Otherwise they are added inside the ``class`` attribute,
        found by its leading space so that an attribute whose name ends in
        ``class`` is left alone.
        """
        attrs: str = self.button.flat_attrs
        if not self.modifiers:
            return attrs

        def add(found: re.Match[str]) -> str:
            names = [*found.group(2).split(), *self.modifiers]
            return f"{found.group(1)}{' '.join(dict.fromkeys(names))}{found.group(3)}"

        return SafeString(self.class_attribute.sub(add, attrs, count=1))


@register.simple_tag(takes_context=True)
def daisyui_button(context: Context, button: Any) -> DrawnButton:
    """Return the pack's drawing of a button.

    Used as ``{% daisyui_button input as drawn %}``. A button in a layout is
    drawn with no form in the context, so the form's statement reaches it only
    through the context name ``daisyui``, which django-crispy-forms copies from
    the helper.

    Args:
        context: The template context, read for the form's statement of
            choices and for the choice of a layout around the button.
        button: The layout object, or the object given to ``add_input``.

    Returns:
        The button's drawing.

    Raises:
        InvalidChoice: A choice that applies to the button is not one daisyUI
            has.
    """
    placed = context.get(Choice.context_name)
    return DrawnButton(
        button,
        choices=FormChoices.lookup(context),
        placed=placed if isinstance(placed, Choice) else None,
        joined=isinstance(context.get(Join.context_name), Join),
    )


@register.simple_tag(takes_context=True)
def daisyui_button_size(context: Context, ordinary: str = "") -> str:
    """Return the size class of a button the pack draws inside a layout object.

    Used for the control that dismisses an ``Alert``, which belongs to the
    alert and so takes the size alone, never a button's colour or variant.

    Args:
        context: The template context, read for the form's statement of
            choices and for the choice of a layout around the object.
        ordinary: The class written when no size is stated, or when None is.

    Returns:
        The class of the size a ``Choice`` around the object states, or failing
        that of the form's, or ``ordinary``.

    Raises:
        InvalidChoice: The size stated is not one daisyUI has.
    """
    choices = FormChoices.lookup(context) or FormChoices()
    placed = context.get(Choice.context_name)
    modifier = Modifiers.resolve(
        "size",
        Modifiers.button,
        own=placed.size if isinstance(placed, Choice) else INHERIT,
        form=choices.size,
    )
    return modifier or ordinary


@register.simple_tag(takes_context=True)
def daisyui_sized(context: Context, drawn: str) -> str:
    """Write the form's size on every button in a drawn layout that waits for one.

    A ``Modal`` is drawn by django-crispy-forms with no context, so its close
    button is drawn waiting for a size. A ``Choice`` around the modal has
    written its own by now, and the form's is written on the rest here.

    Args:
        context: The template context, read for the form's statement of choices.
        drawn: The markup of a form's layout.

    Returns:
        The markup with the form's size written in, or with no size where the
        form states none.
    """
    choices = FormChoices.lookup(context)
    return write_size(drawn, choices.size if choices else None)


@register.simple_tag(takes_context=True)
def daisyui_field(context: Context, field: BoundField, **decoration: Any) -> FieldInput:
    """Return the pack's drawing of a bound field's widget.

    Used as ``{% daisyui_field field as drawn %}``: the frame asks the result
    which shape to draw, then draws it with ``drawn.render``. A layout object's
    template adds the options that say how the field is decorated, such as
    ``prepended="$"``.

    Args:
        context: The template context, read for the helper's label and error
            switches. Each is off only when it equals False, as the
            templates read it, and on when absent. It is also read for the
            form's statement of choices and for the choice of a layout around
            the field. Inside a ``ToolbarInline`` the field is drawn unlabelled
            and with no help text.
        field: The bound field whose widget is drawn.
        **decoration: The keyword-only arguments of ``FieldInput``, passed on.

    Returns:
        The field's input.

    Raises:
        InvalidChoice: A choice that applies to the field is not one daisyUI has,
            a drawing is stated that the field's widget does not take, or a
            label is stated for a field that cannot float.
        InvalidMember: The field is a member of a ``Join`` and is not drawn as a
            lone input or select.
        TypeError: The form's helper holds a ``daisyui`` attribute that is not a
            ``FormChoices``.

    Warns:
        DeprecationWarning: The field is drawn for one of django-crispy-forms'
            ``PrependedText``, ``AppendedText``, ``PrependedAppendedText`` or
            ``FieldWithButtons``, which ``Join`` replaces.
    """
    retiring = retiring_decoration(decoration)
    if retiring is not None:
        retiring_layout_object(retiring)
    placed = context.get(Choice.context_name)
    in_row = context.get(ToolbarInline.context_name) is True
    if in_row:
        decoration["unlabelled"] = True
    return FieldInput(
        field,
        show_labels=context.get("form_show_labels") != False,  # noqa: E712
        show_errors=context.get("form_show_errors") != False,  # noqa: E712
        choices=FormChoices.lookup(context, field.form),
        placed=placed if isinstance(placed, Choice) else None,
        wrapper_class=context.get("wrapper_class") or "",
        show_help=not in_row,
        **decoration,
    )


def retiring_decoration(decoration: dict[str, Any]) -> str | None:
    """Return the retiring layout object a field's decoration comes from, if any.

    Args:
        decoration: The options a layout object's template gave ``daisyui_field``.

    Returns:
        The name of the layout object of django-crispy-forms that passes those
        options, or None when the decoration comes from none the pack is
        retiring.
    """
    if decoration.get("join") is not None:
        return "FieldWithButtons"
    prepended = decoration.get("prepended") is not None
    appended = decoration.get("appended") is not None
    if prepended and appended:
        return "PrependedAppendedText"
    if prepended:
        return "PrependedText"
    if appended:
        return "AppendedText"
    return None


def draw_panel(
    context: Context, panel: FormsetPanel, drawn: str, panel_id: str, in_error: bool
) -> str:
    """Draw what a formset's panel holds inside it, as a fieldset is drawn.

    The legend is rendered against the context as it stands, so the caller
    pushes the names the legend may use before calling. A panel holding an
    error is drawn open, with the fieldset's error mark.
    """
    legend = Template(panel.legend).render(context) if panel.legend else ""
    return render_to_string(
        "daisyui/layout/fieldset.html",
        {
            "fieldset": panel,
            "legend": SafeString(legend),
            "fields": SafeString(drawn),
            "fieldset_id": panel_id,
            "fieldset_in_error": in_error,
            "fieldset_open": panel.open or in_error,
        },
    )


@register.simple_tag(takes_context=True)
def daisyui_stacked_form(
    context: Context, formset: BaseFormSet, form: forms.Form, number: int
) -> str:
    """Draw one form of a stacked formset as a panel.

    Args:
        context: The template context.
        formset: The formset the form belongs to, whose helper may state how
            its forms are drawn.
        form: The form to draw.
        number: The form's position in the formset, counting from one.
    """
    choices = FormChoices.lookup(context, formset)
    panel = choices.forms if choices else StackedForms()
    with context.push(form=form, number=number, include_media=False):
        drawn = render_to_string(
            "daisyui/display_form.html", cast(dict[str, Any], context.flatten())
        )
        return draw_panel(
            context, panel, drawn, f"{form.prefix}-panel", bool(form.errors)
        )


@register.simple_tag(takes_context=True)
def daisyui_table_panel(context: Context, formset: BaseFormSet) -> str:
    """Draw a formset's table inside a panel, and nothing for a formset with no forms.

    Args:
        context: The template context.
        formset: The formset to draw.
    """
    choices = FormChoices.lookup(context, formset)
    panel = choices.table if choices else TablePanel()
    with context.push(formset=formset):
        drawn = render_to_string(
            "daisyui/table_inline_formset_table.html",
            cast(dict[str, Any], context.flatten()),
        )
        if not drawn.strip():
            return ""
        in_error = any(form.errors for form in formset)
        return draw_panel(context, panel, drawn, f"{formset.prefix}-table", in_error)


@register.simple_tag(takes_context=True)
def daisyui_host_template(context: Context, path: str) -> str:
    """Return the path to draw where the pack used to draw a template it has moved.

    Used as ``{% daisyui_host_template "daisyui/old.html" as name %}`` followed by
    ``{% if name %}{% include name %}{% endif %}``. The question is asked of the
    engine drawing the template: the page's own in a page template, and the form
    renderer's in a widget template.

    Args:
        context: The template context, read for the engine that draws the
            template.
        path: The path the pack moved away from, as ``mvp_forms.deprecation``
            records it.

    Returns:
        ``path`` when the host project has a template there, which also raises a
        ``DeprecationWarning``, otherwise the path that replaces it, or an empty
        string when nothing does.

    Raises:
        KeyError: ``path`` is not one the pack has moved away from.
    """
    # A tag runs only while a template renders, so the context is bound to it.
    engine = cast(Template, context.template).engine
    return host_template(path, engine.get_template)


@register.filter
def daisyui_date_part(name: str) -> str:
    """Name the part of a date that a select draws, from the end of its name.

    Args:
        name: The select's name, such as ``born_year``.

    Returns:
        The translated name of the part, or an empty string for a name that
        ends in none of year, month or day.
    """
    for suffix, part in DATE_PARTS.items():
        if name.endswith(suffix):
            return str(part)
    return ""


@register.filter
def daisyui_classes(value: str | None) -> str:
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


@register.filter(is_safe=True)
def daisyui_tab_group(panes: str, group_name: str = "") -> str:
    """Give the radios of one tab holder a group name no other holder has.

    When no radio is checked, which is so when the first tab was given
    ``active``, the first radio is checked, so one tab is always open. An inner
    holder has been through this filter before the outer one, so each holder
    gets a name and a check of its own.

    Args:
        panes: The drawn tabs of one holder, each a radio followed by its content.
        group_name: The name the holder drew for its radios. A holder that is
            not the package's own gives none, and the group is named at random.

    Returns:
        The panes with the placeholder name replaced by one name for the holder.
    """
    if f"{TAB_GROUP_PLACEHOLDER} checked" not in panes:
        panes = panes.replace(
            TAB_GROUP_PLACEHOLDER, f"{TAB_GROUP_PLACEHOLDER} checked", 1
        )
    name = group_name or f"tabs-{secrets.token_hex(4)}"
    return panes.replace(TAB_GROUP_PLACEHOLDER, f'name="{escape(name)}"')


@register.filter
def daisyui_shown(inputs: list | None) -> list:
    """Return the inputs a form helper holds that a person can see.

    Args:
        inputs: The objects added to the helper with ``add_input``, or None.

    Returns:
        Every one of them that is not a hidden input, in the order given.
    """
    return [
        item for item in inputs or [] if getattr(item, "input_type", "") != "hidden"
    ]


@register.simple_tag(takes_context=True)
def daisyui_layout_object(context: Context, layout_object: Any) -> SafeString:
    """Draw a layout object held by a form helper as a layout would draw it.

    django-crispy-forms never renders what ``add_input`` was given, so an
    object that draws itself, such as a ``StrictButton``, is rendered here.

    Args:
        context: The template context, read for the form and the pack's name,
            both of which the crispy tag supplies.
        layout_object: The object added to the helper.

    Returns:
        The object's markup.
    """
    with context.push():
        return SafeString(
            layout_object.render(
                context.get("form"), context, template_pack=context["template_pack"]
            )
        )


@register.simple_tag(takes_context=True)
def daisyui_toolbar_dropdown(
    context: Context,
    field: Any = None,
    fields: Any = None,
    label: str = "",
    size: str = "",
    align: str = "start",
    apply_on_change: bool | str = False,
    css_id: str = "",
) -> SafeString:
    """Draw bound fields as a toolbar dropdown, in a template with no layout.

    Used by the ``toolbar-dropdown`` component. The dropdown is drawn through the
    layout machinery, which django-crispy-forms needs to draw a field, and its
    fields have the template pack's defaults because the component's context holds
    none of the page's crispy variables.

    Args:
        context: The template context.
        field: One bound field.
        fields: A list or tuple of bound fields of one form, in place of ``field``.
        label: The button's text and the panel's name. The first field's label
            when empty.
        size: The button's size. The form's when empty.
        align: ``"start"`` or ``"end"``.
        apply_on_change: Send the form as soon as a single-choice field in the
            panel changes. Written as an attribute, it is the text ``"true"`` or
            ``"false"``, in any case.
        css_id: The panel's id. Built from the first field when empty.

    Returns:
        The markup of the dropdown.

    Raises:
        ValueError: There is no bound field, a value is not a bound field, the
            fields belong to more than one form, ``align`` is neither
            ``"start"`` nor ``"end"``, or ``apply_on_change`` is a text other
            than ``"true"`` or ``"false"``.
        InvalidChoice: The size is not one daisyUI has for a button.
    """
    held = component_fields("toolbar-dropdown", field, fields)
    form = held[0].form
    dropdown = ToolbarDropdown(
        *[each.name for each in held],
        label=label or None,
        size=size or None,
        align=align or "start",
        apply_on_change=read_flag("apply_on_change", apply_on_change),
        css_id=css_id or None,
    )
    helper = FormHelper()
    helper.layout = Layout(dropdown)
    return SafeString(helper.render_layout(form, context, TEMPLATE_PACK))


def read_flag(name: str, value: bool | str) -> bool:
    """Read a component attribute that says yes or no.

    Args:
        name: The attribute, for the message.
        value: A boolean, or the text ``"true"`` or ``"false"`` in any case, or
            no text, which a component states for an attribute it was not given.

    Returns:
        What the value says.

    Raises:
        ValueError: The value is a text other than ``"true"`` or ``"false"``.
    """
    if not isinstance(value, str):
        return bool(value)
    words = {"true": True, "false": False, "": False}
    if value.lower() not in words:
        raise ValueError(f'{name} is "true" or "false", not "{value}"')
    return words[value.lower()]


def component_fields(component: str, field: Any, fields: Any) -> list[BoundField]:
    """Return the bound fields a toolbar component was given, all of one form.

    Args:
        component: The component's name, without ``c-``, for the error.
        field: One bound field, or empty.
        fields: A list or tuple of bound fields, used when ``field`` is empty.

    Returns:
        The bound fields, in order.

    Raises:
        ValueError: There is no bound field, a value is not a bound field, or
            the fields belong to more than one form.
    """
    held = [field] if field not in (None, "") else list(fields or ())
    needs = f"<c-{component}> needs field or fields: bound fields of one form"
    if not held or not all(isinstance(each, BoundField) for each in held):
        raise ValueError(f"{needs}, such as form.status")
    if len({id(each.form) for each in held}) > 1:
        raise ValueError(f"{needs}, but it was given fields of more than one form")
    return held


@register.simple_tag(takes_context=True)
def daisyui_toolbar_inline(
    context: Context,
    field: Any = None,
    fields: Any = None,
    size: str = "",
    css_id: str = "",
) -> SafeString:
    """Draw bound fields in a toolbar row, in a template with no layout.

    Used by the ``toolbar-inline`` component, and drawn through the layout
    machinery as ``daisyui_toolbar_dropdown`` is.

    Args:
        context: The template context.
        field: One bound field.
        fields: A list or tuple of bound fields of one form, in place of ``field``.
        size: The fields' size. The form's when empty.
        css_id: The id of the element around the fields. None when empty.

    Returns:
        The markup of the row.

    Raises:
        ValueError: There is no bound field, a value is not a bound field, or the
            fields belong to more than one form.
        InvalidChoice: The size is not one daisyUI has.
    """
    held = component_fields("toolbar-inline", field, fields)
    form = held[0].form
    row = ToolbarInline(
        *[each.name for each in held], size=size or None, css_id=css_id or None
    )
    helper = FormHelper()
    helper.layout = Layout(row)
    return SafeString(helper.render_layout(form, context, TEMPLATE_PACK))


class FormsetTable:
    """Lay a formset's forms out as the rows and columns of one table.

    A template cannot look a field up by name, so the columns and the cell of
    every row are worked out here. Every form is taken to have the first form's
    fields.

    Args:
        formset: The formset whose forms are the rows.
    """

    def __init__(self, formset: BaseFormSet) -> None:
        self.formset = formset

    @property
    def columns(self) -> list[BoundField]:
        """The first form's visible fields, in its own order. Empty with no forms."""
        if not self.formset.forms:
            return []
        return list(self.formset.forms[0].visible_fields())

    @property
    def rows(self) -> list[dict[str, Any]]:
        """One entry per form, in the formset's order: the form and its cells.

        A cell is the form's bound field with the column's name, or None when
        the form has no field of that name. With no columns each row has one
        None cell, so the row's hidden fields have a cell to sit in.
        """
        names = [column.name for column in self.columns]
        return [
            {
                "form": form,
                "cells": [form[name] if name in form.fields else None for name in names]
                or [None],
            }
            for form in self.formset.forms
        ]


@register.simple_tag
def daisyui_formset_table(formset: BaseFormSet) -> FormsetTable:
    """Return a formset's forms laid out as the rows and columns of a table.

    Used as ``{% daisyui_formset_table formset as table %}``.

    Args:
        formset: The formset to lay out.

    Returns:
        The formset's table.
    """
    return FormsetTable(formset)
