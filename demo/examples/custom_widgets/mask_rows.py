"""A masked field in a formset whose rows can be added, and one in a modal."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms
from django.forms import formset_factory

from mvp_forms.layout import Modal
from mvp_forms.widgets import PatternMaskInput

DIALOG_ID = "phone-dialog"


class PhoneLineForm(forms.Form):
    """One phone number in a list."""

    phone = forms.CharField(
        widget=PatternMaskInput("+{49} 000 0000000"),
        help_text="A row added with the button is masked too.",
    )


PhoneLineFormSet = formset_factory(PhoneLineForm, extra=1)


class PhoneModalForm(forms.Form):
    """A name on the page, and the phone number in a modal."""

    name = forms.CharField(required=False)
    phone = forms.CharField(
        widget=PatternMaskInput("+{49} 000 0000000"),
        help_text="Masked inside the modal as on the page.",
    )

    def __init__(self, *args, **kwargs):
        """Put the phone number in a modal."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.layout = Layout(
            "name", Modal("phone", css_id=DIALOG_ID, title="Phone")
        )
        self.helper.add_input(Submit("submit", "Save"))
