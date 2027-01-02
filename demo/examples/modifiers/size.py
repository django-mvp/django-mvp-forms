"""A size for the whole form, and a different one for one field."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit

from demo.examples.modifiers.base import AccountForm
from mvp_forms.layout import StrictButton
from mvp_forms.modifiers import Choice, FormChoices


class SmallForm(AccountForm):
    """Every input and button small, except the notes and the preview button."""

    def __init__(self, *args, **kwargs):
        """State the form's size, and the field and the button that differ."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(
            size="sm",
            fields={"notes": Choice(size="lg")},
        )
        self.helper.layout = Layout(
            *self.fields,
            # A button takes a size of its own in a Choice around it.
            Choice(StrictButton("Preview", type="button"), size="lg"),
        )
        self.helper.add_input(Submit("submit", "Save"))
