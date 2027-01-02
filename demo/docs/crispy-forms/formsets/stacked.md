# Stacked

With no template named on the helper, each form of the formset is drawn under
the last, as a panel, the way a `Fieldset` is drawn. The management form and
each form's delete checkbox and, with `can_order=True`, its order box are drawn
for you.

```{live-example} /examples/formset-stacked/
:title: The lines of an order

../../../examples/formsets/stacked.py
../../../templates/demo/examples/formset.html
```

## All three kinds of error

A formset has three kinds of error: a field's own, one that belongs to a form as
a whole (from the form's `clean`) and one that belongs to the whole formset
(from the formset's `clean`). This order is sent back with all three: the
second line has no quantity, the third orders two sheets of paper, which are sold
ten at a time, and pens are on two lines. The formset's error is drawn once above the forms, and each form's own error inside its panel.

```{live-example} /examples/formset-stacked-errors/
:title: An order sent back with every kind of error

../../../examples/formsets/stacked.py
```

## A legend for each form

State a legend on the helper with `StackedForms`, set through `FormChoices`.
The legend is a template. It can use `number`, the form's place in the
formset counting from one, and `form`, the form itself.

```python
from mvp_forms.formsets import StackedForms
from mvp_forms.modifiers import FormChoices

helper.daisyui = FormChoices(forms=StackedForms(legend="Team member"))
```

```{live-example} /examples/formset-titled/
:title: Every form under the same legend

../../../examples/formsets/collapsible.py
```

## Collapsible forms

`collapsible=True` lets a person open and close each form by its legend, as a
collapsible fieldset is opened. `open=True` draws them open at first, and
without it they start closed. A form holding an error is drawn open, with a
mark beside its legend, whatever `open` says.

A legend taken from a value of the form names each one. Give a default for
the empty form at the end, which has no value yet.

```python
StackedForms(legend='{{ form.name.value|default:"New member" }}', collapsible=True)
```

```{live-example} /examples/formset-collapsible/
:title: Each member closed, under its own name

../../../examples/formsets/collapsible.py
```

Numbered by position, and open at first:

```python
StackedForms(legend="Member {{ number }}", collapsible=True, open=True)
```

```{live-example} /examples/formset-collapsible-numbered/
:title: Each member open, numbered

../../../examples/formsets/collapsible.py
```

Sent back with a mistyped email. The second member opens to show it.

```{live-example} /examples/formset-collapsible-error/
:title: A closed form drawn open to show its error

../../../examples/formsets/collapsible.py
```
