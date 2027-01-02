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

### Image input

`ImageInput` draws an image field with its image. The stored image is a thumbnail, and a file the person chooses takes its place before the form is sent. It is chosen by name: the pack draws an `ImageField` with a plain clearable file input unless the field is given this widget, and a `FileField` always keeps that input.

This is the public surface:

- `mvp_forms.widgets.ImageInput`
- the template `mvp_forms/widgets/image.html` and the script `mvp_forms/image-input.js`

```python
from django import forms

from mvp_forms.widgets import ImageInput

from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["photo", "banner"]
        widgets = {
            "photo": ImageInput(show_input=False, aspect_ratio=1, mask="circle"),
            "banner": ImageInput(aspect_ratio=3, horizontal=True),
        }
```

#### Options

`ImageInput(attrs=None, *, aspect_ratio=None, height=6, mask=None, show_input=True, show_file_name=False, horizontal=False, align="middle")`. Every option is keyword-only, and a value an option cannot take raises a `ValueError` that names it when the widget is made.

| Option | Takes | What it does |
|---|---|---|
| `aspect_ratio` | a number above zero, such as `1`, `3` or `16 / 9` | The thumbnail's width over its height. The image fills it, cropped as the site would show it. With none the thumbnail is square and the whole image is shown inside it, never enlarged past its own size. |
| `height` | a number above zero | The thumbnail's height in rem. |
| `mask` | the name of a daisyUI mask, such as `"squircle"`, `"circle"` or `"hexagon"` | Adds the classes `mask` and `mask-<name>` to the thumbnail, which drops its border. |
| `show_input` | `True` or `False` | `False` leaves the file input out of sight: the thumbnail is a button, named for the field, that opens the file picker. An empty one reads "Add image", and a stored image shows "Change image" over it while the pointer or the focus is on it. |
| `show_file_name` | `True` or `False` | `True` shows the stored file's name, without the folders it is stored in, as a link to the file. |
| `horizontal` | `True` or `False` | `True` sets the thumbnail beside the input where there is room, and the input under it where there is not. With `False` the thumbnail is always above. |
| `align` | `"top"`, `"middle"` or `"bottom"` | Where the input and its controls sit beside a horizontal thumbnail. |

`height` and `aspect_ratio` are written on the thumbnail as `data-height` and `data-ratio`, and `mvp_forms/image-input.js` sets `height: calc(<height> * 1rem)` and `aspect-ratio: calc(<aspect_ratio>)` on it when the page loads, so the page holds no `style` attribute that a strict Content Security Policy blocks. The browser works out the width from the two. No class has to exist in your stylesheet for any size or shape. Until the script has run, and always on a page without it, the thumbnail has no set size.

The mask classes daisyUI has today are written out in `mvp_forms/widgets/image.py`, so a Tailwind build that imports the package's source file, as [Installation](https://github.com/django-mvp/django-mvp-forms#installation) describes, finds them. A name daisyUI adds later is drawn the same way, and works once your stylesheet has its class.

#### What the person sees

- The stored image, with the field's label as its alternative text. A field holding nothing shows a placeholder, and a stored file that will not load is shown as missing rather than as a broken image.
- An optional field holding an image keeps the removal checkbox of a clearable file input, labelled "Remove image", which takes the size and colour stated for the form. A required field has none.
- Choosing an image shows it in the thumbnail and offers "Revert changes", which puts the stored image back and empties the input. A file that is not an image is not previewed, and the person is told it cannot be shown as one. The field still validates what is sent.
- Ticking "Remove image" drops a chosen file and fades the thumbnail. Choosing a file unticks it, since Django refuses a form that asks for both.
- While a change waits, a line under the input says the form must be saved for it to take effect. It is announced politely to assistive technology.
- An error on the field marks the file input invalid, as for any file input. With `show_input=False` the thumbnail's border takes the error colour instead.

#### What the image-input script does

