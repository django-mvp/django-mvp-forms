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

The `timezone` extra adds [django-timezone-field](https://github.com/django-mvp/django-mvp-forms#django-timezone-field) at the release the package is tested against: `pip install "django-mvp-forms[timezone]"`. The `countries` extra adds django-countries, which `mvp_forms.countries` imports, at the release the package is tested against: `pip install "django-mvp-forms[countries]"`. The `tomselect` extra adds django-tomselect, which `mvp_forms.countries` imports for its autocomplete view: `pip install "django-mvp-forms[tomselect]"`. Importing `mvp_forms.countries` without django-countries raises an `ImportError` that names the extra to install. There is no extra for django-pint or django-controlled-vocabularies, because no module of the package imports them: the pack draws what their fields and widgets already produce, and your project installs them as it would anyway.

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

The pack's templates are markup and load nothing. Each file below comes with the media of the widget or layout object named beside it, and a page that draws none of them loads none. The package's scripts are deferred, and a widget with a script lists `mvp_forms/controls.js`, which they share, before its own script, so Django puts it on the page once and in front.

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

`{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write no media, so render `{{ form.media }}` in the page template. A page that loads one of these scripts itself, with `{% static %}`, loads `mvp_forms/controls.js` first. A script loaded without it writes one error to the browser's console and does nothing.

### Content Security Policy

The package asks little of a Content Security Policy:

- **Scripts** are files. `script-src 'self'`, with the origin that serves IMask where you use a mask, starts every widget, and no template writes an inline `<script>`.
- **Styles** are classes and a stylesheet each. No template writes a `style` attribute. The range input's proportions are Tailwind classes, the image input's script sets the thumbnail's size from the page's own script file, and a toolbar dropdown's panel is anchored by the popover itself. `style-src 'self'` is enough, and no widget needs `style-src-attr 'unsafe-inline'`.
- **Inline event handlers** are the one thing a strict policy takes away. These six places write an `on…` attribute, and nothing else the package draws does:

| Where | Handlers | What a strict policy takes away |
|---|---|---|
| A `Modal`'s close button | `onclick` | The button does nothing. Escape still closes a modal your page opened, and a modal drawn open for an error has no other way to close |
| An `Alert`'s dismiss button | `onclick` | The button does nothing, and the alert stays where it is |
| A `ToolbarDropdown`'s panel | `onbeforetoggle`, and `onchange` with `apply_on_change` | Closing the panel after a change no longer sends the form, and a choice no longer sends it at once. Apply still sends the form |
| Its Clear button | `onpointerdown`, `onclick` | The button does nothing: it neither empties the panel's fields nor sends the form |
| Its Apply button | `onpointerdown`, `onclick` | The button still sends the form, but no longer acts as the pointer goes down |
| The flag of django-countries' `CountrySelectWidget` | `onchange`, written by django-countries | The flag stays as the page drew it |

The panel still opens and closes, and a tab, an accordion and everything else the pack draws work under any policy. To turn the handlers back on, allow them and nothing more with `script-src-attr 'unsafe-inline'`, or with `script-src-attr 'unsafe-hashes'` and the SHA-256 hash of each handler's text, which is the value of its attribute in `daisyui/layout/modal.html`, `daisyui/layout/alert.html` or `daisyui/layout/toolbar_dropdown.html` and has to be worked out again if a release changes it. Do not put `'unsafe-inline'` in `script-src` to get the same result: it also allows every inline `<script>` block on the page, which a strict policy exists to refuse.

A project that keeps its policy strict can draw the two buttons its own way (see [Replacing one template](https://github.com/django-mvp/django-mvp-forms#replacing-one-template)). A close button written as `<button type="button" class="btn daisyui-size" commandfor="{{ modal.css_id }}" command="close">` in your own `daisyui/layout/modal.html` closes the dialog with no script, in a browser that has the `command` and `commandfor` attributes, which Chrome, Firefox and Safari gained during 2025. `Alert(..., dismiss=False)` draws an alert with no button. The button that opens a modal in the example under "Container layout objects" is an inline handler too: write it as `<button type="button" commandfor="name-modal" command="show-modal">Edit name</button>`, or open the modal from a script file of your own.

## Public surface

Each module of the package lists in `__all__` the names this README documents, and those names are what a project may rely on across releases. A name a module defines and does not list is internal: any release may change it or remove it. A name `mvp_forms.widgets` imported from one of its modules before this list was written, such as `Check`, can still be imported from there. Every tag and filter of the `daisyui` tag library other than `daisyui_field` and `daisyui_button` is internal, whichever tags the pack adds.

### Template pack `daisyui`

Selected with the two settings above. Every field is drawn inside a daisyUI `fieldset`. A field of one input has a label and its input, except a single checkbox, whose label holds the checkbox and is tied to it by `for`. A field of several inputs that share one label, such as a radio group, a checkbox group or a date drawn as three selects, is drawn as a `<fieldset>` with a `<legend>`, which is described by the field's help text and errors, and which is named by an `aria-label` when the form draws no labels.

The pack draws radio and checkbox groups, a date's selects and a clearable file input from templates of its own, which the form renderer loads, and which a host project replaces in a way of its own (see [Replacing one template](https://github.com/django-mvp/django-mvp-forms#replacing-one-template)). A widget subclass that names a template of its own is drawn by that template, with the daisyUI class only. The widget templates are loaded through the form renderer, so the project's `FORM_RENDERER` must load Django templates: Django's default renderer and `TemplatesSetting` do, and its `Jinja2` renderer does not, so the first group, date or file field it draws fails.

The label is tied to the input, and a required field's label carries a marker that assistive technology skips. The input announces itself as required, as invalid when it has errors, and by its help text and error messages as its description. Label, help text and errors are escaped unless you mark them safe. Help text, the label of a single checkbox, the label of each option in a radio or checkbox group and the label of a file input's removal checkbox wrap onto as many lines as they need, so a long one never makes the form wider than a narrow page. Their input stays centred beside the lines, as daisyUI draws it. Text attached to an input stays on one line. Every id the pack writes is built from the form's `auto_id`, so forms with different prefixes never share one, and a form with `auto_id=False` gets none.

These inputs are drawn as daisyUI components, whichever way crispy-forms is asked to draw the form (`|crispy`, `{% crispy form %}` or `|as_crispy_field`):

- text, email, URL, number, password, date, time, date-time, search, telephone and colour inputs, as `input`. The last three are Django's `SearchInput`, `TelInput` and `ColorInput`
- textareas, as `textarea`
- `Select`, `SelectMultiple` and `NullBooleanSelect`, and selects with named groups, as `select`, and the three selects of a date drawn by `SelectDateWidget`, each named by an `aria-label` of Year, Month or Day unless the widget carries an `aria-label` of its own. The part is read from the end of the select's name, so a subclass that renames `year_field`, `month_field` or `day_field` names its own selects
- `CheckboxInput`, as `checkbox`, inside its own label, with `checkbox-error` when invalid
- `RadioSelect`, as a group of `radio` inputs, and `CheckboxSelectMultiple`, as a group of `checkbox` inputs: each option is an input inside a label of its own, tied to it by `for`, with `radio-error` or `checkbox-error` when invalid. Choices with named groups sit under their name in a nested `<fieldset>`, and an attribute a widget sets on one option stays on that option. A required checkbox group does not mark its options `required`, since that would demand all of them
- `FileInput` and `ClearableFileInput`, as `file-input`, with `file-input-error` when invalid. A `ClearableFileInput` whose field holds a file shows a link to it, and, when the field is optional, a removal checkbox in a label of its own; a required field offers no removal and its input is not `required`, so it can be submitted without choosing another file. A widget that allows several files keeps `multiple`. An image field given `ImageInput` shows its image, as [Image input](https://github.com/django-mvp/django-mvp-forms#image-input) describes.
- `HiddenInput` and `MultipleHiddenInput`, as `<input type="hidden">` and nothing around it, which is described below
- the parts of a `MultiWidget`, each as the component of its own kind, so a `SplitDateTimeField` is two `input` elements. A part that is hidden has no class

Each of them but the checkbox, the radio and the hidden input fills the width of its field. daisyUI gives inputs a fixed width and has no modifier for a full-width one, so the pack adds Tailwind's `w-full`. A width class of your own on the widget, such as `w-40`, replaces it. On a page with no Tailwind at all the class does nothing and the inputs keep daisyUI's width.

Errors that belong to the form as a whole are drawn once, in an element with `role="alert"` ahead of the fields. A form with none draws no such element, and `{{ form|as_crispy_errors }}` draws the same element on its own.

A hidden field is drawn as its `<input type="hidden">` alone, or one per value for a `MultipleHiddenInput`, with no frame, label, help text or error element. Nobody sees a hidden input, so an error on one joins the form-wide errors in that same element, worded by Django as `(Hidden field name) message` and escaped. With errors off it is not drawn.

With `{% crispy form %}` the pack follows these `FormHelper` settings:

- `form_tag`, `form_method`, `form_action`, `form_id`, `form_class` and `attrs` for the `<form>` element, which is `multipart` when the form needs it, and `disable_csrf` for its CSRF token, drawn for a post form
- `form_show_labels`: with labels off, each input is named by an `aria-label` holding the label's text, unless the widget sets its own. A select also shows the label inside its frame, before its value, as daisyUI's select with a label: a `<span class="label">` in a `select` frame, which is a `<label>`, or a `<div>` for a Tom Select control. A select with text attached, buttons joined to it or a place in a `Join` keeps those instead. The same holds for a select drawn by `InlineField`
- `form_show_errors`: with errors off, no field error, no form-wide error and no error styling is drawn, and an input's description names only what is on the page
- `label_class` on each label, and `field_class` on an element wrapped around each input
- `form_error_title` inside the form-wide error element, and `include_media` for the form's media

`help_text_inline` and `error_text_inline` are ignored.

A class, placeholder, input type or row count you give a widget is kept. The pack never changes an input's type, so a date field is a text input unless its widget says otherwise. Fields with any other widget are still drawn in place, without a daisyUI class, except that the parts of a multi-widget are drawn as the inputs they are (see [A multi-widget field](https://github.com/django-mvp/django-mvp-forms#a-multi-widget-field)).

### Disabled and read-only fields

The pack adds no class for either state, and no attribute either, except in one case: `UneditableField` writes `disabled` (see [An uneditable field](https://github.com/django-mvp/django-mvp-forms#an-uneditable-field)). A field with `disabled=True` is drawn by Django with `disabled` on its input, on every option of a radio or checkbox group, and on the removal checkbox of a file field that holds a file, and daisyUI draws its disabled look from that attribute for every component the pack uses. A disabled field still shows its value, except a password input, which never draws one. The browser does not submit a disabled input, and Django takes the field's initial value instead.

Read-only is the browser's and exists only on text inputs and textareas. Set `readonly` on the widget, `forms.TextInput(attrs={"readonly": True})`, and it reaches the input unchanged, with the input's name and value, so the browser still submits it. The attribute does nothing on a select, a checkbox, a radio or a file input, and the pack does not try to make it: use `disabled` for those.

### Layout objects

The layout objects of django-crispy-forms are drawn as daisyUI too, so a form with a `Layout` needs nothing more than the pack selected. Import the structural and button objects from `crispy_forms.layout`, as django-crispy-forms' documentation says. Import the rest from `mvp_forms.layout`: `TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal`, `Alert`, `FormActions`, `StrictButton`, `InlineRadios`, `InlineCheckboxes`, `UneditableField` and `InlineField` are django-crispy-forms' own, passed through unchanged from its `crispy_forms.bootstrap` module, which is named for the framework its own templates were written for. This package adds its own as well: `Choice` (see "One field's own choice") and `Join` (see "Joined groups"), a `Fieldset` that takes everything django-crispy-forms' `Fieldset` takes and can also collapse and carry a description (see [Collapsible fieldsets and descriptions](https://github.com/django-mvp/django-mvp-forms#collapsible-fieldsets-and-descriptions)), `FormText`, a passage of text about the form or a group of its fields (see [Form text](https://github.com/django-mvp/django-mvp-forms#form-text)), `ToolbarDropdown`, a button that opens a panel of fields, for a row of filters (see [Toolbar dropdown](https://github.com/django-mvp/django-mvp-forms#toolbar-dropdown)), and `ToolbarInline`, fields drawn in that row itself (see [Fields in the toolbar row](https://github.com/django-mvp/django-mvp-forms#fields-in-the-toolbar-row)). The structural and button objects are below:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column, Div, Fieldset, Layout, Row
from django import forms


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Fieldset(
                "Data for {{ user.username }}",
                Row(Column("first_name"), Column("last_name")),
                Div("email", css_id="contact"),
                css_class="profile",
            )
        )
```

Build the layout in the form's `__init__`, as above, so each form has its own. django-crispy-forms stores some rendered values back on its layout objects, so one shared between forms or kept on a class is drawn wrongly the second time.

- `Fieldset` is a daisyUI `fieldset` drawn as a panel, as daisyUI's fieldset documentation shows it: a `base-200` background, a `base-300` border and the theme's box radius, with space below it so that panels one after another do not touch. Its legend is a `fieldset-legend` on the border. An empty legend draws no `<legend>`. The legend is rendered as a template against the page's context, as in the example, and markup in a context value is escaped.
- `Div` is a plain `<div>` around its fields.
- `Row` is a `<div>` that sets its columns side by side on a wide page and stacks them on a narrow one. It uses Tailwind layout utilities, because daisyUI has no component for a row.
- `Column` is a `<div>` that takes an equal share of its row. Outside a `Row` it carries the same two layout classes, which do nothing unless its parent is a flex container. A `Row` that holds fields directly draws them in order, without columns.
- `MultiField` is a daisyUI `fieldset` whose `<legend>` is the label you give it, holding its fields in order. Each field is still drawn in its own frame, with its own label, help text and errors, so an error sits beside the field it belongs to and not at the top of the group. The label is drawn as you write it, markup included. Unlike a `Fieldset` legend it is not rendered as a template, so it cannot read the page's context. `css_id`, `css_class`, `label_class` and attributes are kept on the group, and the class names django-crispy-forms writes for other template packs, listed under the buttons below, are not drawn.

Each of the five holds its fields and further layout objects in the order the layout gives, and can be nested to any depth. The `css_id`, `css_class` and attributes you give one are kept on its element, and your classes come after the pack's. Every field inside is still drawn with its own label, help text and errors. An empty container is drawn, and `template=` draws a container with a template of your own.

#### Collapsible fieldsets and descriptions

Import `Fieldset` from `mvp_forms.layout` for three options on top of django-crispy-forms' own, modelled on the fieldsets of the Django admin:

```python
from crispy_forms.layout import Layout
from mvp_forms.layout import Fieldset

layout = Layout(
    Fieldset(
        "Contact",
        "name",
        "email",
        collapsible=True,
        open=True,
        description="We use these only to send your booking confirmation.",
    ),
    Fieldset("Billing address", "street", "town", collapsible=True),
)
```

- `description` is text about the fieldset, drawn at the top of it, before its first field. It is drawn as form text with no size and no variant (see [Form text](https://github.com/django-mvp/django-mvp-forms#form-text)), so a replaced `daisyui/layout/form_text.html` changes both. The fieldset's `aria-describedby` names it, so assistive technology reads it with the fieldset. It is drawn as you write it, with markup escaped.
- `collapsible=True` lets a person open and close the fieldset by its legend. Open, the legend sits on the border as on any fieldset. Closed, it is the title inside the panel and the fields are hidden. A minus or a plus beside the legend shows which way it will go.
- `open=True` draws a collapsible fieldset open at first, as the `open` attribute of `<details>` does. Without it the fieldset starts closed, as a collapsed fieldset does in the admin.
- A collapsible fieldset that holds a field in error, a hidden one included, is drawn open whatever `open` says, with an error mark beside its legend that assistive technology reads.
- `open=True` on a fieldset that is not collapsible, and a collapsible fieldset with no legend, raise `ValueError` when the layout is built.

The control is a checkbox, labelled by the legend, placed before it in the `<fieldset>`. Opening, closing and moving the legend are done by Tailwind utilities on the fieldset's parts, including the `peer-checked:` variant, so the page needs no script. A host project with its own Tailwind build gets them through the package's Tailwind source file, as for every class the pack writes. The ids the fieldset writes start with its `css_id`, or else with its legend made into a slug, and with the form's prefix, so the forms of a formset do not share them.

#### Form text

`FormText` from `mvp_forms.layout` puts a passage of text in a layout: an introduction to the form, a note about the fields that follow, or the small print before the button. It is more prominent than a field's help text, which belongs to one field.

```python
from crispy_forms.layout import Layout
from mvp_forms.layout import Fieldset, FormText

layout = Layout(
    FormText("Tell us about the event you are planning.", size="large"),
    Fieldset(
        "About you",
        "name",
        FormText("We only use this to reply to you."),
        "email",
    ),
    FormText("Nothing is booked until we have replied.", size="small", variant="muted"),
)
```

- The text is drawn in a `<div>` at its place in the layout, inside any container, in the theme's text colour.
- With no `size` it is `text-sm`, the size of the text in an input. `size="small"` draws it `text-xs`, the size of a field's help text, and `size="large"` draws it `text-base`.
- `variant="muted"` draws it `text-base-content/90`, a lighter shade of the text colour for text a person can pass over. It is the lightest of daisyUI's shades, in steps of ten percent, that still reads at 4.5 to 1, on the page and on a fieldset's panel, under all 35 of its built-in themes.
- Any other size or variant raises `ValueError` when the layout is built.
- The text is rendered as a template against the page's context, as a `Fieldset` legend is. Markup you write in it is drawn, and markup in a context value is escaped. Text built from anything a person typed must be escaped before it goes in.
- `css_id`, `css_class` and other keyword arguments are kept on the `<div>`, and your classes come after the pack's. `template=` draws it with a template of your own.
- Form text is not tied to a field. It can sit above several, so assistive technology reads it in page order, like any paragraph. Text that belongs to one field is that field's `help_text`.
- The sizes and the muted shade are Tailwind utilities, as daisyUI has no text component. A host project with its own Tailwind build gets them through the package's Tailwind source file.

#### Toolbar dropdown

`ToolbarDropdown` from `mvp_forms.layout` puts one or more fields behind a button, for a row of filters above a list. Closed, it is a button named by the field's label. Open, a panel under the button holds the fields drawn as they are anywhere else, with Clear and Apply at its foot.

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import ToolbarDropdown


class SiteFilterForm(forms.Form):
    category = forms.MultipleChoiceField(
        choices=[("wells", "Wells"), ("mines", "Mines")], required=False
    )
    status = forms.ChoiceField(
        choices=[("", "Any"), ("draft", "Draft"), ("published", "Published")],
        required=False,
    )
    depth_from = forms.IntegerField(required=False)
    depth_to = forms.IntegerField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_method = "get"
        self.helper.layout = Layout(
            ToolbarDropdown("category"),
            ToolbarDropdown("status", align="end"),
            ToolbarDropdown("depth_from", "depth_to", label="Depth", size="sm"),
        )
```

- It takes the fields, or layout objects holding them, and these keyword arguments: `label`, `size`, `align`, `apply_on_change`, `css_id`, `css_class` and `template`. Any other keyword argument is kept as an attribute of the element around the dropdown.
- `label` names the button and the panel. With none, the first field's label does. A panel holding more than one field shows the label as its title.
- `size` is the button's size, one daisyUI has for a button. With none, the size of a `Choice` around the dropdown is used, then the size stated for the form, then daisyUI's ordinary size. A size daisyUI does not have raises `InvalidChoice` naming it, when the dropdown is built and when it is drawn.
- `align="end"` opens the panel from the button's end edge, for a button at the end of a row. `"start"`, the default, opens it from the start edge. Any other value raises `ValueError`, and so does a dropdown that holds no field.
- `apply_on_change=True` sends the form and closes the panel as soon as a value is chosen in a single-choice field in the panel: a select, a Tom Select holding one value or a radio group. Clearing a Tom Select holding one value with its clear button sends the form too. A multiple-choice Tom Select, a text box and a range keep Apply, because each pick or keystroke would reload the list. It is off by default, and meant for a dropdown holding one single-choice field. In a panel with several fields, a choice in a single-choice one sends the form with the others as they stand.
- `css_id` is the panel's id. With none, it is built from the form's prefix, the first field's name and `dropdown`, such as `status-dropdown`, so two dropdowns on a page never share one. `css_class` and the other keyword arguments go on the element around the button and the panel.
- Every field in the panel is drawn with its label, help text and errors, even where the form hides labels in the row. The fields stay part of the form around the dropdown, so the form sends every filter in the row. A field the form does not have is passed by, as django-crispy-forms passes it in any layout object, and a dropdown holding none of the form's fields draws nothing.
- A dropdown counts as set when any field in it is drawn with a value that is not empty, whether the value comes from the request or from the field's initial value. A multiple-choice field counts each value chosen, a field of several parts counts once when any part holds a value, a choice whose value is empty, such as "Any", does not count, and an initial value of `0` does. A yes/no field (`NullBooleanField`, which is what django-filter's `BooleanFilter` draws) counts when either answer is chosen, "No" as well as "Yes". A set button is drawn in daisyUI's active state with a dot on its corner, and carries the class `mvp-toolbar-dropdown-chosen`. Its width does not change. A screen reader hears how many values are chosen.
- A dropdown holding a field with an error draws its button as daisyUI's error state, outlined with a red dot, marked `aria-invalid`, and never in the set state at once.
- `mvp-toolbar-dropdown-chosen` is the one class on the button the package promises you and never styles, so a project can give a set filter a look of its own. Every other class the dropdown writes belongs to the package. The button also still carries its former name, `toolbar-dropdown-chosen`, which is deprecated and is removed in the next minor version: move a rule written against it to the new name.
- The panel is a popover, so it opens, closes on Escape and closes on a press outside it with no script.
- Apply sends the form, with every filter in the row. Closing the panel with Escape or a press outside it sends the form too, once, when a field in that panel holds something other than it held when the panel opened, and sends nothing when nothing changed. Clear empties the fields of its own panel, a Tom Select control's chosen values included, leaves every other dropdown as it is, and sends the form. Each press sends the form once, whether it was made with the keyboard or a pointer, and a pointer press acts as it goes down.
- These behaviours are inline handlers on the panel and its two buttons, and the package writes no script file for them. What a Content Security Policy that forbids inline handlers takes away, and how to allow them, is in [Content Security Policy](https://github.com/django-mvp/django-mvp-forms#content-security-policy).
- The panel is placed under its button with CSS anchor positioning, so it hangs under the button only in a browser that draws anchored popovers. In a browser that does not, it still opens, closes and sends the form as described, and the stylesheet does not say where it sits.
- The first dropdown a page draws writes a link to the stylesheet `mvp_forms/toolbar-dropdown.css` straight after itself, and no other dropdown does, so a page needs nothing added and a page without a dropdown links nothing. The stylesheet takes every colour from the theme.
- `template=` draws the dropdown with a template of your own, and a template at `daisyui/layout/toolbar_dropdown.html` in your project replaces the pack's for every dropdown.
- In a template with no `Layout`, the `<c-toolbar-dropdown>` component draws the same dropdown for bound fields. It takes `field`, one bound field, or `fields`, a list or tuple of bound fields of one form, each passed with a colon (`<c-toolbar-dropdown :field="form.status" />`), and `label`, `size`, `align`, `apply_on_change` and `id`, which mean what `label`, `size`, `align`, `apply_on_change` and `css_id` mean above. Pass `apply_on_change` with a colon: `:apply_on_change="True"`. It needs django-cotton installed in your project, which this package never requires. A project without it uses `ToolbarDropdown` in a `Layout`. With no bound field, a value that is not a bound field, or fields of more than one form, it raises an error that says what it needs. It adds no form of its own, and it links the stylesheet once for the page like the layout object does.

#### Fields in the toolbar row

`ToolbarInline` from `mvp_forms.layout` draws one or more fields in the toolbar row itself, beside its `ToolbarDropdown` buttons, for a filter a person sets without opening anything, such as an on/off toggle:

```python
from crispy_forms.layout import Layout
from mvp_forms.modifiers import Choice
from mvp_forms.layout import ToolbarDropdown, ToolbarInline

self.helper.layout = Layout(
    ToolbarDropdown("category"),
    ToolbarInline("status", Choice("deep_only", drawing="toggle")),
)
```

- It takes the fields, or layout objects holding them, and these keyword arguments: `size`, `css_id`, `css_class` and `template`. Any other keyword argument is kept as an attribute of the element around the fields. A `ToolbarInline` that holds no field raises `ValueError`, and one holding none of the form's fields draws nothing.
- The fields are drawn in a row, in order, each as the pack draws it anywhere else, except that no label is drawn above a field. The label stays the control's accessible name and, on a text input with no placeholder, is its placeholder. A checkbox or a toggle keeps its label beside it. Help text is never drawn. A field in error is drawn in error, with its message tied to it.
- `size` is the fields' size. With none, the size of a `Choice` around it is used, then the size stated for the form, the same order a `ToolbarDropdown` button takes its size in, so the row is one height. A size daisyUI does not have raises `InvalidChoice` naming it.
- Each field's frame loses its padding so its control lines up with the buttons. A `Field` stating a `wrapper_class` of its own keeps it.
- `template=` draws it with a template of your own, and a template at `daisyui/layout/toolbar_inline.html` in your project replaces the pack's.
- `ToolbarDropdown` and `ToolbarInline` are both a `ToolbarItem`. A page that draws a form's toolbar and its other fields in different places reads the layout once: `held_names(form)` names the form's fields an item holds, at any depth and in order.

```python
from mvp_forms.layout import ToolbarItem

toolbar = set()
for item in form.helper.layout:
    if isinstance(item, ToolbarItem):
        toolbar.update(item.held_names(form))
```

- In a template with no `Layout`, the `<c-toolbar-inline>` component draws the same for bound fields. It takes `field`, one bound field, or `fields`, a list or tuple of bound fields of one form, each passed with a colon (`<c-toolbar-inline :field="form.featured" />`), and `size` and `id`, which mean what `size` and `css_id` mean above. It needs django-cotton, as `<c-toolbar-dropdown>` does, raises the same errors when it is not given bound fields of one form, and adds no form of its own.

Tabs are daisyUI's `tabs`. `TabHolder` and `Tab` come from `mvp_forms.layout`:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Tab, TabHolder


class AccountForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            TabHolder(
                Tab("Name", "first_name", "last_name"),
                Tab("Contact", "email"),
            )
        )
```

- Each `Tab` is one daisyUI `tab` radio, named for assistive technology by the tab's name, followed by its `tab-content` element holding the tab's fields. The radios of one `TabHolder` form one group, so the Tab key reaches the tabs and the arrow keys move between them. No script is involved.
- Exactly one tab is open. It is the first tab that holds a field with an error, including a hidden field, and with no error it is the first tab, also when you gave the first `Tab` `active=True` or `active=False`. A form-wide error alone opens the first tab.
- Every tab that holds a field drawn with an error is marked, open or not, so a person sees all of them at once. A daisyUI `status-error` dot sits at the top corner of the tab, inside an `indicator`, and the tab's radio is described for assistive technology by hidden text saying that it contains a field with an error. The mark is always drawn, with nothing to turn on, also when the helper does not show errors, because the input still reports itself as invalid. A tab is not marked for an error on a hidden field or for a form-wide error, which are shown above the form.
- A tab's radio carries `form=""`, so it belongs to no form and is never submitted: the browser submits only the form's own fields.
- Each holder has a group name of its own, so two holders in one form, a holder in each of two forms on a page and a holder inside a tab do not open each other's tabs. A `Tab` is drawn only inside a `TabHolder`: on its own it has no group and no tab is open.
- The `css_id`, `css_class` and attributes you give a `TabHolder` are kept on its element, and those you give a `Tab` on its `tab-content` element. A `Tab` takes its id from its name unless you give one. The name is escaped. `active` and `tab-pane`, which django-crispy-forms writes for other template packs, are not drawn.
- A browser will not submit a form whose empty required input is in a tab that is not open. Set `self.helper.attrs = {"novalidate": True}` to let the server answer and open the tab that holds the error.

An accordion is a stack of daisyUI `collapse` elements. `Accordion` and `AccordionGroup` come from `mvp_forms.layout` too:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Accordion, AccordionGroup


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Accordion(
                AccordionGroup("Name", "first_name", "last_name"),
                AccordionGroup("Contact", "email", active=True),
            )
        )
```

- Each `AccordionGroup` is a `<details class="collapse">` holding a `<summary class="collapse-title">` with the group's name and a `collapse-content` element with the group's fields. `<details>` and `<summary>` are the browser's own disclosure, so the keyboard and assistive technology work with no script and the accordion draws no input or button of its own.
- Each group opens and closes on its own: opening one does not close another, and no group is given a `name`.
- Which groups are open is decided by django-crispy-forms. Unbound, the first group is open, unless you gave it `active=False`, and a later group you gave `active=True` is open as well. With an error, the first group that holds a field with an error, including a hidden field, is open. A form-wide error alone leaves the first group open.
- Every group that holds a field drawn with an error is marked in the same way, open or closed: a `status-error` dot at the corner of the group's name, and hidden text describing the `<summary>`. An error on a hidden field or a form-wide error marks no group.
- An `Accordion` inside a `Tab` that holds a field with an error opens the tab and the group, and marks both.
- The `css_id`, `css_class` and attributes you give an `Accordion` are kept on its element, and those you give an `AccordionGroup` on its `<details>`. The group's name is escaped. An `Accordion` you give no id gets one from django-crispy-forms.
- A browser will not submit a form whose empty required input is in a group that is closed. Set `self.helper.attrs = {"novalidate": True}` to let the server answer and open the group that holds the error.

A modal is a daisyUI `modal`, drawn as a `<dialog>`. `Modal` comes from `mvp_forms.layout` too:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Modal


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            "email",
            Modal(
                "first_name",
                "last_name",
                css_id="name-modal",
                title="Your name",
                title_id="name-modal-title",
            ),
        )
```

- The modal is a `<dialog class="modal">` with the `css_id` you give, holding a `modal-box` with the title, the fields and one close button. The dialog is where the layout puts it, inside the form element, so its fields are submitted with the rest of the form. Give two modals two ids and two `title_id` values: the title's id is built from `title_id`, so two modals left on the default share one title id and the second is named by the first one's title.
- The pack draws nothing that opens the modal. Your page does, by the modal's id. A button outside the dialog that calls `showModal()` on it is enough: `<button type="button" onclick="document.getElementById('name-modal').showModal()">Edit name</button>`. A `<dialog>` opened this way is shown above the page, can be closed with the Escape key and returns focus to the button.
- The close button is a `<button type="button">`, so it never submits the form, and closing the modal leaves what was typed in its fields as it was. The modal holds no submit button: submit with a button of the form.
- The close button takes the size stated for the form, `FormChoices(size="sm")`, so it matches the form's other buttons, and the size of a `Choice` around the `Modal` wins over the form's. It takes the size alone: `button_color` and `button_variant` do not reach it, and neither do the colour and variant of a `Choice`, because the button belongs to the modal and is not one you placed. With no size stated it carries none.
- The title is an `<h3>` with the id `<title_id>-label`, and the dialog's `aria-labelledby` names it, so it is the dialog's accessible name. The title is escaped. `title_class` is added to the title, which the pack gives no class of its own, and `title_id` defaults to `modal_title_id`.
- The modal is drawn open when a field inside it has an error, including inside a `Tab` or an `AccordionGroup` in the modal, and then the tab and the group that hold the error are open too. It opens even when the helper's `form_show_errors` is off. A modal that holds only an `HTML` object never opens, and an error in a field outside it does not open it. A modal drawn open this way takes the keyboard focus when the page arrives and is closed with its close button. It was not opened with `showModal()`, so the Escape key does not close it and the page behind it can still be reached with the Tab key.
- The `css_class` and attributes you give a `Modal` are kept on its `<dialog>`. A `Modal` you give no id gets `modal_id` from django-crispy-forms, so give each its own.
- A browser will not submit a form whose empty required input is in a closed modal. Set `self.helper.attrs = {"novalidate": True}` to let the server answer and open the modal that holds the error.

An alert is a daisyUI `alert`. `Alert` comes from `mvp_forms.layout` too:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Alert


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            "first_name",
            Alert(
                "<strong>Check the spelling.</strong> Names are printed as written.",
                css_class="alert-warning",
                css_id="name-note",
            ),
            "last_name",
        )
```

- The alert is a `<div role="alert" class="alert">` where the layout puts it, holding its content in a `<span>`. It is drawn again when the form is bound, and two alerts in one form are each drawn.
- Colour it with a daisyUI modifier in `css_class`, as above: `alert-info`, `alert-success`, `alert-warning`, `alert-error`, `alert-soft`, `alert-outline` or `alert-dash`. The `css_id` and attributes you give are kept on the alert, and your classes come after the pack's.
- A dismiss button is drawn by default: a `<button type="button">` named by an `aria-label`, which removes the alert from the page. It never submits the form. A dismissal is not remembered, so the alert is back the next time the page is drawn. Pass `dismiss=False` to draw the alert with no button.
- The dismiss button sits at the end of the alert, the right under left-to-right text and the left under right-to-left, with the content at the start. It carries Tailwind's `ms-auto` utility for that, because daisyUI's alert has no class that places a button there.
- The dismiss button is small, `btn-sm`, until a size is stated. It then takes the size stated for the form, or the size of a `Choice` around the `Alert`, which wins. `Choice(Alert(...), size=None)` draws it small again. Like a modal's close button it takes the size alone, never `button_color`, `button_variant` or the colour and variant of a `Choice`.
- `block=True` is accepted and changes nothing, because daisyUI has no counterpart to the Bootstrap class it adds. `alert-block` is never drawn.
- The content is trusted. It is written into the page as markup, as django-crispy-forms documents, so a tag in it is a tag in the page, and a context value in it is not filled in. Anything a person typed must be escaped before it is put there, for example with `django.utils.html.escape` or `format_html`.

Two of the buttons above run a line of script written on the button itself, in its `onclick` attribute: the close button of a `Modal` and the dismiss button of an `Alert`. Under a Content Security Policy that forbids inline event handlers both draw and neither does anything. [Content Security Policy](https://github.com/django-mvp/django-mvp-forms#content-security-policy) lists what a strict policy takes away, how to allow these handlers and how to draw the buttons with no script.

Buttons are drawn as daisyUI buttons. `FormActions` and `StrictButton` come from `mvp_forms.layout`:

```python
from crispy_forms.layout import Button, ButtonHolder, Reset, Submit
from mvp_forms.layout import FormActions, StrictButton

FormActions(
    Submit("save", "Save"),
    Reset("clear", "Clear"),
    Button("help", "Help"),
    StrictButton("Save for {{ user.username }}", type="submit", css_class="btn-accent"),
)
```

- `Submit`, `Reset` and `Button` are `<input>` elements of type `submit`, `reset` and `button`, each carrying `btn` (a `Submit` also `btn-primary`). Their value can read the page's context, as in `Submit("save", "Save {{ user.username }}")`. Pass `disabled=True` to draw one disabled. Eight class names are never drawn, even when you give them yourself, because django-crispy-forms writes them for other template packs: `btn-inverse`, `ctrlHolder`, `blockLabel`, `error`, `tab-pane`, `active`, `alert-block` and `uneditable-input`. Every one of them is dropped from the `css_class` of these buttons, of a `MultiField` (and its `label_class`), of a `Tab` and of an `Alert`, so a class of your own called `active` on any of them is not drawn either.
- `StrictButton` is a `<button>` of type `button` unless you give another `type=`. Its content may hold markup and context values; the values are escaped.
- `ButtonHolder` and `FormActions` hold buttons side by side in one container, wrapping on a narrow page. `ButtonHolder` accepts an id and classes; `FormActions` also keeps any other attributes.
- A button added to the form helper with `self.helper.add_input(Submit("save", "Save"))` is drawn after the fields, inside the form element, in a container of its own. It is the same element as the same button in a layout, with two limits that are django-crispy-forms' own: the value of a `Submit`, `Reset` or `Button` added this way is drawn as written and is not rendered as a template, and `template=` applies to a button in a layout only. A `StrictButton` added to the helper is drawn as it is in a layout. A `Hidden` added to the helper is drawn inside the form, outside the container of the buttons. With `form_tag` off, the buttons of a layout are still drawn.

Raw markup and hidden values go in a layout as they do in django-crispy-forms:

```python
from crispy_forms.layout import HTML, Hidden

Layout(
    "first_name",
    HTML("<p>Prepared for {{ user.username }}.</p>"),
    "last_name",
    Hidden("step", "details"),
)
```

- `HTML` is drawn where you put it, between fields or inside a `Fieldset`, `Column`, `ButtonHolder` or `FormActions`. Your markup is kept as written, and a context value in it, as in the example, is filled in with any markup in the value escaped.
- `Hidden` is an `<input type="hidden">` with the name and value you give, inside the form element. It carries no class and no id, so `css_id` and `css_class` do nothing on it. Pass `id=` or any other attribute as a keyword argument to add it.

### Layout objects that decorate a field

Some layout objects draw one field with something added to it. Text or buttons attached to an input are a `Join` of one field (see "Text or buttons attached to one field" under "Joined groups").

`wrapper_class` works on any field: it is added to the class of the frame's outer element, whether that is a `<div>` or a `<fieldset>`. `Field("name", wrapper_class="wide")` draws `class="fieldset wide"`.

#### Choices in a line

`InlineRadios` and `InlineCheckboxes` come from `mvp_forms.layout`. They draw a radio group or a checkbox group with its options along a line instead of one under another:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import InlineCheckboxes, InlineRadios


class SurveyForm(forms.Form):
    size = forms.ChoiceField(
        choices=[("s", "Small"), ("m", "Medium"), ("l", "Large")],
        widget=forms.RadioSelect,
    )
    extras = forms.MultipleChoiceField(
        choices=[("a", "Ketchup"), ("b", "Mustard")],
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(InlineRadios("size"), InlineCheckboxes("extras"))
```

- Each option is a `radio` or a `checkbox` input inside a `<label>` of its own, tied to it by `for`, exactly as in a group drawn without the layout object. The options sit in a `<div>` that lets them run along a line and wrap onto the next one when the group has many options or long labels.
- The frame is the group's usual one: a `<fieldset>` with a `<legend>`, the required marker, the help text and the errors, described by the help text and the error. Initial and submitted values check the same options, disabled options stay disabled, choices with named groups sit under their names, and `cleaned_data` is what the group without the layout object gives.
- A widget that names a template or an option template of its own is drawn by it. A field with no choices is drawn with its frame and no option, and a field that is not a group, such as a text field, is drawn as it is without the layout object.
- `css_class` and extra attributes go to every option, as they do for `Field`. `wrapper_class` reaches the frame's outer element and `template=` draws your own template.

#### An uneditable field

`UneditableField` comes from `mvp_forms.layout`. It draws one field with its current value shown and the input disabled, such as an account number on a profile form:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import UneditableField


class ProfileForm(forms.Form):
    account = forms.CharField(initial="AC-1001", help_text="Issued once")
    reference = forms.CharField(initial="R-7", disabled=True)
    nickname = forms.CharField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            UneditableField("account"),
            UneditableField("reference"),
            "nickname",
        )
