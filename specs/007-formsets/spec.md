# FS-007: Formsets drawn stacked or as a table

**Serves**: G1 (Any Django form or formset draws as correct daisyUI markup with no per-form work), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A developer hands a formset to the template pack, a plain formset, a model formset or an inline formset, with `{% crispy formset %}` or `{{ formset|crispy }}`, and gets back the whole of it: every form in the formset's order, the management form and every hidden field Django needs to read the submission back, and every error the formset holds, each beside what it belongs to. They choose one of two layouts in Python, on the helper, with the setting django-crispy-forms already has for a formset's template. Stacked, the default, draws each form as the pack draws a single form, inside a panel of its own drawn as a fieldset is. As a table, each form is one row and each visible field one column, inside one such panel. The delete and order inputs Django adds are drawn as the pack's checkbox and number input. On the same helper the developer can give each form, or the table, a legend and let a person open and close it. A person filling in the formset finds every input named, every error with its own field, form or the formset as a whole, and a form holding a mistake drawn open. The pack draws and stops there: adding and removing rows in the browser, the view that builds and saves the formset, and the page around it belong to django-mvp or the host project.

## User stories

### US-1 — A developer draws a formset stacked, with no per-form work — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a formset of three forms and no layout chosen, **When** it is drawn, **Then** the three forms are drawn in the formset's order, each in a `<fieldset>` of its own that holds that form's fields and no other form's, with every visible field present.
2. **Given** any formset, **When** it is drawn, **Then** its management form is drawn once, ahead of the forms, as its four hidden inputs, and the page submitted unchanged binds to a formset with the same number of forms, which is valid.
3. **Given** a model formset or an inline formset, **When** it is drawn, **Then** every hidden field of every form, such as the primary key or the foreign key, is inside its own form's `<fieldset>` and takes no visible place.
4. **Given** a field drawn in a stacked formset, **When** it is compared with the same field drawn by the pack in a single form, **Then** the two are the same markup, with the label, required marker, help text and input tied together.
5. **Given** a helper that asks for the form element, **When** the formset is drawn with `{% crispy formset %}`, **Then** one `<form>` element wraps the whole formset and none is drawn per form. **Given** a helper that asks for none, **When** it is drawn, **Then** no `<form>` element is drawn.
6. **Given** a formset with no forms, **When** it is drawn and submitted, **Then** the page renders, the management form is present, and the submission binds to a valid empty formset.
7. **Given** a formset handed to the pack with no helper, or through `{{ formset|crispy }}`, **When** it is drawn, **Then** it is drawn stacked; the filter draws no form element, no buttons and no media.
8. **Given** a helper with a layout, **When** the formset is drawn stacked, **Then** the layout is applied to each form in turn, and the delete and order inputs are drawn only when the layout names `DELETE` or `ORDER`.
9. **Given** a helper with buttons added and media to include, **When** the formset is drawn with `{% crispy formset %}`, **Then** the buttons are drawn once, after the last form, and the formset's media once; with `include_media` off the media is left out.
10. **Given** a helper whose `FormChoices` states a size and a button colour, **When** the formset is drawn in either layout, **Then** every visible input of every form takes the size, the helper's button takes the size and the colour, and the hidden inputs are unchanged.
11. **Given** a helper that turns errors off, **When** a bound formset with errors is drawn in either layout, **Then** no error of any kind is drawn. **Given** `{{ formset|as_crispy_errors }}`, **When** it is drawn, **Then** only the formset-wide errors are drawn.

### US-2 — A developer draws the same formset as a table — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

The lines of an order, one row per form and one column per field.

**Acceptance scenarios**

