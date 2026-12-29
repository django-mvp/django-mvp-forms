"""The layout objects a form uses, beyond those of ``crispy_forms.layout``.

``Join`` is the package's own, and ``Fieldset`` is django-crispy-forms' own with
the option to collapse. The others come from django-crispy-forms'
``crispy_forms.bootstrap`` module, which is named for the framework its own
templates were written for, and are passed through unchanged so that a form
imports them from here. The ``daisyui`` template pack draws each of them.
"""

from contextlib import contextmanager
from dataclasses import dataclass
from html import unescape
from typing import Any, cast

from crispy_forms.bootstrap import (
    Accordion as CrispyAccordion,
)
from crispy_forms.bootstrap import (
    AccordionGroup as CrispyAccordionGroup,
)
from crispy_forms.bootstrap import (
    Alert,
    FormActions,
    InlineCheckboxes,
    InlineField,
    InlineRadios,
    StrictButton,
    UneditableField,
)
from crispy_forms.bootstrap import (
    Modal as CrispyModal,
)
from crispy_forms.bootstrap import (
    Tab as CrispyTab,
)
from crispy_forms.bootstrap import (
    TabHolder as CrispyTabHolder,
)
from crispy_forms.layout import HTML, BaseInput, Field, LayoutObject
from crispy_forms.layout import Fieldset as CrispyFieldset
from crispy_forms.utils import TEMPLATE_PACK, flatatt, render_field
from django import forms
from django.template import Context, Template
from django.template.loader import render_to_string
from django.templatetags.static import static
from django.utils.html import strip_tags
from django.utils.safestring import SafeData, SafeString
from django.utils.text import slugify

from mvp_forms.formsets import draw_fieldset, render_legend
from mvp_forms.modifiers import (
    INHERIT,
    Choice,
    FormChoices,
    Inherit,
    InvalidChoice,
    Modifiers,
)

__all__ = [
    "Accordion",
    "AccordionGroup",
    "Alert",
    "Choice",
    "Fieldset",
    "FormActions",
    "FormText",
    "GroupButton",
    "GroupText",
    "InlineCheckboxes",
    "InlineField",
    "InlineRadios",
    "InvalidMember",
    "Join",
    "Member",
    "Modal",
    "StrictButton",
    "Tab",
    "TabHolder",
    "ToolbarDropdown",
    "ToolbarInline",
    "ToolbarItem",
    "UneditableField",
]


IDS_MARK = "mvp_forms_ids"


def scoped_id(form: Any, context: Context, identifier: str) -> str:
    """Return an id that no other element of the page draws.

    The id starts with the form's prefix, so the forms of a formset do not share
    it, and takes a number when the same id was already handed out while the
    page was rendered, as two fieldsets of one legend would.

    Args:
        form: The form the layout object is drawn in.
        context: The template context of the render.
        identifier: The id the layout object would draw on its own.

    Returns:
        The identifier, prefixed and numbered where it must be.
    """
    taken = cast(dict[Any, Any], context.render_context.dicts[0]).setdefault(
        IDS_MARK, set()
    )
    prefix = f"{form.prefix}-" if form.prefix else ""
    base = candidate = f"{prefix}{identifier}"
    number = 1
    while candidate in taken:
        number += 1
        candidate = f"{base}-{number}"
    taken.add(candidate)
    return candidate


@contextmanager
def scoped(layout_object: Any, form: Any, context: Context, *names: str) -> Any:
    """Draw a layout object under ids of its own, and put its ids back after.

    An id the developer wrote is left as it is: only the ids the layout object
    made up, from its name or at random, are prefixed and numbered.

    Args:
        layout_object: A layout object whose ids are attributes.
        form: The form the layout object is drawn in.
        context: The template context of the render.
        *names: The attributes holding ids that the layout object made up.

    Yields:
        Nothing: the layout object is drawn inside the ``with`` block.
    """
    held = {name: getattr(layout_object, name) for name in names}
    for name, value in held.items():
        setattr(layout_object, name, scoped_id(form, context, value))
    try:
        yield
    finally:
        for name, value in held.items():
            setattr(layout_object, name, value)


def holds_invalid_field(layout_object: Any, form: Any, *, hidden: bool = False) -> bool:
    """Return whether a layout object holds a field that is in error.

    An error on a hidden field is shown above the form, so a tab, an accordion
    group or a modal holding only that does not carry a mark for it. A
    collapsible fieldset opens for it all the same.

    Args:
        layout_object: A layout object that holds fields.
        form: The form it is drawn in.
        hidden: Whether a hidden field in error counts.

    Returns:
        True when one of its fields has an error.
    """
    return any(
        pointer.name in form.errors
        and pointer.name in form.fields
        and (hidden or not form[pointer.name].is_hidden)
        for pointer in layout_object.get_field_names()
    )


