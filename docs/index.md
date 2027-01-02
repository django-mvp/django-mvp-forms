# django-mvp-forms

django-mvp-forms is a [daisyUI](https://daisyui.com) template pack for
[django-crispy-forms](https://github.com/django-crispy-forms/django-crispy-forms), with form fields
and widgets for [django-mvp](https://github.com/django-mvp/django-mvp) projects. Select the pack
and every form a project draws with `{{ form|crispy }}` or `{% crispy form %}` comes out as daisyUI
markup: text inputs, choices, booleans, file inputs, every layout object crispy-forms ships, and
formsets drawn stacked or as a table. The package also draws the fields of django-tomselect,
django-controlled-vocabularies, django-countries, django-pint and django-timezone-field, and adds
widgets of its own.

## Guides

| Guide | What it covers |
| --- | --- |
| [Getting started](tutorial/getting-started.md) | Installing the package, selecting the pack and drawing a first form |
| [How the package fits with django-mvp](topics/how-it-fits-with-django-mvp.md) | What django-mvp, crispy-forms and this package each do |
| [Reference](reference/index.md) | Settings, system checks, template tags, extras and every public name |

One guide covers each feature. They are listed in the [README](../README.md#public-surface) and
live in [developer](developer).

## Status

The package is in alpha. The versions of Python, Django, django-crispy-forms and daisyUI it is
tested with are in the README's [Tested versions](../README.md#tested-versions), and the changes
between releases are in the [changelog](../CHANGELOG.md).
