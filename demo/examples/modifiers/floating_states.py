"""Floating labels in their states, sizes, colours and variant."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms

from mvp_forms.modifiers import Choice, FormChoices

SIZES = ["xs", "sm", "md", "lg", "xl"]
COLOURS = ["neutral", "primary", "secondary", "accent", "info", "success"]
COLOURS += ["warning", "error"]


class FloatingStatesForm(forms.Form):
    """Every label floats. It opens as though sent with the required field empty."""

    def __init__(self, *args, **kwargs):
        """Build one field per state, size, colour and the variant."""
        super().__init__(*args, **kwargs)
        stated = {}

        def field(name, label, choice=None, **options):
            options.setdefault("required", False)
            self.fields[name] = forms.CharField(label=label, **options)
            if choice:
                stated[name] = Choice(**choice)

        field("empty", "Empty")
        field("filled", "Filled", initial="Some text")
        field("help", "With help text", help_text="The help text sits under it.")
        field("disabled", "Disabled", disabled=True, initial="Cannot change")
        field("required", "Required, left empty", required=True)
        field("select_floating", "A select", widget=forms.Select(choices=[("a", "A")]))
        for size in SIZES:
            field(f"size_{size}", f"Size {size}", {"size": size})
        for colour in COLOURS:
            field(f"colour_{colour}", f"Colour {colour}", {"color": colour})
        field("ghost", "Variant ghost", {"variant": "ghost"})
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.daisyui = FormChoices(label="floating", fields=stated)
        self.helper.layout = Layout(*self.fields)
        self.helper.add_input(Submit("submit", "Save"))
