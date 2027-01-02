# Getting started

This page takes a Django project to a form drawn as daisyUI.

## Install

```bash
pip install django-mvp-forms
```

Extras add the packages the pack draws fields for: `timezone`, `countries` and `tomselect`. For
example `pip install "django-mvp-forms[timezone]"`. The [reference](../reference/index.md#extras)
says what each is for.

## Add the app and select the pack

```python
INSTALLED_APPS = [
    # ...
    "crispy_forms",
    "mvp_forms",
]

CRISPY_ALLOWED_TEMPLATE_PACKS = ["daisyui"]
CRISPY_TEMPLATE_PACK = "daisyui"
```

The pack's name is `daisyui`, in lower case. `manage.py check` warns when
`CRISPY_TEMPLATE_PACK` is missing (`mvp_forms.W001`) or is a case variant (`mvp_forms.W002`).

## Load daisyUI

The package does not ship daisyUI. A page that draws these forms loads daisyUI 5. The CDN build
needs no build step:

```html
<link href="https://cdn.jsdelivr.net/npm/daisyui@5" rel="stylesheet" type="text/css" />
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
```

A project with its own Tailwind build imports the package's `tailwind/index.css` so that the build
finds the classes the pack writes. The steps are in the README's
[Installation](../../README.md#installation).

## Draw a form

Write a form as you always have:

```python
from django import forms
from django.shortcuts import render


class ContactForm(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)


def contact(request):
    form = ContactForm(request.POST or None)
    return render(request, "contact.html", {"form": form})
```

Draw it in the template:

```django
{% load crispy_forms_tags %}
<form method="post">
  {% csrf_token %}
  {{ form|crispy }}
  <button type="submit" class="btn btn-primary">Send</button>
</form>
```

Every field is drawn inside a daisyUI `fieldset`, with its label, input, help text and errors.
Render `{{ form.media }}` in the page as well: widgets that need a script or stylesheet name it
there, and a page that draws none of them loads none.

## If nothing is drawn

- `CRISPY_TEMPLATE_PACK` is `"daisyui"`.
- `crispy_forms` and `mvp_forms` are both in `INSTALLED_APPS`.
- The page loads daisyUI 5.

## Next

The guides in [docs/developer](../developer) cover layouts, sizes and colours, choice widgets,
formsets, input masks and the supported packages. The [README](../../README.md#public-surface)
lists them.
