"""A MultiField grouping three fields, and a form that carries a Hidden input."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Hidden, Layout, MultiField, Submit
from django import forms


class DeliveryForm(forms.Form):
    """Send it empty: each field in the group keeps its own label and error."""

    street = forms.CharField()
    town = forms.CharField()
    postcode = forms.CharField(help_text="Five digits.")
    notes = forms.CharField(widget=forms.Textarea(attrs={"rows": 2}), required=False)

    def __init__(self, *args, **kwargs):
        """Group the address, and carry which step of the order this is."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.layout = Layout(
            MultiField("Delivery address", "street", "town", "postcode"),
            "notes",
            # Drawn as <input type="hidden" name="step" value="delivery">, which
            # nobody sees. It is sent with the form as any input is.
            Hidden("step", "delivery"),
        )
        self.helper.add_input(Submit("submit", "Continue"))
