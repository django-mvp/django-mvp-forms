"""Joined groups in their states, sizes, colours and variants."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Field, Layout, Submit
from django import forms

from mvp_forms.layout import Join, StrictButton
from mvp_forms.modifiers import Choice

SIZES = ["xs", "sm", "md", "lg", "xl"]
COLOURS = ["neutral", "primary", "secondary", "accent", "info", "success"]
COLOURS += ["warning", "error"]
CODES = [("+49", "+49"), ("+44", "+44")]


class JoinedStatesForm(forms.Form):
    """A code and a number joined, once for each state, size, colour and variant.

    It opens as though sent with the first number empty, so that group shows
    its error.
    """

    def __init__(self, *args, **kwargs):
        """Build one joined group per state and choice."""
        super().__init__(*args, **kwargs)
        groups = []

        def group(key, label, choice=None, disabled=False, required=False):
            self.fields[f"{key}_code"] = forms.ChoiceField(
                choices=CODES, label="Code", disabled=disabled
            )
            self.fields[f"{key}_number"] = forms.CharField(
                label="Number", required=required, disabled=disabled
            )
            join = Join(
                f"{key}_code",
                Field(f"{key}_number"),
                StrictButton("Call", type="button"),
                label=label,
            )
            groups.append(Choice(join, **choice) if choice else join)

        group("required", "Required number, left empty", required=True)
        group("disabled", "Disabled", disabled=True)
        for size in SIZES:
            group(f"size_{size}", f"Size {size}", {"size": size})
        for colour in COLOURS:
            group(f"colour_{colour}", f"Colour {colour}", {"color": colour})
        group("ghost", "Variant ghost", {"variant": "ghost"})
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.layout = Layout(*groups)
        self.helper.add_input(Submit("submit", "Save"))
