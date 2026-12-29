"""How a formset is laid out: its panels, and its forms as the rows of a table."""

from typing import Any

from django.forms.boundfield import BoundField
from django.forms.formsets import BaseFormSet
from django.template import Context, Template
from django.template.loader import render_to_string
from django.utils.safestring import SafeString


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
        legend = Template(self.legend).render(context) if self.legend else ""
        return render_to_string(
            "daisyui/layout/fieldset.html",
            {
                "fieldset": self,
                "legend": SafeString(legend),
                "fields": SafeString(drawn),
                "fieldset_id": panel_id,
                "fieldset_in_error": in_error,
                "fieldset_open": self.open or in_error,
            },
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
