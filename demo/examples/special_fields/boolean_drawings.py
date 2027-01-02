"""A checkbox, a toggle and a switch, each in its states, sizes and colours."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms

from mvp_forms.modifiers import Choice, FormChoices

SIZES = ["xs", "sm", "md", "lg", "xl"]
COLOURS = ["neutral", "primary", "secondary", "accent", "info", "success"]
COLOURS += ["warning", "error"]


class DrawingForm(forms.Form):
    """One drawing of a boolean field in each state, size and colour.

    It opens as though sent with nothing ticked, so the required box shows its
    error. ``drawing`` is ``checkbox``, ``toggle`` or ``switch``.
    """

    drawing = "checkbox"

    def __init__(self, *args, **kwargs):
        """Build one field per state, size and colour, each with its own choice."""
        super().__init__(*args, **kwargs)
        stated = {}
        # A checkbox is what a boolean field is drawn as when nothing is stated.
        drawing = {} if self.drawing == "checkbox" else {"drawing": self.drawing}

        def field(name, label, choice=None, **options):
            options.setdefault("required", False)
            self.fields[name] = forms.BooleanField(label=label, **options)
            stated[name] = Choice(**drawing, **(choice or {}))

        field("off", "Not ticked")
        field("on", "Ticked", initial=True)
        field("disabled", "Disabled", disabled=True)
        field("disabled_on", "Disabled and ticked", disabled=True, initial=True)
        field("required", "Required, left unticked", required=True)
        for size in SIZES:
            field(f"size_{size}", f"Size {size}", {"size": size}, initial=True)
        for colour in COLOURS:
            field(
                f"colour_{colour}", f"Colour {colour}", {"color": colour}, initial=True
            )
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.daisyui = FormChoices(fields=stated)
        self.helper.layout = Layout(*self.fields)
        self.helper.add_input(Submit("submit", "Save"))


class CheckboxStatesForm(DrawingForm):
    """The checkbox, in its states, sizes and colours."""

    drawing = "checkbox"


class ToggleStatesForm(DrawingForm):
    """The toggle, in its states, sizes and colours."""

    drawing = "toggle"


class SwitchStatesForm(DrawingForm):
    """The switch, in its states, sizes and colours."""

    drawing = "switch"
