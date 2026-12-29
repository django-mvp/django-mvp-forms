# Toolbar dropdown

`ToolbarDropdown` puts one or more fields behind a button, for the row of
filters above a list. It comes from `mvp_forms.layout`.

A filter row otherwise mixes whatever each field draws: a select, a searchable
list with its own input, a pair of number boxes. Behind a `ToolbarDropdown`
every filter is the same button, named by its label. A button with a value
chosen in it carries a dot on its corner, so the row shows which filters are
on without any button changing width.

```python
from mvp_forms.layout import ToolbarDropdown

layout = Layout(
    "q",
    ToolbarDropdown("category"),
    ToolbarDropdown("country"),
    ToolbarDropdown("status"),
    ToolbarDropdown("depth"),
    ToolbarDropdown("measured_after", "measured_before", label="Measured"),
)
```

Pressing the button opens a panel holding the fields, drawn as they are
anywhere else: the searchable list, the radio buttons and the range all work
inside it unchanged. **Apply** sends the form, **Clear** empties the fields in
the panel and sends it, and closing the panel with something changed sends it
too. Escape or a press outside closes it. On a phone the panel rises from the
foot of the screen.

The example's two Tom Select fields keep their list open under the search box,
as "A list that stays open" on the [Tom Select](../../custom-widgets/tom-select.md) page describes,
so a panel holding one keeps its size as you search and choose.

The fields stay in the filter form, so the query string, the back button and
a shared address work as they did.

```{live-example} /examples/toolbar-dropdown/
:title: Filters above a list of sites

../../../examples/layout_objects/toolbar_dropdown.py
```

## Applying as soon as a value is chosen

A dropdown that holds one choice makes a person press **Apply** for nothing:
choosing the value is the whole decision. Give it `apply_on_change=True` and
choosing sends the form and closes the panel.

```python
Layout(
    ToolbarDropdown("country", apply_on_change=True),
    ToolbarDropdown("status", apply_on_change=True),
    ToolbarDropdown("category"),
)
```

It applies to a select, a Tom Select holding one value and a radio group, and
clearing that Tom Select with its clear button sends the form too. A text box,
a range and a multiple-choice Tom Select keep **Apply**, because each keystroke
or pick would reload the list. It is meant for a dropdown holding one
single-choice field: in a panel with several fields, choosing in a single-choice
one sends the form with the others as they stand. Left out, the option is off and
the dropdown works as above.

In the example, the country and the status apply as they are chosen and the
category keeps **Apply**.

```{live-example} /examples/toolbar-dropdown-apply-on-change/
:title: Filters that apply as soon as a value is chosen

../../../examples/layout_objects/toolbar_dropdown.py
```

## In a template with no layout

A page that draws its fields by hand has no `Layout` to hold a `ToolbarDropdown`.
For a project with [django-cotton](https://django-cotton.com) installed, the
package ships the `<c-toolbar-dropdown>` component, which draws the same
dropdown for bound fields:

```django
<form method="get">
  <c-toolbar-dropdown :field="form.category" />
  <c-toolbar-dropdown :fields="measured" label="Measured" size="sm" align="end" />
</form>
```

It takes `field`, one bound field, or `fields`, a list or tuple of bound fields
of one form, each passed with a colon. It also takes `label`, `size`, `align`, `apply_on_change` and `id`, which mean
what `label`, `size`, `align`, `apply_on_change` and `css_id` mean above. Pass
`apply_on_change` with a colon: `:apply_on_change="True"`. It
raises an error that says what it needs when it is given no bound field,
something that is not a bound field, or fields of more than one form. The
component adds no form of its own, so the fields still belong to the `<form>`
around it. A project without django-cotton uses `ToolbarDropdown` in a `Layout`.

```{live-example} /examples/toolbar-dropdown-component/
:title: The component in a template with no layout

../../../examples/layout_objects/toolbar_dropdown.py
```

## With filters chosen

The same list opened with a category, a country, a status and a start date
chosen. Those four buttons carry a dot. Every button keeps the width
it has with nothing chosen.

```{live-example} /examples/toolbar-dropdown-chosen/
:title: Filters with values chosen

../../../examples/layout_objects/toolbar_dropdown.py
```

## With an error

A range that ends before it starts. The button that holds the field is drawn
in the error colour, so the error is found without opening every panel.

```{live-example} /examples/toolbar-dropdown-error/
:title: A filter with an error

../../../examples/layout_objects/toolbar_dropdown.py
```

## Styling a filter that is set

A button with a value chosen carries daisyUI's `btn-active` and the class
`mvp-toolbar-dropdown-chosen`. The pack draws nothing from that class, so a project
can give set filters a look of its own with one rule, such as
`.mvp-toolbar-dropdown-chosen { @apply btn-primary btn-soft; }`. The former name,
`toolbar-dropdown-chosen`, is still written and is removed in the next minor version. A button holding
an error carries `aria-invalid="true"`.

## Options

- `label`: the button's text. The first field's label when left out. Give one
  when the dropdown holds several fields.
- `size`: `"xs"`, `"sm"`, `"lg"` or `"xl"`, to match the buttons beside it.
- `align="end"`: open the panel from the button's end edge, for a button at
  the end of a row.
- `apply_on_change=True`: send the form and close the panel as soon as a
  single-choice field in it changes. Off by default.
- `css_id`, `css_class` and any other keyword: the panel's id, and classes
  and attributes of the element around it.
