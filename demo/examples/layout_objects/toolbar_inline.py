"""A row of filters above a list.

Some filters sit behind dropdown buttons, and a select and a toggle are drawn in
the row itself.
"""

from crispy_forms.layout import Div, Field, Layout, Submit
from django import forms

from demo.examples.layout_objects.toolbar_dropdown import STATUSES, SiteToolbarForm
from mvp_forms.layout import ToolbarDropdown, ToolbarInline
from mvp_forms.modifiers import Choice


class SiteInlineForm(SiteToolbarForm):
    """The site filters, with the status and a toggle in the row."""

    status = forms.ChoiceField(choices=STATUSES, required=False)
    deep_only = forms.BooleanField(
        label="Deeper than 2 km",
        required=False,
        help_text="Only sites measured below 2000 m.",
    )

    def __init__(self, *args, **kwargs):
        """Draw the search, two dropdowns, then the status and the toggle inline."""
        super().__init__(*args, **kwargs)
        self.helper.layout = Layout(
            Div(
                Field("q", wrapper_class="!p-0 !m-0 grow"),
                Submit("search", "Search", css_class="btn-neutral"),
                css_class=(
                    "flex items-start gap-2 w-full md:w-auto md:flex-1 md:min-w-60"
                ),
            ),
            ToolbarDropdown("category"),
            ToolbarDropdown("country"),
            ToolbarInline("status", Choice("deep_only", drawing="toggle")),
        )
