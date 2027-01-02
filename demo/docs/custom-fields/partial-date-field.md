# Partial date field

`PartialDateField` is for a date that may be known only to the year or the
month: a sample collected "in June 2019", a paper published "in 2004". It cleans
to ISO text, `2019`, `2019-06` or `2019-06-14`, so you can keep it in a
`CharField` and it still sorts in date order.

```{live-example} /examples/partial-date-field/
:title: Four fields, four rules

../../examples/custom_fields/partial_date_field.py
```

| Option | What it does |
| --- | --- |
| `min_resolution` | The least that must be given: `year` (the default), `month` or `day`. |
| `max_resolution` | The most that may be given: `year`, `month` or `day` (the default). |
| `min_value`, `max_value` | The earliest and latest date accepted, as a partial date or a Python `date`. |

The field is drawn here with a plain text input. The
[partial date widgets](../custom-widgets/partial-date-widgets.md) give it a
masked input, three boxes or three selects.

## With initial values, in a formset and in a modal

Each row of this formset starts with a date known to a different resolution:
a year, a month and a day. A row added in the browser works with no script of
yours. Adding the row is the page's own work, and this page does it with a few
lines of its own.

```{live-example} /examples/partial-date-rows/
:title: Visits, each starting with a date, with rows you can add

../../examples/custom_fields/partial_date_rows.py
../../templates/demo/examples/rows_formset.html
```

The same field in a modal opens with the page's button. It is drawn open, with
its error inside, when the form comes back with one.

```{live-example} /examples/partial-date-modal/
:title: Two dates in a modal, each starting with a value

../../examples/custom_fields/partial_date_rows.py
../../templates/demo/examples/modal_form.html
```