`mvp_forms/image-input.js` comes with the form's media, with `mvp_forms/controls.js` before it, needs nothing else on the page and acts once however often the page includes it. It listens on the document, so an image input added later, by a formset or by htmx, is covered with nothing to call. Without it the stored image, the file input and the removal checkbox all work, and only the preview, the revert button, the status line and the thumbnail as a picker are missing.

### Characters left

`CharactersLeftInput` and `CharactersLeftTextarea` draw a field with a line under it that says how many characters are left before the field's limit. The line is shown from the start, follows every character typed, deleted, pasted or cut, and shows a value over its limit as a negative number, such as "-24 characters remaining", in the error colour. A developer turns it on by naming the widget. The widgets write a few `data-` attributes on the control, the script in their media draws the line, and the field validates and cleans as it did.

This is the public surface:

- `mvp_forms.widgets.CharactersLeftInput`, a text input
- `mvp_forms.widgets.CharactersLeftTextarea`, a textarea
- `mvp_forms.widgets.CharactersLeft`, the mixin both are built on, for a widget of your own
- the script `mvp_forms/characters-left.js`

```python
from django import forms

from mvp_forms.widgets import CharactersLeftInput, CharactersLeftTextarea


class PostForm(forms.Form):
    title = forms.CharField(max_length=80, widget=CharactersLeftInput)
    summary = forms.CharField(
        max_length=300, widget=CharactersLeftTextarea(show_from=40)
    )
```

A subclass of either widget, or a widget of your own that lists `CharactersLeft` before its Django base, shows the line as its parent does.

#### The limit

The limit is the field's `max_length`, which Django writes on the control as `maxlength`. Nothing else sets it, so the line can never promise more than the field accepts. Stating `maxlength` in the widget's `attrs` raises a `ValueError` when the widget is made, and a field with no `max_length` raises a `ValueError` naming the field when the form is drawn.

#### Where the line appears

`CharactersLeftInput(attrs=None, *, show_from=None)` and `CharactersLeftTextarea(attrs=None, *, show_from=None)`. `show_from` is the number of characters left at which the line appears. Without it the line is shown from the start. A value that is not a whole number above zero raises a `ValueError` naming `show_from`.

The widget writes one phrase for each count from zero up to the smaller of the limit and 199, so that each is translated with the plural forms of the language the page is drawn in. The script says a larger count with the phrase for 100 plus the count's last two digits, which takes the same plural form in every language. The phrases are the package's, in its catalogue, and a project changes them through its own translation catalogue. There is no setting for other words.

#### What the person sees

- A value drawn close to its limit shows the line before anything is typed.
- A value longer than its limit shows how far over it is, with a minus before the number and in the error colour. Nothing cuts it, and the field's own validation refuses it when it is submitted.
- A control that is disabled or read-only is counted like any other: with `show_from`, its line shows only when its value is already within that many characters of the limit, or over it.
- The line is drawn from daisyUI's own classes, as the field's help text is, and needs no stylesheet.

#### Line breaks in a textarea

The browser counts a line break in a textarea as one character, and a form submits it as two, so a text that fills the box could be refused after it is sent. `CharactersLeftTextarea`, and a textarea of your own built on `CharactersLeft`, reads every submitted `\r\n` and `\r` as `\n`, so the browser, the line and the field count alike, and the cleaned value holds `\n`. A value stored with `\r\n` reads as changed until it is saved once.

The line counts as the browser's `maxlength` counts, in UTF-16 code units, so a character such as an emoji counts as two. That is never fewer than the field's validation counts, so a text the line says fits is accepted.

#### What assistive technology hears

The line is hidden from assistive technology, and a separate polite status message carries the number. It is written when the line first appears from typing, a second after the person stops typing, and at once when no characters are left. It is never written for each key.

#### What the characters-left script does

`mvp_forms/characters-left.js` comes with the form's media, needs nothing else on the page and acts once however often the page includes it. It listens on the document, so a field added later, by a formset, a modal or htmx, is covered with nothing to call. A form that uses none of the widgets names no script. Without the script the field has its `maxlength`, the `data-` attributes and nothing else, so it still stops at its limit.