```

- The field is drawn in its usual frame, with its label, help text and errors, and its input keeps its component class (`input`, `select`, `textarea`, `checkbox`) and shows the field's value. A field with no value is drawn empty. The value is escaped, as it is for any field.
- The input carries the `disabled` attribute and no class for it: daisyUI draws the disabled look from the attribute. A select, a checkbox and a textarea are disabled the same way, and every option of a radio group or a checkbox group is. The form's own field and widget are not changed, so the same field drawn without the layout object is editable.
- **The browser does not submit a disabled input.** Wrapping a field in `UneditableField` does not make Django ignore what comes back, so a required field left out of the submitted data fails with the `required` code. A form that needs the value kept declares the field disabled in the form class, `forms.CharField(initial="R-7", disabled=True)` as `reference` does above, and Django then uses the initial value whatever is submitted.
- `uneditable-input`, the class django-crispy-forms writes for other template packs, is not drawn on an input a person can see. It is the only name dropped from an input's own classes, so a class of yours called `active` or `error` on an input is still drawn.
- `css_class` and extra attributes go to the input, as they do for `Field`. `wrapper_class` reaches the frame's outer element and `template=` draws your own template.

#### An inline field

`InlineField` comes from `mvp_forms.layout`. It draws one field with no visible label, for a form that sits in a line such as a search bar. The input is named by an `aria-label` and the label is offered as its placeholder:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import InlineField


class SearchForm(forms.Form):
    query = forms.CharField(label="Search", help_text="Names and numbers")
    remember = forms.BooleanField(label="Remember me", required=False)
    note = forms.CharField(label="Note", required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            InlineField("query"),
            InlineField("remember"),
            "note",
        )
```

- The frame holds no `<label>` for the field. The input has an `aria-label` equal to the field's label, and on a text input or a textarea a `placeholder` equal to it as well. A placeholder or an `aria-label` that the widget sets is kept. A label marked safe reaches both as plain text.
- The help text and the error element are still drawn, still described by the input, and a failing input has `aria-invalid` and its error modifier.
- A single checkbox keeps its `<label>`, with the checkbox inside it. A select and a radio group get no placeholder; a select is named by an `aria-label` and also shows its label as text inside its frame, as [ADR 0061](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/adr/0061-a-select-with-no-label-above-it-shows-its-label-in-its-frame.md) decides for every select with no label above it, and a group is named by an `aria-label` on its fieldset, without a legend.
- A field beside it that is not inline keeps its label. `css_class` and extra attributes go to the input, `wrapper_class` reaches the frame's outer element and `template=` draws your own template.

#### A multi-widget field

`MultiWidgetField` comes from `crispy_forms.layout`. It draws a field whose widget is several widgets, such as a `SplitDateTimeField`, and lets you give each part attributes of its own:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, MultiWidgetField
from django import forms


class EventForm(forms.Form):
    starts = forms.SplitDateTimeField(label="Starts", help_text="Local time")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            MultiWidgetField(
                "starts",
                attrs=({"placeholder": "2026-10-03"}, {"class": "mine"}),
            ),
        )
```

- `attrs` is a sequence with one set of attributes for each part, in order, or one set that goes on every part. A sequence shorter than the parts leaves the last parts with none, and raises nothing. A part given `{"type": "hidden"}` is drawn as a hidden input.
- Each part is drawn as the daisyUI component of its kind: the two parts of a split date and time are `input`, with `input-error` when the field fails, and a class of your own on a part is kept beside it. A size, a colour and a variant stated for the form, or with a `Choice` around the layout object, reach every part as they reach any input, and a failing field's parts have the error modifier and not the colour.
- A multi-widget drawn through Django's own multi-widget template whose visible parts are all inputs or selects is drawn as one daisyUI join: the visible parts in `<div class="join w-full">`, then any hidden parts outside it. The joined parts take the widths of a `Join`'s members, an input `flex-1` and a select `w-auto`, in place of `w-full`. A widget with a template of its own, such as the split date and time, is not joined, and neither is one with a visible part that is not an input or a select.
- The frame is one `<fieldset>` with one `<legend>`, one help text and one error element, and the fieldset is described by the help text and the error. Each part has an `aria-label`: Date and Time for a split date and time, and the field's label for the parts of any other multi-widget. An `aria-label` you give a part is kept.
- A `SplitDateTimeField` with no layout object is drawn the same way. A split field whose widget is hidden is drawn as hidden inputs and nothing around them. On a field with one widget, `MultiWidgetField` draws the field with the attributes.
- The form's own widget and its parts are not changed: the classes and names are written on a copy for each render, so drawing a form twice gives the same markup. `wrapper_class` reaches the frame's outer element and `template=` draws your own template.
- Do not make a part of a `SplitDateTimeField` hidden: the hidden widget of that field is itself a multi-widget, and validating the form then fails. To hide the whole field, give it `widget=forms.SplitHiddenDateTimeWidget`.

#### Joined groups

`Join` comes from `mvp_forms.layout`, and is the package's own, not django-crispy-forms'. It draws several fields, and any buttons you put with them, as one daisyUI join under one label, such as a country code and a phone number:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Field, Layout
from django import forms
from mvp_forms.layout import Join


class ContactForm(forms.Form):
    name = forms.CharField()
    country_code = forms.ChoiceField(choices=[("+49", "+49"), ("+44", "+44")])
    number = forms.CharField(help_text="Digits only")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            "name",
            Join("country_code", Field("number", autocomplete="tel"), label="Phone"),
        )
```

- A group holds field names, `Field` objects, `Choice` objects, buttons and `HTML`, in the order they are drawn. A `Field` gives its attributes and its `css_class` to the input of each name it holds, and a `Choice` states its size, colour and variant for the names and buttons it holds. A member has no frame of its own, so a `Field` given a `wrapper_class` or a `template` raises `InvalidMember` with `Field` as `member`. Anything else in a group raises `InvalidMember` too, when the form is drawn, with the class name as `member`: a `Div`, an `InlineField`, a `Hidden`, another `Join`, and a subclass of `Field` such as `MultiWidgetField`. A subclass of `HTML` raises as well.
- A member is an input or a select drawn on its own. A checkbox, a toggle, a radio group, a checkbox group, a textarea, a file input, a multi-widget field, a date drawn as three selects, a rating, a range and a field whose widget the pack does not draw as an input raise `InvalidMember` with the field's name as `member`. A hidden field is accepted.
- A group of several fields is one `<fieldset>`. Its `label` is the `<legend>`, as escaped text, with the required marker when any member is required, and a group with no label has no legend. A group of one field is drawn differently, as the next section says. A member draws no label of its own: its input is named by an `aria-label` that is its own field's label, and an `aria-label` you wrote on the widget or on the `Field` is kept. With the helper's `form_show_labels` off the legend is not drawn and the fieldset takes the group's label as its `aria-label`.
- Each member keeps its own help text and errors. They are drawn after the join, inside the fieldset, once for each member, with the ids Django gives them, `<id>_helptext` and `<id>_error`. A member's input is described by its own help text and errors only, and only the member that failed is `aria-invalid`.
- The inputs are the direct children of the one element that carries `join`, in the order the group holds them. A hidden member is drawn as its hidden input after that element, inside the fieldset, because daisyUI squares the first and last child of a join whatever they are. A disabled member stays in its place disabled, and a read-only member keeps its attribute.
- The `css_id`, `css_class` and attributes you give `Join` are on the element that carries `join`, so `Join("width", "height", css_class="join-vertical")` stacks the inputs. A class written for another template pack is dropped. A name the form lacks is left to django-crispy-forms: it logs it, or raises when `CRISPY_FAIL_SILENTLY` is `False`, and draws nothing for it.
- `Join.members()` returns the fields a group holds as a list of `Member`, one for each field name in order, each with its `name`, the `attrs` of the `Field` that held it and the `choice` around it. `Join.contents()` returns the same members with a `GroupButton` in the place of each button, carrying the `button` and the `choice` around it, and a `GroupText` in the place of each `HTML`, carrying the `text` and the `choice` around it. Both raise `InvalidMember` for a layout object the group cannot hold, so a layout can be checked without drawing a form.
- A group that holds nothing draws nothing, and a group with no visible member and no button draws the hidden inputs of its members alone, even when it holds text.
- The join fills its width. An input takes the room the others leave and a select takes its own width. A width class of your own on a widget or a `Field`, such as `w-24`, is kept and the pack adds none.
- A floating label never applies to a member. The form's `label="floating"` passes it over, and the same statement on a member raises `InvalidChoice` with `kind="label"`.
- Size, colour and variant apply to each member as they do on any field, in the order under "One field's own choice". A `Choice` around the group states them for every member. A `Choice` around one member, or an entry for it in `FormChoices(fields=...)`, wins for that member, and the form's statement applies to every member the others leave alone. A member's own size wins for that member, and the group enforces no one size. A member in error carries its error modifier and no colour modifier, and the other members keep the colour.
- A form with no `Join` is drawn as before, and the form posts and cleans to the same data joined and not joined. In a formset drawn stacked every form draws the group. A formset drawn as a table shows each field as a column, so it draws no join and raises nothing.

A group can hold buttons as well as fields, so a select, a text input and a button make one search bar:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.modifiers import FormChoices
from mvp_forms.layout import Join, StrictButton


class SearchForm(forms.Form):
    scope = forms.ChoiceField(choices=[("all", "Everything"), ("people", "People")])
    query = forms.CharField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(button_color="primary")
        self.helper.layout = Layout(
            Join(
                "scope", "query", StrictButton("Search", type="submit"), label="Search"
            ),
        )
```

- A button is a `StrictButton`, a `Submit`, a `Button` or a `Reset`, and it sits in the join in the place you gave it, among the inputs. It is drawn by the same code as a button anywhere else, so a `Submit` keeps its name and value, and the pack adds `join-item` to it, so the parts meet as one piece. A button after the `Join` in the layout is not part of the group and takes no `join-item`.
- A button in a group takes the form's `size`, `button_color` and `button_variant`, as any other button does. A `Choice` around the group is stated for its members and its buttons alike, so state only what both have: a variant that only buttons have, such as `outline`, raises `InvalidChoice` for an input. A `Choice` around one button inside the group is stated for that button alone, and wins over the one around the group.
- Your `css_class`, `css_id` and attributes are kept on every button, and a `join-item` you wrote is not written twice.
- The members of a group that holds buttons are drawn exactly as in a group that holds none: the label, the required marker, each member's help text and errors and the cleaned data are unchanged.

A group can hold text between its fields too, such as a measurement and its uncertainty written with a `±` between them. Put django-crispy-forms' own `HTML` where the text goes:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import HTML, Layout
from django import forms
from mvp_forms.layout import Join


class HeatFlowForm(forms.Form):
    value = forms.FloatField()
    uncertainty = forms.FloatField(min_value=0)
    unit = forms.ChoiceField(choices=[("mW/m²", "mW/m²"), ("W/m²", "W/m²")])

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Join("value", HTML("±"), "uncertainty", "unit", label="Heat flow"),
        )
```