1. **Given** a formset of three forms whose helper names `daisyui/table_inline_formset.html` as its template, **When** it is drawn, **Then** there is one daisyUI table with one body row per form, in the formset's order, and one column per visible field, in the form's own order.
2. **Given** a formset drawn as a table, **When** its headings are read, **Then** each visible field's label is one column heading, and a required field's heading holds the required marker.
3. **Given** a formset drawn as a table, **When** any input is inspected, **Then** it carries an `aria-label` equal to its field's label and is described by its help text drawn in the same cell; a radio or checkbox group keeps its `<fieldset>`, which carries the `aria-label`.
4. **Given** a formset drawn as a table, **When** it is inspected, **Then** the management form is drawn once, every hidden field of a form is in the first cell of its row, and hidden fields add no heading and no cell.
5. **Given** the same formset and template, **When** the helper's template is set or unset, **Then** the layout changes and nothing else in the host project had to.
6. **Given** a formset drawn as a table and submitted unchanged, **When** Django binds it, **Then** it validates with the same number of forms as were drawn.
7. **Given** a helper with a layout, **When** the formset is drawn as a table, **Then** the layout is not applied and every visible field of the form has a column; the columns are the first form's visible fields, and a form without one of them has an empty cell there.
8. **Given** a formset with no forms, **When** it is drawn as a table, **Then** no table and no panel are drawn, and the management form is.
9. **Given** a formset drawn as a table, **When** it is drawn with `{% crispy formset %}`, **Then** the form element, the CSRF token, the media and the helper's buttons are drawn as in the stacked layout.

### US-3 — A person fills in a formset drawn as a table — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** an input in a table row, **When** a person using assistive technology reaches it, **Then** it is announced with its column's label and, where the field has one, its help text.
2. **Given** a radio or checkbox group in a table row, **When** a person using assistive technology reaches it, **Then** it is announced as one group named by its column's label.
3. **Given** a required field's column, **When** a person reads its heading, **Then** the heading shows the required marker.
4. **Given** a table wider than the page, **When** a person views it on a narrow screen, **Then** the table scrolls sideways inside its panel and the page does not widen.

### US-4 — A person correcting a formset finds every error beside what it belongs to — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a bound formset with an error on one field of the second form, **When** it is drawn in either layout, **Then** the error is within the second form's panel or row, under the field's input, which names it with `aria-describedby`, and in no other form.
2. **Given** a bound formset whose third form has an error that belongs to no one field, **When** it is drawn stacked, **Then** the error is inside the third form's panel. **Given** the same formset, **When** it is drawn as a table, **Then** the error is in the first cell of the third form's row, and every input in the row names it with `aria-describedby`.
3. **Given** an error on a hidden field of a form, **When** the formset is drawn, **Then** it is shown with that form's own errors.
4. **Given** a bound formset with an error that belongs to the formset as a whole, such as too few forms, **When** it is drawn in either layout, **Then** the error is drawn once, in an element with `role="alert"` ahead of the forms and above the table, outside every form, under the helper's `formset_error_title` when one is set.
5. **Given** a bound formset with all three kinds of error, **When** it is drawn in either layout, **Then** every message the formset reports is drawn exactly once.
6. **Given** an unbound formset or a valid bound one, **When** it is drawn, **Then** there is no alert element and no row is described by an error.
7. **Given** an error message, a form's own message or a label holding markup, **When** it is drawn, **Then** it is escaped.
8. **Given** a submission whose management data is damaged, **When** the formset is drawn again, **Then** the formset-wide error Django reports is drawn alone, without Django's own unstyled error list beside it.

### US-5 — A developer turns on the delete and order inputs — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a formset with `can_delete` on, **When** it is drawn in either layout, **Then** each form Django gives a delete field has a delete input drawn as the pack draws a boolean field's checkbox.
2. **Given** a formset with `can_order` on, **When** it is drawn in either layout, **Then** each form has an order input drawn as the pack draws an integer field's number input.
3. **Given** a formset drawn as a table with both on, **When** it is inspected, **Then** the delete and order inputs each have a column, a heading and an `aria-label`.
4. **Given** a formset with `can_delete_extra=False`, **When** it is drawn, **Then** its extra forms have no delete input, their cell in the delete column is empty, and every row has as many cells as there are headings.

