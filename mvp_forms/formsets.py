"""How a formset is laid out: its panels, and its forms as the rows of a table."""

from typing import Any, cast

from django.forms.boundfield import BoundField
from django.forms.formsets import BaseFormSet
from django.template import Context, Template
from django.template.loader import render_to_string
from django.utils.safestring import SafeString

__all__ = [
    "FormsetPanel",
    "FormsetTable",
    "StackedForms",
    "TablePanel",
]


def render_legend(fieldset: Any, context: Context) -> str:
    """Render a fieldset's legend, which is a template, against the context.

    Args:
        fieldset: A ``Fieldset`` or a ``FormsetPanel``.
        context: The template context, as it stands.

    Returns:
        The legend's markup, empty when there is none.
    """
    return Template(str(fieldset.legend)).render(context) if fieldset.legend else ""


def draw_fieldset(
    template: str,
    context: Context,
    fieldset: Any,
    legend: str,
    fields: SafeString,
    fieldset_id: str,
    in_error: bool,
) -> SafeString:
    """Draw a fieldset or a formset's panel with the names its template reads.

    Args:
        template: The template that draws the fieldset.
        context: The template context.
        fieldset: A ``Fieldset`` or a ``FormsetPanel``, which hold whether it
            collapses and whether it is first drawn open.
        legend: The legend, rendered.
        fields: What the fieldset holds, already drawn.
        fieldset_id: The id the fieldset's ids start with.
        in_error: Whether what the fieldset holds has an error. It is then
            drawn open whatever ``open`` says, with the error mark.

    Returns:
        The fieldset's markup.
    """
    names = {
        "fieldset": fieldset,
        "legend": SafeString(legend),
        "fields": fields,
        "fieldset_id": fieldset_id,
        "fieldset_in_error": in_error,
        "fieldset_open": fieldset.open or in_error,
    }
    with context.push(names):
        return SafeString(
            render_to_string(template, cast(dict[str, Any], context.flatten()))
        )


class FormsetPanel:
    """How a formset's panels are set out: their legend, and whether they collapse.

    A panel is drawn as a ``Fieldset`` is. Its legend is a template, rendered
    against the page's context with the names each kind of panel adds.

    Args:
        legend: The legend. Empty, the panel has no heading.
        collapsible: Whether a person can open and close the panel.
        open: Whether a collapsible panel is first drawn open. A panel holding
            an error is drawn open whatever this says.

    Raises:
        ValueError: ``open`` is true for a panel that is not collapsible, or a
            collapsible panel has no legend to open it by.
    """

    css_id = ""
    css_class = ""
    flat_attrs = ""
    description = ""

    def __init__(
        self,
        *,
        legend: str = "",
        collapsible: bool = False,
        open: bool = False,  # noqa: A002 - named as <details> names it
    ) -> None:
        if open and not collapsible:
            raise ValueError("Only a collapsible panel can be drawn open")
        if collapsible and not legend:
            raise ValueError("A collapsible panel needs a legend to open it by")
        self.legend = legend
        self.collapsible = collapsible
        self.open = open

    def draw(self, context: Context, drawn: str, panel_id: str, in_error: bool) -> str:
        """Draw what the panel holds inside it, as a fieldset is drawn.

        The legend is rendered against the context as it stands, so the caller
        pushes the names the legend may use before calling. A panel holding an
        error is drawn open, with the fieldset's error mark.

        Args:
            context: The template context.
            drawn: What the panel holds, already drawn.
            panel_id: The id the panel's ids start with.
            in_error: Whether what the panel holds has an error.

        Returns:
            The panel's markup.
        """
        return draw_fieldset(
            "daisyui/layout/fieldset.html",
            context,
            self,
            render_legend(self, context),
            SafeString(drawn),
            panel_id,
            in_error,
        )


class StackedForms(FormsetPanel):
    """Each form of a stacked formset as a panel, stated as ``FormChoices(forms=...)``.

    The legend is rendered with two names added: ``number``, the form's
    position counting from one, and ``form``, the form.
    """


class TablePanel(FormsetPanel):
    """The panel a formset's table is drawn in, stated as ``FormChoices(table=...)``.

    Every form stays one row of the table, so it is the whole table that takes
    a legend and collapses. The legend is rendered with ``formset`` added. The
    panel carries ``min-w-0``, so the table can still scroll sideways inside it.
    """

    css_class = "min-w-0"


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

        Returns:
            A list of dicts, each with ``form`` and ``cells``.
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