class Tab(CrispyTab):
    """A tab, whose id carries the form's prefix when the developer gave none."""

    def __init__(
        self, name: str, *fields: Any, css_id: str | None = None, **kwargs: Any
    ) -> None:
        super().__init__(name, *fields, css_id=css_id, **kwargs)
        self.id_made_up = css_id is None

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> Any:
        """Draw the tab under an id of its own, marked when it holds an error."""
        names = ("css_id",) if self.id_made_up else ()
        self.in_error = holds_invalid_field(self, form)
        with scoped(self, form, context, *names):
            return super().render(form, context, template_pack, **kwargs)


class TabHolder(CrispyTabHolder):
    """Tabs, whose radios form one group named for the form and the render."""

    group_name = ""

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> Any:
        """Draw the tabs with a radio group name no other holder on the page has."""
        self.group_name = scoped_id(form, context, "tabs")
        return super().render(form, context, template_pack, **kwargs)


class AccordionGroup(CrispyAccordionGroup):
    """An accordion group, whose id carries the form's prefix when none was given."""

    def __init__(
        self, name: str, *fields: Any, css_id: str | None = None, **kwargs: Any
    ) -> None:
        super().__init__(name, *fields, css_id=css_id, **kwargs)
        self.id_made_up = css_id is None

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> Any:
        """Draw the group under an id of its own, marked when it holds an error."""
        names = ("css_id",) if self.id_made_up else ()
        self.in_error = holds_invalid_field(self, form)
        with scoped(self, form, context, *names):
            return super().render(form, context, template_pack, **kwargs)


class Accordion(CrispyAccordion):
    """An accordion, whose id carries the form's prefix when none was given."""

    def __init__(self, *groups: Any, css_id: str | None = None, **kwargs: Any) -> None:
        super().__init__(*groups, css_id=css_id, **kwargs)
        self.id_made_up = css_id is None

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> Any:
        """Draw the accordion under an id of its own."""
        names = ("css_id",) if self.id_made_up else ()
        with scoped(self, form, context, *names):
            return super().render(form, context, template_pack, **kwargs)


class Modal(CrispyModal):
    """A native dialog, whose ids carry the form's prefix when none were given.

    A dialog carries neither ``role`` nor ``tabindex``: the element has the
    role, and a ``tabindex`` would make the box take focus in place of its first
    field.
    """

    def __init__(
        self,
        *fields: Any,
        css_id: str | None = None,
        title_id: str | None = None,
        **kwargs: Any,
    ) -> None:
        super().__init__(
            *fields,
            css_id=css_id or "modal_id",
            title_id=title_id or "modal_title_id",
            **kwargs,
        )
        self.ids_made_up = [
            name
            for name, given in (("css_id", css_id), ("title_id", title_id))
            if given is None
        ]
        own = {"template", "title", "css_class", "title_class"}
        self.attributes = {k: v for k, v in kwargs.items() if k not in own}
        self.name_title()

    def name_title(self) -> None:
        """Write the attributes of the dialog, which name its title."""
        self.flat_attrs = flatatt(
            {**self.attributes, "aria-labelledby": f"{self.title_id}-label"}
        )

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> Any:
        """Draw the dialog under ids of its own, open when it holds an error."""
        self.in_error = holds_invalid_field(self, form)
        try:
            with scoped(self, form, context, *self.ids_made_up):
                self.name_title()
                return super().render(form, context, template_pack, **kwargs)
        finally:
            self.name_title()


class InvalidMember(ValueError):
    """Something in a joined group that cannot be joined.

    Args:
        member: The name of the field, when its widget is not an input or a
            select, or the class name of the layout object, when the group holds
            anything but field names, ``Field``, ``Choice``, buttons and
            ``HTML``.
    """

    def __init__(self, member: str) -> None:
        self.member = member
        super().__init__(
            f"{member!r} cannot be a member of a joined group: only a field drawn "
            "as an input or a select can, named alone, in a Field or in a Choice, "
            "a button and HTML"
        )


@dataclass(frozen=True)
class Member:
    """One field of a joined group, with what the group says about it.

    Args:
        name: The field's name.
        attrs: The attributes of the ``Field`` that held the name, as
            django-crispy-forms keeps them. Empty for a bare name.
        choice: The ``Choice`` around the name, merged over any ``Choice``
            further out in the group, or None when none is.
    """

    name: str
    attrs: dict[str, Any]
    choice: Choice | None

    def field(self, template: str) -> Field:
        """Return a ``Field`` that draws the member with a template.

        Args:
            template: The template that draws one member.

        Returns:
            A ``Field`` for the name, with the attributes the group gave it.
        """
        field = Field(self.name, template=template)
        field.attrs.update(self.attrs)
        return field


