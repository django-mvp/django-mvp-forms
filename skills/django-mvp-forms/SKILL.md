---
name: django-mvp-forms
description: >-
  Draw Django forms as daisyUI with django-mvp-forms, the daisyUI template pack for
  django-crispy-forms. Use when rendering a form or formset with crispy-forms in a daisyUI or
  django-mvp project, choosing a size, colour, variant, floating label, toggle or rating for
  fields, laying a form out with tabs, accordions, joined groups or toolbars, using the package's
  widgets (Tom Select, masks, partial dates, coordinates, card and pill choices), or replacing one
  of the pack's templates.
---

# django-mvp-forms

django-mvp-forms is a template pack for django-crispy-forms, named `daisyui`. crispy-forms decides
what a form is made of and where each part goes; the pack decides the markup, and draws every
field, layout object and formset as daisyUI. The package also ships widgets and fields that need
daisyUI to look right. It has no models, URLs or migrations, and it does not depend on django-mvp.

This file is a map over the package's documentation. Open the page for the task in hand rather
than reading everything. The pages live at
`https://github.com/django-mvp/django-mvp-forms/blob/main/docs/`.

In a django-mvp project, the form views, formset row handling and page templates belong to
django-mvp: use the `django-mvp` skill for those. This skill covers how the form itself is drawn.

## Critical decisions

| Concern | Correct | Wrong, or a trap |
|---|---|---|
| Selecting the pack | `CRISPY_TEMPLATE_PACK = "daisyui"` and `CRISPY_ALLOWED_TEMPLATE_PACKS = ["daisyui"]` | `"daisyUI"` or any other case (`manage.py check` warns, `mvp_forms.W002`); leaving out the allowed list, which breaks `{% crispy form "daisyui" %}` |
| Apps | `"crispy_forms"` and `"mvp_forms"` in `INSTALLED_APPS` | a replacement template in an app listed after `mvp_forms`, which is never used |
| Size, colour and variant | a `FormChoices` set on the helper instance: `self.helper.daisyui = FormChoices(size="sm", color="primary")` | classes written on widgets; `daisyui` as a class attribute of a `FormHelper` subclass, which crispy-forms does not pass to every template |
| One field's own choice | `FormChoices(fields={"notes": Choice(color=None)})`, or `Choice("notes", ...)` in a layout | a second helper; `None` is not "inherit" (it is the pack's plain drawing), `INHERIT` is |
| Names | daisyUI's own: sizes `xs`–`xl`, colours `neutral` `primary` `secondary` `accent` `info` `success` `warning` `error`, the keyword spelt `color` | any other name raises `InvalidChoice` when the form is drawn; it is never written as a class that does nothing |
| Button colour and variant | `button_color` and `button_variant` on `FormChoices` | expecting `color` or `variant` to reach buttons: they never do. `size` does reach buttons |
| A boolean drawn as a toggle, or a rating or range | `Choice(drawing=...)` on the field | a custom widget or template |
| Tabs, accordions, modals and fieldsets | the classes in `mvp_forms.layout` (`TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal`, `Fieldset`) | crispy-forms' bootstrap layout objects, or hand-written daisyUI markup in an `HTML` object |
| Imports | modifiers from `mvp_forms.modifiers`, layout objects from `mvp_forms.layout`, formset panels from `mvp_forms.formsets`, widgets from `mvp_forms.widgets` | `mvp_forms.choices`, the old home, which warns and will go |
| Widget scripts and styles | render `{{ form.media }}` on the page | adding a CDN tag for Tom Select or the mask script: the package ships both and names them in the widget's media |
| daisyUI itself | the host project loads daisyUI 5. A project with its own Tailwind build imports the package's `tailwind/index.css` so the build keeps the pack's classes; a django-mvp project gets this through django-mvp's build | assuming the package ships daisyUI |

## Where to look

