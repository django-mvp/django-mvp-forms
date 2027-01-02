# django-timezone-field

[django-timezone-field](https://github.com/mfogel/django-timezone-field) gives a form `TimeZoneFormField`, a choice of every timezone Python's `zoneinfo` knows. The pack draws it as a daisyUI select, as it draws any select, but several hundred names in one plain list are hard to use. `mvp_forms.widgets.TimeZoneSelect` draws the field as a searchable [Tom Select control](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md#tom-select-widgets) with the timezones listed under their regions:

```python
from django import forms
from timezone_field import TimeZoneFormField

from mvp_forms.widgets import TimeZoneSelect


class MeetingForm(forms.Form):
    timezone = TimeZoneFormField(widget=TimeZoneSelect)
```

Install the package with the `timezone` extra, which names the release of django-timezone-field the widget is tested against:

```bash
pip install "django-mvp-forms[timezone]"
```

The field keeps its own choices, validation and cleaning, so the form receives a `zoneinfo.ZoneInfo` as it would with django-timezone-field's own select. The widget changes only how the options are drawn:

- Each option goes under a heading for the part of its name before the first slash, `Europe` for `Europe/Berlin` and `America` for `America/Argentina/Buenos_Aires`, with the regions in alphabetical order.
- A name with no region, such as `UTC`, goes under "Other", after every region. The heading is translatable.
- Each option keeps the label the field gave it, so `choices_display="WITH_GMT_OFFSET"` still shows each name with its offset from GMT, under its region.
- An empty choice, which a model form writes for an optional model field, stays first and outside every group.
- Choices already written in groups are drawn as they are.

`TimeZoneSelect` is a `TomSelect`, so it takes the same settings, such as `placeholder` and `clear_button`, and brings Tom Select with its media. Every option is written into the page, so no view or URL answers for them. For a model's `TimeZoneField`, name the widget in the model form's `Meta.widgets`.

No module of the package imports django-timezone-field. `TimeZoneSelect` draws any single choice field whose values are timezone names, and a project that has not installed django-timezone-field imports and uses the package as before.

The support is tested against django-timezone-field 7.2.2, which the development dependencies name as the least release. Which releases of django-timezone-field are supported is stated here.