@dataclass(frozen=True)
class GroupButton:
    """One button of a joined group, with the choice the group states for it.

    Args:
        button: The ``StrictButton``, ``Submit``, ``Button`` or ``Reset``.
        choice: The ``Choice`` around the button in the group, merged over any
            ``Choice`` further out in the group, or None when none is.
    """

    button: Any
    choice: Choice | None

    @staticmethod
    def accepts(item: Any) -> bool:
        """Whether a layout object is a button a joined group can hold.

        A ``Hidden`` is an input of django-crispy-forms like a ``Submit`` and is
        not a button, so it is not one.

        Args:
            item: The layout object.
        """
        if isinstance(item, StrictButton):
            return True
        return isinstance(item, BaseInput) and item.input_type != "hidden"


@dataclass(frozen=True)
class GroupText:
    """Text of a joined group, with the choice the group states for it.

    Args:
        text: The ``HTML`` layout object that holds the text.
        choice: The ``Choice`` around the text in the group, merged over any
            ``Choice`` further out in the group, or None when none is.
    """

    # The component the text is drawn as, so that it is framed and sized as the
    # inputs beside it are.
    component = "input"
    template = "%s/layout/join_text.html"

    text: HTML
    choice: Choice | None

    def classes(self, choices: FormChoices) -> list[str]:
        """Return the classes of the size, colour and variant the text takes.

        The text takes them as an input of the group does: the form's, then a
        ``Choice`` around it in the group.

        Args:
            choices: The form's statement.

        Returns:
            The classes for size, colour and variant, in that order, for each
            one that resolves to a class.

        Raises:
            InvalidChoice: A size, colour or variant stated is not one daisyUI
                has for an input, or the ``Choice`` around the text states a
                drawing or a label, which text has none of.
        """
        own = Choice() if self.choice is None else self.choice
        for kind in ("drawing", "label"):
            stated = getattr(own, kind)
            if stated is not None and stated is not INHERIT:
                raise InvalidChoice(kind, stated, ())
        resolved = (
            Modifiers.resolve(
                kind,
                self.component,
                own=getattr(own, kind),
                form=getattr(choices, kind),
            )
            for kind in ("size", "color", "variant")
        )
        return [modifier for modifier in resolved if modifier]