### US-6 — A person deletes forms and puts them in order — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a drawn formset in which a person ticks one form's delete input and submits, **When** Django binds it, **Then** that form and no other is in `deleted_forms`.
2. **Given** a drawn formset in which a person gives the forms an order and submits, **When** Django binds it, **Then** `ordered_forms` holds them in that order.
3. **Given** a form a person marked for deletion, **When** the formset comes back after a failed submission, **Then** its delete input is still ticked, and its own field errors are drawn with it.

### US-7 — A developer gives each form, or the table, a panel with a legend that can collapse — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A stacked formset of order lines, each panel headed "Line 1", "Line 2", and closed until a person opens it.

**Acceptance scenarios**

1. **Given** a formset drawn stacked with nothing stated, **When** it is drawn, **Then** each form is a panel of its own, drawn as a `Fieldset` is, with no legend.
2. **Given** `FormChoices(forms=StackedForms(legend="Line {{ number }}"))` on the helper, **When** the formset is drawn, **Then** each panel's legend carries its form's place, counting from one.
3. **Given** a legend that reads a value of the form, such as `'{{ form.name.value|default:"New line" }}'`, **When** the formset is drawn, **Then** each legend shows that form's value, escaped, and a form with no value shows the default.
4. **Given** forms stated collapsible, **When** the formset is drawn, **Then** every form starts closed, unless `open=True` is stated, when every form starts open.
5. **Given** a formset drawn as a table, **When** it is drawn, **Then** the table sits inside one panel and every form is still one row of it.
6. **Given** `FormChoices(table=TablePanel(legend=..., collapsible=True))`, **When** the formset is drawn as a table, **Then** the legend can read `formset`, and the table starts closed unless `open=True` is stated.
7. **Given** `StackedForms` or `TablePanel` with `open=True` and not collapsible, or collapsible with no legend, **When** it is built, **Then** it raises `ValueError`.
8. **Given** the statement on the helper the formset carries as `formset.helper`, **When** the formset is drawn through `{{ formset|crispy }}`, **Then** the statement is followed.
9. **Given** collapsible forms, **When** the formset is drawn, **Then** the ids each form's panel writes start with that form's prefix, and the table's with the formset's, so no two panels share one.

### US-8 — A person opens and closes a formset's forms, and finds one holding a mistake open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a formset whose forms are collapsible, **When** a person activates a form's legend, **Then** that form opens or closes and no other does.
2. **Given** a bound formset with collapsible forms in which one form holds a field error or a form-wide error, **When** it is drawn, **Then** that form is open and marked as holding an error, and the others keep their starting state.
3. **Given** a collapsible table holding an error in any row, **When** it is drawn, **Then** the table is open and marked as holding an error.

## Behaviour

### How a formset reaches the pack, and the layout chosen

- The pack carries the four templates django-crispy-forms asks a pack for, by name (ADR 0017): `daisyui/whole_uni_formset.html` for `{% crispy formset %}`, `daisyui/uni_formset.html` for `{{ formset|crispy }}`, which the first includes, `daisyui/errors_formset.html` for `{{ formset|as_crispy_errors }}`, and `daisyui/table_inline_formset.html`, chosen with `helper.template = "daisyui/table_inline_formset.html"`, the name packs written for django-crispy-forms give their table. The pack adds no setting, tag argument or helper class. With no template named, or no helper, or through the filter, the formset is drawn stacked.
- The helper is the formset's: the one given to `{% crispy formset helper %}`, or `formset.helper`. A formset with no helper gets django-crispy-forms' default `FormHelper`.
- Either layout draws, in order: the form element when `formset_tag` is on, the CSRF token for a post formset whether or not the form element is drawn, the formset's media once when `include_media` is on (each form is drawn with media off), the management form field by field, the formset-wide errors, the forms, and the helper's buttons through `daisyui/inputs.html` (FS-003).

### Stacked

- `daisyui/uni_formset.html` draws each form with the tag `daisyui_stacked_form`, which renders `daisyui/display_form.html` for it, so a field is drawn exactly as in a single form, and a helper layout, which django-crispy-forms has rendered onto each form as `form.form_html`, is applied to each form. A layout draws only the fields it names and the hidden ones, so `DELETE` and `ORDER` appear only when named; a layout naming `DELETE` on a formset with `can_delete_extra=False` makes django-crispy-forms raise for the extra forms while `DEBUG` is on, which the README says.
- Each form's own errors, its form-wide errors and its hidden fields' errors, are drawn inside its panel by `daisyui/errors.html`, as for a single form (FS-001).

