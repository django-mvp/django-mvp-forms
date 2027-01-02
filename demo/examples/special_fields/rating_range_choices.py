"""A rating and a range, each with help text, in every size and colour."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms

from mvp_forms.modifiers import Choice, FormChoices

SIZES = ["xs", "sm", "md", "lg", "xl"]
COLOURS = ["neutral", "primary", "secondary", "accent", "info", "success"]
COLOURS += ["warning", "error"]
STARS = [(count, f"{count} stars") for count in range(1, 6)]


class RatingChoicesForm(forms.Form):
    """A rating in each size and colour, each with help text."""

    drawing = "rating"

    def make(self, name, label, help_text):
        """Return the field the drawing is stated on."""
        return forms.ChoiceField(
            choices=STARS, label=label, help_text=help_text, required=False, initial=3
        )

    def __init__(self, *args, **kwargs):
        """Build one field per size and colour, each stating the drawing."""
        super().__init__(*args, **kwargs)
        stated = {}
        for size in SIZES:
            name = f"size_{size}"
            self.fields[name] = self.make(
                name, f"Size {size}", f"Drawn at size {size}."
            )
            stated[name] = Choice(drawing=self.drawing, size=size)
        for colour in COLOURS:
            name = f"colour_{colour}"
            self.fields[name] = self.make(
                name, f"Colour {colour}", f"Drawn in the {colour} colour."
            )
            stated[name] = Choice(drawing=self.drawing, color=colour)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.daisyui = FormChoices(fields=stated)
        self.helper.layout = Layout(*self.fields)
        self.helper.add_input(Submit("submit", "Send"))


class RangeChoicesForm(RatingChoicesForm):
    """A range in each size and colour, each with help text."""

    drawing = "range"

    def make(self, name, label, help_text):
        """Return the field the drawing is stated on."""
        return forms.IntegerField(
            min_value=0,
            max_value=100,
            step_size=5,
            initial=50,
            label=label,
            help_text=help_text,
            required=False,
        )
