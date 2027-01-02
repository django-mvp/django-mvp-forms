# django-tomselect

The pack draws the select widgets of [django-tomselect](https://github.com/OmenApps/django-tomselect) so that they sit in a daisyUI form as a stock select does. It covers the single and the multiple widget, over a model and over a list of choices: `TomSelectModelWidget`, `TomSelectModelMultipleWidget`, `TomSelectIterablesWidget` and `TomSelectIterablesMultipleWidget`, which `TomSelectModelChoiceField`, `TomSelectModelMultipleChoiceField`, `TomSelectChoiceField` and `TomSelectMultipleChoiceField` build. django-tomselect is not a dependency of the package. Only `mvp_forms.countries` imports it, where it is installed, for its autocomplete view, so a project without it is drawn as before.

`{{ form|crispy }}` and `{% crispy form %}` need nothing from you for these widgets. They write daisyUI's `select` class on the `<select>` with `w-full`, the size, the colour and the variant stated for the form or for the field, and `select-error` in place of the colour on a field in error, exactly as for a stock select. A disabled field carries the `disabled` attribute and its label is tied to the select. Tom Select copies the classes of the element it replaces to the wrapper it builds, so the wrapper is a daisyUI select, and the dropdown sits inside it and takes its size from it. The package ships one stylesheet, `mvp_forms/tomselect.css`, that draws Tom Select controls, whether django-tomselect builds them or this package's own [Tom Select widgets](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md#tom-select-widgets) do. It fits Tom Select's own parts, its tags, its dropdown and its clear button, inside them. Every colour, radius and size in it comes from the daisyUI theme, so a control follows the theme as a stock select does, and the stylesheet styles nothing outside a control, other than the list of a select marked `data-open-list`, which sits beside its select. The pack writes a link to the stylesheet straight after each django-tomselect control it draws, after the markup django-tomselect writes, so a page that draws one loads it with nothing more from you. A browser fetches it once however many links a page holds. A select in error, one that carries `aria-invalid="true"`, has its control drawn in the theme's error colour, as `select-error` draws a stock select.

## What to install and load

1. Install django-tomselect and set it up as its documentation says. A model-backed widget reads the current request, so `django_tomselect.middleware.TomSelectMiddleware` is in `MIDDLEWARE`.
2. List `mvp_forms` in `INSTALLED_APPS`, as in the [README's installation steps](../../README.md#installation), so that Django's static files finder serves `mvp_forms/tomselect.css`.
3. On every page that draws a django-tomselect select, load django-tomselect's two stylesheets and its script. The pack links `mvp_forms/tomselect.css` itself:

```django
{% load static %}
<link rel="stylesheet" href="{% static 'django_tomselect/vendor/tom-select/css/tom-select.default.css' %}" />
<link rel="stylesheet" href="{% static 'django_tomselect/css/django-tomselect.css' %}" />
<script src="{% static 'django_tomselect/js/django-tomselect.min.js' %}"></script>
```

The stylesheets can be loaded in any order. django-tomselect's also arrive with a form's media, which `{% crispy form %}` writes beside the form, after anything in the page's head, and `mvp_forms/tomselect.css` is written to win either way. Without `mvp_forms/tomselect.css` daisyUI hides whatever overflows a select, so the dropdown, which Tom Select builds inside the wrapper, would be cut off, and a single control would draw two carets. A page that also loads the stylesheet in its head is drawn the same.

On Django 6.1, django-tomselect's `{% tomselect_media %}` tag writes no links and logs an error, because form media holds objects where it expects strings. Load the files by path, as above, or through form media, which `{% crispy form %}` writes beside the form. The controls work on Django 6.1 when their files are loaded.

The package also distributes one template of its own for django-tomselect, `django_tomselect/tomselect.html`, which extends django-tomselect's template of the same path. It is listed with the other templates, under [a supported package's templates](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/replacing-one-template.md#a-supported-packages-templates), and Django finds it ahead of django-tomselect's own only when `mvp_forms` is listed before `django_tomselect` in `INSTALLED_APPS`.

## One look

The look that is supported is django-tomselect's `default`, which is what its `css_framework` setting holds unless you change it. The Bootstrap 4 and Bootstrap 5 looks are not supported: leave `DEFAULT_CSS_FRAMEWORK` out of the `TOMSELECT` setting or set it to `default`.

## Size, colour, variant and state

A control takes the size, the colour and the variant stated for the form or for the field by the rules of [Size, colour and variant](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/size-colour-and-variant.md#size-colour-and-variant), with the names a stock select takes. State them as for any other field:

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

## Plugins

The clear button, `PluginClearButton`, and the remove button on each tag of a multiple control, `PluginRemoveButton`, are drawn. Another plugin works and keeps django-tomselect's own look. Support for another is added when a project asks for it.

## Tagging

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

## Grouping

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

## In a modal and in a table

A control works inside a `Modal` layout object and inside a formset drawn as a table with no change to either. The stylesheet does two things for them. An open control is lifted above the controls after it, and the two boxes that would otherwise cut off its dropdown, daisyUI's modal box and the scroller around a table, show what overflows them for as long as a dropdown inside is open. A modal or a table that has been scrolled loses its scroll position while that lasts, because a box that shows its overflow does not scroll. Give a form in a modal a prefix, so that the ids and the button names inside it do not repeat those of the page. The formset's own prefix keeps the controls of each row apart.

## Loaded by htmx

A form that htmx swaps into the page has its controls started as it arrives, provided `use_htmx` is on. Turn it on once, for every control, in the `TOMSELECT` setting:

```python
TOMSELECT = {"DEFAULT_CONFIG": {"use_htmx": True}}
```

Without it a control's script starts the control when the document finishes loading, and a swapped-in form is not a document load. The package changes nothing to make this automatic. Give each form you fetch a prefix of its own, such as one that counts the fetches, so that a second copy swapped in beside or over the first does not repeat its ids. The stylesheet needs nothing more, since it is already loaded by the page that fetches. A page reached by htmx navigation starts its controls in the same way.

## What of django-tomselect is not supported

- django-tomselect's token widget, `TomSelectTokenWidget`, which the stylesheet does not style.
- django-tomselect's Bootstrap looks.
- A floating label, text attached to a control, buttons joined to it and a joined group that holds it. The pack does not change what it draws when one is asked for.

## The release tested

The support is tested against django-tomselect 2026.6.2, which the development dependencies name as the least release. That release declares Django up to 6.0, and its controls work on Django 6.1, apart from the `{% tomselect_media %}` tag above. Which releases of django-tomselect are supported is stated here.
