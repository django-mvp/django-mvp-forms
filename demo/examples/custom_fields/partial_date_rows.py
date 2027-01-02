"""Partial dates holding initial values, in a formset whose rows can be added and in a modal."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms
from django.forms import formset_factory

from mvp_forms.fields import PartialDateField
from mvp_forms.layout import Modal
from mvp_forms.widgets import PartialDateInput, PartialDateMaskInput

DIALOG_ID = "dates-dialog"


class VisitLineForm(forms.Form):
    """One visit, known to the year, the month or the day."""

    visited = PartialDateField(widget=PartialDateInput)


VisitLineFormSet = formset_factory(VisitLineForm, extra=1)
VISITS = [{"visited": "2019"}, {"visited": "2020-06"}, {"visited": "2021-09-14"}]


class DatesModalForm(forms.Form):
    """Two partial dates in a modal, each starting with a value."""

    name = forms.CharField(required=False)
    collected = PartialDateField(initial="2019-06", widget=PartialDateInput)
    published = PartialDateField(
        initial="2021", widget=PartialDateMaskInput, required=False
    )

    def __init__(self, *args, **kwargs):
        """Put the dates in a modal."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.layout = Layout(
            "name",
            Modal("collected", "published", css_id=DIALOG_ID, title="Dates"),
        )
        self.helper.add_input(Submit("submit", "Save"))