`{% crispy form %}` writes the form's media inside the form. `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write none, so render `{{ form.media }}` in the page template or load `{% static 'mvp_forms/controls.js' %}` and then `{% static 'mvp_forms/characters-left.js' %}` yourself.

#### What the characters-left line does not support

The line is for a text input and a textarea. The Tom Select widgets, the masked inputs, number inputs and every other widget do not offer it. The package's masked inputs fix what can be typed, and a Tom Select control's typing box only searches the field's choices.

### Range inputs

`RangeInput`, `DateRangeInput` and `DateTimeRangeInput` draw a low and a high end as one field: two number inputs, two `date` inputs or two `datetime-local` inputs. Either end may be left empty, so "at least 60" and "up to 2500" can both be written.

This is the public surface:

- `mvp_forms.widgets.RangeInput`, `mvp_forms.widgets.DateRangeInput` and `mvp_forms.widgets.DateTimeRangeInput`
- the template `mvp_forms/widgets/range.html`

Each is a `MultiWidget`. Give it to a field that takes a pair of values, such as django-filter's range filters:

```python
import django_filters

from mvp_forms.widgets import DateRangeInput, RangeInput


class SiteFilter(django_filters.FilterSet):
    depth = django_filters.RangeFilter(widget=RangeInput(compact=True))
    measured = django_filters.DateFromToRangeFilter(widget=DateRangeInput(joined=True))
```

The widget reads a pair, a `slice` as django-filter's range fields give it, or nothing, and sends the two ends back as `<name>_0` and `<name>_1` for the field to clean. A plain Django form takes it on a `MultiValueField` of two number or date fields. The package ships no such field.

#### Layouts

`RangeInput(attrs=None, *, joined=None, compact=None, separator=None)`, and the same for the other two. Every setting is keyword-only, and a value a setting cannot take raises a `ValueError` that names it when the widget is made.

| Setting | Takes | What it does |
|---|---|---|
| none | | Each end sits in its own daisyUI `input` frame, a `<label>` that shows the end's name before it: "Min" and "Max", or "From" and "To". The two sit side by side on a wide screen and one above the other on a narrow one. |
| `joined` | `True` or `False` | `True` draws the two frames as one daisyUI `join`, in one row at every width. On a narrow screen each end gets half the row, which can be too little to show a whole date. |
| `compact` | `True` or `False` | `True` draws both inputs in one `input` frame, with the separator between them and each end's name as its input's placeholder. It cannot be used with `joined`. |
| `separator` | text, or a lazy translation | The text between the ends of a compact range, an en dash by default. It is hidden from assistive technology. Given without `compact`, it raises. |

Through the pack the field is one fieldset whose legend is the label, with one help text and one set of errors. Each input is named by its end's name. Every frame takes the size, colour and variant stated for the form or the field, and the error state of a field in error, and both inputs are marked `aria-invalid`. In a form that draws no labels the field's label is shown in the first frame, and each end's name becomes its input's placeholder. Drawn without the pack, the frames carry no daisyUI class.

The widgets need no script and no stylesheet of the package's.

### Themes

The pack names only daisyUI's semantic colours, so a form follows whichever theme the host project chooses, and the pack sets none. Under each of the 35 themes built into daisyUI 5.8.3, light and dark, every piece of text the pack colours by its own choice can be read: labels, legends, help text, form text, muted or not, attached text, table headers, tabs and the alert that holds a form's errors. What is left is daisyUI's own drawing of a control, or a colour you chose for it.

