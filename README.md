# django-mvp-forms

[![Tests](https://github.com/django-mvp/django-mvp-forms/actions/workflows/tests.yml/badge.svg)](https://github.com/django-mvp/django-mvp-forms/actions/workflows/tests.yml)
[![Build](https://github.com/django-mvp/django-mvp-forms/actions/workflows/build.yml/badge.svg)](https://github.com/django-mvp/django-mvp-forms/actions/workflows/build.yml)
[![Publish](https://github.com/django-mvp/django-mvp-forms/actions/workflows/publish.yml/badge.svg)](https://github.com/django-mvp/django-mvp-forms/actions/workflows/publish.yml)
[![Coverage](https://codecov.io/gh/django-mvp/django-mvp-forms/branch/main/graph/badge.svg)](https://codecov.io/gh/django-mvp/django-mvp-forms)
[![PyPI](https://img.shields.io/pypi/v/django-mvp-forms)](https://pypi.org/project/django-mvp-forms/)
[![Development status](https://img.shields.io/pypi/status/django-mvp-forms)](https://pypi.org/project/django-mvp-forms/)
[![Python](https://img.shields.io/pypi/pyversions/django-mvp-forms)](https://pypi.org/project/django-mvp-forms/)
[![Django](https://img.shields.io/pypi/djversions/django-mvp-forms)](https://pypi.org/project/django-mvp-forms/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Licence](https://img.shields.io/github/license/django-mvp/django-mvp-forms)](https://github.com/django-mvp/django-mvp-forms/blob/main/LICENSE)

A daisyUI template pack for django-crispy-forms, with form fields and widgets for django-mvp projects.

> **Status: pre-release.** The template pack draws text-like fields, choices, booleans, file inputs and hidden inputs, every layout object django-crispy-forms ships, including the nine that decorate a field and `TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal` and `Alert`, and formsets drawn stacked or as a table, and it draws the select controls of django-tomselect and the fields of django-controlled-vocabularies, django-countries, django-pint and django-timezone-field. The versions of Django, django-crispy-forms and daisyUI it is tested with are in [Tested versions](https://github.com/django-mvp/django-mvp-forms#tested-versions).

## Why

[django-mvp](https://github.com/django-mvp/django-mvp) renders its pages with [daisyUI](https://daisyui.com), and its forms with [django-crispy-forms](https://github.com/django-crispy-forms/django-crispy-forms). That leaves a gap: a crispy template pack that produces daisyUI markup and covers everything crispy-forms can lay out.

Two packs exist. [crispy-tailwind](https://github.com/django-crispy-forms/crispy-tailwind) emits plain Tailwind utility classes, not daisyUI components, and has had no release since February 2024. [crispy-daisyui](https://github.com/fabge/crispy-daisyui) is a fork of it that its author describes as modified just enough for their own needs, with no test suite. Neither is a base we want django-mvp's form rendering to rest on, so this package provides a pack that is maintained alongside django-mvp and tested against the Django and daisyUI versions it supports.

## Scope & philosophy

The package covers how a form is drawn and what goes in it:

- a complete daisyUI template pack for django-crispy-forms, covering every layout object it ships
- formsets, drawn when one is handed to the pack
- form fields and widgets that have proved useful across django-mvp projects

It stays out of everything around the form. Form views, adding and removing formset rows, and form page templates belong to django-mvp. There are no models, no URLs and no migrations here.

The pack's templates are plain Django templates. They do not use [django-cotton](https://github.com/wrabit/django-cotton) or daisy-cotton, so the pack works in any daisyUI project, with or without django-mvp. For the same reason this package does not depend on django-mvp. The dependency runs the other way.

The package may also ship django-cotton components, for projects that have django-cotton installed. Cotton is never a dependency of the package and the package never imports it. Every feature stays usable without Cotton, through crispy-forms layout objects, and a component has no twin that works without it.

Fields and widgets are collected as real projects need them. They are not planned ahead and do not appear on the roadmap, so the set grows unevenly and that is intended. The package is complete without any of them, and each one has to fit the pack without changing what the pack promises.

Widgets from popular third-party Django packages may get templates here so they sit properly in a daisyUI form. Which packages are supported is the maintainers' call, and none of them becomes a dependency. A supported package whose controls are built by script, as django-tomselect's are, may also get one stylesheet, which the pack links after each such control it draws. The pack's own templates define no class and need no stylesheet, and there is never one stylesheet for several packages. The package also ships one script, for its input mask widgets, which a form names in its media. A project that uses none of those widgets never loads it, and the pack's own templates need no script.

When two reasonable designs conflict, stock daisyUI markup wins over custom styling, and matching crispy-forms' documented behaviour wins over inventing a new one.

## Installation

```bash
pip install django-mvp-forms
```

The `timezone` extra adds [django-timezone-field](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-timezone-field.md#django-timezone-field) at the release the package is tested against: `pip install "django-mvp-forms[timezone]"`. The `countries` extra adds django-countries, which `mvp_forms.countries` imports, at the release the package is tested against: `pip install "django-mvp-forms[countries]"`. The `tomselect` extra adds django-tomselect, which `mvp_forms.countries` imports for its autocomplete view: `pip install "django-mvp-forms[tomselect]"`. Importing `mvp_forms.countries` without django-countries raises an `ImportError` that names the extra to install. There is no extra for django-pint or django-controlled-vocabularies, because no module of the package imports them: the pack draws what their fields and widgets already produce, and your project installs them as it would anyway.

Then add it to `INSTALLED_APPS` alongside crispy-forms:

```python
INSTALLED_APPS = [
    # ...
    "crispy_forms",
    "mvp_forms",
]
```

The host project supplies daisyUI itself. The pack's templates are markup and need no stylesheet of ours, and the package ships scripts and stylesheets for its interactive widgets and layout objects, each of which comes with the media of the widget or layout object that needs it and is listed in [What the package loads](https://github.com/django-mvp/django-mvp-forms#what-the-package-loads). The classes of its own that a project may style are named `mvp-…` and listed in this README. Pages that draw these forms must load daisyUI 5. Its CDN build needs no build step, so daisyUI's own CDN install in the page's `<head>` is enough:

```html
<link href="https://cdn.jsdelivr.net/npm/daisyui@5" rel="stylesheet" type="text/css" />
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
```

A host project with its own Tailwind build has to make that build produce the classes the pack writes. Tailwind only generates a class it finds in the files it scans, and the package ships `mvp_forms/tailwind/index.css`, a Tailwind source file that scans the installed `mvp_forms` package for them. `MvpFormsConfig.tailwind_css` names it. There are two ways to use it:

- A project built with django-mvp names the package to django-mvp's `mvp_tailwind`, which finds the file through the app's `tailwind_css`.
- Any other project imports the file from its own Tailwind entry stylesheet, with the path from that stylesheet to the installed package. This command prints the path of the file in the environment it runs in:

```bash
python -c "import mvp_forms, pathlib; print(pathlib.Path(mvp_forms.__file__).parent / 'tailwind' / 'index.css')"
```

Write the path it prints, relative to the stylesheet, as the `@import`. For a virtualenv beside the stylesheet's folder, the output and the line look like this:

```css
@import "../.venv/lib/python3.13/site-packages/mvp_forms/tailwind/index.css";
```

The file lists classes and defines no rules of its own, and it carries no daisyUI or theme: your build supplies both.

## Tested versions

The test suite runs on Python 3.12, 3.13 and 3.14, Django 5.2, 6.0 and 6.1, django-crispy-forms 2.7 and daisyUI 5. The package's metadata names the oldest Django and django-crispy-forms it installs with, and sets no upper limit on either.

## Quickstart

Select the pack in your settings. `CRISPY_TEMPLATE_PACK` selects the pack. crispy-forms also checks `CRISPY_ALLOWED_TEMPLATE_PACKS` when a template names a pack, as in `{% crispy form "daisyui" %}`, so set both.

```python
CRISPY_ALLOWED_TEMPLATE_PACKS = ["daisyui"]
CRISPY_TEMPLATE_PACK = "daisyui"
```

Write a form as you always have, and a view that hands it to a template:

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

Draw it in a template of a page that loads daisyUI:

```django
{% load crispy_forms_tags %}
<!DOCTYPE html>
<html lang="en">
  <head>
    <link href="https://cdn.jsdelivr.net/npm/daisyui@5" rel="stylesheet" type="text/css" />
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
  </head>
  <body>
    <form method="post">
      {% csrf_token %}
      {{ form|crispy }}
      <button type="submit" class="btn btn-primary">Send</button>
    </form>
  </body>
</html>
```

If nothing is drawn, or crispy-forms raises a template error:

- `CRISPY_TEMPLATE_PACK` is `"daisyui"`, in lower case. `manage.py check` warns when the setting is missing or is a case variant of that name.
- `crispy_forms` and `mvp_forms` are both in `INSTALLED_APPS`.
- The page loads daisyUI 5, from the CDN build or from a Tailwind build that scans the package, as described above.

## What the package loads

Each file below comes with the media of the widget, or the template of the layout object, named beside it, and a page that draws none of them loads none. The package's scripts are deferred, and a widget with a script lists `mvp_forms/controls.js`, which they share, before its own script, so Django puts it on the page once and in front.

| File | Named by | What it does |
|---|---|---|
| `mvp_forms/controls.js` | every widget below that has a script | Starts each script on the elements it draws, on the page as it loads and as elements are added or removed, with one observer for them all |
| `mvp_forms/imask.js` | `PatternMaskInput`, `RegexMaskInput`, `NumberMaskInput`, `DynamicMaskInput`, `CoordinateMaskInput`, `PartialDateMaskInput`, `PointInput` | Hands each input's options to IMask, which the page loads |
| `mvp_forms/partial-date.js` | `PartialDateInput`, `PartialDateSelect` | Keeps a date's three parts in step |
| `mvp_forms/vendor/tom-select/tom-select.complete.min.js` and `mvp_forms/tomselect.js` | `TomSelect`, `TomSelectMultiple`, `TimeZoneSelect`, `CountrySelect`, `CountrySelectMultiple` | Tom Select's complete build, and the script that starts a control on each select |
| `mvp_forms/vendor/tom-select/tom-select.min.css` and `mvp_forms/tomselect.css` | the same widgets | Tom Select's own stylesheet, and the pack's, which is also linked after each django-tomselect control the pack draws |
| `mvp_forms/image-input.js` | `ImageInput` | Shows the chosen image, and sizes the thumbnail |
| `mvp_forms/characters-left.js` | `CharactersLeftInput`, `CharactersLeftTextarea` | Writes the characters-left line |
| `mvp_forms/choice-fold.js` | `ChipSelect`, `ChipSelectMultiple`, `CardSelect`, `CardSelectMultiple` | Folds a long list of choices behind a button |
| `mvp_forms/toolbar-dropdown.css` | `ToolbarDropdown` and `<c-toolbar-dropdown>` | Places the panel against its button, linked after the first dropdown a page draws and no other |
| `mvp_forms/toolbar-dropdown.js` | `ToolbarDropdown` and `<c-toolbar-dropdown>` | Sends the form when the panel closes after a change, and empties the panel on Clear, linked beside the stylesheet |
| `mvp_forms/dismiss.js` | `Modal`, and `Alert` with its dismiss button | Removes a dismissed alert, and closes a modal in a browser without the `command` attribute, linked after each one |

`{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write no media, so render `{{ form.media }}` in the page template. A page that loads one of these scripts itself, with `{% static %}`, loads `mvp_forms/controls.js` first. A script loaded without it writes one error to the browser's console and does nothing.

### Content Security Policy

The package asks little of a Content Security Policy:

- **Scripts** are files. `script-src 'self'`, with the origin that serves IMask where you use a mask, starts every widget, and no template writes an inline `<script>`.
- **Styles** are classes and a stylesheet each. No template writes a `style` attribute. The range input's proportions are Tailwind classes, the image input's script sets the thumbnail's size from the page's own script file, and a toolbar dropdown's panel is anchored by the popover itself. `style-src 'self'` is enough, and no widget needs `style-src-attr 'unsafe-inline'`.
- **Inline event handlers** are written by none of the package's templates. The modal's close button, the alert's dismiss button and a toolbar dropdown's panel, Clear and Apply are driven by `mvp_forms/dismiss.js` and `mvp_forms/toolbar-dropdown.js`, which the templates that need them link, so `script-src 'self'` keeps every one of them working.

The one inline handler left on a page the package draws is django-countries' own: `CountrySelectWidget` writes an `onchange` on its select that changes the flag beside it. Under a policy that forbids inline handlers the select still works and the flag stays as the page drew it.

The button that opens a modal in the example in the [Layout objects](docs/developer/layout-objects.md) guide is an inline handler of your page's own. Under a strict policy, write it as `<button type="button" commandfor="name-modal" command="show-modal">Edit name</button>`, or open the modal from a script file of your own.

## Public surface

Each module of the package lists in `__all__` the names the documentation describes, and those names are what a project may rely on across releases. A name a module defines and does not list is internal: any release may change it or remove it. A name `mvp_forms.widgets` imported from one of its modules before this list was written, such as `Check`, can still be imported from there. Every tag and filter of the `daisyui` tag library other than `daisyui_field` and `daisyui_button` is internal, whichever tags the pack adds.

Each part of the surface has a guide under [docs/developer](docs/developer):

- [The template pack `daisyui`](docs/developer/template-pack.md)
- [Disabled and read-only fields](docs/developer/disabled-and-read-only-fields.md)
- [Layout objects](docs/developer/layout-objects.md)
- [Layout objects that decorate a field](docs/developer/layout-objects-that-decorate-a-field.md)
- [Size, colour and variant](docs/developer/size-colour-and-variant.md)
- [One field's own choice](docs/developer/one-fields-own-choice.md)
- [Buttons](docs/developer/buttons.md)
- [Checkbox, toggle and switch](docs/developer/checkbox-toggle-and-switch.md)
- [Rating and range](docs/developer/rating-and-range.md)
- [Choice widgets](docs/developer/choice-widgets.md)
- [Floating labels](docs/developer/floating-labels.md)
- [What is refused and what is passed over](docs/developer/what-is-refused-and-what-is-passed-over.md)
- [Formsets](docs/developer/formsets.md)
- [Replacing one template](docs/developer/replacing-one-template.md)
- [django-tomselect](docs/developer/django-tomselect.md)
- [Tom Select widgets](docs/developer/tom-select-widgets.md)
- [django-controlled-vocabularies](docs/developer/django-controlled-vocabularies.md)
- [django-countries](docs/developer/django-countries.md)
- [django-pint](docs/developer/django-pint.md)
- [django-timezone-field](docs/developer/django-timezone-field.md)
- [Input masks](docs/developer/input-masks.md)
- [Partial dates](docs/developer/partial-dates.md)
- [Coordinates](docs/developer/coordinates.md)
- [Image input](docs/developer/image-input.md)
- [Characters left](docs/developer/characters-left.md)
- [Range inputs](docs/developer/range-inputs.md)
- [Themes](docs/developer/themes.md)

## Contributing

Standards for this repository live in
[CONSTITUTION.md](https://github.com/django-mvp/django-mvp-forms/blob/main/CONSTITUTION.md),
and the vocabulary to use in issues and commits lives in
[CONTEXT.md](https://github.com/django-mvp/django-mvp-forms/blob/main/CONTEXT.md).

```bash
uv sync
uv run pytest
uv run pre-commit install
```

The test that builds `mvp_forms/tailwind/index.css` with Tailwind installs Tailwind from npm into a temporary directory, so it needs Node and a network connection. It is skipped where `npm` is not installed.

### The daisyUI class lists

The suite checks every class the pack writes against the class lists in `tests/data/daisyui-classes-<version>.txt`, one for each daisyUI minor version it tests, and runs each comparison once for every list. To add or refresh one, run `uv run python -m tools.daisyui_classes 5.8`. It finds the newest patch release of that minor version, reads the stylesheet daisyUI publishes for it and writes the list, and it uses the network. When the newest list changes, also replace `tests/data/daisyui-themes.css` with the `themes.css` of the same patch release, which the legibility check reads.

### The demo project

`demo/` is a Django project on django-mvp's application shell, for looking at
this package in a browser while working on it. Its pages are written in Markdown
under `demo/docs/` and served by django-mvp-sphinx, so the pages are built before
the server starts:

```bash
uv run python manage.py migrate
uv run python manage.py seed_demo
uv run python manage.py build_docs
uv run python manage.py runserver
```

The demo has its own user model, `demo.User`, which stores each person's
preferences as django-mvp 0.40 requires. A `demo.sqlite3` made before that change
cannot be migrated to it, so delete the file and run the commands above again to
create it afresh.

The sidebar follows the package:

- **Crispy forms**: every field Django ships on one plain form, the fields the pack
  draws in a special way, the modifiers that change a field, the layout objects and
  formsets.
- **Custom fields** and **Custom widgets**: the fields and widgets this package
  ships.
- **Third-party support**: django-tomselect, django-controlled-vocabularies, django-countries, django-pint and django-timezone-field drawn by the pack.

Each page shows live examples: a running form in a frame beside the files that
make it. Every example is one Python file under `demo/examples/` and one route in
`demo/examples/urls.py`. Sending a form shows its errors, or says it was accepted.
Nothing is saved. The theme switch in the top bar changes the page and every
example on it.

## Changelog

See [CHANGELOG.md](https://github.com/django-mvp/django-mvp-forms/blob/main/CHANGELOG.md).

## License

MIT. See [LICENSE](https://github.com/django-mvp/django-mvp-forms/blob/main/LICENSE).