- The text sits in the join in the place you gave it, inside `<span class="input join-item w-auto">`, so it is framed and as tall as the inputs beside it and takes the width of its text. The `HTML` is rendered with the form's context, as it is anywhere else, and its markup is kept.
- The text takes the size, colour and variant an input of the group takes: the form's `size`, `color` and `variant`, then a `Choice` around the group or around the text. A `Choice` around the text that states a `label` or a `drawing` raises `InvalidChoice`, because text has neither.
- Text is not a member and has no label, help text or error, and it posts nothing. The members of a group that holds text are drawn and cleaned exactly as in a group that holds none.

#### Text or buttons attached to one field

A group of one field is how text or a button is attached to an input, such as a currency, a unit or a search button:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import HTML, Layout
from django import forms
from mvp_forms.layout import Join, StrictButton


class PriceForm(forms.Form):
    amount = forms.DecimalField(help_text="Before tax")
    weight = forms.DecimalField()
    budget = forms.IntegerField()
    query = forms.CharField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Join(HTML("$"), "amount"),
            Join("weight", HTML("kg")),
            Join(HTML("$"), "budget", HTML(".00")),
            Join("query", StrictButton("Search", type="submit")),
        )
```

- A group whose one visible member is a field is drawn in that field's frame, as the field is drawn anywhere else: a `<label>` for its input, then the join, then the field's help text and errors. Its hidden members are drawn after the join. The frame's outer element is a `<div>` with the id `div_<id>`.
- The label is the group's `label` when you give one, and otherwise the field's own label, with the required marker when the field is required. A group's `label` also becomes the input's `aria-label`, unless you wrote one. With the helper's `form_show_labels` off no label is drawn and the input is named by its `aria-label`.
- The text and the buttons are items of the join, drawn as in any group. The text is not part of the input's name, so put a unit in the field's label if it has to be announced.
- A floating label never applies, as for any member.

#### Attached text and a field with buttons, deprecated

django-crispy-forms' `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons` are deprecated. The pack still draws them in this version, with a `DeprecationWarning` each time, and stops in the next minor version. Each is a `Join` of one field:

| Deprecated | Write instead |
|---|---|
| `PrependedText("amount", "$")` | `Join(HTML("$"), "amount")` |
| `AppendedText("weight", "kg")` | `Join("weight", HTML("kg"))` |
| `PrependedAppendedText("budget", "$", ".00")` | `Join(HTML("$"), "budget", HTML(".00"))` |
| `FieldWithButtons("query", StrictButton("Go"))` | `Join("query", StrictButton("Go"))` |

The text was drawn inside the input's daisyUI wrapper and is now an item of the join beside the input. A `Field` as the first item of a `FieldWithButtons` becomes a `Field` member of the group, and its `css_id`, `css_class` and attributes go to the `Join`. A size, colour or variant reaches the input, the text and the buttons as described above.

Python shows a `DeprecationWarning` under a test runner, or when you run with `python -W default`, so run your tests to find the layouts that need changing. The pack records the four in `mvp_forms.deprecation.RETIRING`, with what replaces each, and warns through `mvp_forms.deprecation.retiring_layout_object` when it draws one, so you call neither.

### Size, colour and variant

State a size, a colour and a variant once, in Python, and the pack adds daisyUI's modifier for each to every input it draws for the form. You write no class on any widget. The statement is a `FormChoices`, set as the `daisyui` attribute of the form's helper:

```python
from crispy_forms.helper import FormHelper
from django import forms
from mvp_forms.modifiers import Choice, FormChoices


class SettingsForm(forms.Form):
    name = forms.CharField()
    notes = forms.CharField(widget=forms.Textarea)
    newsletter = forms.BooleanField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(
            size="sm",
            color="primary",
            variant="ghost",
            fields={"notes": Choice(color=None)},
        )
```

It takes effect with `{{ form|crispy }}` and with `{% crispy form %}`, whether or not the form has a layout, and wherever a field sits in one. Set it on the helper's instance, as above, and not as a class attribute of a `FormHelper` subclass: django-crispy-forms passes a helper's instance attributes on to the templates and leaves its class attributes behind, so a class attribute would not reach everything the pack draws.

The names are daisyUI's own, and nothing else is accepted. For inputs:

- size: `xs`, `sm`, `md`, `lg`, `xl`
- colour: `neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning`, `error`
- variant: `ghost`, for text-like inputs, textareas, selects and file inputs

For buttons, the same sizes and colours and these variants:

- variant: `outline`, `dash`, `soft`, `ghost`, `link`

The classes the names mean are written out in the tables of `Modifiers`, in `mvp_forms.modifiers`, one for sizes, one for colours and one for variants. The keyword is spelt `color`, as daisyUI spells it. The three are independent: changing one leaves the other two as they were. Every one is optional, and a form that states nothing is drawn exactly as it was before.

- `fields` gives one field a `Choice` of its own, by the field's name. Each of size, colour and variant that the `Choice` states wins over the form's for that field, and each it leaves out, which is `INHERIT` and the default, falls back to the form's. A `Choice` also states a drawing, which the form has no statement of: see "Checkbox, toggle and switch" and "Rating and range" below. `None` is the pack's ordinary drawing, so `Choice(color=None)` undoes the form's colour for that field, as `notes` does above. `INHERIT` is the one value of the type `Inherit`.
- Every input of a field takes the choices: each option of a radio or checkbox group, each select of a date, and the removal checkbox of a file field that holds a file, which takes the size and the colour.
- A choice that one kind of input has no modifier for is passed over for that kind. `variant="ghost"` leaves a checkbox, a toggle and a radio as they are and draws the text input beside them in ghost.
- A name that is not in the lists above raises `InvalidChoice`, a `ValueError`, when the form is drawn. It carries the `kind`, the `value` and the names `allowed`.
- A field in error keeps its error modifier and is drawn without the chosen colour, so the error is the only colour it shows. Its size and variant still apply.
- Hidden inputs, labels, help text, error text and the `required`, `disabled` and `readonly` attributes are never changed, and classes you put on a widget are kept.
- The size reaches every button too, as `btn-sm` and the like. A colour or a variant for the form's buttons is stated apart from the inputs', as `button_color` and `button_variant`, so `color` and `variant` reach no button and the two never touch. Buttons are described below. The size also reaches the two buttons the pack draws itself, the close button of a `Modal` and the dismiss button of an `Alert`.

### One field's own choice

One field can state a size, a colour or a variant of its own, and a drawing as well. A floating label is stated the same way: see "Floating labels" below. There are two ways, and they combine.

In a layout, wrap the field in a `Choice`. It draws what it holds, with its choice in force for everything inside it:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column, Layout, Row
from django import forms
from mvp_forms.modifiers import Choice, FormChoices


class SearchForm(forms.Form):
    search = forms.CharField()
    name = forms.CharField()
    city = forms.CharField()
    notes = forms.CharField(widget=forms.Textarea)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(size="sm", color="primary")
        self.helper.layout = Layout(
            Choice("search", size="lg"),
            Choice(Row(Column("name"), Column("city")), color=None),
            "notes",
        )
```

Here `search` is large and keeps the form's colour, `name` and `city` keep the form's size and lose its colour, and `notes` takes the form's choices. A `Choice` may hold a `Row`, a `Fieldset` or any other layout object, and a `Choice` inside a `Choice` is merged over the outer one, each of its five kinds on its own, so the inner one wins for what it states. You can also wrap fields already in a layout, with `helper["search"].wrap(Choice, size="lg")`.

For a form drawn without a layout, name the field in `FormChoices`, as `notes` was in the section above: `FormChoices(fields={"search": Choice(size="lg")})`. It works with `{{ form|crispy }}` and with `{% crispy form %}`, and changes no other field.

When both are given for a field, the `Choice` in the layout wins over the one in `fields`, which wins over the form's, for each of size, colour and variant on its own, and the drawing is taken from the first of the two that states one. What a `Choice` leaves out is inherited, and `None` is the pack's ordinary drawing: `Choice("notes", color=None)` undoes the form's colour for that field and keeps its size. A size, colour or variant that the field's input has no modifier for raises `InvalidChoice` when the form is drawn, because you asked for it by name. The form's own statement is passed over for such an input.

### Buttons

A `Submit`, `Reset`, `Button` or `StrictButton` takes the form's `size`, `button_color` and `button_variant`, in a layout and when added with `helper.add_input`. The names are the sizes and colours listed above and the variants `outline`, `dash`, `soft`, `ghost` and `link`. A choice is stated for one button by wrapping it in a `Choice`, as below, and for every button in the form by `size`, `button_color` and `button_variant` of `FormChoices`.

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Reset, Submit
from django import forms
from mvp_forms.modifiers import Choice, FormChoices
from mvp_forms.layout import StrictButton


class ConfirmForm(forms.Form):
    name = forms.CharField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(
            size="sm", button_color="neutral", button_variant="outline"
        )
        self.helper.layout = Layout(
            "name",
            Submit("save", "Save"),
            Reset("clear", "Clear"),
            Choice(StrictButton("Delete", type="submit"), color="error"),
        )
```

Here every button is small and outlined, `Delete` is in the error colour and the others are neutral, and the text input is small. Wrap one button in a `Choice` to give it a choice of its own: what the `Choice` states wins over the form's, what it leaves out is inherited, and `None` is the ordinary drawing. A `Choice` takes the same `color` and `variant` for a button as for a field, and the form's `button_color` and `button_variant` are the ones it is merged over.

- A `Submit` is drawn `btn-primary` unless a colour is stated for it, by `button_color` or by a `Choice`. Then only the colour you stated is written. A `btn-primary` you pass as `css_class` is kept.
- Your `css_class`, `css_id` and attributes are kept on every button, and a `Hidden` is never changed.
- The close button of a `Modal` and the dismiss button of an `Alert` are drawn by the pack and belong to their containers. They take the form's `size`, or the size of a `Choice` around the container, and nothing else: `button_color`, `button_variant` and a `Choice`'s colour and variant pass them by, and a `Choice` around the container is never checked against them.
- The statement reaches a button as the context name `daisyui`, which django-crispy-forms copies from the helper, so it works under whatever name the page gives its form, and with `{% crispy form %}`. Buttons are drawn only by the tag: `{{ form|crispy }}` draws no layout and no helper.

### Checkbox, toggle and switch

A boolean field, which is any field whose widget is a `CheckboxInput` or a subclass of one, such as a `BooleanField`, is drawn as a checkbox. To draw it another way, state a `drawing` in a `Choice`, in a layout or by the field's name, the same two ways as a size or a colour:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.modifiers import Choice, FormChoices


class SettingsForm(forms.Form):
    remember = forms.BooleanField(required=False)
    notify = forms.BooleanField(required=False)
    publish = forms.BooleanField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(
            size="sm", fields={"notify": Choice(drawing="toggle")}
        )
        self.helper.layout = Layout(
            "remember",
            "notify",
            Choice("publish", drawing="switch", color="primary"),
        )
```

Here `remember` is a checkbox, `notify` is a toggle and `publish` is a switch in the primary colour, all small. The three drawings are:

- `"checkbox"`, daisyUI's checkbox. It is what a boolean field is drawn as when no drawing is stated, and stating it changes nothing.
- `"toggle"`, daisyUI's toggle: the same checkbox input with the class `toggle` in place of `checkbox`.
- `"switch"`, daisyUI's toggle again, with `role="switch"` on the input, so assistive technology announces a switch and not a checkbox. daisyUI has no separate switch, so a toggle and a switch look the same. The role replaces a `role` written on the widget's own attributes.

Each is still one `<input type="checkbox">` with the field's name, inside the label a checkbox sits in, so a form posts and cleans to `True` and `False` exactly as it does with checkboxes. The pack adds no script. A bound or initial `True` is drawn checked in every drawing, and a field in error keeps an error modifier of its own, `toggle-error`, as a checkbox keeps `checkbox-error`. A toggle and a switch are never widened. A toggle and a switch keep what a checkbox has: the label is tied to the input, the help text and the errors describe it, a required field carries the required marker, and a disabled field is disabled.

- The drawing is stated one field at a time. `FormChoices` has no `drawing` of its own, so a form cannot say that all its boolean fields are toggles. Name each one in `fields`, or wrap it in a `Choice`.
- A `Choice` in a layout wins over the one in `fields`, and a `Choice` that leaves the drawing out takes the one around it. `None` is the ordinary drawing, so `Choice("remember", drawing=None)` undoes a drawing stated around it.
- A field that states no drawing is drawn exactly as it was before, whatever the other fields of the form state.
- A boolean field takes these three drawings. A field that holds one choice takes the rating of "Rating and range" below, a number field takes the range there, and nothing else takes a drawing: a null-boolean select, a checkbox group, a text input or anything else that is neither a `CheckboxInput` nor one of those, and neither does a button.
- A hidden boolean field is a hidden input whatever is stated for it.
- A toggle and a switch take the form's size and colour, and the field's own, like any input: `toggle-sm` and `toggle-primary` for a toggle or a switch, where a checkbox takes `checkbox-sm` and `checkbox-primary`. They have no variant. A variant stated for the form is passed over for them and one stated on the field itself raises `InvalidChoice`, as for a checkbox. A field in error keeps `toggle-error` and is drawn without the colour.

For a boolean field, a name that is not one of the three raises `InvalidChoice` with `kind="drawing"`, naming the field as `target`, with `checkbox`, `toggle` and `switch` as the names `allowed`. One of the three, `checkbox` included, stated for a field that is not a boolean field raises the same error, and `allowed` holds the drawings that field takes: `rating` for a field that holds one choice, `range` for a number field and nothing for any other. One stated around a button raises it too, with nothing allowed. A `Choice` that holds fields states its drawing for each of them, so `Choice(Row("name", "agree"), drawing="toggle")` raises for a text input `name`. `None` and `INHERIT` state nothing and never raise. A drawing stated by name in `FormChoices(fields=...)` is checked when its field is drawn, so one for a field the layout leaves out is never looked at.

### Rating and range

A field that holds one choice can be drawn as daisyUI's rating, with one star for each choice, and a number field can be drawn as daisyUI's range, a slider. A rating is for a field whose widget is a `Select` or a `RadioSelect`, or a subclass of either that still uses Django's own templates, such as a `ChoiceField`, a `TypedChoiceField` or a `ModelChoiceField`. A range is for a field whose widget is a `NumberInput` or a subclass of one, which is what an `IntegerField`, a `FloatField` and a `DecimalField` have unless they are localised. State either as any drawing is stated, with `drawing="rating"` or `drawing="range"` in a `Choice`, in a layout or by the field's name:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.modifiers import Choice, FormChoices

STARS = [(count, f"{count} stars") for count in range(1, 6)]


class ReviewForm(forms.Form):
    score = forms.ChoiceField(choices=STARS)
    comfort = forms.ChoiceField(choices=[("", "No answer"), *STARS], required=False)
    volume = forms.IntegerField(min_value=0, max_value=100, step_size=5)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(
            size="sm", color="primary", fields={"score": Choice(drawing="rating")}
        )
        self.helper.layout = Layout(
            "score",
            Choice("comfort", drawing="rating"),
            Choice("volume", drawing="range", color="accent"),
        )
```

Here `score` is a rating by its name in `FormChoices`, `comfort` is a rating in the layout and `volume` is a range in the layout, from 0 to 100 in steps of 5. The form states a small size and the primary colour, so both ratings and the range are small, the ratings are primary, and `volume` states the accent colour of its own. The form posts and cleans exactly as it does with a select, because only the way the choices are drawn changes: a person picks a star and the form receives the value of that choice, and the field and its widget are not changed.

- Each choice that has a value is one `<input type="radio">` with the field's name, in the field's order, inside an element with the class `rating`. daisyUI draws every child of a rating as a star, so a star has no `<label>` around it. It is named by an `aria-label` that holds its choice's label as plain text, unless the widget already gives the input one. The pack adds no text of its own.
- A choice whose value is the empty string is not a star. It is the way to clear the rating, drawn first, whatever its place among the choices, as the input daisyUI hides with `rating-hidden`, so that an optional field can be submitted empty and cleans to its empty value. A choice whose value is `0` is a star. A field with no empty choice offers no way to clear it.
- A bound or initial value is drawn as the star picked, and a field that holds no value is drawn with no star picked. Choices in named groups are stars in the field's order and the group names are not drawn. A field with no choices is drawn with its frame and no star. A model choice field has its empty label as the way to clear.
- A select and a radio group with the same choices are drawn as the same inputs. A select is drawn through a radio group that is made for the draw from its attributes and choices, and a radio group is drawn through a copy of itself.
- A rating keeps what a radio group has. The stars are one group in a `<fieldset>` named by a `<legend>` that holds the field's label and the required marker, and by an `aria-label` on the fieldset when the form draws no labels. The help text and the errors are drawn and describe the fieldset, each star of a field in error is `aria-invalid`, and every star of a disabled field is disabled. A field in error draws its stars in the error colour, `bg-error`. A class or an attribute you set on the widget is on every input of the rating, the one that clears included.
- A rating and a range take the form's size and colour, and the field's own, like any input, and have no variant. A variant stated for the form is passed over for them and one stated on the field itself raises `InvalidChoice`. A range takes `range-sm` and `range-primary` and the like on its input. A rating's size is on the element with the class `rating`, the group of stars, as `rating-sm`, and its colour is on each star, as daisyUI's background colour class `bg-primary`, and never on the input that clears it. A field in error keeps its error modifier and is drawn without the chosen colour: a rating's stars carry `bg-error`, a range carries `range-error`, and the size still applies.
- A rating is drawn the same through `{{ form|crispy }}` and `{% crispy form %}`, in a formset stacked or as a table, and inside a `Row`, a `Fieldset`, a `Tab` or an `AccordionGroup`. `InlineRadios` around a rating draws the rating, and a layout object that attaches text to an input leaves it as it is. A hidden field is a hidden input whatever is stated for it. The pack adds no script.

A range is one `<input type="range">` with the field's name and id and the class `range`. It is drawn through a copy of the field's widget with its type changed, by Django's own input template, so what is submitted, validated and cleaned is what a number input gives, and the field and its widget are not changed.

- A range's lowest value, highest value and step are the ones Django already writes on the field's widget: `min`, `max` and `step` from `min_value`, `max_value` and `step_size`, and the `step` a `FloatField` or a `DecimalField` gets when none is declared. The pack adds none and refuses nothing for a field that has no limits, so an `IntegerField` that declares none is drawn with none, and the slider takes the browser's own: 0 to 100 in steps of 1.
- A bound or initial value is the input's `value`. A range keeps what a number input has: the label is tied to it, the help text and the errors are drawn and describe it, a field in error is `aria-invalid` and carries `range-error`, a required field carries the required marker, a disabled field is disabled, and with labels off it is named by an `aria-label`. A class or an attribute you set on the widget is kept, and a range fills its field unless a class you set holds a width.
- A range is drawn the same through `{{ form|crispy }}` and `{% crispy form %}`, in a formset stacked or as a table, and inside a `Row`, a `Fieldset`, a `Tab` or an `AccordionGroup`. A layout object that attaches text to an input, such as `PrependedText`, draws the range with no attached text. A hidden field is a hidden input whatever is stated for it. The pack adds no script, so a person moves the slider and the value reaches the server.
- A slider always submits a number. An optional number field drawn as a range is therefore never submitted empty, however far the person has moved it. Leave a field a person may skip as a number input.
- In a formset, an extra form nobody touched still submits its slider's position, and Django compares that with the field's initial value. A field with no `initial` has nothing to match, so the form counts as changed and is validated as a filled-in form. Give the field an `initial` the slider can rest on, one within its limits and on its step: the slider is drawn there, an untouched form submits that value, and Django passes the form over as unchanged. The pack does not refuse a range whose field has no `initial`.

A field that cannot be drawn as a rating or a range raises `InvalidChoice` with `kind="drawing"` when the form is drawn, naming the field as `target`. For a rating that is a multiple select, a checkbox group, a null-boolean select, a text input, a number input, a boolean field, and a select or a radio group whose widget names a template of its own, because the pack cannot draw a rating through a template it does not own. For a range it is a field whose widget is not a number input, which includes a localised `IntegerField`, `FloatField` or `DecimalField`, whose widget is a text input, and a rating or one of a boolean field's drawings stated for a number field. The names `allowed` are the field's own: `rating` for a field that holds one choice, `range` for a number field, the three drawings of a boolean field for a checkbox, and none for the others.

### Choice widgets

A choice field can be drawn with large choices instead of a select or a column of small radios: as one row of segments, as rounded toggles, as large toggles that show a long label in full, or as cards that say what each choice means. Name one of seven widgets on the field. Each draws one `<input type="radio">` or `<input type="checkbox">` for each choice with the field's name and the choice's value, so the field validates and cleans exactly as it does with `RadioSelect` or `CheckboxSelectMultiple`. The widgets use daisyUI's classes and Tailwind's utilities and no stylesheet of the package's.

This is the public surface:

- `mvp_forms.widgets.ScaleSelect`, a single choice drawn as one row of segments
- `mvp_forms.widgets.PillSelect` and `mvp_forms.widgets.PillSelectMultiple`, one choice and several drawn as rounded toggles
- `mvp_forms.widgets.ChipSelect` and `mvp_forms.widgets.ChipSelectMultiple`, one choice and several drawn as large toggles
- `mvp_forms.widgets.CardSelect` and `mvp_forms.widgets.CardSelectMultiple`, one choice and several drawn as cards
- the settings `low` and `high` of `ScaleSelect`, `show` and `fold_label` of the chip and card widgets, and `descriptions`, `icons`, `meta`, `columns` and `mark` of the card widgets
- the templates `mvp_forms/widgets/scale.html`, `mvp_forms/widgets/pills.html`, `mvp_forms/widgets/chips.html`, `mvp_forms/widgets/cards.html` and `mvp_forms/widgets/card_option.html`
- the script `mvp_forms/choice-fold.js`, which the chip and card widgets name in their media

```python
from django import forms

from mvp_forms.widgets import CardSelect, ChipSelectMultiple, PillSelect, ScaleSelect


class SurveyForm(forms.Form):
    recommend = forms.ChoiceField(
        choices=[(score, str(score)) for score in range(11)],
        widget=ScaleSelect(low="Not at all likely", high="Extremely likely"),
    )
    colour = forms.ChoiceField(
        choices=[("red", "Red"), ("green", "Green"), ("blue", "Blue")],
        widget=PillSelect,
    )
    interests = forms.MultipleChoiceField(
        choices=INTERESTS,
        widget=ChipSelectMultiple(show=["cycling", "cooking"]),
    )
    plan = forms.ChoiceField(
        choices=[("basic", "Basic"), ("premium", "Premium")],
        widget=CardSelect(descriptions={"basic": "One user."}, columns=2),
    )
