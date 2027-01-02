# Rows and columns

`Row`, `Column`, `Div` and `MultiField` set fields out on the page. `HTML` puts a piece of
markup between them. All four come from `crispy_forms.layout`, and the pack
draws them as daisyUI.

Send the form empty. Every field is required, and each error is drawn inside the
container that holds its field.

```{live-example} /examples/rows-columns/
:title: A row of two columns, a note and a div

../../../examples/layout_objects/rows_columns.py
```

## A group of fields, and a hidden input

`MultiField` draws its fields in a fieldset under the label you give it. Each
field keeps its own label, help text and error. `Hidden` adds an input nobody
sees: this form carries `<input type="hidden" name="step" value="delivery">`
after the notes, and sends it with the rest. Look at the page's source to find
it. Both come from `crispy_forms.layout`.

Send the form empty to see each error beside its field inside the group.

```{live-example} /examples/multi-field/
:title: Three fields grouped under one legend, and a hidden input

../../../examples/layout_objects/multi_field.py
```

## Buttons

`Submit`, `Reset` and `Button` are inputs of type `submit`, `reset` and `button`.
`ButtonHolder` and `FormActions` keep them together. A `Row` can also hold field
names directly, without a `Column` around each.

Press "Start again" to put back what a field held when the page was drawn.

```{live-example} /examples/button-holder/
:title: Two fields in a row, then a button holder

../../../examples/layout_objects/buttons.py
```

`FormActions` is the same idea and also takes a plain `Button`.

```{live-example} /examples/form-actions/
:title: A submit, a reset and a plain button in form actions

../../../examples/layout_objects/buttons.py
```
