"""The pack's tags and filters, which draw inputs and buttons as daisyUI."""

import secrets
from typing import Any, cast

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from crispy_forms.utils import TEMPLATE_PACK
from django import forms, template
from django.forms.boundfield import BoundField
from django.forms.formsets import BaseFormSet
from django.template import Context, Template
from django.template.loader import render_to_string
from django.utils.html import escape
from django.utils.safestring import SafeString
from django.utils.translation import gettext_lazy

from mvp_forms.deprecation import host_template, retiring_layout_object
from mvp_forms.drawing import DrawnButton, FieldInput, without_upstream_classes
from mvp_forms.formsets import FormsetTable, StackedForms, TablePanel
from mvp_forms.layout import (
    Join,
    ToolbarDropdown,
    ToolbarInline,
    drawn_form,
    holds_invalid_field,
)
from mvp_forms.modifiers import (
    INHERIT,
    Choice,
    FormChoices,
    Modifiers,
    write_size,
)

__all__ = [
    "daisyui_button",
    "daisyui_field",
]

register = template.Library()

DATE_PARTS = {
    "_year": gettext_lazy("Year"),
    "_month": gettext_lazy("Month"),
    "_day": gettext_lazy("Day"),
}
# Class names django-crispy-forms writes for other template packs. daisyUI does
# not define them, so a button or a group is drawn without them.
# Written by layout/tab-pane.html in place of a group name; daisyui_tab_group
# swaps it for the name one tab holder's radios share.
TAB_GROUP_PLACEHOLDER = 'name="daisyui-tab-group"'


@register.simple_tag(takes_context=True)
def daisyui_button(context: Context, button: Any) -> DrawnButton:  # noqa: DOC502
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
def daisyui_button_size(context: Context, ordinary: str = "") -> str:  # noqa: DOC502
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
def daisyui_field(context: Context, field: BoundField, **decoration: Any) -> FieldInput:  # noqa: DOC502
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
    drawn_form.set(field.form)
    return FieldInput(
        field,
        show_labels=context.get("form_show_labels") != False,  # noqa: E712
        show_errors=context.get("form_show_errors") != False,  # noqa: E712
        choices=FormChoices.lookup(context, field.form),
        placed=placed if isinstance(placed, Choice) else None,
        wrapper_class=context.get("wrapper_class") or "",
        show_help=not in_row,
        row_errors=context.get("daisyui_row_errors") or "",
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

    Returns:
        The drawn panel.
    """
    choices = FormChoices.lookup(context, formset)
    panel = choices.forms if choices else StackedForms()
    with context.push(form=form, number=number, include_media=False):
        drawn = render_to_string(
            "daisyui/display_form.html", cast(dict[str, Any], context.flatten())
        )
        return panel.draw(context, drawn, f"{form.prefix}-panel", bool(form.errors))


@register.simple_tag(takes_context=True)
def daisyui_table_panel(context: Context, formset: BaseFormSet) -> str:
    """Draw a formset's table inside a panel, and nothing for a formset with no forms.

    Args:
        context: The template context.
        formset: The formset to draw.

    Returns:
        The drawn panel, or an empty string when the formset has no forms.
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
        return panel.draw(context, drawn, f"{formset.prefix}-table", in_error)


@register.simple_tag(takes_context=True)
def daisyui_host_template(context: Context, path: str) -> str:  # noqa: DOC502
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
    return without_upstream_classes(value)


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
def daisyui_toolbar_dropdown(  # noqa: DOC502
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
def daisyui_toolbar_inline(  # noqa: DOC502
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


@register.simple_tag
def daisyui_in_error(container: Any) -> bool:
    """Return whether a container of fields holds one that is in error.

    The form is asked, never the markup drawn, so a container is marked for an
    error whether or not the form shows its errors. The pack's own tabs,
    accordion groups and modals ask the form they are drawn in. A container
    from django-crispy-forms asks the form whose fields it has just drawn.

    Args:
        container: The ``div`` or ``modal`` a container's template is handed.

    Returns:
        True when a visible field in it is in error.
    """
    in_error = getattr(container, "in_error", None)
    if in_error is not None:
        return bool(in_error)
    form = drawn_form.get()
    if form is None:
        return False
    # A form drawn earlier in the request that is not this container's own holds
    # none of its fields.
    names = [pointer.name for pointer in container.get_field_names()]
    owns = all(name in form.fields for name in names)
    return owns and holds_invalid_field(container, form)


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