class Join(LayoutObject):
    """Fields, text and buttons drawn as one daisyUI join under one label.

    A group of several fields is a fieldset whose legend is the label. A group
    of one field is drawn as that field is anywhere else: a label for its input,
    which is the group's label or else the field's own, the join, and the
    field's help text and errors. Text before or after one input, such as
    ``Join("price", HTML("$"))``, is a group of one field. Each member is an input
    or a select, named for assistive technology by its own label, and keeps its
    own help text and errors. A hidden member is drawn beside the join, not in
    it. A ``Field`` holds the names it gives attributes to, and a ``Choice`` the
    names and buttons it states a size, colour or variant for. A button is drawn
    in its place in the join, as it is drawn anywhere else, with ``join-item``
    added. ``HTML`` is text between the inputs, such as a ``±`` between a value
    and its uncertainty, drawn in its place in the join, framed and sized as an
    input. Nothing else is held, and a ``Field`` with a ``wrapper_class`` or a
    ``template`` of its own is refused, because a member has no frame for either
    to apply to.

    ``FieldInput``'s ``member`` and ``is_member`` are about this. Its ``join``
    option and ``is_joined`` property are about django-crispy-forms'
    ``FieldWithButtons``, which this replaces.

    Args:
        *fields: The field names, ``Field`` objects, ``Choice`` objects,
            buttons and ``HTML`` that make up the group, in the order they are
            drawn.
        label: The group's one label, as text. A group of several fields
            without one has no legend, and a group of one field without one
            takes the field's label.
        css_id: The id of the element that carries ``join``.
        css_class: Classes for the element that carries ``join``.
        **attrs: Attributes for the element that carries ``join``. Underscores
            in a name become hyphens.
    """

    template = "%s/layout/join.html"
    member_template = "%s/layout/join_member.html"
    # Placed in the context while a button of the group is drawn.
    context_name = "daisyui_join"

    def __init__(
        self,
        *fields: Any,
        label: str | None = None,
        css_id: str | None = None,
        css_class: str | None = None,
        **attrs: Any,
    ) -> None:
        self.fields = list(fields)
        self.label = label
        self.css_id = css_id
        self.css_class = css_class
        self.flat_attrs = flatatt(attrs)

    @property
    def label_text(self) -> str:
        """The label as plain text, for an attribute that is escaped once.

        A label marked safe is markup, so its tags are dropped and its entities
        read as characters. Any other label is returned as written, and no label
        is an empty string.
        """
        if self.label is None:
            return ""
        # A lazy label says whether it is safe only once it is read.
        plain = str(self.label)
        if isinstance(plain, SafeData):
            return unescape(strip_tags(plain)).strip()
        return plain

    def members(self) -> list[Member]:
        """Return the fields the group holds, in the order it holds them.

        Returns:
            One entry for each field name: a name on its own, each name of a
            ``Field`` with that ``Field``'s attributes, and each name a
            ``Choice`` holds with the ``Choice`` merged over any ``Choice``
            further out in the group.

        Raises:
            InvalidMember: See ``contents``.
        """
        return [entry for entry in self.contents() if isinstance(entry, Member)]

    def contents(self) -> list[Member | GroupButton | GroupText]:
        """Return the fields, the buttons and the text the group holds, in order.

        Returns:
            The members, as ``members`` gives them, one ``GroupButton`` for
            each button and one ``GroupText`` for each ``HTML``, in the order
            the group holds them.

        Raises:
            InvalidMember: The group holds a layout object other than ``Field``,
                ``Choice``, a button and ``HTML``, which includes a subclass of ``Field``
                and a ``Hidden``, or a ``Field`` with a ``wrapper_class`` or a
                ``template`` of its own, which a member has no frame for.
        """
        return self.contents_of(self.fields, None)

    def contents_of(
        self, held: list[Any], outer: Choice | None
    ) -> list[Member | GroupButton | GroupText]:
        """Return the contents of one level of the group.

        Args:
            held: What a ``Join`` or a ``Choice`` in it holds.
            outer: The merged ``Choice`` around ``held``, or None.

        Returns:
            The contents, in order.

        Raises:
            InvalidMember: See ``contents``.
        """
        found: list[Member | GroupButton | GroupText] = []
        for item in held:
            if isinstance(item, str):
                found.append(Member(item, {}, outer))
            elif GroupButton.accepts(item):
                found.append(GroupButton(item, outer))
            elif type(item) is HTML:
                found.append(GroupText(item, outer))
            elif type(item) is Field:
                if item.wrapper_class or item.template != Field.template:
                    raise InvalidMember(type(item).__name__)
                found.extend(
                    Member(name, dict(item.attrs), outer) for name in item.fields
                )
            elif isinstance(item, Choice):
                placed = item.over(outer if outer is not None else Choice())
                found.extend(self.contents_of(item.fields, placed))
            else:
                raise InvalidMember(type(item).__name__)
        return found

    def draw(
        self,
        entry: Member | GroupButton | GroupText,
        form: Any,
        context: Context,
        template_pack: str,
        lone: bool = False,
    ) -> SafeString:
        """Draw one entry through django-crispy-forms.

        For a member, a ``Field`` made for it, with the member template and the
        attributes it was given, is rendered by ``render_field``.
        django-crispy-forms marks the field as rendered, applies the attributes
        and deals with a name the form lacks. A button is rendered by
        ``render_field`` as it is anywhere else, with the group placed in the
        context so that it is drawn as an item of the join. Either is drawn
        inside the entry's ``Choice`` when it has one. Text is drawn by its
        ``HTML`` with the form's context, inside an element that is an item of
        the join and takes the size, colour and variant an input would.

        Args:
            entry: The member, the button or the text to draw.
            form: The form being drawn.
            context: The template context.
            template_pack: The template pack drawing the layout.
            lone: Whether the entry is the group's one field, which the group's
                label names, unless the developer wrote an ``aria-label``.

        Returns:
            The entry's markup, empty for a name the form lacks.

        Raises:
            InvalidChoice: See ``GroupText.classes``.
        """
        if isinstance(entry, GroupText):
            choices = FormChoices.lookup(context, form) or FormChoices()
            return SafeString(
                render_to_string(
                    entry.template % template_pack,
                    {
                        "text": entry.text.render(
                            form, context, template_pack=template_pack
                        ),
                        "classes": " ".join(entry.classes(choices)),
                    },
                )
            )
        held: Any = (
            entry.button
            if isinstance(entry, GroupButton)
            else entry.field(self.member_template % template_pack)
        )
        if (
            lone
            and self.label is not None
            and isinstance(entry, Member)
            and "aria-label" not in form.fields[entry.name].widget.attrs
        ):
            held.attrs.setdefault("aria-label", self.label_text)
        if entry.choice is not None:
            chosen = entry.choice.over(Choice())
            chosen.fields = [held]
            held = chosen
        layer = {self.context_name: self} if isinstance(entry, GroupButton) else {}
        with Choice.placed_in(context, layer):
            drawn: SafeString = render_field(
                held, form, context, template_pack=template_pack
            )
        return drawn

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> SafeString:
        """Draw the group.

        A group of one visible field is drawn in that field's frame, under a
        label for its input. A hidden member is drawn beside the join, because daisyUI squares the
        first and last child of the element that carries ``join``, whatever
        they are. Whether a member is hidden is read after it is drawn, because
        ``Field("name", type="hidden")`` makes it so while it is drawn. A name
        the form lacks is neither a visible nor a hidden member. A button and
        text are drawn in the join in their place. Text has nothing to stand
        between without a visible member or a button, so it alone draws no join.

        Args:
            form: The form being drawn.
            context: The template context.
            template_pack: The template pack drawing the layout.
            **kwargs: Not used. django-crispy-forms passes them to every layout
                object.

        Returns:
            The group's markup. Nothing for a group that holds nothing, and
            only the hidden inputs for a group with no visible member and no
            button.

        Raises:
            InvalidMember: See ``contents``.
            InvalidChoice: A choice the group states is not one daisyUI has.
        """
        inputs: list[str] = []
        hidden: list[str] = []
        shown: list[Any] = []
        has_control = False
        contents = self.contents()
        visible = [
            entry
            for entry in contents
            if isinstance(entry, Member)
            and entry.name in form.fields
            and not form[entry.name].is_hidden
            and entry.attrs.get("type") != "hidden"
        ]
        lone = visible[0] if len(visible) == 1 else None
        for entry in contents:
            drawn = self.draw(entry, form, context, template_pack, entry is lone)
            if isinstance(entry, GroupText):
                inputs.append(drawn)
                continue
            if isinstance(entry, GroupButton):
                inputs.append(drawn)
                has_control = True
                continue
            if entry.name not in form.fields:
                continue
            bound = form[entry.name]
            if bound.is_hidden:
                hidden.append(drawn)
            else:
                inputs.append(drawn)
                shown.append(bound)
                has_control = True
        if not has_control:
            return SafeString("".join(hidden))
        required = next((bound for bound in shown if bound.field.required), None)
        markup: SafeString = SafeString(
            render_to_string(
                self.get_template_name(template_pack),
                {
                    **cast(dict[str, Any], context.flatten()),
                    "join": self,
                    "inputs": SafeString("".join(inputs)),
                    "hidden": SafeString("".join(hidden)),
                    "members": shown,
                    "lone": shown[0] if len(shown) == 1 else None,
                    "required": required,
                },
            )
        )
        return markup


