# Range inputs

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

## Layouts

`RangeInput(attrs=None, *, joined=None, compact=None, separator=None)`, and the same for the other two. Every setting is keyword-only, and a value a setting cannot take raises a `ValueError` that names it when the widget is made.

| Setting | Takes | What it does |
|---|---|---|
| none | | Each end sits in its own daisyUI `input` frame, a `<label>` that shows the end's name before it: "Min" and "Max", or "From" and "To". The two sit side by side on a wide screen and one above the other on a narrow one. |
| `joined` | `True` or `False` | `True` draws the two frames as one daisyUI `join`, in one row at every width. On a narrow screen each end gets half the row, which can be too little to show a whole date. |
| `compact` | `True` or `False` | `True` draws both inputs in one `input` frame, with the separator between them and each end's name as its input's placeholder. It cannot be used with `joined`. |
| `separator` | text, or a lazy translation | The text between the ends of a compact range, an en dash by default. It is hidden from assistive technology. Given without `compact`, it raises. |

Through the pack the field is one fieldset whose legend is the label, with one help text and one set of errors. Each input is named by its end's name. Every frame takes the size, colour and variant stated for the form or the field, and the error state of a field in error, and both inputs are marked `aria-invalid`. In a form that draws no labels the field's label is shown in the first frame, and each end's name becomes its input's placeholder. Drawn without the pack, the frames carry no daisyUI class.

The widgets need no script and no stylesheet of the package's.