### As a table

- `daisyui/table_inline_formset.html` draws the table with the tag `daisyui_table_panel`, which renders `daisyui/table_inline_formset_table.html` inside a panel and draws nothing for a formset with no forms (ADR 0068). The table is a daisyUI `table` inside a `<div class="overflow-x-auto">`, with `<th scope="col">` headings holding each column's label and the required marker (`daisyui/required_marker.html`).
- `FormsetTable` (`mvp_forms/formsets.py`, `mvp_forms/templatetags/daisyui.py`, from the tag `daisyui_formset_table`) works out the rows and columns, because a template cannot look a field up by name: the columns are the first form's visible fields, each row has that form's field for each column or an empty cell, and a formset whose forms hold only hidden fields gives each row one cell. Initial forms come first, so the first form has the delete field whenever any form does (ADR 0018).
- Each cell includes the helper's field template with `form_show_labels=False`, so each input is named by an `aria-label` and described by its help text drawn in the cell (FS-001). Every form is exactly one `<tr>`: its hidden fields, and its own errors in an element with the id `<prefix>_errors` and `role="alert"`, are in the row's first cell, and every input in the row names that element with `aria-describedby`, after its own help text and error, because a screen reader announces no description on a `<tr>` (ADR 0018). The cell passes the id to the field template as `daisyui_row_errors`, which `{% daisyui_field %}` reads. A helper layout is not applied.

### Errors

- A field's error is drawn under its input by the field frame, in its form's panel or its row's cell (FS-001). The formset-wide errors, `formset.non_form_errors`, are drawn once by `daisyui/errors_formset.html` in a `<div role="alert" class="alert alert-error alert-soft text-base-content">`, with `formset_error_title` first when set, and nothing when there are none. Django reports too few or too many forms and damaged management data through the same list; the management form is drawn field by field so its own error list is not drawn as well. All text is escaped by the template layer, and with `form_show_errors` off none of the three kinds is drawn.

### Delete and order inputs

- `DELETE` is a `BooleanField` and `ORDER` an `IntegerField` that Django adds to each form, so the pack draws them as it draws any checkbox and number input, a column each in the table. What `deleted_forms` and `ordered_forms` report is Django's, read from the inputs as drawn. The pack draws the forms in the order the formset yields them and never reorders them.

### Panels, legends and collapsing

