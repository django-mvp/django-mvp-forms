"""Every size, colour and variant, each on an input and on a button."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row
from django import forms

from mvp_forms.layout import StrictButton
from mvp_forms.modifiers import Choice

SIZES = ["xs", "sm", "md", "lg", "xl"]
COLOURS = ["neutral", "primary", "secondary", "accent", "info", "success"]
COLOURS += ["warning", "error"]
BUTTON_VARIANTS = ["outline", "soft", "dash", "ghost", "link"]


class EveryChoiceForm(forms.Form):
    """One text input for each choice, then a row of buttons with the same choices.

    ``kind`` is ``size``, ``color`` or ``variant``, and ``inputs`` and
    ``buttons`` list the names it takes on each.
    """

    kind = ""
    inputs: list[str] = []
    buttons: list[str] = []

    def __init__(self, *args, **kwargs):
        """Add one input per choice, and the buttons, each in a Choice of its own."""
        super().__init__(*args, **kwargs)
        for value in self.inputs:
            self.fields[value] = forms.CharField(
                label=f"{self.kind} {value}", required=False
            )
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            *[Choice(value, **{self.kind: value}) for value in self.inputs],
            Row(
                *[
                    Choice(StrictButton(value, type="button"), **{self.kind: value})
                    for value in self.buttons
                ],
                css_class="gap-2",
            ),
        )


class EverySizeForm(EveryChoiceForm):
    """Each of the five sizes, on an input and on a button."""

    kind = "size"
    inputs = SIZES
    buttons = SIZES


class EveryColourForm(EveryChoiceForm):
    """Each of the eight colours, on an input and on a button."""

    kind = "color"
    inputs = COLOURS
    buttons = COLOURS


class EveryVariantForm(EveryChoiceForm):
    """The input's one variant, and the five a button has."""

    kind = "variant"
    inputs = ["ghost"]
    buttons = BUTTON_VARIANTS