```

Every setting is keyword-only. A setting a widget does not have, or a value a setting cannot take, raises an error that names the setting when the widget is made. The widgets work on every field Django draws with a radio group or a checkbox group: `ChoiceField`, `TypedChoiceField`, `ModelChoiceField`, `MultipleChoiceField`, `TypedMultipleChoiceField` and `ModelMultipleChoiceField`. A scale holds one value, so it has no multiple widget.

#### Which lists each suits

| Widget | Suits |
|---|---|
| `ScaleSelect` | An ordered set of up to eleven short choices, such as 0 to 10. The segments narrow as their number grows. |
| `PillSelect`, `PillSelectMultiple` | A short set of short labels, such as colours. A long label does not wrap. |
| `ChipSelect`, `ChipSelectMultiple` | A longer set, or labels of any length. A chip shows its label in full and wraps it. |
| `CardSelect`, `CardSelectMultiple` | Choices that need explaining, with an icon, a short line and a description. |

#### Settings

| Widget | Setting | Takes | What it does |
|---|---|---|---|
| `ScaleSelect` | `low`, `high` | text, or a lazy translation | The words under the first and the last segment. Each is optional, and a scale with none draws none. A screen reader reads the words with the first and the last choice. |
| chip and card widgets | `show` | a collection of values | The values of the choices that stay on show. With none given every choice is on show. It is read as text, so a primary key matches, and a value the field does not offer is passed over. |
| chip and card widgets | `fold_label` | text, or a lazy translation | The words on the button that shows the folded choices, after a plus sign. Without it the button says "More options", which is translatable. |
| card widgets | `descriptions` | a mapping from a value to text | The softer text under a choice's label. It is escaped unless marked safe. |
| card widgets | `icons` | a mapping from a value to markup | The icon of a choice, drawn as the markup given, so mark it safe. The package names no icon set. |
| card widgets | `meta` | a mapping from a value to text | A short line above a choice's label. It is escaped unless marked safe. |
| card widgets | `columns` | `1`, `2` or `3` | The number of cards across on a wide screen, 2 by default. One card sits across on a narrow screen. Any other number raises when the widget is made. |
| card widgets | `mark` | `"end"` or `"start"` | The side of the card the radio or checkbox is drawn on. With `"end"`, the default, a card draws its icon, its text and then its mark. With `"start"` it draws the mark, the text and then the icon. Any other value raises a `ValueError` naming `mark` when the widget is made. |

Each mapping is optional for every choice, and a choice a mapping does not name is drawn with its label alone. A mapping is read by the choice's value as text, so a `ModelChoiceField` is keyed by primary key. A mapping keyed by a value the field does not offer is passed over.

#### Clearing a single choice

A choice whose value is the empty string is not drawn among the others. A single-choice widget draws it after them as the way to say "none", and choosing it submits the field empty. A model choice field's empty label is that choice when the field is given `blank=True`, because Django drops the empty label of a field drawn as a radio group otherwise, and a `ChoiceField` is given `("", "No answer")`. A field with no empty choice offers no way to clear it. A multiple widget draws such a choice as any other, since clearing a multiple field is unticking its choices. A choice whose value is `0` is drawn among the others.

#### The fold

A chip or card widget given `show` draws every choice in one row or grid, in the field's order. A choice that is not named and not chosen carries `data-choice-folded`, and a `<button type="button">` follows the choices, hidden in the markup. For chips the button is drawn as a chip, and for cards as a card-shaped tile, each with a plus sign and "More options" or the words in `fold_label`. A chosen choice is never folded, so a bound or initial value is always on show. When no choice would stay on show, nothing is folded, and when none would be folded, no button is drawn.

Which choices matter often depends on the person, so `show` can be set on the form's own copy of the widget in `__init__`. Another form made from the same class is not affected.

```python
class InterestsForm(forms.Form):
    interests = forms.MultipleChoiceField(
        choices=INTERESTS, widget=ChipSelectMultiple, required=False
    )

    def __init__(self, *args, usual=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["interests"].widget.show = set(usual)
```

- The control is a native `<button>`, so the keyboard operates it.
- Without the script every choice is shown and the button stays hidden, so a person chooses any choice and submits the form.
- With the script, the choices marked as folded that are not chosen are hidden on load, and the button is shown. Pressing it shows them in place, in the field's order, removes the button and moves the focus to the first choice shown.
- The script acts on choices added to the page after it has loaded, such as a row added to a formset or a form that htmx swaps in, and acts once on each button however many times the page includes it. It writes no inline script and uses no inline handler.
- A disabled field's button still shows the folded choices, so a person can read them, and none can be chosen.
- A form drawn again after a failed submission draws every choice the person had chosen on show.

The widgets of the chip and the card name `mvp_forms/choice-fold.js` in their media, and the scale and the pills name no script. Render `{{ form.media }}` in the page template, or load `{% static 'mvp_forms/controls.js' %}` and then `{% static 'mvp_forms/choice-fold.js' %}` yourself. `{% crispy form %}` writes the form's media inside the form, and `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write none. A project that uses no chip or card widget never loads the script.

#### Size and colour

The widgets take the form's size and colour and the field's own, as any input does, and have no variant. A variant stated for the form is passed over for them, and one stated on the field raises `InvalidChoice` with `kind="variant"`. A drawing stated for a field that uses one of them raises `InvalidChoice` with `kind="drawing"`, since the widget is already the drawing.

- A scale, the pills and the chips are drawn as daisyUI's `btn`. The size is the button's size modifier, such as `btn-sm`, and the colour is written on a chosen choice with Tailwind's `checked:` state utilities, such as `checked:bg-primary`, because daisyUI has no modifier that colours a checked button.
- A card holds its label and its extras, and its mark is daisyUI's `radio` or `checkbox`, which takes the form's size and colour like any radio or checkbox. A card has no size of its own, so its size is its mark's. The card's edge and tint take the colour through `has-checked:` utilities, and with no colour stated they are drawn in the primary colour.
- A field in error is drawn in the error colour in place of the stated one, a card's edge and mark included, and the size still applies.

#### Frame, errors and where they are drawn

Each widget is a group: a fieldset named by a legend that holds the field's label and the required marker, with the help text and the errors describing it. Each input is `aria-invalid` when the field is in error and disabled when the field is. A choice is named by an `aria-label` that holds its label as plain text, unless the widget already gives it one, and a scale names its first and last choice by the words at their end as well. A class or an attribute you set on the widget is kept on every input, the one that clears included.

The widgets are drawn the same through `{{ form|crispy }}` and `{% crispy form %}`, in a formset stacked or as a table, and inside a `Row`, a `Fieldset`, a `Tab`, an `AccordionGroup` or a `Modal`. A host project replaces any of their templates as it replaces any other of the pack's (see [Replacing one template](https://github.com/django-mvp/django-mvp-forms#replacing-one-template)). A subclass of one of the widgets is drawn as its parent is. Choices in named groups are drawn in the field's order and the names of the groups are not drawn.

#### The classes the widgets share

Three classes in `mvp_forms.widgets` hold what the seven share, for a project that writes a choice widget of its own in the same shape:

- `ChoiceLayout` goes before `RadioSelect` or `CheckboxSelectMultiple`. It lists the choices in the field's order without the names of groups, names each input by its label, and sets the empty choice of a single-choice widget apart as `clearing`. A subclass sets `choice_component` and `input_classes`.
- `FoldedChoices` builds on `ChoiceLayout` and adds `show`, `fold_label` and the split of the choices into those on show and those in the fold.
- `CardChoices` builds on `FoldedChoices` and adds `descriptions`, `icons`, `meta`, `columns` and `mark`.

#### What the choice widgets do not support

- A second tap on a chosen single choice that clears it. The empty choice is the way to clear.
- Reordering the choices in the browser, and folding by a count of choices instead of by named values.
- Hiding the other choices once one is chosen.
- An icon set, and icons on pills, chips or a scale.
- Headings for choices in named groups.
- A stylesheet of the package's own.

### Floating labels

A floating label is daisyUI's own: the label sits inside the field and takes the place of its placeholder while the field is empty, then moves to the field's edge once it is focused or holds a value. State it once for the form, or for one field, the same two ways as a size or a colour. You write no template and no class. The statement is `label="floating"`, in `FormChoices` for the form and in `Choice` for a field:

```python
from crispy_forms.helper import FormHelper
from django import forms
from mvp_forms.modifiers import Choice, FormChoices


class SignInForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(
        widget=forms.PasswordInput, help_text="At least eight characters"
    )
    country = forms.ChoiceField(choices=[("de", "Germany"), ("uk", "United Kingdom")])
    notes = forms.CharField(widget=forms.Textarea, required=False)
    remember = forms.BooleanField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(
            label="floating", fields={"notes": Choice(label=None)}
        )
```

Here `email`, `password` and `country` have a floating label, `notes` has its ordinary label, and `remember` is drawn as it is without the statement. It takes effect with `{{ form|crispy }}` and with `{% crispy form %}`, whether or not the form has a layout, and in each form of a formset drawn stacked. In a layout, wrap the field in a `Choice`: `Choice("email", label="floating")`.

The label is drawn once, in a `<label class="floating-label">` that holds the input and is tied to it by `for`. The required marker is inside it. daisyUI hides that label while the field is empty, so the pack writes the label's text into the placeholder of an input or a textarea, followed by the marker when the field is required, as in `placeholder="Email *"`. Someone looking over an empty form can see which fields are required. Once the label has moved to the edge, daisyUI hides the placeholder, so the marker is shown once in either state. The input carries `required`, which is what tells assistive technology the field is required. The marker on the label is hidden from it, but a placeholder is exposed as written, so a screen reader that reads the placeholder out may read the marker too. A placeholder you set on the widget is kept as you wrote it, with no marker added. A select has no placeholder, and its label sits at the edge from the start, marker included. The help text and the errors are drawn as they are for any field, with the input's `aria-describedby` and `aria-invalid` unchanged, and the form posts and cleans to the same data as with ordinary labels. Size, colour and variant apply as they do on any field: the form's, an entry in `FormChoices(fields=...)` and a `Choice` in a layout, the layout winning over the entry and the entry over the form's, as under "One field's own choice". A floating field takes the same modifier it takes with an ordinary label, and one in error carries its error modifier and no colour.

- A floating label is for an input, a textarea or a select drawn on its own. The form's statement is passed over, with no error, for every other field: a checkbox, a toggle, a radio group, a checkbox group, a file input, a rating, a range, a multi-widget field, a date drawn as three selects, and a field drawn with attached text on an input or a select, with buttons joined to it, or with no visible label by `InlineField`, and a member of a joined group. A textarea inside a `PrependedText` has no attached text to draw, so it floats.
- The same statement made for one of those fields, by name or in a layout, raises `InvalidChoice` with `kind="label"`, nothing allowed and the field as `target`. A `Choice` around a `FieldWithButtons` is stated for its buttons too, and they are drawn first, so there the `target` is the first button. A name other than `floating` raises it too, with `floating` as the name allowed. `None` undoes the form's statement for a field and never raises.
- An empty field with no placeholder of your own is given its label's text as its placeholder, which is how daisyUI shows the label in place. A select has none. A placeholder you set on the widget is kept.
- A disabled field is drawn with its ordinary label, so a person can still see what it is, and is never an error. The field is disabled when its form field has `disabled=True`, when its widget has a `disabled` attribute, or when it is drawn with a `disabled` option. A field disabled only by a `<fieldset disabled>` around it is not detected, so give it `Choice(label=None)`. A read-only field floats.
- With `form_show_labels` off no label is drawn, so nothing floats and the input is named by an `aria-label`. A field with no label text is drawn as any field with none is. A formset drawn as a table shows each label as its column heading, so nothing floats there and nothing raises.
- The label is escaped as every label is. In the placeholder it is plain text.

### What is refused and what is passed over

A name daisyUI does not have is refused when the form is drawn, never written as a class that does nothing. It raises `InvalidChoice`, a `ValueError` carrying `kind` (`"size"`, `"color"`, `"variant"`, `"drawing"` or `"label"`), the `value` you stated and the names `allowed`. It is raised for a choice stated for the form's inputs, for its buttons (`button_color` and `button_variant`), on one field by name, on one field with a `Choice` in a layout, and on one button. When it was stated on a field or a button, `target` names it: the field's name, or a button's name, or the content of a `StrictButton`. For a choice stated for the form, `target` is `None`. What is stated for the form is checked whenever a form is drawn, so `{{ form|crispy }}`, which draws no button, still reports a mistake in `button_color`.

A choice stated for the form that a kind of input has no modifier for is passed over, with no error: `variant="ghost"` leaves a checkbox, a toggle, a radio group and a checkbox group as they are and the rest take it. The same choice stated on one of those fields raises, and so does any choice stated on a field whose widget the pack does not draw as an input of its own, because you asked for it by name.

A floating label stated for the form is passed over for every field that cannot take one, listed under "Floating labels", with no error. Stated on one of them it raises `InvalidChoice` with `kind="label"`, the field as `target` and nothing allowed, and so does one stated around a button. A name other than `floating` raises it with `floating` allowed.

A `Join` that holds a layout object it cannot join, which is anything but a field name, a `Field`, a `Choice`, a button and an `HTML` (a subclass of `HTML` still raises it), or a field it cannot draw as an input or a select, raises `InvalidMember`, from `mvp_forms.layout`, when the form is drawn. It is a `ValueError` carrying `member`: the layout object's class name, or the field's name. Nothing is passed over, because a field is named in the group on purpose. See "Joined groups".

A name in `FormChoices(fields=...)` that is not a field of the form raises `UnknownField`, a `KeyError` whose `names` lists them, when a field of the form is drawn.

A `Choice` in a layout is checked against each field and button it holds, as a choice stated on each of them. `Choice(Row("name", "agree"), variant="ghost")` raises for a checkbox `agree`, which has no ghost, and a `Choice` holding a field and a button needs a variant both have. Size and colour apply to every kind, so a `Choice` that states only those can hold anything.

The `daisyui` attribute of the helper a form carries as `form.helper` must be a `FormChoices`: anything else, `None` included, raises `TypeError` when a field of the form is drawn. Leave the attribute off to state nothing. A page variable that happens to be called `daisyui` and is not a `FormChoices` is ignored, and so is such a value on a helper handed to the tag on its own, as `{% crispy form helper %}`, where the pack cannot tell it from the page's. Keep the statement on the helper the form carries: with `{% crispy form helper %}` the inputs still read `form.helper`, and the buttons only the helper that draws them.
### Formsets

A formset is drawn when you hand it to the pack, as a form is, and it needs no work per form. A plain formset, a model formset and an inline formset are all drawn the same way:

```django
{% load crispy_forms_tags %}

{% crispy formset %}
```

`{% crispy formset %}` follows the formset's helper, which is the `FormHelper` you give `{% crispy formset helper %}` or the one on the formset. `{{ formset|crispy }}` draws the forms and the management form with no `<form>` element around them and no helper. With no choice made, the formset is drawn stacked: every form one after another.

What is drawn:

- the management form, once, as its four hidden inputs, ahead of the forms
- each form in a `<fieldset>` of its own that holds that form's fields and no other form's, drawn as a panel exactly as a `Fieldset` is, through `daisyui/layout/fieldset.html`
- every hidden field of every form, such as a model formset's primary key or an inline formset's foreign key, inside its form's `<fieldset>`
- each form's fields as the pack draws them in a single form, with the same label, required marker, help text, errors and input
- one `<form>` element around the whole formset, never one per form, unless the helper's `form_tag` is off, and the CSRF token once for a post form
- through `{% crispy formset %}`, the formset's media once, unless `include_media` is off, and the helper's buttons once, after the last form. `{{ formset|crispy }}` draws neither, as for a single form

A helper's layout is applied to each form. A form drawn through a layout shows the fields the layout names and its hidden fields, so the `DELETE` and `ORDER` fields that Django adds to a formset are drawn only when the layout names them.

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit

helper = FormHelper()
helper.layout = Layout("name", "quantity", "DELETE")
helper.add_input(Submit("save", "Save"))
```

A layout that names `DELETE` or `ORDER` needs every form to have that field. With `can_delete_extra=False` the extra forms have no `DELETE` field, and django-crispy-forms raises for a field a form does not have while `DEBUG` is on. Leave `DELETE` out of the layout for such a formset, or draw it as a table.

The two templates are `daisyui/whole_uni_formset.html`, which `{% crispy formset %}` asks for, and `daisyui/uni_formset.html`, which `{{ formset|crispy }}` asks for and the first includes.

#### A legend for each form, and forms that collapse

How each form's panel is drawn is stated on the helper, with `StackedForms` from `mvp_forms.formsets` as the `forms` of the helper's `FormChoices`:

```python
from mvp_forms.formsets import StackedForms
from mvp_forms.modifiers import FormChoices

helper.daisyui = FormChoices(
    forms=StackedForms(legend="Line {{ number }}", collapsible=True)
)
```

- `legend` is drawn as each panel's legend. It is a template rendered against the page's context with `number`, the form's position counting from one, and `form`, the form, so `'{{ form.name.value|default:"New member" }}'` names each form by a value it holds. With no legend the panels have none.
- `collapsible` makes each legend open and close its form, as it does for a collapsible `Fieldset`. A collapsible form starts closed unless `open=True`.
- a form holding an error of any kind is drawn open, with the error mark a collapsible fieldset carries beside its legend, whatever `open` says
- the ids of a form's panel start with the form's prefix, so no two forms share one

`StackedForms` raises `ValueError` for `open=True` on forms that are not collapsible, and for collapsible forms with no legend to open them by. The statement is read from the helper the formset carries as `formset.helper` too, so it reaches `{{ formset|crispy }}`.

#### As a table

To draw the same formset as a table, set the helper's template. Nothing else changes, and `{% crispy formset helper %}` stays as it is:

```python
helper = FormHelper()
helper.template = "daisyui/table_inline_formset.html"
```

What is drawn:

- one daisyUI `table`, with a row for each form and a column for each visible field, in the form's own order, inside an element with Tailwind's `overflow-x-auto` so a wide table scrolls instead of widening the page
- a heading for each visible field, holding its label and, for a required field, the required marker
- each input named by an `aria-label` equal to its label, and described by its help text when it has any. A radio or checkbox group keeps its `<fieldset>`, which carries the `aria-label`
- every hidden field in the first cell of its form's row, with no heading and no cell of its own
- the management form, the `<form>` element, the CSRF token, the media and the helper's buttons as in the stacked layout
- the table inside one panel, drawn as a `Fieldset` is, which carries Tailwind's `min-w-0` so the table can still scroll inside it
- no table and no panel at all for a formset with no forms, though the management form is still drawn so the formset can be posted back

Every form stays one row, so it is the whole table that takes a legend and collapses. State it with `TablePanel` from `mvp_forms.formsets` as the `table` of the helper's `FormChoices`:

```python
from mvp_forms.formsets import TablePanel
from mvp_forms.modifiers import FormChoices

helper.daisyui = FormChoices(
    table=TablePanel(
        legend="Order lines ({{ formset.initial_form_count }})", collapsible=True
    )
)
```

The legend is a template rendered against the page's context with `formset` added. A collapsible table starts closed unless `open=True`, and a table holding an error in any of its rows is drawn open, with the error mark beside its legend. `TablePanel` raises `ValueError` as `StackedForms` does. Both take their three arguments and their checks from `FormsetPanel`, which is not stated on a helper itself.

A helper's layout is not applied in a table: every visible field of the form gets a column. The columns are the first form's visible fields and every form is taken to have the same ones. A form that lacks one of them has an empty cell there.

#### Errors

Every error is drawn once, next to what it belongs to, in both layouts:

- a field's error under its input, which the input's `aria-describedby` names
- a form's own errors, its form-wide errors and those of its hidden fields, in the form's own container when stacked, and in the first cell of the form's row in a table. The row's `aria-describedby` names them, and a row with none carries no `aria-describedby`
- errors that belong to the formset as a whole, such as a minimum or maximum number of forms, once in an element with `role="alert"` ahead of the forms, outside every form's container and above the table

`formset_error_title` is drawn at the top of the formset-wide element when the helper sets it. A formset with no such error draws no such element, and with `form_show_errors` off none of the three kinds is drawn. `{{ formset|as_crispy_errors }}` draws the formset-wide errors on their own, through `daisyui/errors_formset.html`.

#### Delete and order inputs

When a formset has `can_delete` or `can_order` on, each form's delete input is drawn as the pack's checkbox and its order input as the pack's number input, the same as a boolean or an integer field in a single form. In the table each has a column of its own, with a heading and an `aria-label`. What a posted form reports in `deleted_forms` and `ordered_forms` is Django's, read from the inputs as drawn.

A form that has no delete field, such as an extra form of a formset with `can_delete_extra=False`, leaves that cell empty, so every row has as many cells as there are headings. A form that was marked for deletion and is drawn again after a failed post keeps its delete input ticked.

A form marked for deletion is left out of the formset's validation by Django, but it still holds its own field errors, and they are drawn with it when the page comes back.

The pack draws a formset and nothing around it. It draws no empty form to copy, adds no script, and has no view: adding and removing rows in the browser, handling the post and saving belong to django-mvp or to your own code.

### Replacing one template

A host project replaces one template of the pack by putting a file at the same path where Django finds it first. The replacement stands in for that template wherever the pack draws it, in every form of the project, and every other template stays the pack's. It needs nothing but the file: no setting of the pack's, no Python and no change to a form. A replacement is a whole template, since the pack's templates have no blocks to override, and it is the host project's own: the pack adds nothing to it and does not check it. A layout object's own `template=`, a helper's `field_template` and a helper's `template` still win for the form that sets them.

A replacement is found by one of two routes, and the last column of the list below says which:

- The templates outside `daisyui/widgets/` and `mvp_forms/widgets/` are found through `TEMPLATES`. Put the replacement in a directory listed in `DIRS`, or in the `templates` directory of an app listed in `INSTALLED_APPS` before `mvp_forms`.
- The templates under `daisyui/widgets/` and `mvp_forms/widgets/` are loaded by the form renderer, and Django's default renderer does not read `TEMPLATES`. It looks in Django's own form templates and then in the `templates` directory of each installed app, in order, so with the default renderer a replacement is found only in an app listed before `mvp_forms`. A project that keeps it in a `DIRS` directory sets `FORM_RENDERER = "django.forms.renderers.TemplatesSetting"` and adds `"django.forms"` to `INSTALLED_APPS`, so Django's own widget templates are still found.

An app listed after `mvp_forms` is never used. Once django-crispy-forms has loaded `daisyui/field.html`, `daisyui/uni_form.html`, `daisyui/uni_formset.html`, `daisyui/whole_uni_form.html` or `daisyui/whole_uni_formset.html` it keeps it in memory, so restart the development server after you add or edit a replacement for one of those five.

#### A required marker of your own

The pack draws a required field's marker with `daisyui/required_marker.html`, a star that assistive technology skips. To draw an abbreviation with a translated title instead, put this file at `daisyui/required_marker.html` in a directory listed in your `TEMPLATES` setting's `DIRS`:

```django
{% load i18n %}{% if field.field.required %} <abbr title="{% translate "required" %}">*</abbr>{% endif %}
```

Every required field in the project now carries that marker, in its label, in a group's legend and in a table's column heading, and every other template is still the pack's. The template reads `field`, which is what its row in the list below says it is handed.

#### The templates

Each row is one template the pack distributes, apart from the django-cotton components under `cotton/`, which are documented with their component (see "Toolbar dropdown"). `Draws` says what it draws. `Handed` lists the names the pack's own template reads from outside itself, which a replacement can read too: a value Django or django-crispy-forms supplies is listed by its name alone, and `drawn` and `table`, which the pack supplies, are listed one level down, by the part read, as `drawn.is_group`. A template that sets `drawn` or `table` itself is not handed it and lists none, and `daisyui/frame.html` and `daisyui/field_body.html` are handed `drawn` by whichever template includes them. `Found by` is the route above.

The pack's own template tags also read the page's context, which no template shows. For example `daisyui_field` reads `form_show_labels`, `form_show_errors` and `wrapper_class`, and `daisyui_layout_object` reads `form` and `template_pack`. A replacement that calls a tag gets what the pack's template gets. The list covers what is written in a template and not what the tags read.

Two tags carry the form's size to the buttons the pack draws inside a container. `{% daisyui_button_size "btn-sm" %}` writes the class of the size stated for the form, or by a `Choice` around the layout object, and the class it is given when none is stated. django-crispy-forms draws a `Modal` with no context, so no tag in `daisyui/layout/modal.html` can read the form's size: the template writes the class `daisyui-size` on its close button, a `Choice` around the modal replaces it with its own size, and `{% daisyui_sized form.form_html %}` in `daisyui/display_form.html` replaces what is left with the form's, or removes it. A replacement for `daisyui/display_form.html` that draws `{{ form.form_html }}` without that tag leaves `daisyui-size` on the button, where it does nothing, and a replacement for `daisyui/layout/modal.html` that leaves the class out draws a close button that keeps one size. Both are `mvp_forms.choices.write_size` at work, which you do not call.

| Template | Draws | Handed | Found by |
|---|---|---|---|
| `daisyui/whole_uni_form.html` | The whole form that `{% crispy form %}` draws: the `<form>` element when the helper asks for one, a CSRF token for a post, the fields and the helper's buttons. | `csrf_token`, `disable_csrf`, `flat_attrs`, `form`, `form_method`, `form_tag` | `TEMPLATES` |
| `daisyui/display_form.html` | The form's media, its form-wide errors and then its fields, or the form's own `form_html` in their place when it has one, drawn through `{% daisyui_sized %}`, which writes the form's size on the close button of each `Modal` in it. | `form`, `form_show_errors`, `include_media` | `TEMPLATES` |
| `daisyui/uni_form.html` | The form's media, its form-wide errors and each of its fields with no `<form>` element around them, which is what the `crispy` filter asks for when it is given a form. | `field_template`, `form`, `form_show_errors`, `include_media` | `TEMPLATES` |
| `daisyui/errors.html` | The errors of the form as a whole in one alert under the helper's error title, and nothing for a form that has none. | `form`, `form_error_title` | `TEMPLATES` |
| `daisyui/error_alert.html` | The alert that holds the errors of a whole form or formset, which `daisyui/errors.html` and `daisyui/errors_formset.html` include: each error in a paragraph under an optional title, and nothing when there are no errors. | `errors`, `title` | `TEMPLATES` |
| `daisyui/inputs.html` | The helper's buttons and inputs, with the hidden inputs first and the rest in a row. | `inputs` | `TEMPLATES` |
| `daisyui/field.html` | One field: the pack draws the field's widget and the frame puts it in place. | `field` | `TEMPLATES` |
| `daisyui/frame.html` | The frame around a field's widget: a daisyUI fieldset holding the label, or the legend of a group, with the required marker, and then the field's body, and a hidden field is its input alone. | `drawn.group_description`, `drawn.is_floating`, `drawn.is_group`, `drawn.is_single_checkbox`, `drawn.label_text`, `drawn.show_labels`, `drawn.wrapper_class`, `field`, `label_class` | `TEMPLATES` |
| `daisyui/field_body.html` | What sits inside the frame: the widget, which may be a single checkbox in its own label, have text attached, have buttons joined to it or sit in a floating label, then the field's help text and its errors, which `daisyui/field_messages.html` draws. | `buttons`, `drawn.appended`, `drawn.attached_class`, `drawn.attached_tag`, `drawn.has_attached_text`, `drawn.is_floating`, `drawn.is_joined`, `drawn.is_single_checkbox`, `drawn.join`, `drawn.prepended`, `drawn.render`, `drawn.show_labels`, `field`, `field_class`, `label_class` | `TEMPLATES` |
| `daisyui/field_messages.html` | A field's help text, with the id that the input's description names, and its errors in one element with an id of its own, unless the form turns errors off. A joined group draws it once for each of its members. Inside a `ToolbarInline` the help text is left out. | `daisyui_toolbar_inline`, `field`, `form_show_errors` | `TEMPLATES` |
| `daisyui/messages.html` | The help text, with the id that the input's description names, and the errors in one element with an id of its own, which `daisyui/field_messages.html` and the box of each vocabulary of a concepts field include. Inside a `ToolbarInline` the help text is left out. | `daisyui_toolbar_inline`, `errors`, `form_show_errors`, `help_text`, `id` | `TEMPLATES` |
| `daisyui/required_marker.html` | The marker a required field's label and a required column's heading carry, and nothing for an optional field. | `field` | `TEMPLATES` |
| `daisyui/multifield.html` | A field inside a `MultiField`, drawn as any field is: it reads nothing itself and passes `field` on to `daisyui/field.html`. | `field` | `TEMPLATES` |
| `daisyui/layout/fieldset.html` | A `Fieldset`: a daisyUI fieldset drawn as a panel, with its legend, its description and its fields, and for a collapsible one the checkbox that opens and closes it. | `fields`, `fieldset`, `fieldset_id`, `fieldset_in_error`, `fieldset_open`, `legend` | `TEMPLATES` |
| `daisyui/layout/error_mark.html` | The hidden text that tells assistive technology a container holds a field in error, which a fieldset, a tab and an accordion group include: a `<span>` with the id `id` and `-error`, which the container's `aria-describedby` names. | `id` | `TEMPLATES` |
| `daisyui/layout/form_text.html` | A `FormText`, and the description of a `Fieldset`: the text in a `<div>` with its size, its colour and your classes. | `attrs`, `classes`, `css_id`, `text` | `TEMPLATES` |
| `daisyui/layout/div.html` | A `Div`: a `<div>` holding its fields, or the pane of a tab when it is one. | `div`, `fields` | `TEMPLATES` |
| `daisyui/layout/row.html` | A `Row`: a `<div>` that lays its fields out along a row. | `div`, `fields` | `TEMPLATES` |
| `daisyui/layout/column.html` | A `Column`: a `<div>` that takes an equal share of its row and holds its fields. | `div`, `fields` | `TEMPLATES` |
| `daisyui/layout/tab.html` | A `TabHolder`: a `<div>` holding the tabs it is given, whose radio inputs share one group name. | `content`, `tabs` | `TEMPLATES` |
| `daisyui/layout/tab-pane.html` | One `Tab`: a radio input that names and selects it, and its pane holding its fields. | `div`, `fields` | `TEMPLATES` |
| `daisyui/layout/tab-link.html` | Nothing: django-crispy-forms renders it for every tab and hands the result to `daisyui/layout/tab.html` as `links`, which the pack's `tab.html` does not draw, so a replacement shows only beside a replacement of `tab.html` that draws `links`. |  | `TEMPLATES` |
| `daisyui/accordion.html` | An `Accordion`: a `<div>` stacking its groups. | `accordion`, `content` | `TEMPLATES` |
| `daisyui/accordion-group.html` | An `AccordionGroup`: a collapsible `<details>` with its name as the summary, holding its fields. | `div`, `fields` | `TEMPLATES` |
| `daisyui/layout/modal.html` | A `Modal`: a `<dialog>` with its title, its fields and a button that closes it, open when a field in it fails. The button carries the class `daisyui-size` where its size goes, which whatever draws around the modal replaces. | `fields`, `modal` | `TEMPLATES` |
| `daisyui/layout/alert.html` | An `Alert`: its content in an element with `role="alert"`, and a button that dismisses it when it can be dismissed, sized by `{% daisyui_button_size %}`. | `alert`, `content`, `dismiss` | `TEMPLATES` |
| `daisyui/layout/toolbar_dropdown.html` | A `ToolbarDropdown`: a button and the popover panel it opens, holding its fields with a Clear and an Apply button at its foot, and the link to the dropdown's stylesheet after the first one a page draws. | `align`, `apply_on_change`, `attrs`, `chosen`, `css_class`, `fields`, `id`, `invalid`, `label`, `several`, `size`, `stylesheet` | `TEMPLATES` |
| `daisyui/layout/toolbar_inline.html` | A `ToolbarInline`: a row holding its fields, each drawn with no label above it and no help text. | `attrs`, `css_class`, `fields`, `id` | `TEMPLATES` |
| `daisyui/layout/multifield.html` | A `MultiField`: a fieldset with its label as the legend, holding its fields. | `fields_output`, `multifield` | `TEMPLATES` |
| `daisyui/layout/buttonholder.html` | A `ButtonHolder`: a row holding its buttons. | `buttonholder`, `fields_output` | `TEMPLATES` |
| `daisyui/layout/formactions.html` | `FormActions`: a row holding its buttons. | `fields_output`, `formactions` | `TEMPLATES` |
| `daisyui/layout/button.html` | A `StrictButton`: a `<button>` element holding its content. | `button` | `TEMPLATES` |
| `daisyui/layout/baseinput.html` | A `Submit`, `Button`, `Reset` or `Hidden`: one `<input>` with the type, name and value the layout object gives it. | `input` | `TEMPLATES` |
| `daisyui/layout/prepended_appended_text.html` | A `PrependedText`, `AppendedText` or `PrependedAppendedText`: a field with text before or after its input, in the field's frame. Deprecated with them. | `crispy_appended_text`, `crispy_prepended_text`, `field` | `TEMPLATES` |
| `daisyui/layout/field_with_buttons.html` | A `FieldWithButtons`: a field's input joined to its buttons, in the field's frame. Deprecated with it. | `div`, `field` | `TEMPLATES` |
| `daisyui/layout/join.html` | A `Join`: the visible members, the buttons and the text as the children of one element that carries `join`, the hidden members after it and the help text and errors of each member. A group of several fields is a fieldset with the group's label as its legend. A group of one field, `lone`, is drawn in that field's frame under a label for its input. | `form_show_labels`, `hidden`, `inputs`, `join`, `label_class`, `lone`, `members`, `required` | `TEMPLATES` |
| `daisyui/layout/join_element.html` | The opening tag of the element that carries `join`, with its id, the classes you gave the group and its attributes, which `daisyui/layout/join.html` and `daisyui/field_body.html` include. The template that includes it writes the closing tag. | `join`, `join_class` | `TEMPLATES` |
| `daisyui/layout/join_member.html` | One member of a `Join`: a field drawn as an input or a select of the join, or as its hidden input when it is hidden. | `field` | `TEMPLATES` |
| `daisyui/layout/join_text.html` | The text of an `HTML` in a `Join`: an item of the join framed as an input, with the size, colour and variant an input of the group takes. | `classes`, `text` | `TEMPLATES` |
| `daisyui/layout/inline_field.html` | An `InlineField`: a field with no visible label, named by an `aria-label`, in the field's frame. | `field` | `TEMPLATES` |
| `daisyui/layout/uneditable_input.html` | An `UneditableField`: a field's input disabled and showing the field's value, in the field's frame. | `field` | `TEMPLATES` |
| `daisyui/layout/radioselect_inline.html` | An `InlineRadios`: a radio group with its options along a line, in the field's frame. | `field` | `TEMPLATES` |
| `daisyui/layout/checkboxselectmultiple_inline.html` | An `InlineCheckboxes`: a checkbox group with its options along a line, in the field's frame. | `field` | `TEMPLATES` |
| `daisyui/whole_uni_formset.html` | The whole formset that `{% crispy formset %}` draws: the `<form>` element when the helper asks for one, a CSRF token for a post, the forms and the helper's buttons. | `csrf_token`, `disable_csrf`, `flat_attrs`, `formset`, `formset_method`, `formset_tag` | `TEMPLATES` |
| `daisyui/uni_formset.html` | The formset's media, its management form, its formset-wide errors and its forms one after another, each drawn as a panel through `daisyui/layout/fieldset.html`, which is what the `crispy` filter asks for when it is given a formset. | `form_show_errors`, `formset`, `include_media` | `TEMPLATES` |
| `daisyui/errors_formset.html` | The errors of the formset as a whole in one alert under the helper's formset error title, and nothing for a formset that has none. | `formset`, `formset_error_title` | `TEMPLATES` |
| `daisyui/table_inline_formset.html` | A formset as one table inside a panel, chosen by setting the helper's `template`: the `<form>` element, the management form, the formset-wide errors and the helper's buttons around it. | `csrf_token`, `disable_csrf`, `flat_attrs`, `form_show_errors`, `formset`, `formset_method`, `formset_tag`, `include_media` | `TEMPLATES` |
| `daisyui/table_inline_formset_table.html` | The table itself, with a row for each form and a column for each visible field, drawn inside the panel through `daisyui/layout/fieldset.html`. | `field_template`, `form_show_errors`, `formset` | `TEMPLATES` |
| `daisyui/widgets/group.html` | A radio group or a checkbox group with its options one under another. | `widget` | `FORM_RENDERER` |
| `daisyui/widgets/inline_group.html` | A radio group or a checkbox group with its options along a line, wrapping onto the next line. | `widget` | `FORM_RENDERER` |
| `daisyui/widgets/group_options.html` | The options of a radio group or a checkbox group, each an input in a label of its own, under a nested fieldset where the choices have group names, which the two group templates include. | `widget` | `FORM_RENDERER` |
| `daisyui/widgets/rating.html` | A field drawn as a rating: the element that holds the stars and one radio input for each choice, where `widget` also holds `rating_class`, the classes of that element, and `inputs`, the choices in the order they are drawn, the one that clears the rating first. | `widget` | `FORM_RENDERER` |
| `daisyui/widgets/select_date.html` | A date drawn by `SelectDateWidget`: a select for each part of the date, side by side. | `widget` | `FORM_RENDERER` |
| `daisyui/widgets/joined_parts.html` | A multi-widget drawn through Django's own multi-widget template whose visible parts are all inputs or selects: the visible parts side by side in one daisyUI join, then any hidden parts. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/partial_date.html` | A partial date drawn by `PartialDateInput` or `PartialDateSelect`: one element that holds a year, a month and a day side by side, each a part of one field. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/image.html` | An image field drawn by `ImageInput`: a thumbnail of the stored image, the file input or, with `show_input=False`, a button over the thumbnail that opens the file picker, the removal checkbox of an optional field, a revert button and a status line, each carrying the `data-image-input-` hook its script reads. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/point.html` | A point drawn by `PointInput`: a latitude input and a longitude input, each inside its own daisyUI `input` frame that shows its name before it. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/framed_parts.html` | The parts of a point or a range, each inside its own daisyUI `input` frame that shows its name before it, two to a row from `sm` up. `point.html` is this template alone, and `range.html` includes it when the range is neither joined nor drawn without a label. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/range.html` | A range input drawn by `RangeInput`, `DateRangeInput` or `DateTimeRangeInput`: two inputs, each inside its own daisyUI `input` frame that shows its end's name, the two frames joined when `joined` is set, or both inputs in one frame with the separator between them when `compact` is set. In a form with labels off, the field's label in the first frame. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/scale.html` | A single choice drawn by `ScaleSelect`: one row of segments, one radio input for each choice, the words for the two ends under the row where they are given, and the choice that clears the field after it, where `widget` also holds `options`, the choices in the order they are drawn without the one that clears, and `clearing`. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/pills.html` | A choice drawn by `PillSelect` or `PillSelectMultiple`: a wrapping row of toggles, one radio or checkbox input for each choice, where `widget` also holds `options` and `clearing`, which a single choice draws last. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/choice_input.html` | One input of a scale, pill, chip or card widget, which each of those templates includes for every choice: the radio or checkbox with the name, value and attributes of `option`, marked `data-choice-folded` when `folded` is set. | `folded`, `option` | `FORM_RENDERER` |
| `mvp_forms/widgets/chips.html` | A choice drawn by `ChipSelect` or `ChipSelectMultiple`: a wrapping row of large toggles, every choice in the one row with the folded ones marked `data-choice-folded`, a hidden button that shows them, and the choice that clears a single choice after the row, where `widget` also holds `shown`, `folded`, `fold_label` and `clearing`. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/cards.html` | A choice drawn by `CardSelect` or `CardSelectMultiple`: a grid of cards with the folded cards marked and the hidden button of `chips.html` drawn as a card-shaped tile, one to three cards across on a wide screen by `columns`, and the choice that clears a single choice after the grid, where `widget` also holds `shown`, `folded`, `fold_label`, `columns`, `mark`, `choice_class` and `clearing`. | `widget` | `FORM_RENDERER` |
| `mvp_forms/widgets/card_option.html` | One card drawn by `cards.html`: a label holding the icon tile where an icon is given, the short line, the choice's label and the description where given, and the input as the card's mark, at the start with the icon moved to the end, or at the end, by `widget.mark`, the label drawn on the page's base background with a base-300 edge, drawn faded when its input is disabled, and taking the classes of `widget.choice_class` for the edge and tint of a chosen card. | `option`, `widget` | `FORM_RENDERER` |
| `daisyui/widgets/clearable_file_input.html` | A clearable file input: the link to the file held, a removal checkbox when the field is optional, and the file input, where `widget` also holds `removal_class`, which the pack adds for the removal checkbox's size and colour. | `widget` | `FORM_RENDERER` |
| `daisyui/widgets/attrs.html` | The attributes of a widget or of one of its options, written inside the tag that includes it. | `widget` | `FORM_RENDERER` |

#### A supported package's templates

A template under `django_tomselect/` or `controlled_vocabularies/` is a template of that package that the pack extends or replaces. It is not a replacement for one of the pack's own, and it has no `Handed` column because what it reads is the package's own context.

| Template | Draws | Found by |
|---|---|---|
| `django_tomselect/tomselect.html` | django-tomselect's own template with one block added: an option that carries an `optgroup` key is listed under a heading of that name. | Application directories: list `mvp_forms` before `django_tomselect` in `INSTALLED_APPS`, since the first app that has the template supplies it and the other is never used. |
| `controlled_vocabularies/widgets/concepts_by_vocabulary.html` | The search boxes of django-controlled-vocabularies' `ConceptsByVocabularyField`, each framed, labelled and described as the pack draws a field, with its errors listed under it as `<ul id="<box id>_error">`. Replaces django-controlled-vocabularies' own. | Application directories: list `mvp_forms` before `controlled_vocabularies` in `INSTALLED_APPS`. |

#### When a listed template changes

A listed path, and the names a template is handed, change only through one minor version in which the old one still works. For that version a replacement at the old path is still drawn, and it raises a `DeprecationWarning` naming the old path and what replaces it. A project with nothing at the old path sees no warning. Python shows a `DeprecationWarning` under a test runner, or when you run with `python -W default`, as it does Django's own, so run your tests to find a replacement that needs moving. A name a template is handed that is renamed or withdrawn keeps its value under the old name for that version. The CHANGELOG entry of that release says what changed and what replaces it. The pack records the paths it has moved away from in `mvp_forms.deprecation.WITHDRAWN` and asks `mvp_forms.deprecation.host_template` whether your project has a template at one, so you call neither.

A path on its way out stays a row of the table for as long as it is honoured, with what replaces it said in its `Draws` cell. The paths django-crispy-forms itself chooses, such as `daisyui/field.html`, change only if django-crispy-forms changes them.

The markup and the class names inside a template of the pack are not part of this promise and can change in any release. A replacement that copied the old markup keeps drawing it until its owner updates it.

#### The template tags a replacement calls

A replacement copied from one of the pack's templates calls the pack's tags and filters, loaded with `{% load daisyui %}`. Two of them are public, and change only as a listed path does:

- `{% daisyui_field field as drawn %}` hands a field's template `drawn`, the pack's drawing of the field. The templates of the layout objects that decorate a field add options to it, such as `prepended=crispy_prepended_text`, `join=div` or `disabled=True`, and those options are promised with it, as are the parts of `drawn` listed above for `daisyui/frame.html` and `daisyui/field_body.html`.
- `{% daisyui_button input as drawn %}` hands a button's template `drawn`, the pack's drawing of a `Submit`, `Button`, `Reset` or `StrictButton`, with its classes as `drawn.css_class` and, for a `StrictButton`, its attributes as `drawn.flat_attrs`.

A release that renames one of the two, or one of their options, keeps the old name working for one minor version. For that version the old name raises a `DeprecationWarning` naming the new one, and the CHANGELOG says what replaces it.

Every other tag and filter of the pack is internal: `daisyui_button_size`, `daisyui_sized`, `daisyui_host_template`, `daisyui_layout_object`, `daisyui_formset_table` and the filters `daisyui_classes`, `daisyui_shown`, `daisyui_date_part` and `daisyui_tab_group`. Any release can rename, change or remove one, a patch release included, so a replacement that calls one may need changing when you upgrade. A tag that no longer exists fails with `TemplateSyntaxError` the first time the template is drawn, so your tests find it.

### django-tomselect

The pack draws the select widgets of [django-tomselect](https://github.com/OmenApps/django-tomselect) so that they sit in a daisyUI form as a stock select does. It covers the single and the multiple widget, over a model and over a list of choices: `TomSelectModelWidget`, `TomSelectModelMultipleWidget`, `TomSelectIterablesWidget` and `TomSelectIterablesMultipleWidget`, which `TomSelectModelChoiceField`, `TomSelectModelMultipleChoiceField`, `TomSelectChoiceField` and `TomSelectMultipleChoiceField` build. django-tomselect is not a dependency of the package. Only `mvp_forms.countries` imports it, where it is installed, for its autocomplete view, so a project without it is drawn as before.

`{{ form|crispy }}` and `{% crispy form %}` need nothing from you for these widgets. They write daisyUI's `select` class on the `<select>` with `w-full`, the size, the colour and the variant stated for the form or for the field, and `select-error` in place of the colour on a field in error, exactly as for a stock select. A disabled field carries the `disabled` attribute and its label is tied to the select. Tom Select copies the classes of the element it replaces to the wrapper it builds, so the wrapper is a daisyUI select, and the dropdown sits inside it and takes its size from it. The package ships one stylesheet, `mvp_forms/tomselect.css`, that draws Tom Select controls, whether django-tomselect builds them or this package's own [Tom Select widgets](https://github.com/django-mvp/django-mvp-forms#tom-select-widgets) do. It fits Tom Select's own parts, its tags, its dropdown and its clear button, inside them. Every colour, radius and size in it comes from the daisyUI theme, so a control follows the theme as a stock select does, and the stylesheet styles nothing outside a control, other than the list of a select marked `data-open-list`, which sits beside its select. The pack writes a link to the stylesheet straight after each django-tomselect control it draws, after the markup django-tomselect writes, so a page that draws one loads it with nothing more from you. A browser fetches it once however many links a page holds. A select in error, one that carries `aria-invalid="true"`, has its control drawn in the theme's error colour, as `select-error` draws a stock select.

#### What to install and load

1. Install django-tomselect and set it up as its documentation says. A model-backed widget reads the current request, so `django_tomselect.middleware.TomSelectMiddleware` is in `MIDDLEWARE`.
2. List `mvp_forms` in `INSTALLED_APPS`, as above, so that Django's static files finder serves `mvp_forms/tomselect.css`.
3. On every page that draws a django-tomselect select, load django-tomselect's two stylesheets and its script. The pack links `mvp_forms/tomselect.css` itself:

```django
{% load static %}
<link rel="stylesheet" href="{% static 'django_tomselect/vendor/tom-select/css/tom-select.default.css' %}" />
<link rel="stylesheet" href="{% static 'django_tomselect/css/django-tomselect.css' %}" />
<script src="{% static 'django_tomselect/js/django-tomselect.min.js' %}"></script>
```

The stylesheets can be loaded in any order. django-tomselect's also arrive with a form's media, which `{% crispy form %}` writes beside the form, after anything in the page's head, and `mvp_forms/tomselect.css` is written to win either way. Without `mvp_forms/tomselect.css` daisyUI hides whatever overflows a select, so the dropdown, which Tom Select builds inside the wrapper, would be cut off, and a single control would draw two carets. A page that also loads the stylesheet in its head is drawn the same.

On Django 6.1, django-tomselect's `{% tomselect_media %}` tag writes no links and logs an error, because form media holds objects where it expects strings. Load the files by path, as above, or through form media, which `{% crispy form %}` writes beside the form. The controls work on Django 6.1 when their files are loaded.

The package also distributes one template of its own for django-tomselect, `django_tomselect/tomselect.html`, which extends django-tomselect's template of the same path. It is listed with the other templates, under [a supported package's templates](https://github.com/django-mvp/django-mvp-forms#a-supported-packages-templates), and Django finds it ahead of django-tomselect's own only when `mvp_forms` is listed before `django_tomselect` in `INSTALLED_APPS`.

#### One look

The look that is supported is django-tomselect's `default`, which is what its `css_framework` setting holds unless you change it. The Bootstrap 4 and Bootstrap 5 looks are not supported: leave `DEFAULT_CSS_FRAMEWORK` out of the `TOMSELECT` setting or set it to `default`.

#### Size, colour, variant and state

A control takes the size, the colour and the variant stated for the form or for the field by the rules of [Size, colour and variant](https://github.com/django-mvp/django-mvp-forms#size-colour-and-variant), with the names a stock select takes. State them as for any other field:

```python
from crispy_forms.helper import FormHelper
from django import forms
from django_tomselect.app_settings import PluginClearButton, TomSelectConfig
from django_tomselect.forms import TomSelectChoiceField

from mvp_forms.modifiers import FormChoices


class TripForm(forms.Form):
    country = TomSelectChoiceField(
        config=TomSelectConfig(
            url="country-autocomplete",
            value_field="value",
            label_field="label",
            plugin_clear_button=PluginClearButton(),
        ),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(size="sm", color="primary")
```

A control is drawn at rest, focused, in error, disabled and open. A control in error is drawn with the error state and none of the colour stated. The label, the required marker, the help text and the errors are tied to the select as they are to a stock select.

#### Plugins

The clear button, `PluginClearButton`, and the remove button on each tag of a multiple control, `PluginRemoveButton`, are drawn. Another plugin works and keeps django-tomselect's own look. Support for another is added when a project asks for it.

#### Tagging

Tagging is a multiple control that offers to add what was typed. Each value is a tag with a remove button, and when the typed text matches no option the dropdown begins with a line to add it, set apart from the options below by a rule. Turn it on with `create=True` in the `TomSelectConfig` of a multiple control that has `PluginRemoveButton`, and the stylesheet draws the tags, the tag the keyboard is on and the line that offers to add a value.

In a multiple control, text typed to find a value stays in the box after the value is picked with Enter. That is Tom Select's default, which django-tomselect does not change. Adding a new value empties the box.

The pack draws the control and nothing more. Saving a new value is yours: django-tomselect posts it as it posts any other, and what your view does with it is up to you. The field has to accept it first, and django-tomselect's stock fields do not. `TomSelectMultipleChoiceField` and `TomSelectModelMultipleChoiceField` reject a value that is not among their choices, so a form with a new tag comes back in error. Write a field of your own that accepts any value, as the demo's `TagsField` does:

```python
from django import forms
from django_tomselect.app_settings import PluginRemoveButton, TomSelectConfig
from django_tomselect.forms import TomSelectMultipleChoiceField


class TagsField(TomSelectMultipleChoiceField):
    def clean(self, value):
        if self.required and not value:
            raise forms.ValidationError(
                self.error_messages["required"], code="required"
            )
        return list(value or [])


class ArticleForm(forms.Form):
    keywords = TagsField(
        config=TomSelectConfig(
            url="keyword-autocomplete",
            value_field="value",
            label_field="label",
            create=True,
            plugin_remove_button=PluginRemoveButton(),
        ),
        required=False,
    )
```

`cleaned_data["keywords"]` is then a list of strings, whether or not each is among the options, and your view decides which of them to save.

#### Grouping

An option can be listed under a heading. Give the option an `optgroup` key whose value is the heading, and every option that carries the same value is listed under it. An option with no `optgroup` key, or an empty one, is listed with no heading. django-tomselect draws the headings and has no setting that names an option's group, so the pack's `django_tomselect/tomselect.html` tells Tom Select to read the group from `optgroup`. You write no template.

A value the control already holds when the page is drawn is added by django-tomselect with its value and label only. If you keep chosen options in the dropdown with `hide_selected=False`, that one is listed with no heading until it is fetched again.

This works only when `mvp_forms` is listed before `django_tomselect` in `INSTALLED_APPS`, because Django uses the first template of a name that it finds. With the order reversed the control is still drawn, with its options in one flat list.

A view names the group on each result. A view over a list of choices does it in `get_iterable`; a view over a model does it in `hook_prepare_results`, from a field it asked for in `value_fields`:

```python
from django_tomselect.autocompletes import (
    AutocompleteIterablesView,
    AutocompleteModelView,
)

from shop.models import Product

ROCKS = {"Igneous": ["Basalt", "Granite"], "Sedimentary": ["Chalk", "Shale"]}


class RockAutocomplete(AutocompleteIterablesView):
    iterable = True

    def get_iterable(self):
        return [
            {"value": rock, "label": rock, "optgroup": group}
            for group, rocks in ROCKS.items()
            for rock in rocks
        ]


class ProductAutocomplete(AutocompleteModelView):
    model = Product
    search_lookups = ["name__icontains"]
    value_fields = ["id", "name", "category__name"]

    def hook_prepare_results(self, results):
        for result in results:
            result["optgroup"] = result.pop("category__name")
        return results
```

A project that has a `django_tomselect/tomselect.html` of its own keeps the grouping by extending the template of the same name: `{% extends "django_tomselect/tomselect.html" %}`. Django resolves that to the next template of that name, which is the pack's, and the pack's extends django-tomselect's.

#### In a modal and in a table

A control works inside a `Modal` layout object and inside a formset drawn as a table with no change to either. The stylesheet does two things for them. An open control is lifted above the controls after it, and the two boxes that would otherwise cut off its dropdown, daisyUI's modal box and the scroller around a table, show what overflows them for as long as a dropdown inside is open. A modal or a table that has been scrolled loses its scroll position while that lasts, because a box that shows its overflow does not scroll. Give a form in a modal a prefix, so that the ids and the button names inside it do not repeat those of the page. The formset's own prefix keeps the controls of each row apart.

#### Loaded by htmx

A form that htmx swaps into the page has its controls started as it arrives, provided `use_htmx` is on. Turn it on once, for every control, in the `TOMSELECT` setting:

```python
TOMSELECT = {"DEFAULT_CONFIG": {"use_htmx": True}}
```

Without it a control's script starts the control when the document finishes loading, and a swapped-in form is not a document load. The package changes nothing to make this automatic. Give each form you fetch a prefix of its own, such as one that counts the fetches, so that a second copy swapped in beside or over the first does not repeat its ids. The stylesheet needs nothing more, since it is already loaded by the page that fetches. A page reached by htmx navigation starts its controls in the same way.

#### What of django-tomselect is not supported

- django-tomselect's token widget, `TomSelectTokenWidget`, which the stylesheet does not style.
- django-tomselect's Bootstrap looks.
- A floating label, text attached to a control, buttons joined to it and a joined group that holds it. The pack does not change what it draws when one is asked for.

#### The release tested

The support is tested against django-tomselect 2026.6.2, which the development dependencies name as the least release. That release declares Django up to 6.0, and its controls work on Django 6.1, apart from the `{% tomselect_media %}` tag above. Which releases of django-tomselect are supported is stated here.

### Tom Select widgets

A Django choice field whose options are known when the form is built can be drawn as a [Tom Select](https://tom-select.js.org/) control by naming a widget on it. The widget draws Django's own select, holding every choice of the field as an option, and a script the form's media names turns it into a searchable control in the browser. No view and no URL answer for the options, and no JavaScript of yours is needed. The widgets add nothing to validation, so a field cleans and validates exactly as it did.

This is the public surface:

- `mvp_forms.widgets.TomSelect`, for a field where a person picks one value
- `mvp_forms.widgets.TomSelectMultiple`, for a field where a person picks several values
- `mvp_forms.widgets.TimeZoneSelect`, a `TomSelect` that lists timezones under their regions, described under [django-timezone-field](https://github.com/django-mvp/django-mvp-forms#django-timezone-field)
- the attribute `data-tom-select`, which holds the settings the script reads as JSON on the widget's `<select>`
- the attributes `data-none-text` and `data-count-text`, which hold the two words of a [counted control](https://github.com/django-mvp/django-mvp-forms#a-counted-control) on its `<select>`, and which the script copies to the box Tom Select builds to hold the chosen values
- the script `mvp_forms/tomselect.js` and the copy of Tom Select the package ships, which the widget names in its media with both stylesheets
- the event `mvp-forms:tomselect`, which the script sends from each select once its control has started, with the Tom Select instance in `event.detail.tomselect`

```python
from django import forms

from mvp_forms.widgets import TomSelect, TomSelectMultiple


class ArticleForm(forms.Form):
    topics = forms.MultipleChoiceField(
        choices=[("geology", "Geology"), ("volcanology", "Volcanology")],
        widget=TomSelectMultiple,
    )
    section = forms.ChoiceField(
        choices=[("", "No section"), ("earth", "Earth"), ("ice", "Ice")],
        required=False,
        widget=TomSelect,
    )
```

`TomSelectMultiple` works on every field Django draws with a multiple select: `MultipleChoiceField`, `TypedMultipleChoiceField` and `ModelMultipleChoiceField`. `TomSelect` works on every field Django draws with a single select: `ChoiceField`, `TypedChoiceField` and `ModelChoiceField`. Each field receives what the stock `SelectMultiple` or `Select` hands it. Choices written in groups are drawn as option groups, as Django draws them, and a subclass of either widget is drawn and started as its parent is. A `help_text`, an error and a label stay tied to the control, and a disabled field has a disabled control.

A control for a single value holds the choice a stock select would show as chosen. A required field with no empty choice starts out holding its first choice. An optional field needs an empty choice, which `ModelChoiceField` writes itself and a `ChoiceField` is given as `("", "No section")`. Tom Select leaves the empty choice out of its dropdown. A person returns the field to no value by focusing the control and pressing Backspace, and the form then submits an empty entry for it.

The pack draws the select as it draws any select, with the size, colour and variant stated for the form or the field and `select-error` on a field in error. The widget writes the attribute through `build_attrs`, so it is the same whether the form is drawn with `{{ form|crispy }}`, `{% crispy form %}`, `{{ field|as_crispy_field }}` or Django's own form rendering. The `attrs` you give the widget are kept. In Django's own rendering the classes come from you and not from the pack, so the control is in Tom Select's own look.

#### Settings

These settings change the control. Each is a keyword-only argument of the widget, and a setting you do not state is not written, so Tom Select's own default applies.

| Argument | Widget | What it does |
| --- | --- | --- |
| `placeholder` | both | Text shown while the control holds no value. |
| `clear_button` | both | `True` adds a button that empties the control. |
| `open_list` | both | `True` keeps the list of options open under the search box, as [A list that stays open](https://github.com/django-mvp/django-mvp-forms#a-list-that-stays-open) describes. `"fill"` makes it take the room its container leaves. |
| `remove_button` | `TomSelectMultiple` | `True` adds a button to each chosen value that removes that value alone. |
| `max_items` | `TomSelectMultiple` | The largest number of values that can be chosen, a whole number above zero. |
| `counted` | `TomSelectMultiple` | `True` shows how many values are chosen in place of the values, as [A counted control](https://github.com/django-mvp/django-mvp-forms#a-counted-control) describes. |
| `none_text` | `TomSelectMultiple` | What a counted control shows while it holds no value. `"Nothing selected"` unless stated. |
| `count_text` | `TomSelectMultiple` | What a counted control shows after the number of values it holds. `"selected"` unless stated. |

```python
from django import forms
from django.utils.translation import gettext_lazy as _

from mvp_forms.widgets import TomSelect, TomSelectMultiple


class ArticleForm(forms.Form):
    topics = forms.MultipleChoiceField(
        choices=[("geology", "Geology"), ("volcanology", "Volcanology")],
        widget=TomSelectMultiple(
            placeholder=_("Pick up to three topics"),
            clear_button=True,
            remove_button=True,
            max_items=3,
        ),
    )
    section = forms.ChoiceField(
        choices=[("", "No section"), ("earth", "Earth"), ("ice", "Ice")],
        required=False,
        widget=TomSelect(placeholder=_("Pick a section"), clear_button=True),
    )
```

The settings arrive in `data-tom-select` under Tom Select's own names. The example above writes `placeholder` and `maxItems` for the first field, and a `plugins` list holding `clear_button` and `remove_button`. A lazy translation is accepted as a placeholder and is turned into text when the form is drawn, so it is in the language of the request. The settings are the same whichever way the form is drawn, and in the empty form of a formset.

A widget refuses a setting that cannot be right when the form class is defined, so the mistake shows at import and not on a page. A `ValueError` names the argument for a placeholder, a `none_text` or a `count_text` that is not text or is empty, for `clear_button`, `remove_button` or `counted` that is not `True` or `False`, and for a `max_items` that is a boolean, is not a whole number or is below one. It also names `none_text` or `count_text` given to a widget that is not counted, and `remove_button` on a counted widget, whose values are not shown. `TomSelect` has none of the settings only `TomSelectMultiple` has, and given one it raises `TypeError`.

Tom Select does not search a single control by typing while it holds a value, so a person clears it or clicks an option, and the clear button makes that visible. `max_items=1` makes Tom Select draw the control as a single one while the form still receives a list. The two buttons are Tom Select plugins, which the copy of Tom Select the package ships carries, as [What to load](https://github.com/django-mvp/django-mvp-forms#what-to-load-for-the-tom-select-widgets) says.

#### A counted control

`counted=True` draws a multiple control that shows how many values it holds, such as "3 selected", in place of a tag for each. Each option in the dropdown has a tick beside it once it is chosen, and the search box sits at the top of the dropdown rather than in the control. It suits a list where the values chosen matter less than finding and ticking them, and where tags would push the form about as they are added.

```python
from django import forms
from django.utils.translation import gettext_lazy as _

from mvp_forms.widgets import TomSelectMultiple


class FieldworkForm(forms.Form):
    countries = forms.MultipleChoiceField(
        choices=[("de", "Germany"), ("fr", "France"), ("it", "Italy")],
        widget=TomSelectMultiple(
            counted=True,
            placeholder=_("Search"),
            clear_button=True,
            none_text=_("No country"),
            count_text=_("countries"),
        ),
    )
```

The setting turns on two of Tom Select's plugins, `checkbox_options` and `dropdown_input`, so `plugins` holds them after any button. The control shows `none_text` while it holds no value, and the number of values followed by `count_text` once it holds one. Both words are translated by default, and a lazy translation stated for either is turned into text when the form is drawn. The widget writes them on the select as `data-none-text` and `data-count-text`, the script copies them to the box Tom Select builds, and `mvp_forms/tomselect.css` draws the count from them, so a page without the stylesheet shows the tags as any multiple control does. A placeholder is shown in the search box.

Each chosen value stays in the control, out of sight, so a screen reader is still told each one by name. Backspace in an empty search box removes the value chosen last, as it does in every Tom Select control.

In a form that draws no labels, such as a row of filters above a list, a counted control would read only "2 selected". The pack draws the field's label inside its frame, so it reads "Category" and then "2 selected", in every state. Pressing the label opens the control, and the control is named by the label. A single control and a stock select are drawn the same way: see `form_show_labels` under [Template pack `daisyui`](https://github.com/django-mvp/django-mvp-forms#template-pack-daisyui).

#### A list that stays open

For a long list that people browse as much as they search, `open_list=True` keeps the list of options shown directly under the search box. Picking an option, or leaving the box, empties the search and shows the whole list again, and the list never takes focus as the page loads. The list is drawn as an input is drawn, with the input's border, corners and inset shadow, and in the error colour on a field in error. The widget writes the attribute `data-open-list` on the select, and the script and `mvp_forms/tomselect.css` do the rest, so the page writes nothing. A select you mark `data-open-list` through `attrs` is drawn the same way.

The list is `14rem` high. Set `--open-list-height` to any length with a class or a `style` on the form or any element around the field, not on the select, since the list sits beside it. `open_list="fill"` makes the list take the height its container leaves, never less than `--open-list-height`, which then defaults to `8rem`: give the element around the form a height.

```python
organisation = forms.ChoiceField(
    choices=ORGANISATIONS,
    widget=TomSelect(placeholder="Search organisations", open_list=True),
)
```

#### Groups and unavailable options

Write choices in groups as Django does, with a heading and a list of options as each pair. The control lists each option under its heading, in the order you wrote, and an option written outside every group is listed with no heading. The widget draws Django's own `<optgroup>` elements and Tom Select reads the headings from them, so there is nothing to set.

No argument of the widget marks an option unavailable. A subclass does it the way it is done for a stock select, by overriding `create_option` and giving the option the `disabled` attribute. Tom Select lists such an option and does not let a person choose it.

```python
from django import forms

from mvp_forms.widgets import TomSelectMultiple


class ClosedOfficeSelectMultiple(TomSelectMultiple):
    closed = "lyon"

    def create_option(self, name, value, *args, **kwargs):
        option = super().create_option(name, value, *args, **kwargs)
        if value == self.closed:
            option["attrs"]["disabled"] = True
        return option


class OfficesForm(forms.Form):
    offices = forms.MultipleChoiceField(
        choices=[
            ("Germany", [("berlin", "Berlin"), ("hamburg", "Hamburg")]),
            ("France", [("paris", "Paris"), ("lyon", "Lyon")]),
            ("remote", "Remote"),
        ],
        widget=ClosedOfficeSelectMultiple,
    )
```

The same override works on `TomSelect`. The attribute is for the browser. The field still checks a posted value against its choices and does not look at the attribute, as it does for a stock select, so a value that must never be accepted is refused in the field's `clean`.

#### What to load for the Tom Select widgets

The form's media brings everything a control needs: a copy of [Tom Select](https://tom-select.js.org/) 2.7.0 that the package ships, Tom Select's own stylesheet, the pack's stylesheet `mvp_forms/tomselect.css`, and the script that starts each control. A page that renders the form's media needs nothing else, and a django-mvp page renders it for every form it draws.

```django
{{ form.media }}
```

The widget's media names these files, in this order:

| Kind | File |
|---|---|
| Stylesheet | `mvp_forms/vendor/tom-select/tom-select.min.css` |
| Stylesheet | `mvp_forms/tomselect.css` |
| Script | `mvp_forms/vendor/tom-select/tom-select.complete.min.js` |
| Script | `mvp_forms/tomselect.js` |

- The copy is Tom Select's complete build, which registers every plugin the widgets can name. Its licence, the Apache License 2.0, is beside it in `mvp_forms/vendor/tom-select/`. Tom Select is a static file inside the package, not a dependency to install.
- The copy runs only on a page that has no Tom Select yet. A page that loads its own Tom Select before the form's media keeps it, and the widgets' controls are started with it. That copy must be a complete build, or one that registers the plugins the widgets name.
- A page that also draws a django-tomselect field loads Tom Select twice and nothing breaks. django-tomselect's script carries its own copy, with plugins of its own. When its script comes first, the package's copy does not run and django-tomselect's is kept. When it comes after, it replaces the package's copy before any control has started. Either way both kinds of control start, and one stylesheet draws both.
- `{% crispy form %}` writes the form's media inside the form. `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write none, so render `{{ form.media }}` in the page template.
- The script waits until the page has been parsed before it starts the controls, which is after every classic and deferred script has run, and starts them with whichever Tom Select the page holds by then. A Tom Select the page loads later than that, with `async` for example, is not used, and with none by the time the page has loaded the script writes one warning to the browser's console and leaves each select as a stock select. That is what a page with an AMD loader, such as RequireJS, gets, because the loader takes the copy of Tom Select the package ships.
- The script is a file and the widget writes no inline script and no inline handler. A page whose Content Security Policy allows scripts from its own origin, and forbids inline script, starts every control.
- A project that uses none of these widgets never loads any of these files. The pack's own templates still need no script.

A page that renders the script and not Tom Select, by loading `{% static 'mvp_forms/controls.js' %}` and `{% static 'mvp_forms/tomselect.js' %}` alone, draws every select as a stock select. Nothing is started, no error is raised in the browser, and the form submits.

#### What the Tom Select script does

The script starts a control on each `select[data-tom-select]` on the page once the page has been parsed. It starts nothing on a select that lacks the attribute, so a stock select and a select drawn by django-tomselect's widgets are left alone. A page that includes the script more than once still starts one control on each select.

It then asks `mvp_forms/controls.js`, which watches the document, for each select that is added afterwards. A select that your own script inserts, a node that holds one, a row added to a formset and a form that a library swaps into the page all get their control with no script of yours, and so does a select in a `Modal`, which is started before the dialog is opened. Each select has one control. A select moved within the page keeps the control it has, and the elements Tom Select adds as it starts a control are not mistaken for new selects. A select inside a `<template>` is inert and is not started until a copy of it is inserted into the page. A select that htmx swaps in, including the page a boosted link brings, is started once the swap has settled, because until then htmx can give it the classes of a select with the same `id` on the page being left.

It destroys the control of a select that leaves the page, alone or inside an element that is removed, as a form swapped out by htmx is. Tom Select keeps listeners on the document and the window for each control until it is destroyed, so a page that swaps forms in and out would otherwise keep the listeners of every control it had shown. The script looks once each batch of changes has been made, so a select moved within the page is back in it by then and keeps its control. A select that is put back after it was removed gets a new control.

The attribute holds a JSON object, and a widget that states no setting writes `{}`. The script reads four names from it and hands them to Tom Select: `placeholder`, `maxItems`, `plugins` and `lockOptgroupOrder`, and it turns `render.option` and `render.item`, which a widget writes as templates, into functions that put each value of an option in escaped. Those templates are written with double-quoted attributes and with no `</`, because a value is escaped for text and for a double-quoted attribute only. It also hands Tom Select `maxOptions: null`, so that every option of the field can be found by typing however many there are. Nothing else in the attribute is passed on. A plugin named in `plugins` has to be in the Tom Select the page holds. The copy the package ships, Tom Select's complete build, and django-tomselect's script carry `clear_button`, `remove_button`, `checkbox_options` and `dropdown_input`, and Tom Select's base build does not. The script also copies `data-none-text` and `data-count-text`, where the select has them, to the box that holds the chosen values.

Tom Select moves the label's `for` to the control's own input, and the script copies the select's `aria-describedby` to that input, so the label, the help text and the errors name the element that takes focus. A select that Tom Select refuses is left as it is, the error is reported in the browser's console, and the script goes on to the next select.

The label of an option is shown as text, in the dropdown and once chosen, and is never read as markup.

#### In a formset

A formset's empty form drawn into the page is itself a select the script starts, and a row copied from a row whose control has started carries Tom Select's wrapper with it. Keep the empty form in a `<template>` element and add a row from it, never by copying a started row. The script starts a control on each select of a row you add, whichever script adds the row, so long as you replace `__prefix__` in the row's markup with the form count before you insert it.

```django
<div id="lines">
  {{ formset.management_form }}
  {% for form in formset %}{{ form.as_div }}{% endfor %}
</div>
<template id="line-template">{{ formset.empty_form.as_div }}</template>
<button type="button" id="add-line">Add a line</button>
<script>
  document.getElementById("add-line").addEventListener("click", function () {
    const total = document.getElementById("id_{{ formset.prefix }}-TOTAL_FORMS");
    const markup = document.getElementById("line-template").innerHTML;
    document
      .getElementById("lines")
      .insertAdjacentHTML("beforeend", markup.replaceAll("__prefix__", total.value));
    total.value = Number(total.value) + 1;
  });
</script>
```

The row's select is submitted under the name of its row, and the control has the field's options and the settings its widget was given.

#### The event

A Tom Select setting the widgets do not carry, or one that is a JavaScript function, is set in a few lines of your own script. The script sends the event `mvp-forms:tomselect` from each select once its control has started. The event bubbles, so a listener on the document hears every select, including one added after the page loaded, and `event.detail.tomselect` is the [Tom Select instance](https://tom-select.js.org/docs/api/). Call a method on it and the control changes.

```js
document.addEventListener("mvp-forms:tomselect", (event) => {
  if (event.target.id !== "id_topics") return;
  event.detail.tomselect.setValue(["geology"]);
});
```

The event is sent once for each select, and never for a select Tom Select refused. Register the listener while the page loads, in a script that comes before or after the form's media, and it hears the controls that are already on the page. A listener registered later hears only the controls started after it, and a control already started is reached through its select: `document.getElementById("id_topics").tomselect`. Where the page's Content Security Policy forbids inline script, the listener goes in a file or carries a nonce, like any other script.

#### Which lists the widgets suit

Every option of the field is written into the page each time the form is drawn. The widgets suit a list short enough to send with the page: the days a shop opens, the topics of an article, the members of a small team. A `ModelMultipleChoiceField` over a large table writes every row, and nothing stops it. For a long list, use [django-tomselect](https://github.com/django-mvp/django-mvp-forms#django-tomselect), whose controls fetch their options from a view as a person types.

#### What the Tom Select widgets do not support

- Adding a value that is not among the field's choices. The field would reject it.
- Options loaded from a view. That is django-tomselect's.
- A Tom Select setting other than `placeholder`, `maxItems`, `plugins`, `lockOptgroupOrder` and `render`, including every setting that is a JavaScript function. The event `mvp-forms:tomselect` is the way to reach those.

### django-controlled-vocabularies

The pack draws the concept fields of [django-controlled-vocabularies](https://github.com/FAIR-DM/django-controlled-vocabularies), which search a SKOS vocabulary as you type with django-tomselect's widgets. `ConceptChoiceField` and `MultiConceptChoiceField` are drawn as any django-tomselect select is, as [django-tomselect](https://github.com/django-mvp/django-mvp-forms#django-tomselect) describes, so install and load what it lists. django-controlled-vocabularies is not a dependency of the package and no module of the package imports it.

`ConceptsByVocabularyField` draws one search box for each vocabulary it names. The pack replaces its template, `controlled_vocabularies/widgets/concepts_by_vocabulary.html`, so that each box is drawn as the pack draws a field:

- the box is framed as a field and its label is drawn in the pack's label style
- the vocabulary's definition, or the help text given to the box's field, is drawn under it as the pack's help text
- a box whose own field fails lists its errors under itself as `<ul id="<box id>_error">`, the id its select names in `aria-describedby`, and is marked `data-invalid`, while its select carries `aria-invalid="true"` and its control is drawn in the theme's error colour

Django finds the pack's template when `mvp_forms` is listed before `controlled_vocabularies` in `INSTALLED_APPS`. The pack links `mvp_forms/tomselect.css` once after the field, so its boxes open below themselves and can be clicked.

### django-countries

The pack draws the form fields of [django-countries](https://github.com/SmileyChris/django-countries) as daisyUI selects. It covers the field a `CountryField` gives a form, the field a `CountryField(multiple=True)` gives one, and either drawn by django-countries' flag widget, `CountrySelectWidget`. django-countries is not a dependency of the package, and a project without it is drawn as before. Only `mvp_forms.countries` imports it, and a project imports that module only when it wants the country controls below.

`{{ form|crispy }}` and `{% crispy form %}` need nothing from you for these fields. They write daisyUI's `select` class on the `<select>` with `w-full`, the size, the colour and the variant stated for the form or for the field, and `select-error` in place of the colour on a field in error, exactly as for a stock select. A disabled field carries the `disabled` attribute, the label is tied to the select, and the form cleans to django-countries' two-letter codes as it does under any other pack.

```python
from django import forms
from django_countries.fields import CountryField
from django_countries.widgets import CountrySelectWidget


class AddressForm(forms.Form):
    country = CountryField().formfield()
    visited = CountryField(multiple=True).formfield(required=False)
    residence = CountryField().formfield(widget=CountrySelectWidget())
```

A model form gets the first two for a model's `CountryField` with no code at all, and the third by naming the widget in its `Meta.widgets`.

#### The flag widget

`CountrySelectWidget` writes a flag image after its select and changes the image when the country changes. The pack draws the select as a daisyUI select, like any other, and leaves the flag where django-countries puts it. To show the flag inside each option instead, use the country controls below.

- The flag images are django-countries' own static files. List `django_countries` in `INSTALLED_APPS` so that Django's static files finder serves them.
- The image of `CountrySelectWidget` changes through an `onchange` handler that django-countries writes on the select. Under a Content Security Policy that forbids inline event handlers the select still works and the flag stays as the page drew it. The handler is django-countries' own, and a policy that forbids it is yours to open, as it is for [the pack's two handlers](https://github.com/django-mvp/django-mvp-forms#layout-objects).

#### Country controls with a flag in each option

`CountrySelect` and `CountrySelectMultiple` from `mvp_forms.countries` are the pack's [Tom Select widgets](https://github.com/django-mvp/django-mvp-forms#tom-select-widgets) for a country field. A person searches the countries by typing, and each country is shown with its flag before its name, in the list and in each chosen value. Every country is written into the page with the form, so the control makes no request.

```python
from django import forms
from django_countries.fields import CountryField

from mvp_forms.countries import CountrySelect, CountrySelectMultiple


class AddressForm(forms.Form):
    country = CountryField().formfield(
        widget=CountrySelect(placeholder="Search for a country", clear_button=True)
    )
    visited = CountryField(multiple=True).formfield(
        widget=CountrySelectMultiple(remove_button=True), required=False
    )
```

`CountrySelect` takes every setting `TomSelect` takes and `CountrySelectMultiple` every setting `TomSelectMultiple` takes: `placeholder`, `clear_button`, `remove_button`, `max_items` and a counted control, with the same checks and the same errors. The form cleans to django-countries' codes as it does with its own widget, and the control is drawn with the classes and attributes of any Tom Select select.

Both are the pack's Tom Select widgets with the mixin `FlaggedOptions`, which writes each country's flag on its option, states the option and item templates and draws the empty option. List it before a Tom Select widget of your own to give that widget the same flags.

A single control whose field holds no value starts holding no country. The widget draws an empty option first when the field has none, so the control never starts on the first country in the list. The widgets need django-countries and nothing else beyond what the pack's Tom Select widgets need, and the flag is the image django-countries serves for each country, so list `django_countries` in `INSTALLED_APPS`. The flag row uses Tailwind utilities written in the module, which your Tailwind build finds through the file the installation section names.

#### Countries fetched as you type

Where [django-tomselect](https://github.com/django-mvp/django-mvp-forms#django-tomselect) is installed, `mvp_forms.countries` also has `CountryAutocomplete`, a django-tomselect view that answers with every country django-countries lists, each result holding `value`, the country's code, `label`, its name, and `flag`, the address of its flag image. A search matches the name or the code, whatever the case, and results come in pages of 20 in django-countries' order. The package ships no URL, so you route the view yourself, and `country_config` configures a django-tomselect field to fetch from it with the same flag in every option.

```python
# urls.py
from django.urls import path
from mvp_forms.countries import CountryAutocomplete

urlpatterns = [
    path("countries/", CountryAutocomplete.as_view(), name="countries"),
]
```

```python
# forms.py
from django import forms
from django_tomselect.forms import TomSelectChoiceField

from mvp_forms.countries import country_config


class AddressForm(forms.Form):
    country = TomSelectChoiceField(
        config=country_config("countries", placeholder="Search for a country")
    )
```

`country_config(url, **kwargs)` takes the name of the URL and any other setting of django-tomselect's `TomSelectConfig`. It sets `value_field` and `label_field` for the view's results and a minimum query length of 0, so the list opens before anything is typed. The page holds none of the list. `CountryAutocomplete` and `country_config` exist only where django-tomselect is installed, and the widgets above import without it.

#### Countries first

django-countries can list some countries ahead of the rest, through `first` and `first_break` on a `Countries` subclass given to the field, or through its `COUNTRIES_FIRST` and `COUNTRIES_FIRST_BREAK` settings for every field. The country widgets and `CountryAutocomplete` take that with no setting of their own.

```python
from django import forms
from django_countries import Countries
from django_countries.fields import CountryField

from mvp_forms.countries import CountrySelect


class GermanSpeakingFirst(Countries):
    first = ["DE", "AT", "CH"]
    first_break = "Other"


class AddressForm(forms.Form):
    country = CountryField(countries=GermanSpeakingFirst).formfield(
        widget=CountrySelect(), required=False
    )
```

The widgets keep the countries first at the top, outside any group, and write every other country in one group headed by the break's text. The break is never a value a person can choose, and a single control starts holding no country. Without `first_break` the countries first sit at the top and no group is written. Each country is listed once, so `first_repeat` has no effect on the country controls: a country the field lists again is kept where it first comes. `grouped_at_break(choices)` does the regrouping and is public for a widget of your own that lists countries.

`CountryAutocomplete` answers from django-countries' own list. Give `as_view()` a `countries` to answer from another, as in `CountryAutocomplete.as_view(countries=GermanSpeakingFirst())`. The countries first come first in its results, and every other result carries the break's text in `optgroup`, so the fetched control lists them under that heading. A search lists the matches among the countries first above the heading. The stock select of a django-countries field is drawn as it is today, the break as an option of empty value.

#### What is not covered

- django-countries' own behaviour: its settings, its translations, the countries it lists and what a `CountryField` stores. The pack draws the field and changes none of it.
- django-countries' Django REST framework, GraphQL and admin filter support, which draw no form field.

#### The release tested

The support is tested against django-countries 9.1.0, which the development dependencies name as the least release. That release declares Django 4.2, 5.2, 6.0 and 6.1. Which releases of django-countries are supported is stated here.

### django-pint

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

### django-timezone-field

[django-timezone-field](https://github.com/mfogel/django-timezone-field) gives a form `TimeZoneFormField`, a choice of every timezone Python's `zoneinfo` knows. The pack draws it as a daisyUI select, as it draws any select, but several hundred names in one plain list are hard to use. `mvp_forms.widgets.TimeZoneSelect` draws the field as a searchable [Tom Select control](https://github.com/django-mvp/django-mvp-forms#tom-select-widgets) with the timezones listed under their regions:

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

### Input masks

A mask is a rule [IMask](https://imask.js.org/) applies to a text input as a person types: it decides what can be typed and how it is shown. The package gives a developer a widget to name on a field, and one script that hands what the widget wrote to IMask. The widgets add nothing to validation, so a field cleans and validates exactly as it did.

This is the public surface:

- `mvp_forms.widgets.PatternMaskInput`, with the three blocks it takes, `RangeBlock`, `EnumBlock` and `PatternBlock`, from the same module
- `mvp_forms.widgets.RegexMaskInput`
- `mvp_forms.widgets.NumberMaskInput`
- `mvp_forms.widgets.DynamicMaskInput`
- `mvp_forms.widgets.CoordinateMaskInput`, described under Coordinates, which writes the kind `coordinate`: the `number` kind with its bounds checked by the script instead of IMask
- the attribute `data-imask`, which holds a widget's options as JSON on its `<input>`
- the script `mvp_forms/imask.js`, which each widget names in its media
- the event `mvp-forms:imask`, which the script sends from each input once its mask is applied, with the IMask instance in `event.detail.mask`

The widgets are written for IMask 7, and the package's tests run against 7.6.1. IMask is not a dependency of the package and the package does not distribute it.

#### What to load for the mask widgets

Two things have to be on a page that draws a masked field: IMask, and the form's media, which names the script.

```django
<script src="https://cdn.jsdelivr.net/npm/imask@7.6.1/dist/imask.min.js"
        integrity="sha384-UO8YwPv//GjwHj93ZlwXcDNjv3BSxdBFUB2jtiOuL3d/a0kS9E8sYvHjTBkQI8u8"
        crossorigin="anonymous"></script>
{{ form.media }}
```

- `{% crispy form %}` writes the form's media inside the form, so the page template writes only IMask. A page with several forms drawn this way holds the script once for each of them, and the script acts once however often it is included.
- `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write no media. Render `{{ form.media }}` in the page template, or load `{% static 'mvp_forms/controls.js' %}` and then `{% static 'mvp_forms/imask.js' %}` yourself. A script loaded without `controls.js` before it logs one error in the browser's console and does nothing.
- The script waits until the page has been parsed before it looks for IMask, so it may be written before or after IMask, as long as IMask is loaded by then. An IMask loaded later than that, with `async` for example, is not found for the inputs already on the page. A project that bundles IMask exposes it as `window.IMask`, the name IMask publishes, and the widgets work as they do with the copy from a CDN.
- The script is a file and the widgets write no inline script and no inline handler. A page whose Content Security Policy allows scripts from its own origin and from the origin serving IMask, and forbids inline script, masks every field.
- A project that uses none of these widgets never loads the script. The pack's own templates still need no script.

A page that does not load IMask draws every masked field as an ordinary text input. Nothing is masked, no error is raised in the browser, and the form submits.

#### `PatternMaskInput`

The pattern is written as [IMask's pattern text](https://imask.js.org/guide.html#masked-pattern), unchanged. In it `0` stands for a digit, `a` for a letter and `*` for any character, a part in square brackets is optional, and every other character is fixed.

```python
from django import forms

from mvp_forms.widgets import PatternMaskInput


class BookingForm(forms.Form):
    phone = forms.CharField(widget=PatternMaskInput("+{49} 000 0000000"))
    reference = forms.CharField(
        widget=PatternMaskInput(
            "aa-0000", lazy=False, placeholder_char={"0": "#", "a": "a"}
        )
    )
```

`PatternMaskInput(mask, attrs=None, *, definitions=None, blocks=None, lazy=None, placeholder_char=None, overwrite=None, eager=None, display_char=None)`. Every option is written on the input under IMask's own name, and an option you do not state is not written, so IMask's default applies.

| Option | IMask's name | What it does |
|---|---|---|
| `definitions` | `definitions` | A mapping from one character to the regular expression it stands for, written as text in JavaScript's dialect: `{"S": "[1-6]"}` |
| `blocks` | `blocks` | A mapping from a name used in the pattern to a block, described below |
| `lazy` | `lazy` | `False` shows the whole pattern, with its placeholder, before anything is typed. A field nothing was typed into submits nothing, and a field partly filled in submits what is shown, placeholder characters included |
| `placeholder_char` | `placeholderChar` | One character shown in each open position, or a mapping from a definition's character to the character shown for it: `{"0": "#", "a": "a"}` |
| `overwrite` | `overwrite` | `True` has what is typed replace what is there, and `"shift"` has it replace and shift the rest |
| `eager` | `eager` | `True` writes the fixed characters ahead of the cursor, `"append"` and `"remove"` do so in one direction only |
| `display_char` | `displayChar` | The character shown in place of what was typed, for a PIN |

A mapping for `placeholder_char` may name `0`, `a`, `*` and any definition you state. For one of IMask's three own definitions the script reads the expression from IMask, so the package holds no copy of it.

A value that cannot be right raises `ValueError` when the form class is defined, and its message names the option: an empty or non-text pattern, a definition that is not one character and text, a placeholder or display character that is not one character, a block that is not one of the three classes, a `lazy` that is not `True` or `False`, an `overwrite` or `eager` that is not one of the values above, a `RangeBlock` `autofix` that is not `True`, `False` or `"pad"`, and a `PatternBlock` `repeat` that is not a whole number of at least one. An option the widget does not have is Python's own `TypeError`.

Your own `attrs` are kept. A pattern holding a quote or an angle bracket is escaped as any attribute value is.

#### Blocks

A block is a named part of a pattern with a rule of its own. Name it in `blocks` and write its name in the pattern.

```python
from mvp_forms.widgets import EnumBlock, PatternBlock, PatternMaskInput, RangeBlock

date = PatternMaskInput(
    "d{.}`m{.}`Y",
    lazy=False,
    overwrite=True,
    blocks={
        "d": RangeBlock(1, 31, max_length=2, placeholder_char="d"),
        "m": RangeBlock(1, 12, max_length=2, placeholder_char="m"),
        "Y": RangeBlock(1900, 2100, placeholder_char="y"),
    },
)
resolution = PatternMaskInput("Q", blocks={"Q": EnumBlock(["HD", "TV", "VR"])})
serial = PatternMaskInput("N", blocks={"N": PatternBlock("0", repeat=4)})
```

| Block | What it takes |
|---|---|
| `RangeBlock(minimum, maximum, *, max_length=None, autofix=None, placeholder_char=None)` | A whole number between the bounds. `max_length` is the number of digits, and `autofix=True` corrects a number outside the bounds to the nearest one. A bound or a `max_length` that is not a whole number, and a minimum above the maximum, raise `ValueError` |
| `EnumBlock(values, *, placeholder_char=None)` | One of a list of values. An empty list, and anything that is not a list of text, raise `ValueError` |
| `PatternBlock(mask, *, repeat=None, placeholder_char=None)` | A pattern of its own, repeated `repeat` times when that is stated |

A date is masked with a pattern whose day, month and year are ranges, and Django's `DateField` reads the result through `input_formats`.

#### `RegexMaskInput`

A [regular expression mask](https://imask.js.org/guide.html#masked-base) accepts a character only while the whole value still matches the expression. Use it where a field has no fixed shape but a limited alphabet: digits only, letters and hyphens, a hexadecimal colour.

```python
from django import forms

from mvp_forms.widgets import RegexMaskInput


class AccountForm(forms.Form):
    customer_number = forms.CharField(widget=RegexMaskInput(r"^\d{0,8}$"))
    colour = forms.CharField(widget=RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i"))
```

`RegexMaskInput(mask, attrs=None, *, flags=None)`. `mask` is the expression as text, and `flags` is its flags as text, such as `"i"` for a match that ignores case. Both are written on the input and IMask runs them in the browser, so the expression is written in JavaScript's dialect and Python never compiles it. A difference between the two dialects, such as `(?<name>...)` for a named group, is yours to mind.

An empty or non-text `mask`, which includes a compiled Python pattern, and a flag JavaScript does not have (`d`, `g`, `i`, `m`, `s`, `u`, `v` and `y` are the ones it has) raise `ValueError` when the form class is defined, and the message names the option.

IMask tests the value after every keystroke, so the expression has to accept every partial value on the way to a whole one. An expression that matches only a finished value, such as `^\d{5}$`, accepts no first character and the field cannot be typed into. Write `^\d{0,5}$` instead, and let the field's own validation decide that five digits were required.

#### `NumberMaskInput`

A [number mask](https://imask.js.org/guide.html#masked-number) writes the separators as a number is typed: `1 234 567,5` appears as `1234567,5` is keyed in. The field receives the plain number, so a `DecimalField` or an `IntegerField` needs no cleaning code.

```python
from django import forms

from mvp_forms.widgets import NumberMaskInput


class InvoiceForm(forms.Form):
    amount = forms.DecimalField(
        widget=NumberMaskInput(scale=2, thousands_separator=" ", radix=",")
    )
    quantity = forms.IntegerField(
        widget=NumberMaskInput(scale=0, min_value=0, max_value=100, autofix=True)
    )
```

`NumberMaskInput(attrs=None, *, scale=None, thousands_separator=None, radix=None, map_to_radix=None, pad_fractional_zeros=None, normalize_zeros=None, min_value=None, max_value=None, autofix=None)`. An option you do not state is not written, so IMask's default applies: two decimal places, no thousands separator and a comma as the decimal mark.

| Option | IMask's name | What it does |
|---|---|---|
| `scale` | `scale` | The number of decimal places. `0` takes whole numbers only |
| `thousands_separator` | `thousandsSeparator` | The character between groups of three digits, or `""` for none |
| `radix` | `radix` | The decimal mark, one character |
| `map_to_radix` | `mapToRadix` | A list of other characters to read as the decimal mark |
| `pad_fractional_zeros` | `padFractionalZeros` | `True` pads the decimal places with zeros |
| `normalize_zeros` | `normalizeZeros` | `False` keeps needless zeros |
| `min_value` | `min` | The smallest value, an `int`, a `float` or a `Decimal`, written as a JSON number |
| `max_value` | `max` | The largest value, of the same kinds |
| `autofix` | `autofix` | `True` corrects a value outside the bounds to the nearest one |

A value that cannot be right raises `ValueError` when the form class is defined, and its message names the option: a `scale` that is negative, not a whole number or a boolean, an `autofix` that is not `True`, `False` or `"pad"`, a `pad_fractional_zeros` or `normalize_zeros` that is not `True` or `False`, a `thousands_separator` or `radix` that is more than one character, a `thousands_separator` that is the decimal mark (a comma when you state no `radix`, so `NumberMaskInput(thousands_separator=",")` is refused until you state `radix="."`), a `map_to_radix` that is not a list of single characters, a `min_value` or `max_value` that is not a finite number, and a `min_value` above the `max_value`.

The input is a text input, since IMask masks no other type, and it asks a touch device for a decimal keypad, or a numeric one when `scale=0`. An `inputmode` in your `attrs` replaces that.

The widget reads and writes the number by one rule, with IMask on the page or not:

- A submitted value has its thousands separator removed and its decimal mark written as a full stop, so `1 234 567,5` reaches the field as `1234567.5`, a negative keeps its sign, and an empty value stays empty.
- A value the form is drawn with, a `Decimal`, a number or a plain string such as `"1234.5"`, is written with the widget's decimal mark and no thousands separator: `1234,5`. IMask adds the separators when it applies the mask, and without IMask the same text reads back as the same number. The widget does not localise the value, whatever the field's `localize` says, because its own options say how the number is written.

A page that does not load IMask shows the number as the widget wrote it, with no separators, and the field still reads what is typed by the rule above. A person who types `1234.56` where the decimal mark is a comma and the thousands separator a full stop therefore submits `123456`, since the full stop is dropped as a separator. The field's own validation is what catches a number that is not what was meant.

#### `DynamicMaskInput`

A [dynamic mask](https://imask.js.org/guide.html#masked-dynamic) is a list of masks. As a person types, IMask applies the mask from the list that takes the most of what has been typed, and the earlier one where two take the same. Use it where one field takes values of more than one shape: a phone number of two lengths, a card number of two.

```python
from django import forms

from mvp_forms.widgets import DynamicMaskInput, PatternMaskInput


class ContactForm(forms.Form):
    phone = forms.CharField(
        widget=DynamicMaskInput(
            [PatternMaskInput("000-0000"), PatternMaskInput("(000) 000-0000")]
        )
    )
```

`DynamicMaskInput(masks, attrs=None)`. `masks` is a list of `PatternMaskInput`, `RegexMaskInput` and `NumberMaskInput` widgets, in the order IMask tries them, and each is written with its own options. Only a widget's options are used: its `attrs` are not, and the way a `NumberMaskInput` reads and writes a number is not. The widget takes no options of its own, since which mask applies is IMask's decision.

An empty list, a value that is not a list, and an item that is not one of the three widgets (another `DynamicMaskInput` included) raise `ValueError` when the form class is defined, and the message names `masks`.

The field receives the submitted text unchanged, as it does from a pattern or a regular expression, including where a mask in the list is a number. A list that holds a pattern with a `display_char` shows that character and submits what was typed.

#### Inputs added later

The script applies a mask to each masked input on the page when it loads, and then watches the document for inputs added afterwards. A formset row added by a script, a form that htmx 2 swaps into the page and a node your own script inserts all get their mask with no script of yours, and so does a field in a `Modal`, which is masked before the dialog is opened. Each input has one mask: an input moved within the page keeps its mask, and a page that includes the script more than once masks each input once.

A formset's `empty_form`, the template a script clones to add a row, is drawn through the same widget, so it carries the same `data-imask` as the rows beside it.

A disabled or a read-only masked input shows its value under the mask and stays disabled or read-only. A disabled input adds no entry to the form's data, as for any input.

#### The event

An option that is a JavaScript function, or any other option the widgets do not carry, is set in a few lines of your own script. The script sends the event `mvp-forms:imask` from each input once its mask is applied. The event bubbles, so a listener on the document hears every input, including one added after the page loaded, and `event.detail.mask` is the [IMask instance](https://imask.js.org/guide.html). Change an option on it with `updateOptions` and it applies to what is typed next.

```js
document.addEventListener("mvp-forms:imask", (event) => {
  if (event.target.id !== "id_reference") return;
  event.detail.mask.updateOptions({
    prepareChar: (char) => char.toUpperCase(),
  });
});
```

Register the listener before the script runs, so that it hears the inputs that are already on the page: write it in a script that comes before the form's media. Where the page's Content Security Policy forbids inline script, the listener goes in a file or carries a nonce, like any other script.

#### What the form receives

A pattern, a regular expression or a list of masks hands the field the text as the person saw it, fixed characters included, and the field cleans it as it would any text. A number mask hands it the plain number, as described above. A pattern submitted half filled in reaches the field half filled in, with its placeholder characters where `lazy=False` shows them, and whether that is acceptable is the field's validation to decide: add a validator to a field that must match a shape. A pattern nothing was typed into submits nothing, whatever placeholder it shows, so a required field left untouched is still reported as empty.

A field with a `display_char` shows that character, and the form receives what was typed. In these two cases, a display character and an untouched placeholder, the script sets the field's entry in the form's data when the form's data is read, which covers a native submit and a script that builds a `FormData` from the form, as htmx 2 does. Every other masked input is submitted by the browser as it shows. So is any masked input whose value was changed without typing, by a reset button or by a script that assigns to it: the form receives what the input then shows. A masked input that has been removed from its form, is disabled by itself or by a `<fieldset>`, or has no name adds no entry.

Options IMask refuses, such as a regular expression JavaScript cannot compile, leave that one input unmasked and are reported in the browser's console. Every other input on the page is masked as usual.

#### What the mask widgets do not support

An option whose value is a JavaScript function cannot be written in Python and is not supported: function masks, `prepare`, `prepareChar`, `commit`, `validate`, `dispatch`, `format` and `parse`. IMask's date mask needs two of them for any format but its default, so none of the four widgets is a date widget: a date is a pattern of range blocks, and a partial date has a widget of its own, [`PartialDateMaskInput`](https://github.com/django-mvp/django-mvp-forms#partial-dates). There are no widgets for one particular format, such as a phone number or an IBAN, because the pattern differs by country and each is one line with `PatternMaskInput`. IMask's pipes, which format a value with no input, are not covered.

### Partial dates

A partial date is a date known to the year, to the month or to the day: a letter dated 1894, a sample collected in March 2021, a birth on 14 March 2021. `PartialDateField` takes one from a form, checks it against the calendar and hands the form `cleaned_data` ISO text.

This is the public surface:

- `mvp_forms.fields.PartialDateField`
- `mvp_forms.widgets.PartialDateMaskInput`
- `mvp_forms.widgets.PartialDateInput`
- `mvp_forms.widgets.PartialDateSelect`
- the template `mvp_forms/widgets/partial_date.html` and the script `mvp_forms/partial-date.js`

#### The field

```python
from django import forms

from mvp_forms.fields import PartialDateField


class SampleForm(forms.Form):
    collected = PartialDateField(required=False)
```

The field takes `CharField`'s own arguments, and `required`, `disabled`, `validators`, `error_messages`, `label`, `help_text` and `initial` behave as they do there. With no widget named it is drawn as a text input, in the pack's `input` class with the size, colour and variant stated for the form, and its form's media names no script.

| Entered | `cleaned_data` |
|---|---|
| `2021` | `"2021"` |
| `2021-03` | `"2021-03"` |
| `2021-3` | `"2021-03"` |
| `2021-03-14` | `"2021-03-14"` |
| `2021-3-4` | `"2021-03-04"` |
| `2021-` | `"2021"` |
| nothing, or only space | `""` |

A value is a year of four digits, then a month, then a day, each part joined to the last by a hyphen. A month or a day of one digit is padded to two. Space around the value is dropped, and so is one trailing hyphen. A part is only ever left out from the right: a month with no year and a day with no month are refused. Every part is made of the digits 0 to 9, so a year written in the digits of another script is refused. A date has to exist: `2023-02-29` is refused and `2024-02-29` is not, and the Gregorian rules apply to every year from 0001.

The field returns text, as a `CharField` does, and never a `datetime.date`, since a year alone is no date. A `datetime.date` given as the field's `initial` is shown as its ISO text, and so is the date of a `datetime.datetime`, with no time. A model's `CharField` with `max_length=10` takes the value as it is, and so does a model field of your own that stores a partial date. How a project stores it is the project's.

#### Error codes

Every error is raised with a `code`, so a test or a form's `has_error` can name it, and each message can be replaced through `error_messages`:

| Code | The value |
|---|---|
| `required` | is empty on a required field |
| `invalid` | is not a date written with hyphens: it holds anything but the digits 0 to 9 and hyphens, has more than three parts, an empty part at its end, or more than one trailing hyphen |
| `year` | has a year of fewer or more than four digits, or the year `0000` |
| `month` | has a month above 12, or a month of `0` or `00` |
| `day` | has a day the month does not have, including 29 February in a year that is not a leap year, or a day of `0` or `00` |
| `no_year` | has a month or a day and no year |
| `no_month` | has a day and no month |
| `needs_month` | is a year alone, on a field whose `min_resolution` is `"month"` |
| `needs_day` | is a year alone or a year and a month, on a field whose `min_resolution` is `"day"` |
| `month_not_allowed` | has a month or a day, on a field whose `max_resolution` is `"year"` |
| `day_not_allowed` | has a day, on a field whose `max_resolution` is `"month"` |
| `min_value` | is before the field's `min_value`. The limit is in the error's `params` as `limit` |
| `max_value` | is after the field's `max_value`. The limit is in the error's `params` as `limit` |

A value cut off inside a part cannot be told from a part of one digit, so `2021-0` is a month of zero and `202` is a year of three digits.

#### How much of a date must be given

`min_resolution` is the lowest resolution a field accepts and `max_resolution` is the highest. Each is one of `"year"`, `"month"` or `"day"`. With nothing stated a field accepts all three, as `min_resolution="year"` and `max_resolution="day"`.

```python
class SampleForm(forms.Form):
    analysed = PartialDateField(min_resolution="month")  # a year alone is refused
    published = PartialDateField(max_resolution="month")  # a day is refused
    founded = PartialDateField(max_resolution="year")  # a year and nothing else
```

The field refuses a value lower than `min_resolution` or higher than `max_resolution` with the code that names what is missing or not allowed, `needs_month`, `needs_day`, `month_not_allowed` or `day_not_allowed`. A value that is not a date is refused with its own code first, whatever the resolutions.

A resolution that is not one of the three, and a `max_resolution` lower than `min_resolution`, raise `ValueError` when the form class is defined. The message names the option at fault, and both options when the `max_resolution` is lower than the `min_resolution`.

Every widget follows the `max_resolution`, and you state it nowhere but on the field, so changing a widget is changing one name:

- `PartialDateMaskInput` writes the resolution in its `data-imask`, so at `"month"` the input takes a year and a month and no day, and at `"year"` it takes the year alone.
- `PartialDateInput` and `PartialDateSelect` draw no part higher than the maximum resolution: at `"month"` a year and a month, at `"year"` the year alone. A day sent to a field of that resolution anyway is refused with `day_not_allowed`.
- A widget on a field that is not a `PartialDateField` has no maximum resolution stated and keeps `"day"`: the masked input takes a full date and the other two draw all three parts.

The field tells its widget the first time its form reads the field, so a widget your form's `__init__` puts in its place is told as well, and two forms of one class never share a widget.

```python
class SampleForm(forms.Form):
    published = PartialDateField(max_resolution="month")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["published"].widget = PartialDateSelect()
```

A widget is swapped before the form is first drawn or validated, since a form keeps the bound field it first made.

`min_resolution` is checked by the field alone. A three-part widget still draws every part up to the maximum resolution, and a masked input still takes a year alone, so a value of too low a resolution comes back from the field with `needs_month` or `needs_day`.

#### The earliest and latest date

`min_value` is the earliest date a field accepts and `max_value` the latest. Each takes a partial date as text, in any of the three resolutions, or a `datetime.date`. With neither stated the field accepts any date.

```python
import datetime


class SampleForm(forms.Form):
    letter = PartialDateField(min_value="1850", max_value="1899")
    sample = PartialDateField(min_value="1998-03-15", max_value="2004-09")
    filed = PartialDateField(min_value=datetime.date(2010, 1, 1))
```

A value outside the limits is refused with the code `min_value` or `max_value`, and the limit, padded to ISO text, is in the error's `params` as `limit`. A value that is not a date is refused with its own code first, and a value higher or lower than the field allows is refused for its resolution before the limits are looked at.

A partial value is inside the limits when any day it could be is. The comparison is of the first and last day each value covers:

- A value is refused by `min_value` when its last possible day is before the first day of `min_value`.
- A value is refused by `max_value` when its first possible day is after the last day of `max_value`.
- A limit given to the year or to the month stands for the whole of it. As an earliest date `1998-03` means 1 March 1998, and as a latest date it means 31 March 1998.

With `min_value="1998-03-15"`, `1998`, `1998-03` and `1998-03-15` are accepted, because each of them holds a day on or after the 15th of March, and `1997`, `1998-02` and `1998-03-14` are refused. With `max_value="1998-03-15"` the same three are accepted and `1999`, `1998-04` and `1998-03-16` are refused.

A limit that is not a partial date, and a `min_value` later than the `max_value`, raise `ValueError` when the form class is defined. The message names the option at fault, and both options when the earliest date is the later one.

A limit is fixed when the form class is defined, and a class body runs once, when the module is imported. A limit that follows today's date, such as a sample that cannot be dated in the future, is given by declaring the field in the form's `__init__`, which runs for every form:

```python
class SampleForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["collected"] = PartialDateField(
            max_value=datetime.date.today(), required=False
        )
```

Every widget is told the limits by the field, as it is told the resolution, and you state them nowhere else:

- `PartialDateMaskInput` writes `min` and `max` in its `data-imask`, as padded ISO text, for each limit the field states and for no other.
- `PartialDateInput` and `PartialDateSelect` write `data-partial-date-min` and `data-partial-date-max` on the element that holds the parts, again for each limit stated and for no other.
- `PartialDateSelect` lists the years from the year of `max_value` back to the year of `min_value`, latest first. With no `max_value` the list starts this year, or a hundred years on from the year of `min_value` when that year is still to come. With no `min_value` it reaches a hundred years back from where it starts. A year the form already holds that is outside the limits is still put first, so a refused date is drawn as it was sent.
- A widget on a field that is not a `PartialDateField` is told no limits and writes none.

A date outside the limits that was sent is drawn again as it was sent, in every widget, with the field's error.

How a person is kept inside the limits depends on the widget:

- `PartialDateMaskInput` refuses the digit that would leave no date inside the limits, as [What the mask does](https://github.com/django-mvp/django-mvp-forms#what-the-mask-does) describes.
- `PartialDateInput` and `PartialDateSelect` offer only the months and days inside the limits, as [What the partial-date script does](https://github.com/django-mvp/django-mvp-forms#what-the-partial-date-script-does) describes.
- With `PartialDateInput` the year is typed, and a text input has no minimum. A typed year outside the limits keeps the month closed, and the field's error says which limit was crossed once the form is sent. Nothing else in the browser says so. `PartialDateSelect` offers only the years inside the limits, so a person cannot choose one outside them.

#### The masked input

`PartialDateMaskInput` draws one text input and has IMask put the hyphens in as a person types.

```python
from mvp_forms.widgets import PartialDateMaskInput


class SampleForm(forms.Form):
    collected = PartialDateField(
        required=False,
        widget=PartialDateMaskInput(attrs={"placeholder": "2021-03-14"}),
    )
```

`PartialDateMaskInput(attrs=None)` takes HTML attributes and nothing else. Every option is a keyword of the field. The input is drawn with the field's name and id, with `inputmode="numeric"` so a touch device offers a numeric keypad unless your `attrs` state an `inputmode`, and with every other attribute you gave kept. Its `data-imask` holds `{"kind": "partial-date", "resolution": "day"}`, with the field's `max_resolution` in place of `"day"` when the field states one, and `min` and `max` when the field states a limit. It carries a `placeholder` of `YYYY-MM-DD`, `YYYY-MM` or `YYYY` for the field's `max_resolution`, unless your `attrs` state one. In the pack it is an `input`, takes the size, colour and variant stated for the form, and is drawn the same way through Django's own rendering.

The page has to load what a page loads for any mask widget: IMask and the form's media, which names `mvp_forms/imask.js`. [What to load](https://github.com/django-mvp/django-mvp-forms#what-to-load-for-the-mask-widgets) says how, and how a page's Content Security Policy and a project's bundler are met.

A page that does not load IMask draws the input as an ordinary text input. Nothing is masked, no error is raised in the browser, and the form submits what was typed to the field, which checks it as it does any value.

The widget on a field that is not a `PartialDateField` is a text input that submits what was typed.

##### What the mask does

The year is four digits, then a hyphen, a month and a hyphen, a day, and the hyphens are placed as the digits are typed.

- While the input has focus its open positions are shown in place: `YYYY-MM-DD` when it is empty, `19YY-MM-DD` after `19`, and `1998-0M-DD` after `19980`. A field whose `max_resolution` is `"month"` shows `YYYY-MM` and one whose `max_resolution` is `"year"` shows `YYYY`. The caret waits at the first open position. When focus leaves, the input holds the partial date alone, `1998-03`, and an empty input is empty. The form is sent the same text whether or not the input has focus at that moment: `199803` typed and Enter pressed submits `1998-03`.
- A digit that would make the month `00` or above 12 is not accepted. A digit that would make a day the typed month does not have is not accepted, and February takes the 29th only in a leap year. A change to the year or the month that would leave the day with no date is not accepted either: the input keeps the date it held.
- With limits stated, a digit is also refused when no date inside the limits could follow from what has been typed. With `min_value="1998-03-15"` and `max_value="2004-09"`, `1997` keeps `199`, `19980314` keeps `1998-03-1`, `19980315` is taken whole, and `200410` keeps `2004-0`. The mask works out the first and the last day the typed text could still become, the way the field does, so a year or a month alone is taken while a date inside the limits remains.
- A first digit that can only be the whole month, 2 to 9, or the whole day, 4 to 9, is padded with a zero as it is typed: `202145` gives `2021-04-05`. A pasted date is padded in the same way: `2021-3-4` gives `2021-03-04`.
- Typing writes over the positions it reaches and moves nothing. With `2020-12-25` in the input, `1999` typed with the caret at the start gives `1999-12-25`, and so does selecting the year and typing `1999`. Selecting the month and typing `03` gives `2020-03-25`, and selecting everything and typing `19980304` gives `1998-03-04`. A digit that is refused for the month, the day or the limits is refused when it is typed over a digit too.
- A change inside a value never alters a part you did not touch. Delete deletes the digit after the caret and Backspace the one before it, and the digit is not taken out of its part: deleting the `1` of the month in `2020-12-25` gives `2020-02-25`, and typing `1` writes it back. A deletion that would move a digit of another part into its place is not applied, and the input keeps the value it held, and the selection with it. Backspace or Delete inside the year of `2020-12-25`, and Delete between the digits of the month, leave `2020-12-25`. A digit is corrected by typing over it.
- Pasted text that is longer than one character and holds anything but digits and hyphens, such as `14.03.2021`, is not taken: nothing of it is inserted.
- A person may stop after the year or after the month. `2021` and `2021-03` are submitted as they stand, and the field accepts them.
- A value the form was drawn with is shown under the mask, `2021-03` as `2021-03`. A value the mask would cut, such as `2021-02-30`, or `1997-03-14` where the earliest date is `1998-03-15`, held in a form's `initial` or in a bound form that failed, is shown whole so that the person sees what was sent. The mask is put on the input once the person has changed it to a value the mask takes.

The mask refuses the digits a calendar cannot have and nothing more. The field is what checks the value.

The padding is done by a subclass of IMask's range block that overrides `_appendCharRaw`, a method that IMask's guide does not document, because the two options the guide does document for changing typed text lose the rest of a value that is changed in the middle. The widget is tested against IMask 7.6.1, and a newer release needs the browser tests run against it before it is relied on.

#### The year, the month and the day

`PartialDateInput` draws a year, a month and a day as three parts that make one value, and `PartialDateSelect` is the same with the year chosen from a list.

```python
from mvp_forms.widgets import PartialDateInput, PartialDateSelect


class SampleForm(forms.Form):
    collected = PartialDateField(required=False, widget=PartialDateInput())
    born = PartialDateField(required=False, widget=PartialDateSelect())
```

Both take `attrs` and nothing else, and every option is a keyword of the field. The attributes you give reach every part. The parts are one joined group in a single element that carries `data-partial-date`:

- The year is a text input of four digits with a numeric keypad, or, in `PartialDateSelect`, a select of years.
- The month is a select of the twelve months, named in the active language.
- The day is a select of 1 to 31.

Each part carries an `aria-label` that says which part it is and `data-partial-date-part` set to `year`, `month` or `day`. The parts submit under the field's name followed by `_year`, `_month` and `_day`, so a field named `collected` is posted as `collected_year`, `collected_month` and `collected_day`. In the pack the parts are drawn in one fieldset whose legend is the label, with one help text and one set of errors, and each part takes the size, colour and variant stated for the form. Only the year carries `required`, because a month and a day may be left out. Through Django's own rendering the same three controls are drawn.

The widget joins the parts with hyphens and leaves out the empty ones from the right, so the field receives `2021`, `2021-03` or `2021-03-14`. A day with no month and a month with no year reach the field and are refused with `no_month` and `no_year`. A part holding a hyphen is not joined to the others: the form is refused with `invalid`. A form drawn again after a refused submission shows each part as it was sent, including `2021-02-30`, a day with no month and a part holding a hyphen. An `initial` value, as text or as a `datetime.date`, fills the parts it has and leaves the rest empty.

`PartialDateSelect` lists the years from this year back a hundred years, latest first, or the years between the field's limits when it states them. The list stops at the year `0001`. A year the form already holds that is not on the list is still an option, so a stored `1850` is shown and not lost.

The widgets name `mvp_forms/partial-date.js` in the form's media. The script needs no IMask, and a page that loads the form's media is all it asks for.

##### What the partial-date script does

The script keeps the three parts in step with the calendar as the person fills them in.

- No month can be chosen until the year has four digits, and no day can be chosen until a month is chosen. The parts that cannot be used yet are disabled, and so are not submitted.
- The days on offer are the days the chosen month has in the entered year, and February offers the 29th only in a leap year. A day the month does not have is not in the list at all, so nothing greyed out is left to puzzle over.
- The limits narrow the same lists. Under a year the limits leave no date in, no month can be chosen. In the first year only the months from the earliest date on are offered, and in the last year only the months up to the latest. The days of a month the limit falls in are cut the same way: with an earliest date of `1998-03-15`, March 1998 offers the 15th onward.
- A month or a day the change has made impossible is cleared and never moved to another one. A chosen 31st is cleared when the month becomes February, and a chosen 29th of February is cleared when the year stops being a leap year. A day the new month still has is kept. A month the new year puts outside the limits, such as February when the year changes to the earliest one, is cleared, and so is a day a limit now rules out.
- A form drawn holding a value that is not a date, such as `2021-02-30`, a day with no month, or a date outside the limits, shows what was sent until the person changes a part. The person sees what the field refused, and the first change puts the parts back in step.
- A group added to the page later, such as the extra form of a formset, behaves in the same way, and a page that holds the form's media several times has the script act once. Add a row from the formset's empty form, held in a `<template>` with `__prefix__` replaced by the form count, and never clone a row in use: a clone of a row whose month was cut down to February offers only the days February has, because the script takes the options a select holds when it first meets it for its full list.

The script writes no inline script and no inline handler, and it makes no request. It holds on to the full list of a part's options the first time it meets it, and puts back into the select only those that can be chosen.

A page that does not load the script draws the same three parts with every option: twelve months and the days 1 to 31, each part enabled. The form submits, and the field refuses a combination that is not a date, so a day with no month comes back as `no_month` and a date such as `2021-02-30` as `day`.

### Coordinates

A place on the earth is a latitude and a longitude in decimal degrees, as Leaflet, Google Maps and the GeoJSON format write them. `LatitudeField` and `LongitudeField` take one number each from a form, check it against the range the earth allows and hand the form `cleaned_data` a `Decimal`.

This is the public surface:

- `mvp_forms.fields.LatitudeField`
- `mvp_forms.fields.LongitudeField`
- `mvp_forms.fields.PointField`
- `mvp_forms.widgets.CoordinateMaskInput`
- `mvp_forms.widgets.PointInput`

#### The latitude and longitude fields

```python
from django import forms

from mvp_forms.fields import LatitudeField, LongitudeField


class SiteForm(forms.Form):
    latitude = LatitudeField()
    longitude = LongitudeField(required=False)
```

A latitude is from -90 to 90 and a longitude from -180 to 180, both ends included. A value past either is refused, never wrapped round to the other side. The field takes `DecimalField`'s own arguments but `max_digits`, which stays unset, and `required`, `disabled`, `validators`, `error_messages`, `label`, `help_text` and `initial` behave as they do there. Both are subclasses of `mvp_forms.fields.CoordinateField`, which holds everything they share and is not meant to be used on its own.

| Entered | `cleaned_data` |
|---|---|
| `51.5` | `Decimal("51.5")` |
| `-0.127758` | `Decimal("-0.127758")` |
| `+51.5`, `.5`, `90.` | `Decimal("51.5")`, `Decimal("0.5")`, `Decimal("90")` |
| `-0` | `Decimal("0")` |
| nothing, or only space | `None` |

A value is an optional sign, digits and an optional full stop with digits after it. Space around it is dropped. A comma for the decimal mark, an exponent such as `5e1`, `inf` and `nan` are refused as not a number, whatever the active language. A value of more than six decimal places is refused and never rounded, since a rounded coordinate is a different place. A minus zero is cleaned to zero.

A number given in Python, such as the `float` initial value of a disabled field, is read as the number it is. A `float` near zero, which Python writes in exponent form as `5e-05`, is accepted.

| Option | Takes | Default |
|---|---|---|
| `min_value` | an `int`, `float` or `Decimal` of at least minus the limit | -90, or -180 |
| `max_value` | an `int`, `float` or `Decimal` of at most the limit | 90, or 180 |
| `decimal_places` | a whole number of at least zero | `6` |

```python
class SiteForm(forms.Form):
    north = LatitudeField(min_value=40, max_value=60)
    south = LatitudeField(min_value=-60, max_value=-40)
    whole_degrees = LongitudeField(decimal_places=0)
```

Equal bounds are allowed, and a value is taken at either bound. `decimal_places=0` takes whole numbers only. A value below `min_value` is refused with `min_value` and above `max_value` with `max_value`, and `params["limit_value"]` is the bound you stated. The widget's `data-imask` follows the options.

A field with a bound that is not a finite number (text, `bool`, `nan` and `inf` included) or lies outside the range, a `min_value` above the `max_value`, or `decimal_places` that is not a whole number of at least zero (a `bool` is not one) raises a `ValueError` naming the option when the form class is defined.

#### Error codes

| Code | When |
|---|---|
| `required` | A required field is empty |
| `invalid` | The text is not a plain number |
| `min_value` | The value is below the lower bound. `params["limit_value"]` is the bound |
| `max_value` | The value is above the upper bound. `params["limit_value"]` is the bound |
| `max_decimal_places` | The value has more decimal places than `decimal_places` |

A message of your own replaces each code's message through `error_messages`, as on any field.

#### The masked input

Both fields draw `CoordinateMaskInput`, a text input that has IMask refuse what can never be a coordinate as a person types.

```python
from mvp_forms.widgets import CoordinateMaskInput

latitude = LatitudeField(widget=CoordinateMaskInput(attrs={"placeholder": "51.5"}))
```

`CoordinateMaskInput(attrs=None)` takes HTML attributes and nothing else. The field tells it the decimal places and the bounds when the form is drawn, so two fields with different bounds each draw their own. Its `data-imask` holds `{"kind": "coordinate", "scale": 6, "radix": ".", "thousandsSeparator": "", "min": -90, "max": 90}` for a latitude with no options, and `-180` and `180` for a longitude. On a field that is not a coordinate field it holds no `min` and `max`. The input is a text input with no `step`, `min` or `max` attribute, so a browser's own number rules do not apply to it. It carries no `inputmode`, because the decimal keypad of a phone has no minus key and offers a comma where the language's decimal mark is one. An `inputmode` in your `attrs` is kept. In the pack it takes the size, colour and variant stated for the form.

The form's media names `mvp_forms/imask.js`, and the page has to load IMask as the section on input masks describes under "What to load". With IMask the input refuses:

- a digit that leaves no number between the bounds, so `91` stops at `9` for a latitude, and `3` is refused where the bounds are 40 and 60 while `4`, `45` and `45.5` are taken
- a seventh decimal place, or more than the field's `decimal_places`
- a minus sign anywhere but the start
- a second full stop
- anything that is not a digit, a minus sign or a full stop

The bounds are never handed to IMask as `min` and `max`, which would change a value outside them whenever the input is committed. The script checks them itself, so what a person typed is what is posted and the field refuses it with its own code. A `4` left in the input under bounds of 40 and 60 is posted as `4`, and the field refuses it with `min_value`. An input drawn holding `35` under the same bounds posts `35`. The reasoning is in [ADR 0056](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/adr/0056-the-coordinate-mask-checks-its-own-bounds.md).

An input drawn holding a value the mask would cut, such as `51.50740123`, is left unmasked and posts that value unchanged, and the field refuses it with `max_decimal_places`. It is masked once the person changes it.

A `-` and nothing after it, left in the input, is posted as it is, and the field refuses it as not a number. A stored value with trailing zeros, such as `51.507400`, is shown and kept as it is written.

A page that does not load IMask draws the input as an ordinary text input. Nothing is masked and no error is raised in the browser, and the field refuses a value outside its bounds or with too many decimal places when the form is sent.

#### The point field

`PointField` takes a latitude and a longitude from one field and cleans them to WKT text with the spatial reference in front, longitude first, which is the order GeoDjango writes.

```python
from django import forms

from mvp_forms.fields import PointField


class SiteForm(forms.Form):
    place = PointField()
```

| Entered | `cleaned_data["place"]` |
|---|---|
| latitude `51.5074`, longitude `-0.1278` | `"SRID=4326;POINT(-0.1278 51.5074)"` |
| latitude `51.50`, longitude `0` | `"SRID=4326;POINT(0 51.50)"` |
| both empty, not required | `None` |

Each number is written as typed, in plain decimal notation. A GeoDjango model's `PointField` takes that text and turns it into a point when the model is saved (Django's [Geometry Field Types](https://docs.djangoproject.com/en/6.1/ref/contrib/gis/model-api/#geometry-field-types) and [GEOSGeometry input formats](https://docs.djangoproject.com/en/6.1/ref/contrib/gis/geos/#django.contrib.gis.geos.GEOSGeometry) pages describe it), so nothing from `django.contrib.gis` is imported and GDAL is not needed. An empty point is `None`, which a model's `null=True` field takes.

The field is two halves, a `LatitudeField` and a `LongitudeField`, each applying its own range and decimal places and refusing with the codes above. A half's error names the half, and `params["limit_value"]` is that half's bound.

| Option | Takes | Default |
|---|---|---|
| `min_latitude`, `max_latitude` | an `int`, `float` or `Decimal` from -90 to 90 | -90, 90 |
| `min_longitude`, `max_longitude` | an `int`, `float` or `Decimal` from -180 to 180 | -180, 180 |
| `decimal_places` | a whole number of at least zero, for both halves | `6` |

A bad option raises a `ValueError` naming the option when the form class is defined, for the same reasons as a latitude or a longitude does. A longitude range does not run across the antimeridian, so `min_longitude` above `max_longitude` is refused.

A point with one half filled is refused with the code `incomplete`, whether the field is required or not, and the message names the half that is missing. Replace a message through `error_messages` with `incomplete_latitude` or `incomplete_longitude`:

```python
place = PointField(
    error_messages={"incomplete_latitude": "Enter the latitude of the site."}
)
```

Both halves empty is `required` on a required field and `None` on one that is not.

#### The starting value

`PointInput` draws the field's two halves and reads a starting value, from `initial` or a model instance, in four forms:

- an object with `x` and `y`, such as a GEOS point, whose `srid` is `None` or `4326` and whose `z` is `None`
- WKT text, `POINT(-0.1278 51.5074)` or `SRID=4326;POINT(-0.1278 51.5074)`, in any case and with any spacing
- a list or tuple of `(latitude, longitude)`
- `None` or empty text, which draws two empty inputs

A point the form cannot show raises a `ValueError` when the form is drawn, naming the cause: a spatial reference other than 4326, whose numbers are not degrees, a point with a height, which the form has no input for, and text that is not a two-dimensional point, such as `POINT Z (1 2 3)`, `POINT EMPTY` or `LINESTRING(1 2, 3 4)`. A person cannot fix the cause, so the error is yours to see the first time you open the form. Convert the point to 4326 before drawing it.

A form posted with the coordinates of its initial point reports the field as not changed.

#### The point widget

`PointInput(attrs=None)` is a `MultiWidget` of two `CoordinateMaskInput` parts, drawn by `mvp_forms/widgets/point.html` as two inputs, side by side on a wide screen and one above the other on a narrow one. Each input sits inside its own daisyUI `input` frame, a `<label>` that shows the half's name, "Latitude" or "Longitude", before the input, and the input carries the same name as its `aria-label`. The field tells each part its half's bounds and the decimal places when the form is drawn. Through the pack the field is one fieldset whose legend is the label, with one help text and one set of errors, and both frames take the size, colour and variant stated for the form, and both inputs are marked `aria-invalid` when the field is in error. Each is masked as described above, and the page loads IMask the same way.

#### On a model form

Declare the field on a model form for a GeoDjango `PointField`:

```python
from django import forms

from mvp_forms.fields import PointField

from .models import Site


class SiteForm(forms.ModelForm):
    location = PointField(required=False)

    class Meta:
        model = Site
        fields = ["name", "location"]
```

The form's own `PointField` in `django.contrib.gis.forms` has the same name and cleans to a GEOS point, so a form that imports both renames one on import. A model's `PointField` takes either, so saving is the same.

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

To see where the pack stands, run `uv run python -m tests.legibility`: it prints this table as the check would write it, then the ratio of each disabled control's dimmed parts under every theme. When the check fails, repair the markup with a stock daisyUI class that passes under every theme, or, where no such class exists, paste the report's table between the two markers above.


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

The suite checks every class the pack writes against the class lists in `tests/data/daisyui-classes-<version>.txt`, one for each daisyUI minor version it tests, and runs each comparison once for every list. To add or refresh one, run `uv run python -m tests.daisyui_classes 5.8`. It finds the newest patch release of that minor version, reads the stylesheet daisyUI publishes for it and writes the list, and it uses the network. When the newest list changes, also replace `tests/data/daisyui-themes.css` with the `themes.css` of the same patch release, which the legibility check reads.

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