class Fieldset(CrispyFieldset):
    """A fieldset drawn as a panel, which can carry a description and collapse.

    Everything django-crispy-forms' own ``Fieldset`` takes is taken here and kept
    as it is. A collapsible fieldset is opened and closed by its legend, and one
    holding a field in error is drawn open whatever ``open`` says.

    Args:
        legend: The fieldset's legend, rendered as a template against the page's
            context.
        *fields: The fields and layout objects it holds.
        collapsible: Whether a person can open and close it.
        open: Whether a collapsible fieldset is first drawn open. It is drawn
            closed unless this is true, as ``<details>`` is.
        description: Help text drawn at the top of the fieldset, before its
            first field, and read out with the fieldset's name.
        **kwargs: Passed to django-crispy-forms' ``Fieldset``.

    Raises:
        ValueError: ``open`` is true for a fieldset that is not collapsible, or
            a collapsible fieldset has no legend to open it by.
    """

    def __init__(
        self,
        legend: str,
        *fields: Any,
        collapsible: bool = False,
        open: bool = False,  # noqa: A002 - named as <details> names it
        description: str = "",
        **kwargs: Any,
    ) -> None:
        if open and not collapsible:
            raise ValueError("Only a collapsible fieldset can be drawn open")
        if collapsible and not legend:
            raise ValueError("A collapsible fieldset needs a legend to open it by")
        super().__init__(legend, *fields, **kwargs)
        self.collapsible = collapsible
        self.open = open
        self.description = description

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> SafeString:
        """Draw the fieldset, open when it holds a field in error.

        The ids the template writes start with the fieldset's ``css_id``, or
        with its legend made into a slug, and with the form's prefix, so the
        forms of a formset do not share them.
        """
        fields = self.get_rendered_fields(form, context, template_pack, **kwargs)
        legend = render_legend(self, context)
        name = self.css_id or slugify(
            strip_tags(legend) or self.description, allow_unicode=True
        )
        return draw_fieldset(
            self.get_template_name(template_pack),
            context,
            self,
            legend,
            fields,
            scoped_id(form, context, name or "fieldset"),
            holds_invalid_field(self, form, hidden=True),
        )


