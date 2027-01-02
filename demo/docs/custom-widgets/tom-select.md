# Tom Select

`TomSelect` and `TomSelectMultiple` turn a Django choice field into a select you
can type into. The options are known when the form is built and are written into
the page, so there is no view to write. Use them for a list long enough to
search. For options fetched as you type, see
[django-tomselect](../third-party-support/django-tomselect.md).

Name the widget on the field. The field cleans and validates as it did.

```{live-example} /examples/tom-select/
:title: One value, several values and groups

../../examples/custom_widgets/tom_select.py
../../templates/demo/examples/tom_select_form.html
```

Send the form empty to see the required field in error, then pick a topic and
try the clear button. Choices written in groups, as Django writes them, are
listed under their headings.

The link under the form loads the page again through htmx, which swaps the new
page in rather than loading it. Each control is started once htmx has finished
the swap, so it looks and works as it does on a page loaded in full.

| Option | Widget | What it does |
| --- | --- | --- |
| `placeholder` | Both | Text shown while nothing is chosen. |
| `clear_button` | Both | `True` adds a button that clears the control. |
| `remove_button` | `TomSelectMultiple` | `True` adds a button to each chosen value. |
| `open_list` | Both | `True` keeps the list under the box, `"fill"` makes it fill its container. |
| `max_items` | `TomSelectMultiple` | The most values that can be chosen. |
| `counted` | `TomSelectMultiple` | `True` shows a count in place of the chosen values. |
| `none_text` | `TomSelectMultiple` | What a counted control shows while nothing is chosen. |
| `count_text` | `TomSelectMultiple` | What a counted control shows after the count. |

The page loads nothing for these controls. The form's media brings Tom Select,
which the package ships, its stylesheet, the package's stylesheet
`mvp_forms/tomselect.css` and the script that starts each control.

## A count in place of the chosen values

With `counted=True`, the control shows how many values are chosen rather than
listing them. Each chosen option has a tick in the list, and the search box sits
at the top of the list.

```{live-example} /examples/tom-select-counted/
:title: Counted controls

../../examples/custom_widgets/counted_select.py
../../templates/demo/examples/tom_select_form.html
```

Untick every discipline and send the form to see the field in error. Search the
countries in the list and pick a few, then clear them with the button. A screen
reader is told each chosen value by name. Backspace in an empty search box
removes the value chosen last, as it does in any Tom Select control.

## A list that stays open

For a long list that people browse as much as they search, such as choosing an
organisation, the options can sit under the search box and stay there. Picking
one leaves the list where it is. Pass `open_list=True` to either widget. This is
Tom Select's own
[remote data example](https://tom-select.js.org/examples/remote/), and the page
needs no code for it.

The list is drawn as an input is drawn: the input's border, corners and shadow,
the error colour on a field in error, and no arrow on the box. It has a height of
its own, so it keeps its size when a search finds nothing.

```{live-example} /examples/tom-select-open-list/
:title: A list that stays open

../../examples/custom_widgets/tom_select_open_list.py
```

### The height of the list

Set `--open-list-height` to any length, such as `16rem` or `320px`. Set it with
a class or a `style` on the form or on any element around the field, not on the
select, since the list sits beside the select and not inside it. Without it the
list is `14rem` high.

For a list that takes the room there is, pass `open_list="fill"` and give the
element around the form a height, from a class, a style or the page's layout. The
form fills that element and the list fills what the other fields leave, never
less than `--open-list-height`, which then defaults to `8rem`.

The same list in a container of a fixed height, filling it:

```{live-example} /examples/tom-select-open-list-fill/
:title: A list that fills its container

../../examples/custom_widgets/tom_select_open_list.py
../../templates/demo/examples/tom_select_open_list_fill.html
```

A select marked `data-open-list` through `attrs`, bare or with `fill`, is drawn
the same way. The widget writes that attribute for `open_list`.

## In a row of filters

In a form that draws no labels, with `form_show_labels = False`, a select shows
its label inside its frame, before the value. A counted control reads "Category"
and then "2 selected", so a row of them can still be told apart once something is
chosen. A Tom Select control, a counted one and a stock select are all drawn this
way. A text input has no frame to show it in, so give it a placeholder.

Pressing the label opens the control. A screen reader hears the field's label
as the control's name, chosen or not.

To put a Tom Select filter in a toolbar, use the
[toolbar dropdown](../crispy-forms/layout-objects/toolbar-dropdown.md), which
keeps a row of filters compact.

## In a formset, and in a modal

A control in a row added to a formset in the browser starts with no script of
yours. Adding the row is the page's own work, and this page does it with a few
lines of its own.

```{live-example} /examples/tom-select-rows/
:title: Topics, with rows you can add

../../examples/custom_widgets/tom_select_rows.py
../../templates/demo/examples/rows_formset.html
```

The same field in a modal opens with the page's button. It is drawn open, with
its error inside, when the form comes back with one.

```{live-example} /examples/tom-select-modal/
:title: A topic in a modal

../../examples/custom_widgets/tom_select_rows.py
../../templates/demo/examples/modal_form.html
```

## Beside django-tomselect and a stock select

This package's control, a control of django-tomselect and a stock select, one
above the next. The pack draws all three at the same size, in the same frame.

```{live-example} /examples/tom-select-beside/
:title: This package's control, django-tomselect's and a stock select

../../examples/custom_widgets/tom_select_rows.py
../../templates/demo/examples/django_tomselect_form.html
```
