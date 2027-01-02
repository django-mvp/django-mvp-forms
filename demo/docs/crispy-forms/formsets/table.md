# Table

Name `daisyui/table_inline_formset.html` as the helper's `template` and the
same formset is drawn as a table: one row for each form, one column for each
field, the order and delete boxes included, with the labels as the column headings. The table is drawn in a panel,
the way a `Fieldset` is drawn.

Send the form empty. An error sits in the row and cell it belongs to.

```{live-example} /examples/formset-table/
:title: The lines of an order as a table

../../../examples/formsets/table.py
```

## All three kinds of error

A formset has three kinds of error: a field's own, one that belongs to a form as
a whole (from the form's `clean`) and one that belongs to the whole formset
(from the formset's `clean`). This order is sent back with all three: the
second line has no quantity, the third orders two sheets of paper, which are sold
ten at a time, and pens are on two lines. The formset's error is drawn once above the table, and a line's own error in the first cell of its row, where every input of the row is described by it.

```{live-example} /examples/formset-table-errors/
:title: The order as a table, sent back with every kind of error

../../../examples/formsets/table.py
```

## A legend for the table

State a legend on the helper with `TablePanel`, set through `FormChoices`. The
legend is a template, and it can use `formset`.

```python
from mvp_forms.formsets import TablePanel
from mvp_forms.modifiers import FormChoices

helper.daisyui = FormChoices(table=TablePanel(legend="Order lines"))
```

```{live-example} /examples/formset-table-titled/
:title: The table under a legend

../../../examples/formsets/table.py
```

## A collapsible table

Every form stays one row, so it is the whole table that opens and closes, by
its legend. `open=True` draws it open at first, and without it the table
starts closed. A table holding an error in any row is drawn open, with a mark
beside its legend, whatever `open` says.

```python
TablePanel(
    legend="Order lines ({{ formset.initial_form_count }})",
    collapsible=True,
)
```

```{live-example} /examples/formset-table-collapsible/
:title: The table closed, with how many lines it holds

../../../examples/formsets/table.py
```

Sent back with no quantity on the second line. The table opens to show it.

```{live-example} /examples/formset-table-collapsible-error/
:title: A closed table drawn open to show its error

../../../examples/formsets/table.py
```
