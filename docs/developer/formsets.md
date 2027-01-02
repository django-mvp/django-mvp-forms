# Formsets

A formset is drawn when you hand it to the pack, as a form is, and it needs no work per form. A plain formset, a model formset and an inline formset are all drawn the same way:

```django
{% load crispy_forms_tags %}

{% crispy formset %}
```

`{% crispy formset %}` follows the formset's helper, which is the `FormHelper` you give `{% crispy formset helper %}` or the one on the formset. `{{ formset|crispy }}` draws the forms and the management form with no `<form>` element around them and no helper. With no choice made, the formset is drawn stacked: every form one after another.

What is drawn:

- the management form, once, as its four hidden inputs, ahead of the forms
- each form in a `<fieldset>` of its own that holds that form's fields and no other form's, drawn as a panel exactly as a `Fieldset` is, through `daisyui/layout/fieldset.html`
- every hidden field of every form, such as a model formset's primary key or an inline formset's foreign key, inside its form's `<fieldset>`
- each form's fields as the pack draws them in a single form, with the same label, required marker, help text, errors and input
- one `<form>` element around the whole formset, never one per form, unless the helper's `form_tag` is off, and the CSRF token once for a post form
- through `{% crispy formset %}`, the formset's media once, unless `include_media` is off, and the helper's buttons once, after the last form. `{{ formset|crispy }}` draws neither, as for a single form

A helper's layout is applied to each form. A form drawn through a layout shows the fields the layout names and its hidden fields, so the `DELETE` and `ORDER` fields that Django adds to a formset are drawn only when the layout names them.

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit

helper = FormHelper()
helper.layout = Layout("name", "quantity", "DELETE")
helper.add_input(Submit("save", "Save"))
```

A layout that names `DELETE` or `ORDER` needs every form to have that field. With `can_delete_extra=False` the extra forms have no `DELETE` field, and django-crispy-forms raises for a field a form does not have while `DEBUG` is on. Leave `DELETE` out of the layout for such a formset, or draw it as a table.

The two templates are `daisyui/whole_uni_formset.html`, which `{% crispy formset %}` asks for, and `daisyui/uni_formset.html`, which `{{ formset|crispy }}` asks for and the first includes.

## A legend for each form, and forms that collapse

How each form's panel is drawn is stated on the helper, with `StackedForms` from `mvp_forms.formsets` as the `forms` of the helper's `FormChoices`:

```python
from mvp_forms.formsets import StackedForms
from mvp_forms.modifiers import FormChoices

helper.daisyui = FormChoices(
    forms=StackedForms(legend="Line {{ number }}", collapsible=True)
)
```

- `legend` is drawn as each panel's legend. It is a template rendered against the page's context with `number`, the form's position counting from one, and `form`, the form, so `'{{ form.name.value|default:"New member" }}'` names each form by a value it holds. With no legend the panels have none.
- `collapsible` makes each legend open and close its form, as it does for a collapsible `Fieldset`. A collapsible form starts closed unless `open=True`.
- a form holding an error of any kind is drawn open, with the error mark a collapsible fieldset carries beside its legend, whatever `open` says
- the ids of a form's panel start with the form's prefix, so no two forms share one

`StackedForms` raises `ValueError` for `open=True` on forms that are not collapsible, and for collapsible forms with no legend to open them by. The statement is read from the helper the formset carries as `formset.helper` too, so it reaches `{{ formset|crispy }}`.

## As a table

To draw the same formset as a table, set the helper's template. Nothing else changes, and `{% crispy formset helper %}` stays as it is:

```python
helper = FormHelper()
helper.template = "daisyui/table_inline_formset.html"
```

What is drawn:

- one daisyUI `table`, with a row for each form and a column for each visible field, in the form's own order, inside an element with Tailwind's `overflow-x-auto` so a wide table scrolls instead of widening the page
- a heading for each visible field, holding its label and, for a required field, the required marker
- each input named by an `aria-label` equal to its label, and described by its help text when it has any. A radio or checkbox group keeps its `<fieldset>`, which carries the `aria-label`
- every hidden field in the first cell of its form's row, with no heading and no cell of its own
- the management form, the `<form>` element, the CSRF token, the media and the helper's buttons as in the stacked layout
- the table inside one panel, drawn as a `Fieldset` is, which carries Tailwind's `min-w-0` so the table can still scroll inside it
- no table and no panel at all for a formset with no forms, though the management form is still drawn so the formset can be posted back

Every form stays one row, so it is the whole table that takes a legend and collapses. State it with `TablePanel` from `mvp_forms.formsets` as the `table` of the helper's `FormChoices`:

```python
from mvp_forms.formsets import TablePanel
from mvp_forms.modifiers import FormChoices

helper.daisyui = FormChoices(
    table=TablePanel(
        legend="Order lines ({{ formset.initial_form_count }})", collapsible=True
    )
)
```

The legend is a template rendered against the page's context with `formset` added. A collapsible table starts closed unless `open=True`, and a table holding an error in any of its rows is drawn open, with the error mark beside its legend. `TablePanel` raises `ValueError` as `StackedForms` does. Both take their three arguments and their checks from `FormsetPanel`, which is not stated on a helper itself.

A helper's layout is not applied in a table: every visible field of the form gets a column. The columns are the first form's visible fields and every form is taken to have the same ones. A form that lacks one of them has an empty cell there.

## Errors

Every error is drawn once, next to what it belongs to, in both layouts:

- a field's error under its input, which the input's `aria-describedby` names
- a form's own errors, its form-wide errors and those of its hidden fields, in the form's own container when stacked, and in the first cell of the form's row in a table. Every input in the row names them in its `aria-describedby`, after its own help text and error, since a screen reader announces no description on a table row
- errors that belong to the formset as a whole, such as a minimum or maximum number of forms, once in an element with `role="alert"` ahead of the forms, outside every form's container and above the table

`formset_error_title` is drawn at the top of the formset-wide element when the helper sets it. A formset with no such error draws no such element, and with `form_show_errors` off none of the three kinds is drawn. `{{ formset|as_crispy_errors }}` draws the formset-wide errors on their own, through `daisyui/errors_formset.html`.

## Delete and order inputs

When a formset has `can_delete` or `can_order` on, each form's delete input is drawn as the pack's checkbox and its order input as the pack's number input, the same as a boolean or an integer field in a single form. In the table each has a column of its own, with a heading and an `aria-label`. What a posted form reports in `deleted_forms` and `ordered_forms` is Django's, read from the inputs as drawn.

A form that has no delete field, such as an extra form of a formset with `can_delete_extra=False`, leaves that cell empty, so every row has as many cells as there are headings. A form that was marked for deletion and is drawn again after a failed post keeps its delete input ticked.

A form marked for deletion is left out of the formset's validation by Django, but it still holds its own field errors, and they are drawn with it when the page comes back.

The pack draws a formset and nothing around it. It draws no empty form to copy, adds no script, and has no view: adding and removing rows in the browser, handling the post and saving belong to django-mvp or to your own code.