class FormText(LayoutObject):
    """Text about a form, a fieldset or a group of fields, drawn between them.

    Args:
        text: The text, rendered as a template against the page's context.
            Markup in it is drawn, and markup in a context value is escaped.
        size: ``"small"`` or ``"large"``. With no size it is drawn at the
            size of the text in the inputs beside it.
        variant: ``"muted"`` draws it in a lighter shade of the text colour,
            for text a person can pass over. With no variant it is drawn in
            the text colour.
        css_id: The id of the element the text is drawn in.
        css_class: Classes of your own, after the pack's.
        template: A template of your own to draw it with.
        **kwargs: Attributes of the element.

    Raises:
        ValueError: The size is not ``"small"`` or ``"large"``, or the
            variant is not ``"muted"``.
    """

    template = "%s/layout/form_text.html"
    sizes = {"small": "text-xs", None: "text-sm", "large": "text-base"}
    variants = {None: "text-base-content", "muted": "text-base-content/90"}

    def __init__(
        self,
        text: str,
        size: str | None = None,
        variant: str | None = None,
        css_id: str | None = None,
        css_class: str | None = None,
        template: str | None = None,
        **kwargs: Any,
    ) -> None:
        if size not in self.sizes:
            raise ValueError(f"{size!r} is not a size: use 'small' or 'large'")
        if variant not in self.variants:
            raise ValueError(f"{variant!r} is not a variant: use 'muted'")
        # It holds no fields, so a container that looks through what it holds
        # finds none here.
        self.fields: list[Any] = []
        self.text = text
        self.size = size
        self.variant = variant
        self.css_id = css_id
        self.css_class = css_class
        self.template = template or self.template
        self.flat_attrs = flatatt(kwargs)

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> SafeString:
        """Draw the text, rendered against the page's context."""
        return render_to_string(
            self.get_template_name(template_pack),
            {
                "css_id": self.css_id,
                "classes": " ".join(
                    filter(
                        None,
                        [
                            self.sizes[self.size],
                            self.variants[self.variant],
                            self.css_class,
                        ],
                    )
                ),
                "attrs": self.flat_attrs,
                "text": Template(str(self.text)).render(context),
            },
        )


def values_chosen(bound_field: Any) -> int:
    """Count the values a person has chosen in one field.

    The value counted is the one the field is drawn with, so a value from the
    request and an initial value count alike. A multiple-choice field counts each
    value that is not empty. A field of two or more parts, or a range given as a
    ``slice``, counts once when any part holds a value. A yes/no field
    counts when either answer is chosen, a boolean counts when it is true, and
    anything else when its value is not empty, so an initial ``0``
    counts.

    Args:
        bound_field: The field, bound to its form.

    Returns:
        How many values are chosen: 0 when the field is empty.
    """
    value = bound_field.value()
    if isinstance(bound_field.field, forms.MultipleChoiceField):
        held = [value] if isinstance(value, str) else (value or [])
        return len([item for item in held if item not in (None, "")])
    if isinstance(value, slice):
        return int(value.start not in (None, "") or value.stop not in (None, ""))
    if isinstance(value, (list, tuple)):
        return int(any(item not in (None, "") for item in value))
    if isinstance(bound_field.field, forms.NullBooleanField):
        return int(value is not None)
    if isinstance(value, bool):
        return int(value)
    return int(value not in (None, ""))


