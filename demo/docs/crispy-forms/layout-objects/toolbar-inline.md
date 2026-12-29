# Toolbar inline

`ToolbarInline` draws one or more fields in the row of filters above a list,
beside the buttons a [`ToolbarDropdown`](toolbar-dropdown.md) draws, for a
filter a person sets without opening anything: a select, or an on/off toggle.
It comes from `mvp_forms.layout`.

```python
from mvp_forms.modifiers import Choice
from mvp_forms.layout import ToolbarDropdown, ToolbarInline

layout = Layout(
    "q",
    ToolbarDropdown("category"),
    ToolbarDropdown("country"),
    ToolbarInline("status", Choice("deep_only", drawing="toggle")),
)
```

Each field is drawn in order, as the pack draws it anywhere else, with three
differences that suit a row of controls:

- No label is drawn above it. The label still names the control for screen
  readers and, on a text input with no placeholder, is its placeholder. A
  select shows its label inside the control, and a checkbox or a toggle keeps
  its label beside it.
- Help text is never drawn.
- With no `size` stated, the fields take the size of a `Choice` around the
  row, or else the form's, as the dropdown buttons beside them do, so the row
  is one height.

A field in error is still drawn in the error colour, with its message under it.

```{live-example} /examples/toolbar-inline/
:title: A select and a toggle in the row

../../../examples/layout_objects/toolbar_inline.py
```

## With filters chosen

```{live-example} /examples/toolbar-inline-chosen/
:title: A status, a toggle and a country chosen

../../../examples/layout_objects/toolbar_inline.py
```

## With an error

A status the form does not offer, as a hand-edited address would send.

```{live-example} /examples/toolbar-inline-error/
:title: A field in the row with an error

../../../examples/layout_objects/toolbar_inline.py
```

## Which fields are in the toolbar

`ToolbarInline` and `ToolbarDropdown` are both a `ToolbarItem`, and each has
`held_names(form)`, which names the form's fields it holds, at any depth, in
order. A page that draws a form's toolbar and its other fields in different
places reads the layout once:

```python
from mvp_forms.layout import ToolbarItem

in_toolbar = set()
for item in form.helper.layout:
    if isinstance(item, ToolbarItem):
        in_toolbar.update(item.held_names(form))
elsewhere = [name for name in form.fields if name not in in_toolbar]
```

## In a template with no layout

For a project with [django-cotton](https://django-cotton.com) installed, the
`<c-toolbar-inline>` component draws the same for bound fields:

```django
<form method="get">
  <c-toolbar-dropdown :field="form.category" />
  <c-toolbar-inline :fields="row_fields" size="sm" />
</form>
```

It takes `field`, one bound field, or `fields`, a list or tuple of bound fields
of one form, each passed with a colon, and `size` and `id`, which mean what
`size` and `css_id` mean below. It raises an error that says what it needs when
it is given no bound field, something that is not a bound field, or fields of
more than one form.

## Options

- `size`: `"xs"`, `"sm"`, `"md"`, `"lg"` or `"xl"`, to match the buttons
  beside it.
- `css_id`, `css_class` and any other keyword: the id, classes and attributes
  of the element around the fields.
- `template`: a template of your own to draw it with. The pack's is
  `daisyui/layout/toolbar_inline.html`.
