# django-tomselect

[django-tomselect](https://github.com/OmenApps/django-tomselect) draws a select
that fetches its options from a view as you type. The pack draws it as it draws a
stock select, with the size, colour and variant of the form, and nothing is added
to the field. The pack follows each control with a link to the package's
stylesheet `mvp_forms/tomselect.css`, which keeps the dropdown from being cut
off, so your page loads only django-tomselect's own files.

```{live-example} /examples/django-tomselect/
:title: One value, several values, tags and groups

../../examples/third_party/tomselect.py
../../templates/demo/examples/django_tomselect_form.html
```

Type in the country control to search the list. The keywords control offers to
add a keyword the list does not hold, which needs a field that accepts it:
django-tomselect's stock multiple field refuses a value outside its choices, so
`TagsField` here does not. Options that carry an `optgroup` key are listed under
that heading in the rock control, provided `mvp_forms` comes before
`django_tomselect` in `INSTALLED_APPS`.

Send the form with a country chosen to see the values it cleaned to, drawn under
it.

The autocomplete views behind the controls answer from lists, so the examples
need no model.

## Beside a stock select and a text input

A control holding one value and one holding several, above a stock select and a
text input. The pack draws all four in the same frame, at the same size.

```{live-example} /examples/django-tomselect/beside/
:title: django-tomselect's controls beside a stock select and a text input

../../examples/third_party/tomselect.py
```

## Sizes, colours, the variant and the states

Each size and each colour is stated for one control with `FormChoices`, as for
any field. The ghost variant, a disabled control and a required control left
empty follow. The form opens as though just sent, so the error state shows.

```{live-example} /examples/django-tomselect/modifiers/
:title: Every size and colour, the ghost variant, disabled and in error

../../examples/third_party/tomselect.py
```

## In a modal, in a table and fetched with htmx

A control in a modal opens with the page's button. It is drawn open, with its
error inside, when the form comes back with one.

```{live-example} /examples/django-tomselect/modal/
:title: A control in a modal

../../examples/third_party/tomselect.py
../../templates/demo/examples/django_tomselect_form.html
```

In a table formset each control is a cell of its row.

```{live-example} /examples/django-tomselect/table/
:title: Countries visited, as a table

../../examples/third_party/tomselect.py
../../templates/demo/examples/django_tomselect_formset.html
```

A form fetched with htmx and put into the page after it arrived starts its
controls as a form drawn with the page does.

```{live-example} /examples/django-tomselect/fetched/
:title: A form fetched with htmx

../../examples/third_party/tomselect.py
../../templates/demo/examples/django_tomselect_fetched.html
```