| Open | When you are |
|---|---|
| [`tutorial/getting-started.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/tutorial/getting-started.md) | Installing the package and drawing a first form |
| [`topics/how-it-fits-with-django-mvp.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/topics/how-it-fits-with-django-mvp.md) | Working out whether something belongs to django-mvp, crispy-forms or this package |
| [`reference/index.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/reference/index.md) | Checking a setting, a system check, an extra, a template tag or any public name |
| [`developer/template-pack.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/template-pack.md) | Asking what markup a field, label, help text or error is drawn as |
| [`developer/size-colour-and-variant.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/size-colour-and-variant.md) | Stating a size, colour or variant for a form |
| [`developer/one-fields-own-choice.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/one-fields-own-choice.md) | Giving one field, or one part of a layout, a choice of its own |
| [`developer/buttons.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/buttons.md) | Styling submit, reset and other buttons |
| [`developer/floating-labels.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/floating-labels.md) | Drawing labels inside their fields |
| [`developer/checkbox-toggle-and-switch.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/checkbox-toggle-and-switch.md), [`developer/rating-and-range.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/rating-and-range.md) | Drawing a boolean as a toggle, or a number as a rating or a range |
| [`developer/layout-objects.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects.md) | Tabs, accordions, modals, alerts, fieldsets, form text and toolbar rows |
| [`developer/layout-objects-that-decorate-a-field.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects-that-decorate-a-field.md) | Joined groups (`Join`), prepended text, inline radios and checkboxes, uneditable fields |
| [`developer/formsets.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/formsets.md) | Drawing a formset stacked or as a table |
| [`developer/choice-widgets.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/choice-widgets.md) | Choices drawn as cards, pills, chips or a scale |
| [`developer/tom-select-widgets.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md) | A searchable select |
| [`developer/input-masks.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/input-masks.md), [`developer/partial-dates.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/partial-dates.md), [`developer/coordinates.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/coordinates.md), [`developer/range-inputs.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/range-inputs.md) | Masked input, dates known to the year or month, latitude and longitude, date ranges |
| [`developer/characters-left.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/characters-left.md), [`developer/image-input.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/image-input.md) | A character count under a text field, or an image upload with a preview |
| [`developer/django-tomselect.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-tomselect.md), [`developer/django-countries.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-countries.md), [`developer/django-pint.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-pint.md), [`developer/django-timezone-field.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-timezone-field.md), [`developer/django-controlled-vocabularies.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-controlled-vocabularies.md) | Fields and widgets from those packages |
| [`developer/disabled-and-read-only-fields.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/disabled-and-read-only-fields.md) | A field that cannot be changed |
| [`developer/replacing-one-template.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/replacing-one-template.md) | Changing what the pack draws for one part, everywhere in the project |
| [`developer/what-is-refused-and-what-is-passed-over.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/what-is-refused-and-what-is-passed-over.md) | A form raises `InvalidChoice`, `InvalidMember`, `UnknownField` or `TypeError` |
| [`developer/themes.md`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/themes.md) | Checking contrast under a daisyUI theme |

## Quickstart

```python
# settings.py
INSTALLED_APPS = [
    # ...
    "crispy_forms",
    "mvp_forms",
]
CRISPY_ALLOWED_TEMPLATE_PACKS = ["daisyui"]
CRISPY_TEMPLATE_PACK = "daisyui"
```

```python
# forms.py
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms
from mvp_forms.layout import Tab, TabHolder
from mvp_forms.modifiers import Choice, FormChoices


class ProfileForm(forms.Form):
    name = forms.CharField()
    bio = forms.CharField(widget=forms.Textarea, required=False)
    newsletter = forms.BooleanField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(size="sm", color="primary", button_color="primary")
        self.helper.layout = Layout(
            TabHolder(
                Tab("About you", "name", "bio"),
                Tab("Email", Choice("newsletter", drawing="toggle")),
            ),
        )
        self.helper.add_input(Submit("save", "Save"))
```

```django
{% load crispy_forms_tags %}
{{ form.media }}
{% crispy form %}
```

`{{ form|crispy }}` draws the fields with no `<form>` element and no buttons.
`{% crispy form %}` follows the helper: its layout, its inputs and its `<form>` element.

## Rules that are easy to get wrong

- **A bad choice is an error, not a no-op.** `InvalidChoice` is raised when the form is drawn, with
  `kind`, `value`, `allowed` and, for a field or button, `target`. A form-wide choice that a kind
  of input has no modifier for (`variant="ghost"` on a checkbox) is passed over. The same choice
  stated on that field by name raises.
- **`helper.daisyui` must be a `FormChoices`.** `None` or anything else raises `TypeError`. Leave
  the attribute off to state nothing.
- **A field in error shows only the error colour.** The chosen colour is dropped for it; its size
  and variant stay.
- **Five templates are cached.** After adding or editing a replacement for `daisyui/field.html`,
  `uni_form.html`, `uni_formset.html`, `whole_uni_form.html` or `whole_uni_formset.html`,
  restart the development server.
- **Widget templates are found by the form renderer, not by `TEMPLATES`.** A replacement under
  `daisyui/widgets/` or `mvp_forms/widgets/` goes in an app listed before `mvp_forms`, unless the
  project's form renderer reads `TEMPLATES`.
- **Only `daisyui_field` and `daisyui_button` are public tags** in `{% load daisyui %}`. Every
  other tag and filter there can change in any release.