- Each stacked form, and the table, is drawn as a panel by `daisyui/layout/fieldset.html` itself, through `FormsetPanel.draw`, exactly as a collapsible `Fieldset` is (FS-003, ADR 0066, ADR 0068). How the panels are set out is stated on the helper's `FormChoices` (FS-006): `forms=StackedForms(legend=, collapsible=, open=)` and `table=TablePanel(legend=, collapsible=, open=)`, both from `mvp_forms.choices` and both taking their three keyword arguments and their two `ValueError` checks from `FormsetPanel`. `FormChoices.lookup` reads the statement from the context or from `formset.helper`, so it reaches the filter too.
- A legend is a template rendered against the page's context: a stacked form's with `number` and `form` added, the table's with `formset` added. Values in it are escaped by the template layer; the legend itself is template source the developer writes, and a person's text must reach it through the context (https://github.com/django-mvp/django-mvp-forms/issues/345). With no legend a panel has none.
- A form holding any error, field or form-wide, and a table holding an error in any row, is drawn open with the error mark a collapsible fieldset carries. The ids start with `<form prefix>-panel` for a stacked form and `<formset prefix>-table` for the table. The table's panel carries `min-w-0` (`TablePanel.css_class`), so the table can still scroll sideways inside it.

### What the pack does not do

- It draws no spare empty form, adds no script, and has no view, URL, model or migration. A formset whose forms differ in their fields is drawn correctly stacked and is outside what the table promises. A formset nested in another formset's form is not covered. The limits Django enforces are Django's.
- The templates are plain Django templates of daisyUI classes and Tailwind utilities named in `LAYOUT_UTILITIES`, so a formset draws on a page loading daisyUI's CDN build with no build step (FS-001).
- The demo project shows this feature on its Stacked and As a table pages in its Formsets group (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **The layout is chosen with the helper's `template`**, the setting django-crispy-forms already has, under the name other packs give their table; no setting of the pack's own (ADR 0017).
- **In a table every form is exactly one row**: hidden fields and a form's own errors go in its first cell, named by the row, and a formset with no forms draws no table (ADR 0018).
- **In a table the label is a column heading and every input is still named**, by an `aria-label` and its help text in the cell.
- **A helper layout applies stacked and not in the table**, as django-crispy-forms' own table templates do, and decides whether a delete or order input is drawn.
- **A formset's forms are drawn as fieldset panels, stated on the helper**, so they look and collapse as a `Fieldset` does, by its own template; a panel holding an error is open (ADR 0068).
- **The pack draws a formset and nothing around it**: no empty form, no script hook, no view. What django-mvp needs to add rows is an open question (https://github.com/django-mvp/django-mvp-forms/issues/13).
- **A formset's media is drawn once**, and the CSRF token whether or not the form element is.

## Out of scope

- The field frame and every input drawn inside a formset: FS-001 and FS-002. The pack's `Fieldset` and its collapsing, whose template draws the panels, and the helper's buttons: FS-003.
- `FormChoices` and `Choice`, and size, colour and variant reaching a formset's inputs and buttons: FS-006. A boolean drawn as a toggle in every row: FS-008.
- Tabs, accordion groups and modals inside a formset's forms: FS-005. Tom Select controls in rows added later: FS-019.
- The demo project's Stacked and As a table pages: FS-028.
- Adding and removing rows in the browser, form views, saving, and the page around a formset: django-mvp or the host project. A typed row set with a button for each kind of row is a separate request (https://github.com/django-mvp/django-mvp-forms/issues/319).
- Nested formsets, and a formset whose forms differ, in the table.

## Code

- Templates in `mvp_forms/templates/daisyui/`: `whole_uni_formset.html`, `uni_formset.html`, `errors_formset.html`, `table_inline_formset.html`, `table_inline_formset_table.html`, `display_form.html`, `layout/fieldset.html`, `inputs.html`, `required_marker.html`
- `mvp_forms/formsets.py`, `mvp_forms/templatetags/daisyui.py` (`daisyui_stacked_form`, `daisyui_table_panel`, `FormsetPanel.draw`, `FormsetTable`, `daisyui_formset_table`)
- `mvp_forms/formsets.py` (`FormsetPanel`, `StackedForms`, `TablePanel`; `FormChoices` `forms` and `table`)
- Tests: `tests/test_pack/test_formsets.py` (`TestStackedFormset`, `TestTableFormset`, `TestFormsetErrors`, `TestDeleteAndOrder`, `TestStackedFormsOptions`, `TestTablePanelOptions`, `TestStackedPanels`, `TestTablePanel`), `tests/test_templatetags/test_daisyui.py` (`TestFormsetTable`), `tests/test_pack/test_choices.py` (`TestFormsetChoices`), `tests/test_pack/test_independence.py` (`STATES`: the stacked and table formsets, with and without errors), and the fixtures `plain_formset`, `no_forms_formset`, `model_formset` and `inline_formset` in `tests/conftest.py`
- Demo: `demo/docs/crispy-forms/formsets/` (`index.md`, `stacked.md`, `table.md`), `demo/examples/formsets/`
- README: "Formsets" and its parts "A legend for each form, and forms that collapse", "As a table", "Errors", "Delete and order inputs"
- ADRs: `docs/adr/0017-a-formsets-layout-is-chosen-with-the-helpers-template.md`, `0018-in-a-table-every-form-is-exactly-one-row.md`, `0068-a-formsets-forms-are-drawn-as-fieldset-panels.md`