class ToolbarItem(LayoutObject):
    """A layout object that places the fields it holds in a toolbar row.

    ``ToolbarDropdown`` and ``ToolbarInline`` are the two. A page that draws a
    form's toolbar and its other fields in different places reads the layout
    once: the fields held by a ``ToolbarItem`` go in the toolbar, and every other
    field goes elsewhere.

    .. code-block:: python

        toolbar = set()
        for item in form.helper.layout:
            if isinstance(item, ToolbarItem):
                toolbar.update(item.held_names(form))

    Args:
        *fields: The fields, or layout objects holding them.
        size: The size of the button or fields, as a ``Choice`` states it.
        css_id: The id of the element around what it draws.
        css_class: Classes of your own on that element.
        template: A template of your own to draw it with.
        **kwargs: Attributes of that element.

    Raises:
        ValueError: It holds no field.
        InvalidChoice: The size is not one daisyUI has for a button.
    """

    template = ""

    def __init__(
        self,
        *fields: Any,
        size: str | None = None,
        css_id: str | None = None,
        css_class: str | None = None,
        template: str | None = None,
        **kwargs: Any,
    ) -> None:
        if not fields:
            raise ValueError(f"A {type(self).__name__} holds at least one field")
        allowed = Modifiers.names("size", Modifiers.button)
        if size is not None and size not in allowed:
            raise InvalidChoice("size", size, allowed)
        self.fields = list(fields)
        self.size = size
        self.css_id = css_id
        self.css_class = css_class
        self.template = template or self.template
        self.flat_attrs = flatatt(kwargs)

    def held_names(self, form: Any) -> list[str]:
        """Name the form's fields this holds, at any depth.

        Args:
            form: The form being drawn.

        Returns:
            The names of the fields it holds that the form has, in order.
        """
        names = []
        for pointer in self.get_field_names():
            name = pointer.name if hasattr(pointer, "name") else pointer[1]
            if name in form.fields:
                names.append(name)
        return names


class ToolbarDropdown(ToolbarItem):
    """One or more fields behind a button, for a row of filters above a list.

    Closed, it is a button named by the field's label, the same size as the other
    buttons in the row, with a dot on its corner when something is chosen. Open, a
    panel under it holds the fields drawn as they always are, with Clear and Apply
    at its foot. On a phone the panel rises from the foot of the screen.

    The panel is a popover, so it opens, closes on Escape and closes on a press
    outside it with no script. The first dropdown a page draws links the
    stylesheet that places the panel, and no other does.

    A button with a value chosen carries ``toolbar-dropdown-chosen``, a class the
    package draws nothing from, so a project can style a set filter its own way.

    Args:
        *fields: The fields, or layout objects holding them.
        label: The button's text, and the panel's name. The first field's label
            when left out.
        size: The button's size, as a ``Choice`` states it. The size of a
            ``Choice`` around the dropdown, or else of the form, when left out.
        align: ``"start"`` opens the panel from the button's start edge, and
            ``"end"`` from its end edge, for a button at the end of a row.
        apply_on_change: Send the form and close the panel as soon as a
            single-choice field in it changes: a select, a Tom Select holding
            one value, or a radio group, including clearing that Tom Select. A
            text box, a range and a multiple-choice field keep Apply, since each
            keystroke or pick would reload the list. For a panel holding one
            single-choice field.
        css_id: The panel's id. Built from the form's prefix and the first
            field's name when left out.
        css_class: Classes of your own on the element around the dropdown.
        template: A template of your own to draw it with.
        **kwargs: Attributes of the element around the dropdown.

    Raises:
        ValueError: It holds no field, or ``align`` is neither ``"start"`` nor
            ``"end"``.
        InvalidChoice: The size is not one daisyUI has for a button.
    """

    template = "%s/layout/toolbar_dropdown.html"
    alignments = ("start", "end")
    stylesheet = "mvp_forms/toolbar-dropdown.css"
    stylesheet_mark = "mvp_forms_toolbar_dropdown_stylesheet"

    def __init__(
        self,
        *fields: Any,
        label: str | None = None,
        size: str | None = None,
        align: str = "start",
        apply_on_change: bool = False,
        css_id: str | None = None,
        css_class: str | None = None,
        template: str | None = None,
        **kwargs: Any,
    ) -> None:
        super().__init__(
            *fields,
            size=size,
            css_id=css_id,
            css_class=css_class,
            template=template,
            **kwargs,
        )
        if align not in self.alignments:
            raise ValueError(f"{align!r} is not an alignment: use 'start' or 'end'")
        self.label = label
        self.align = align
        self.apply_on_change = apply_on_change

    def button_size(self, context: Context, form: Any) -> str:
        """Return the class of the button's size.

        Args:
            context: The template context, read for the ``Choice`` around the
                dropdown.
            form: The form being drawn, which may state a size.

        Returns:
            The class of the size the dropdown states, or else a ``Choice``
            around it, or else the form, and an empty string when none is stated.

        Raises:
            InvalidChoice: The size stated is not one daisyUI has for a button.
        """
        placed = context.get(Choice.context_name)
        own: str | Inherit | None = self.size
        if own is None:
            own = placed.size if isinstance(placed, Choice) else INHERIT
        choices = FormChoices.lookup(context, form) or FormChoices()
        return (
            Modifiers.resolve("size", Modifiers.button, own=own, form=choices.size)
            or ""
        )

    def links_stylesheet(self, context: Context) -> bool:
        """Say whether this dropdown is the first of its render to be drawn.

        The mark is kept at the bottom scope of the render context, which lasts
        for the whole render of a page. A higher scope is new for each template
        rendered, so a mark kept there is lost.

        Args:
            context: The template context.

        Returns:
            True for the first dropdown a render draws, and False after it.
        """
        marks = cast(dict[Any, Any], context.render_context.dicts[0])
        if self.stylesheet_mark in marks:
            return False
        marks[self.stylesheet_mark] = True
        return True

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> SafeString:
        """Draw the button and the panel holding the fields.

        Inside the panel every field has its label, whatever the row does: the
        row hides labels because the buttons name the filters.

        Args:
            form: The form being drawn.
            context: The template context.
            template_pack: The template pack drawing the layout.
            **kwargs: Passed to the fields it holds.

        Returns:
            The markup, empty when the form has none of the fields it holds.

        Raises:
            InvalidChoice: The size stated is not one daisyUI has for a button.
        """
        with context.push(form_show_labels=True):
            drawn = self.get_rendered_fields(form, context, template_pack, **kwargs)
        names = self.held_names(form)
        if not names:
            return SafeString("")
        bound = [form[name] for name in names]
        panel_id = self.css_id or slugify(
            "-".join(filter(None, [form.prefix, names[0], "dropdown"]))
        )
        return render_to_string(
            self.get_template_name(template_pack),
            {
                "id": panel_id,
                "label": self.label or bound[0].label,
                "chosen": sum(values_chosen(field) for field in bound),
                "invalid": any(field.errors for field in bound),
                "several": len(bound) > 1,
                "size": self.button_size(context, form),
                "align": self.align,
                "apply_on_change": self.apply_on_change,
                "css_class": self.css_class,
                "attrs": self.flat_attrs,
                "fields": drawn,
                "stylesheet": (
                    static(self.stylesheet) if self.links_stylesheet(context) else ""
                ),
            },
        )