The test suite draws every form state the pack has and calculates the contrast of each piece of text, and of each part of a control that shows what it is and what state it is in, against the surface directly behind it, from the colours daisyUI publishes for each theme. The standard is [WCAG 2.2](https://www.w3.org/TR/WCAG22/) level AA: 4.5 to 1 for text, and 3 to 1 for the part of a control that shows what it is or its state. Those parts are the border of an input, a select, a textarea and a file input, the border of a checkbox or radio that is off, a toggle that is off, the mark and fill of each when on, a rating's stars, lit and unlit, a range's track and thumb, the arrow of a select and of an accordion group, the bar under the chosen tab, and the dot that marks a tab or an accordion group holding an error. A button is held by its text alone. A field drawn with the ghost variant has no border by daisyUI's design, so none is measured for it.

An error message is drawn in the text colour, not in daisyUI's error colour, which falls short against the page under many themes. An invalid input is marked by its border, which takes the error colour, a tab or group holding one by a dot in the error colour, and the errors of a form as a whole are gathered in an alert at the top of it. The border of an invalid input is measured like any other and appears in the list below where it falls short.

The scale, pills, chips and cards are measured chosen and not chosen, in each colour. A chosen choice is filled in the colour you set, or in `primary` when you set none, and a chosen card's text is measured on the card's tint as well as on its plain surface. The text of a card's short line and description is drawn at 90% of the text colour and takes the full text colour once the card is chosen.

A disabled control is dimmed by daisyUI. Its own content, such as its text, border and mark, is measured and reported, and is never held to the standard. Its label and help text are held. daisyUI does not dim a disabled rating, but its stars are measured and not held in the same way.

A theme your project writes or alters is not measured: the suite reads the themes of the pinned daisyUI version and no others. The pack's own text is drawn in the theme's `base-content` on `base-100` and `base-200`, and in the error alert on its tinted fill, so a theme whose `base-content` reaches 4.5 to 1 on both reads the same. The borders, marks and buttons that take a colour of the theme, and a colour or variant you state with `FormChoices` or `Choice`, depend on that theme's own colours, and the list below shows which of daisyUI's colours fall short on `base-100` under the shipped themes.

Where daisyUI's own drawing, or a colour you chose for a control, falls short under a theme, no stock daisyUI class repairs it and the pack adds no style of its own. Each such pairing is listed here with the themes it falls short under, and the test suite fails when this list and what it measures differ.

<!-- known-exceptions:start -->
| Pairing | Seen on | Themes |
| --- | --- | --- |
| border, `accent` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `accent` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `accent` on `accent` at 10% over `base-100` | checkbox, radio | light, cupcake, emerald, retro, cyberpunk, valentine, pastel, fantasy, wireframe, black, luxury, cmyk, autumn, acid, lemonade, coffee, nord, abyss |
| border, `accent` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | light, cupcake, emerald, retro, cyberpunk, valentine, pastel, fantasy, wireframe, black, luxury, cmyk, autumn, acid, lemonade, coffee, nord, abyss |
| border, `base-content` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `base-content` at 20% on `base-100` | checkbox, file-input, input, radio, rating, select, textarea | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `base-content` at 20% on `base-200` | input | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `base-content` at 50% on `base-100` | toggle | emerald, retro, valentine, luxury, coffee, winter, nord, caramellatte, silk |
| border, `error` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `error` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `error` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | light, bumblebee, corporate, retro, cyberpunk, garden, lofi, pastel, business, lemonade, winter, caramellatte, silk |
| border, `error` on `base-200` | input | light, bumblebee, emerald, corporate, retro, cyberpunk, garden, lofi, pastel, fantasy, business, lemonade, winter, caramellatte, silk |
| border, `error` on `error` at 10% over `base-100` | checkbox, radio | light, bumblebee, emerald, corporate, retro, cyberpunk, garden, lofi, pastel, fantasy, business, lemonade, winter, caramellatte, silk |
| border, `info` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `info` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `info` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | light, cupcake, bumblebee, emerald, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, black, cmyk, autumn, lemonade, winter, nord, silk |
| border, `info` on `info` at 10% over `base-100` | checkbox, radio | light, cupcake, bumblebee, emerald, retro, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, black, cmyk, autumn, lemonade, winter, nord, silk |
| border, `neutral` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `neutral` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `neutral` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | dark, synthwave, halloween, forest, aqua, wireframe, black, luxury, dracula, business, night, coffee, dim, sunset, abyss |
| border, `neutral` on `neutral` at 10% over `base-100` | checkbox, radio | dark, synthwave, halloween, forest, aqua, wireframe, black, luxury, dracula, business, night, coffee, dim, sunset, abyss |
| border, `primary` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `primary` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `primary` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | cupcake, bumblebee, emerald, retro, cyberpunk, pastel, wireframe, black, cmyk, business, acid |
| border, `primary` on `primary` at 10% over `base-100` | checkbox, radio | cupcake, bumblebee, emerald, retro, cyberpunk, valentine, garden, pastel, wireframe, black, cmyk, business, acid |
| border, `secondary` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `secondary` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `secondary` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | cupcake, bumblebee, retro, cyberpunk, halloween, aqua, pastel, wireframe, black, luxury, acid, lemonade, coffee, nord |
| border, `secondary` on `secondary` at 10% over `base-100` | checkbox, radio | cupcake, bumblebee, retro, cyberpunk, halloween, aqua, pastel, wireframe, black, luxury, acid, lemonade, coffee, nord |
| border, `success` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `success` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `success` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | light, cupcake, bumblebee, cyberpunk, valentine, garden, lofi, pastel, acid, lemonade, winter, nord, silk |
| border, `success` on `success` at 10% over `base-100` | checkbox, radio | light, cupcake, bumblebee, emerald, corporate, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, autumn, acid, lemonade, winter, nord, silk |
| border, `warning` at 10% on `base-100` | range | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `warning` at 20% on `base-100` | rating | light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
| border, `warning` on `base-100` | checkbox, file-input, input, radio, select, textarea, toggle | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, lofi, pastel, fantasy, cmyk, autumn, acid, lemonade, winter, nord, caramellatte, silk |
| border, `warning` on `warning` at 10% over `base-100` | checkbox, radio | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, lofi, pastel, fantasy, cmyk, autumn, acid, lemonade, winter, nord, caramellatte, silk |
| button text, `accent-content` on `accent` | btn, file-input | corporate, retro, garden, pastel |
| button text, `accent` on 8% `accent` in `base-100` | btn | light, cupcake, emerald, corporate, retro, cyberpunk, valentine, garden, pastel, fantasy, wireframe, black, luxury, cmyk, autumn, acid, lemonade, coffee, winter, nord, abyss |
| button text, `accent` on `base-100` | btn | light, cupcake, emerald, corporate, retro, cyberpunk, valentine, garden, pastel, fantasy, wireframe, black, luxury, cmyk, autumn, acid, lemonade, coffee, winter, nord, abyss |
| button text, `error-content` on `error` | btn, file-input | cupcake, bumblebee, retro, valentine, pastel, autumn, business, caramellatte, abyss, silk |
| button text, `error` on 8% `error` in `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, dracula, cmyk, autumn, business, acid, lemonade, winter, nord, caramellatte, silk |
| button text, `error` on `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, cmyk, business, acid, lemonade, winter, nord, caramellatte, silk |
| button text, `info-content` on `info` | btn, file-input | bumblebee, corporate, retro, halloween, aqua, pastel |
| button text, `info` on 8% `info` in `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, halloween, garden, aqua, lofi, pastel, fantasy, black, cmyk, autumn, business, acid, lemonade, winter, nord, silk |
| button text, `info` on `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, halloween, garden, aqua, lofi, pastel, fantasy, black, cmyk, autumn, acid, lemonade, winter, nord, silk |
| button text, `neutral-content` on `neutral` | btn, file-input | pastel, autumn |
| button text, `neutral` on 9% `neutral` in `neutral-content` at 88% over `base-100` | btn | synthwave, pastel, autumn, sunset, caramellatte |
| button text, `neutral` on `base-100` | btn | dark, synthwave, halloween, forest, aqua, wireframe, black, luxury, dracula, autumn, business, night, coffee, dim, sunset, abyss |
| button text, `primary-content` on `primary` | btn, file-input | dark, corporate, valentine, garden, winter |
| button text, `primary` on 8% `primary` in `base-100` | btn | dark, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, pastel, wireframe, black, cmyk, business, acid, lemonade, winter, nord |
| button text, `primary` on `base-100` | btn | dark, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, pastel, wireframe, black, cmyk, business, acid, lemonade, nord |
| button text, `secondary-content` on `secondary` | btn, file-input | light, dark, bumblebee, emerald, valentine, aqua, pastel, fantasy |
| button text, `secondary` on 8% `secondary` in `base-100` | btn | light, dark, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, halloween, aqua, pastel, fantasy, wireframe, black, luxury, cmyk, autumn, business, acid, lemonade, coffee, nord |
| button text, `secondary` on `base-100` | btn | light, dark, cupcake, bumblebee, emerald, retro, cyberpunk, valentine, halloween, aqua, pastel, wireframe, black, luxury, cmyk, autumn, acid, lemonade, coffee, nord |
| button text, `success-content` on `success` | btn, file-input | corporate, pastel, black |
| button text, `success` on 8% `success` in `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, black, autumn, acid, lemonade, winter, nord, silk |
| button text, `success` on `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, black, autumn, acid, lemonade, winter, nord, silk |
| button text, `warning-content` on `warning` | btn, file-input | retro, pastel |
| button text, `warning` on 8% `warning` in `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, cmyk, autumn, acid, lemonade, winter, nord, caramellatte, silk |
| button text, `warning` on `base-100` | btn | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, cmyk, autumn, acid, lemonade, winter, nord, caramellatte, silk |
| mark, `accent` on `base-100` | btn, card, radio, range, rating, toggle | light, cupcake, emerald, retro, cyberpunk, valentine, pastel, fantasy, wireframe, black, luxury, cmyk, autumn, acid, lemonade, coffee, nord, abyss |
| mark, `error` on `base-100` | btn, card, radio, range, rating, status, toggle | light, bumblebee, corporate, retro, cyberpunk, garden, lofi, pastel, business, lemonade, winter, caramellatte, silk |
| mark, `error` on `base-200` | status | light, bumblebee, emerald, corporate, retro, cyberpunk, garden, lofi, pastel, fantasy, business, lemonade, winter, caramellatte, silk |
| mark, `info` on `base-100` | btn, card, radio, range, rating, toggle | light, cupcake, bumblebee, emerald, cyberpunk, valentine, garden, aqua, lofi, pastel, fantasy, black, cmyk, autumn, lemonade, winter, nord, silk |
| mark, `neutral` on `base-100` | btn, card, radio, range, rating, toggle | dark, synthwave, halloween, forest, aqua, wireframe, black, luxury, dracula, business, night, coffee, dim, sunset, abyss |
| mark, `primary` on `base-100` | btn, card, radio, range, rating, toggle | cupcake, bumblebee, emerald, retro, cyberpunk, pastel, wireframe, black, cmyk, business, acid |
| mark, `secondary` on `base-100` | btn, card, radio, range, rating, toggle | cupcake, bumblebee, retro, cyberpunk, halloween, aqua, pastel, wireframe, black, luxury, acid, lemonade, coffee, nord |
| mark, `success` on `base-100` | btn, card, radio, range, rating, toggle | light, cupcake, bumblebee, cyberpunk, valentine, garden, lofi, pastel, acid, lemonade, winter, nord, silk |
| mark, `warning` on `base-100` | btn, card, radio, range, rating, toggle | light, cupcake, bumblebee, emerald, corporate, retro, cyberpunk, valentine, garden, lofi, pastel, fantasy, cmyk, autumn, acid, lemonade, winter, nord, caramellatte, silk |
| placeholder, `base-content` at 50% on `base-100` | input, textarea | light, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk |
<!-- known-exceptions:end -->

To see where the pack stands, run `uv run python -m tools.legibility`: it prints this table as the check would write it, then the ratio of each disabled control's dimmed parts under every theme. When the check fails, repair the markup with a stock daisyUI class that passes under every theme, or, where no such class exists, paste the report's table between the two markers above.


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
