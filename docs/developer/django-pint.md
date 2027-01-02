# django-pint

The pack draws the quantity fields of [django-pint](https://github.com/CarliJoy/django-pint): `QuantityFormField`, `IntegerQuantityFormField` and `DecimalQuantityFormField`. Each draws its number and its unit with one widget, a multi-widget of a number input and a select, and the pack draws the two as one daisyUI join. The number fills the row and the unit select is as wide as its longest unit. django-pint is not a dependency of the package and no module of the package imports it, so a project without it is drawn as before.

`{{ form|crispy }}` and `{% crispy form %}` need nothing from you for these fields. The size, the colour and the variant stated for the form or for the field reach both parts, and a field in error has `input-error` on the number and `select-error` on the unit. The form cleans to the same quantity as it does under any other pack.

```python
from django import forms
from quantityfield.fields import QuantityFormField


class SampleForm(forms.Form):
    weight = QuantityFormField(
        base_units="kilogram", unit_choices=["kilogram", "gram", "pound"]
    )
```

Each part is named by the field's label, so a screen reader reads the number and the unit both as "Weight". `MultiWidgetField` names each part, which is how a form names the unit:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, MultiWidgetField


class SampleForm(forms.Form):
    weight = QuantityFormField(
        base_units="kilogram", unit_choices=["kilogram", "gram", "pound"]
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            MultiWidgetField(
                "weight",
                attrs=({"aria-label": "Weight"}, {"aria-label": "Weight unit"}),
            ),
        )
```

The support is tested against django-pint 1.0.4, which the development dependencies name as the least release. Which releases of django-pint are supported is stated here.