class ToolbarInline(ToolbarItem):
    """One or more fields drawn in a toolbar row itself, beside its buttons.

    For a filter a person sets without opening anything, such as an on/off
    toggle. The fields are drawn in order, each as the pack draws it anywhere
    else, except that a field's label is not shown above it: the label names the
    control for assistive technology and, on a text input with no placeholder,
    is its placeholder. A checkbox or a toggle keeps its label beside it. Help
    text is never drawn. A field in error is drawn in error, with its message.

    With no size stated, the fields take the size of a ``Choice`` around it, or
    else of the form, as a ``ToolbarDropdown`` button beside them does, so the
    row is one height.

    Args:
        *fields: The fields, or layout objects holding them.
        size: The fields' size, as a ``Choice`` states it.
        css_id: The id of the element around the fields.
        css_class: Classes of your own on the element around the fields.
        template: A template of your own to draw it with.
        **kwargs: Attributes of the element around the fields.

    Raises:
        ValueError: It holds no field.
        InvalidChoice: The size is not one daisyUI has.
    """

    template = "%s/layout/toolbar_inline.html"
    context_name = "daisyui_toolbar_inline"

    def __init__(
        self,
        *fields: Any,
        size: str | None = None,
        css_id: str | None = None,
        css_class: str | None = None,
        template: str | None = None,
        **kwargs: Any,
    ) -> None:
        super().__init__(
            *fields,
            size=size,
            css_id=css_id,
            css_class=css_class,
            template=template,
            **kwargs,
        )

    def render(
        self,
        form: Any,
        context: Context,
        template_pack: str = TEMPLATE_PACK,
        **kwargs: Any,
    ) -> SafeString:
        """Draw the fields in a row, with no label above them and no help text.

        Args:
            form: The form being drawn.
            context: The template context.
            template_pack: The template pack drawing the layout.
            **kwargs: Passed to the fields it holds.

        Returns:
            The markup, empty when the form has none of the fields it holds.
        """
        # A field's frame loses its padding, so its control lines up with the
        # row's buttons. A Field stating a wrapper class of its own keeps it.
        row = {self.context_name: True, "wrapper_class": "p-0"}
        with Choice.placed_in(context, row):
            if self.size is None:
                drawn = self.get_rendered_fields(form, context, template_pack, **kwargs)
            else:
                sized = Choice(*self.fields, size=self.size)
                drawn = sized.render(form, context, template_pack, **kwargs)
        if not self.held_names(form):
            return SafeString("")
        return render_to_string(
            self.get_template_name(template_pack),
            {
                "id": self.css_id,
                "css_class": self.css_class,
                "attrs": self.flat_attrs,
                "fields": drawn,
            },
        )
