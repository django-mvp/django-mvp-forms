"""The lines of an order, each drawn as a form under the last."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django import forms
from django.forms import BaseFormSet, formset_factory

ITEMS = [("", "---------"), ("pen", "Pen"), ("ink", "Ink"), ("paper", "Paper")]


class OrderLineForm(forms.Form):
    """One line of an order."""

    item = forms.ChoiceField(choices=ITEMS)
    quantity = forms.IntegerField(min_value=1, help_text="How many to order.")
    unit_price = forms.DecimalField(min_value=0, decimal_places=2)

    def clean(self):
        """Refuse paper in fewer than ten sheets, an error of the line as a whole."""
        cleaned = super().clean()
        quantity = cleaned.get("quantity")
        if cleaned.get("item") == "paper" and quantity is not None and quantity < 10:
            raise forms.ValidationError("Paper is sold ten sheets or more at a time.")
        return cleaned


class OrderLines(BaseFormSet):
    """The lines of one order, each item on one line only."""

    def clean(self):
        """Refuse an item ordered on two lines, an error of the whole order."""
        items = [
            form.cleaned_data.get("item")
            for form in self.forms
            if form.has_changed()
            and not self._should_delete_form(form)
            and hasattr(form, "cleaned_data")
        ]
        named = [item for item in items if item]
        if len(named) != len(set(named)):
            raise forms.ValidationError("Put each item on one line only.")


OrderLineFormSet = formset_factory(
    OrderLineForm, formset=OrderLines, extra=2, can_delete=True, can_order=True
)


def sent_with_every_error():
    """Return an order sent with a field error, a line error and an order error.

    The second line has no quantity, the third orders two sheets of paper, and
    pens are on two lines.
    """
    lines = [
        {"item": "pen", "quantity": "12", "unit_price": "1.20", "ORDER": "1"},
        {"item": "pen", "quantity": "", "unit_price": "1.20", "ORDER": "2"},
        {"item": "paper", "quantity": "2", "unit_price": "0.10", "ORDER": "3"},
    ]
    data = {
        "form-TOTAL_FORMS": str(len(lines)),
        "form-INITIAL_FORMS": "0",
        "form-MIN_NUM_FORMS": "0",
        "form-MAX_NUM_FORMS": "1000",
    }
    for index, line in enumerate(lines):
        for name, value in line.items():
            data[f"form-{index}-{name}"] = value
    return data


class OrderHelper(FormHelper):
    """Draws the formset stacked, which is the default, with one submit button."""

    def __init__(self, *args, **kwargs):
        """Add the button."""
        super().__init__(*args, **kwargs)
        self.attrs = {"novalidate": True}
        self.add_input(Submit("submit", "Place the order"))
