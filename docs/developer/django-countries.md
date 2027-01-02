# django-countries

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

## The flag widget

`CountrySelectWidget` writes a flag image after its select and changes the image when the country changes. The pack draws the select as a daisyUI select, like any other, and leaves the flag where django-countries puts it. To show the flag inside each option instead, use the country controls below.

- The flag images are django-countries' own static files. List `django_countries` in `INSTALLED_APPS` so that Django's static files finder serves them.
- The image of `CountrySelectWidget` changes through an `onchange` handler that django-countries writes on the select. Under a Content Security Policy that forbids inline event handlers the select still works and the flag stays as the page drew it. The handler is django-countries' own, and a policy that forbids it is yours to open, as it is for [the pack's two handlers](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects.md#layout-objects).

## Country controls with a flag in each option

`CountrySelect` and `CountrySelectMultiple` from `mvp_forms.countries` are the pack's [Tom Select widgets](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md#tom-select-widgets) for a country field. A person searches the countries by typing, and each country is shown with its flag before its name, in the list and in each chosen value. Every country is written into the page with the form, so the control makes no request.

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

## Countries fetched as you type

Where [django-tomselect](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-tomselect.md#django-tomselect) is installed, `mvp_forms.countries` also has `CountryAutocomplete`, a django-tomselect view that answers with every country django-countries lists, each result holding `value`, the country's code, `label`, its name, and `flag`, the address of its flag image. A search matches the name or the code, whatever the case, and results come in pages of 20 in django-countries' order. The package ships no URL, so you route the view yourself, and `country_config` configures a django-tomselect field to fetch from it with the same flag in every option.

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

## Countries first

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

## What is not covered

- django-countries' own behaviour: its settings, its translations, the countries it lists and what a `CountryField` stores. The pack draws the field and changes none of it.
- django-countries' Django REST framework, GraphQL and admin filter support, which draw no form field.

## The release tested

The support is tested against django-countries 9.1.0, which the development dependencies name as the least release. That release declares Django 4.2, 5.2, 6.0 and 6.1. Which releases of django-countries are supported is stated here.
