# FS-003: Arranging a form: fieldsets, rows, columns, buttons and text

**Serves**: G2 (Every layout object django-crispy-forms ships can be used, including tabs, accordion, modal, alert and prepended or appended text), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology), G5 (Forms follow whichever daisyUI theme the host project uses, with no per-theme work), G6 (The pack works in any daisyUI project, with or without django-mvp)

A developer who writes a `Layout` for a form groups and arranges its fields, puts their own markup and hidden values between them, adds text about the form, and ends the form with buttons. They write the layout with django-crispy-forms' own layout objects, `Fieldset`, `Div`, `Row`, `Column`, `MultiField`, `HTML`, `Hidden`, `Submit`, `Reset`, `Button`, `StrictButton`, `ButtonHolder` and `FormActions`, exactly as its documentation describes, and the pack draws each one as daisyUI markup. The package adds two layout objects of its own: a `Fieldset` that takes everything django-crispy-forms' `Fieldset` takes and can also carry a description and collapse, and `FormText`, a passage of text sized and shaded for the job it does. A person filling in the form finds its groups named by their legends, every field still with its own label, help text and errors, collapsible groups they open by the legend, a group holding a mistake already open, and buttons that do what their type says. The fields inside these objects are drawn by the field frame (FS-001); this feature draws only what surrounds them.

## User stories

### US-1 — A developer arranges fields in fieldsets, divs, rows and columns — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A profile form puts the first and last name side by side in a `Row` of two `Column`s, inside a `Fieldset` whose legend names the user.

**Acceptance scenarios**

1. **Given** a layout with a `Fieldset` that has a legend and two fields, **When** the form is drawn, **Then** both fields are inside one `<fieldset>`, drawn as daisyUI's fieldset panel, under a `<legend>` holding the legend.
2. **Given** a `Fieldset` with an empty legend, **When** the form is drawn, **Then** the fieldset is drawn and no `<legend>` is.
3. **Given** a `Fieldset` whose legend refers to a value in the page's context, **When** the form is drawn, **Then** the legend shows that value, with any markup in the value escaped.
4. **Given** a `Row` holding two `Column`s with one field each, **When** the form is drawn, **Then** each field is inside its own column, both columns are inside the row, and they come in the order the layout gives.
5. **Given** a `Row` whose `Column`s were given no classes, **When** the form is drawn on a page that loads only what FS-001 requires of a host project, **Then** the columns stack on a narrow page and sit side by side, in equal shares, on a wide one, with no further work from the developer.
6. **Given** a `Fieldset`, `Div`, `Row` or `Column` that was given an id, classes or other HTML attributes, **When** the form is drawn, **Then** all of them are on the drawn element, and the developer's classes come after the pack's and do not replace them.
7. **Given** a layout that nests these objects several levels deep, **When** the form is drawn, **Then** every field is drawn exactly once, and the nesting of the drawn elements matches the nesting in the layout.
8. **Given** an empty container, a `Column` outside a `Row`, or a `Row` holding fields directly, **When** the form is drawn, **Then** each is drawn with its contents in layout order, and nothing raises.
9. **Given** one of these objects given a template of the developer's own with `template=`, **When** the form is drawn, **Then** it is drawn with that template and not the pack's.
10. **Given** a layout example from django-crispy-forms' own documentation that uses these layout objects, **When** it is drawn with the pack, **Then** it draws as written, with no argument added or changed for the pack's sake.

### US-2 — A person reads an arranged form as named groups, each field with its own label, help text and errors — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a `Fieldset` with a legend, **When** a person using assistive technology reaches it, **Then** its fields are announced as one group named by the legend.
2. **Given** a `MultiField` with a label, **When** a person using assistive technology reaches it, **Then** its fields are announced as one group named by the label.
3. **Given** a submitted form with an error on a field inside a `Fieldset` inside a `Column`, **When** the form is drawn again, **Then** the error is drawn in the field's own frame and the input names it, exactly as for a field outside any layout object.
4. **Given** a submitted form with an error on one field inside a `MultiField`, **When** the form is drawn again, **Then** the error is drawn beside the field it belongs to, not gathered at the top of the group.
5. **Given** several fieldsets one after another, **When** the form is drawn, **Then** each is a panel whose start and end can be seen, in the theme's colours, with space between one panel and the next.

### US-3 — A developer finishes a form with buttons — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A form ends in a `FormActions` holding a `Submit`, a `Reset`, a `Button` a script listens to, and a `StrictButton` whose content holds an icon.

**Acceptance scenarios**

1. **Given** a `Submit`, a `Reset` and a `Button` in a layout, **When** the form is drawn, **Then** each is an `<input>` of type `submit`, `reset` and `button` respectively, with its name and value, carrying daisyUI's `btn` class, and none carries a class django-crispy-forms writes for another template pack.
2. **Given** a `Submit`, `Reset` or `Button` in a layout whose value refers to a value in the page's context, **When** the form is drawn, **Then** the value is filled in, with any markup in it escaped.
3. **Given** a `StrictButton` whose content holds markup and a value from the page's context, **When** the form is drawn, **Then** it is a `<button>` holding that content, with the markup drawn, the context value filled in and escaped, and of type `button` unless the developer chose another.
4. **Given** any of the four buttons with an id, classes or other HTML attributes, `disabled=True` among them, **When** the form is drawn, **Then** all of them are on the drawn button, with the developer's classes kept beside the pack's.
5. **Given** a `ButtonHolder` or a `FormActions` holding several buttons, **When** the form is drawn, **Then** the buttons are together inside one container, in the order given, side by side and wrapping on a narrow page, and the container carries the id and classes it was given, and for `FormActions` any other attributes too.
6. **Given** a form with no layout whose buttons were added to the form helper with `add_input`, **When** the form is drawn with the crispy tag, **Then** they are drawn after the fields, inside the form element, in one container of their own, each the same element as the same button in a layout, a `StrictButton` included.
7. **Given** a `Hidden` added to the form helper, **When** the form is drawn, **Then** it is drawn inside the form element and outside the container of the buttons, and a helper holding no visible button draws no container.
8. **Given** a `Submit`, `Reset` or `Button` added to the form helper whose value holds markup, **When** the form is drawn, **Then** the value is drawn as written, escaped, and is not rendered as a template.
9. **Given** a form whose helper says not to draw the form tag, **When** the form is drawn, **Then** the buttons in its layout are still drawn.
10. **Given** a button in a layout given a template of the developer's own with `template=`, **When** the form is drawn, **Then** it is drawn with that template.

### US-4 — A person submits, resets or presses a form's buttons — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a `Submit` with a name and a value, **When** a person uses it, **Then** the form is submitted and that name and value are in the submitted data.
2. **Given** a `Reset`, **When** a person uses it, **Then** the form is reset and not submitted.
3. **Given** a `Button`, **When** a person uses it, **Then** the form is neither submitted nor reset.
4. **Given** a button drawn with `disabled=True`, **When** a person tries to use it, **Then** nothing happens.

### US-5 — A developer places raw markup and hidden values in a layout — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** an `HTML` object between two fields in a layout, **When** the form is drawn, **Then** its output is between those two fields, with the markup the developer wrote kept.
2. **Given** an `HTML` object that refers to a value in the page's context, **When** the form is drawn, **Then** the value is filled in, with any markup in it escaped.
3. **Given** an `HTML` object inside a `Fieldset`, a `Column`, a `ButtonHolder` or a `FormActions`, **When** the form is drawn, **Then** its output is inside that container, in layout order.
4. **Given** a `Hidden` object with a name and a value, **When** the form is drawn, **Then** it is an `<input type="hidden">` inside the form element with that name and value, so they are sent with the form.
5. **Given** a `Hidden` object, **When** the form is drawn, **Then** it carries no class and no id, its `css_id` and `css_class` included, and an id or any other attribute passed to it as a keyword argument is kept.
6. **Given** a `Hidden` object whose value refers to a value in the page's context, **When** the form is drawn, **Then** the value is filled in, with any markup in it escaped.

### US-6 — A developer groups fields under one shared label — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A few fields that make sense only together, such as an email address and a phone number to reach someone by, are wrapped in a `MultiField` with one label over them.

**Acceptance scenarios**

1. **Given** a `MultiField` with a label and two fields, **When** the form is drawn, **Then** both fields are inside one `<fieldset>` whose `<legend>` is the label, in layout order, each in its own frame with its own label, help text and errors.
2. **Given** a `MultiField` with an empty label, **When** the form is drawn, **Then** no `<legend>` is drawn.
3. **Given** a `MultiField` label holding markup, **When** the form is drawn, **Then** the markup is drawn as written, and the label is not rendered as a template.
4. **Given** a `MultiField` given `css_id`, `css_class`, `label_class` or other attributes, **When** the form is drawn, **Then** they are on the drawn group, and none of the class names django-crispy-forms writes for other template packs is.
5. **Given** the same layout drawn twice with a field in error, **When** it is drawn the second time, **Then** the markup is the same as the first time.

### US-7 — A developer describes a fieldset and makes it collapsible — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A long form's fieldsets each carry a sentence of explanation, and the ones most people never fill in start closed, as the Django admin's collapsed fieldsets do.

**Acceptance scenarios**

1. **Given** a `Fieldset` from `mvp_forms.layout` with a `description`, **When** the form is drawn, **Then** the description is drawn before the fieldset's first field, as form text with no size and no variant, with markup in it escaped, and the fieldset's `aria-describedby` names it.
2. **Given** a `Fieldset` with `collapsible=True` and `open=True`, **When** the form is drawn, **Then** it is drawn open. **Given** one with `collapsible=True` alone, **When** the form is drawn, **Then** it is drawn closed.
3. **Given** a `Fieldset` with `open=True` that is not collapsible, or a collapsible one with no legend, **When** the layout is built, **Then** it raises `ValueError`.
4. **Given** a `Fieldset` with `description`, `collapsible` and `open`, **When** the form is drawn, **Then** none of the three is written to the page as an HTML attribute, and everything else django-crispy-forms' `Fieldset` takes is drawn as it draws it.
5. **Given** a collapsible `Fieldset` given a `css_id`, **When** the form is drawn, **Then** the ids it writes start with that id; given none, they start with its legend made into a slug.
6. **Given** a formset whose forms each hold a collapsible `Fieldset`, **When** it is drawn, **Then** the ids each form's fieldset writes start with that form's prefix, so each form's fieldset opens and closes on its own.

### US-8 — A person opens and closes a collapsible fieldset, and finds one holding a mistake already open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a closed collapsible fieldset, **When** a person activates its legend with the pointer or the keyboard, **Then** the fieldset opens and shows its fields, with its legend on the border. **When** they activate it again, **Then** it closes, the fields are hidden and the legend is the title inside the panel.
2. **Given** a collapsible fieldset, **When** a person looks at its legend, **Then** a minus or a plus beside it shows which way it will go.
3. **Given** a closed collapsible fieldset holding a field in error, a hidden field included, **When** the form comes back with errors, **Then** the fieldset is open, an error mark sits beside its legend, and assistive technology is told that it contains a field with an error.
4. **Given** a fieldset with a description, **When** a person using assistive technology reaches it, **Then** the description is read with the fieldset.

### US-9 — A developer puts text about the form between its fields — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

An introduction above the form, a note at the top of a group, and the small print before the button.

**Acceptance scenarios**

1. **Given** a `FormText` between two fields, or inside a `Fieldset`, **When** the form is drawn, **Then** its text is in that place in the layout.
2. **Given** a `FormText` with no size, with `size="small"` and with `size="large"`, **When** the form is drawn, **Then** each is drawn at the size of the text in an input, the size of a field's help text and one step larger respectively.
3. **Given** a `FormText` with no variant and one with `variant="muted"`, **When** the form is drawn, **Then** the first is in the theme's text colour and the second in a lighter shade of it.
4. **Given** a `FormText` with any other size or variant, **When** the layout is built, **Then** it raises `ValueError`.
5. **Given** a `FormText` whose text holds markup and a value from the page's context, **When** the form is drawn, **Then** the markup is drawn and the context value is filled in and escaped.
6. **Given** a `FormText` given `css_id`, `css_class` or other keyword arguments, **When** the form is drawn, **Then** they are on its element, with the developer's classes after the pack's. **Given** one given `template=`, **When** the form is drawn, **Then** it is drawn with that template.
7. **Given** a `Fieldset` with a description, **When** the form is drawn, **Then** the description is drawn through the same template as a `FormText` with no size and no variant, so a replacement of that template changes both.

### US-10 — A person reads form text in place — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a `FormText` with no size beside a field with help text, **When** a person reads the form, **Then** the form text is larger than the help text.
2. **Given** a muted `FormText`, **When** it is read on the page or on a fieldset's panel under any of daisyUI's built-in themes, **Then** it meets the pack's standard for text, 4.5 to 1.
3. **Given** a `FormText` above several fields, **When** a person using assistive technology reads the form, **Then** it is read in page order, like any paragraph, and is not tied to any one field.

## Behaviour

### Structural objects

- The pack draws each layout object with the template django-crispy-forms asks for, `daisyui/layout/<name>.html`, reading only the names django-crispy-forms hands it and attributes from the object itself (`div.flat_attrs`, `fieldset.css_id`), never a bare page variable (ADR 0008).
- `Div` is a plain `<div>` (`layout/div.html`), with a class attribute only when given classes. `Row` is a `<div>` with `flex flex-col gap-4 md:flex-row` (`layout/row.html`), and `Column` a `<div>` with `flex-1 min-w-0` (`layout/column.html`): the columns stack below Tailwind's `md` breakpoint and take equal shares from it. A `Column` outside a `Row` carries the same two utilities, which do nothing there; a `Row` holding fields directly draws them in order at the width of their content (ADR 0009).
- Every `Fieldset`, django-crispy-forms' or the package's, is a `<fieldset class="fieldset">` drawn as daisyUI's documented panel, `bg-base-200 border-base-300 rounded-box border p-4 mb-4` (a collapsible one moves the `p-4` from the panel to the box holding its fields), with its legend as a `<legend class="fieldset-legend">` on the border (`layout/fieldset.html`, ADR 0066). The legend is rendered as a template against the page's context before the pack's template sees it. An empty legend draws no `<legend>`.
- `MultiField` is a `<fieldset class="fieldset">` whose legend is its `label_html`, drawn as written and not rendered as a template, with `label_class` on the legend (`layout/multifield.html`). Each field in it is drawn through `daisyui/multifield.html`, which includes the field frame, `daisyui/field.html`, so it keeps its own label, help text and errors (FS-001). Its class strings pass through `daisyui_classes`.
- Each container carries the `css_id`, `css_class` and attributes given, the developer's classes after the pack's. An empty container is drawn. `template=` draws any of them with the developer's template, as django-crispy-forms provides.
- A layout that names a field the form does not have, names one field twice, or leaves some fields out behaves as django-crispy-forms documents; the pack changes none of that. A layout object of another feature placed in one of these containers, such as a tab or a joined group, is drawn by the feature that owns it, and the container only draws itself around it.
- A layout is built in the form's `__init__`, so each form has its own: django-crispy-forms stores some rendered values back on its layout objects, so one kept on a class or shared between forms is drawn wrongly the second time. The README says so.

### Collapsible fieldsets and descriptions

- `mvp_forms.layout.Fieldset` subclasses django-crispy-forms' `Fieldset` and takes three keyword arguments of its own, taken off before the rest are written as attributes: `description`, `collapsible` and `open` (a boolean, false unless given). `open=True` without `collapsible` raises `ValueError("Only a collapsible fieldset can be drawn open")`; `collapsible` with no legend raises `ValueError("A collapsible fieldset needs a legend to open it by")`.
- `Fieldset.render` hands the template `fieldset_id` (the form's prefix and a hyphen when there is one, then the `css_id`, else the legend or description made into a slug, else `fieldset`), `fieldset_in_error` (any field the fieldset holds, at any depth and hidden ones included, has an error in `form.errors`) and `fieldset_open` (`open` or in error).
- The description is drawn by `daisyui/layout/form_text.html` with `text-sm text-base-content`, the classes of form text with no size and no variant, as a plain value, so markup in it is escaped and it reads nothing from the context. Its id is `<fieldset_id>-description`, which the fieldset's `aria-describedby` names.
- A collapsible fieldset is drawn with a visually hidden checkbox (`peer sr-only`, id `<fieldset_id>-toggle`) before its legend, checked when open, and the legend holds a `<label>` for it, so the legend opens and closes the fieldset with the pointer or the keyboard and no script. Closed, the legend is floated into the panel as its title and the fields are hidden; open, it sits on the border and the fields are shown, all by `peer-checked:` utilities. A minus or plus sized to the legend's capital letters shows the way it will go, and a focus outline is drawn on the legend when the checkbox has keyboard focus.
- A collapsible fieldset in error carries daisyUI's `status status-error` dot as the `indicator-item` beside its legend, `aria-hidden`, and a `hidden` element `<fieldset_id>-error` holding the translated text "Contains a field with an error", which the checkbox names with `aria-describedby`, as an accordion group is marked (FS-005). A fieldset that is not collapsible is not marked.

### Form text

- `mvp_forms.layout.FormText(text, size=None, variant=None, css_id=None, css_class=None, template=None, **kwargs)` draws a `<div class="text-wrap py-1 …">` (`layout/form_text.html`). Its text is rendered as a template against the page's context: markup written in it is drawn, and a context value is escaped. It holds no fields, so a container that looks through what it holds finds none in it.
- Sizes: none is `text-sm`, the size of the text in an input; `"small"` is `text-xs`, the size of a field's help text; `"large"` is `text-base`. Variants: none is `text-base-content`; `"muted"` is `text-base-content/90`, the lightest of daisyUI's ten-percent shades that still meets 4.5 to 1 on the page and on a fieldset's panel under all of daisyUI's built-in themes (ADR 0067). Any other value raises `ValueError` when the layout is built. The legibility check measures it (FS-026).
- `css_id`, `css_class` and other keyword arguments are kept on the `<div>`, the developer's classes after the pack's.

### Buttons and button bars

- `Submit`, `Reset`, `Button` and `Hidden` are drawn by `layout/baseinput.html`, an `<input>` of the object's type with its name and value. A name of several words is made into a slug. A button's classes are `DrawnButton.css_class`: django-crispy-forms' own (`btn`, and `btn-primary` for a `Submit`) and the developer's, less the names `daisyui_classes` drops, then any size, colour or variant stated for it (FS-006). A value is rendered as a template by django-crispy-forms when the object is in a layout.
- `StrictButton` is drawn by `layout/button.html`, a `<button>` holding its content, which django-crispy-forms renders as a template, with the attributes it wrote (`btn`, the developer's classes, the id and `type`, `button` unless another is given).
- `ButtonHolder` (`layout/buttonholder.html`) and `FormActions` (`layout/formactions.html`) are each one `<div class="flex flex-wrap gap-2 mt-4">` holding their contents in order. `ButtonHolder` takes an id and classes and nothing else; `FormActions` also keeps other attributes.
- `daisyui_classes` removes from a class string the names in `UPSTREAM_ONLY_CLASSES`, which django-crispy-forms writes for other template packs, and removes repeats. This feature's are `btn-inverse`, `ctrlHolder`, `blockLabel` and `error`; the containers' and the uneditable field's are FS-005's and FS-004's. A developer's own class of one of those names is dropped too (ADR 0010).
- `FormActions` and `StrictButton` come from django-crispy-forms' `crispy_forms.bootstrap` and are passed through unchanged by `mvp_forms.layout`, which the README tells a developer to import them from.

### Buttons added to the form helper

- The form wrapper includes `daisyui/inputs.html` after the fields, inside the form element (FS-001). It draws each hidden input the helper holds first, then, when there is a visible button (`daisyui_shown`), one `<div class="flex flex-wrap gap-2 mt-4">` holding the rest in the order added: a `Submit`, `Reset` or `Button` through `layout/baseinput.html`, and anything that draws itself, such as a `StrictButton`, through its own `render` by `daisyui_layout_object` (ADR 0008).
- django-crispy-forms never renders what `add_input` was given, so the value of a `Submit`, `Reset` or `Button` added this way is drawn as an ordinary escaped variable and not as a template, and `template=` applies to a button in a layout only. The README says both.
- With `form_tag` off, the buttons of a layout are still drawn.

### Raw markup and hidden values

- `HTML` renders its own string as a template against the page's context; the markup the developer wrote is kept and a context value is escaped. It is drawn at its place, inside any of these containers.
- A `Hidden` is drawn with its type, name, value and `flat_attrs` only: `layout/baseinput.html` writes `class` and `id` only for an input that is not hidden, so django-crispy-forms' `hidden` class and generated id are not drawn, and neither is a `css_id` or `css_class` given to it. An id passed as `id=` arrives through `flat_attrs` (ADR 0010).

### Text the developer writes

- Developer-written text in an `HTML` object, a legend, a `StrictButton`'s content and a `FormText` is template source: markup in it is drawn, and a value it reads from the page's context is escaped by the template layer. A `MultiField` label is drawn as written and reads no context. A fieldset's description is escaped. Values a person typed must reach this text through the context, as a variable; the README's advice to escape such text before putting it in is https://github.com/django-mvp/django-mvp-forms/issues/345.

### What the pack needs from a host project

- Every class these templates write is daisyUI's own or a Tailwind utility named in `LAYOUT_UTILITIES` in `tests/test_pack/test_independence.py` (ADR 0003, ADR 0009, ADR 0066, ADR 0067), so the forms draw on a page loading daisyUI's CDN build and Tailwind's browser build, with no build step. A host project with its own Tailwind build gets them through the package's Tailwind source file (FS-001). The templates are plain Django templates; none uses django-cotton, and nothing here imports from django-mvp.
- The demo project shows this feature on its Fieldsets, Form text and Rows and columns pages, in its Layout objects group (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Layouts use django-crispy-forms' own layout objects**, so a layout written from its documentation draws with the pack unchanged. The package adds a class only where django-crispy-forms has none for the job: `Fieldset`'s description and collapsing (ADR 0066) and `FormText` (ADR 0067) (ADR 0008).
- **Rows, columns and button bars are arranged with Tailwind flex utilities**, because daisyUI has no grid, column or button-bar component, and flex gives equal columns for any number of them with utilities django-mvp's stylesheet and Tailwind's browser build both carry (ADR 0009, issue #18).
- **Class names django-crispy-forms writes for other packs are dropped by name**, because a template cannot tell them from the developer's own; subclassing the layout objects to change their defaults is ruled out (ADR 0010).
- **A hidden input carries no class and no id**, because `hidden` does nothing on it and the generated id repeats across forms.
- **A field inside a `MultiField` keeps its own errors**, rather than having them gathered at the top as the Bootstrap packs do, so an error is never apart from its field.
- **The helper's buttons are placed by this feature**, after the fields and inside the form element, drawn with the same templates as buttons in a layout.
- **Developer-written content is drawn as markup, and context values are escaped**, as django-crispy-forms documents; a fieldset's description is escaped.
- **A fieldset is a panel, and the package's own `Fieldset` collapses by a checkbox labelled by its legend**, because only a `<legend>` can sit on a fieldset's border; a fieldset holding an error is drawn open (ADR 0066).
- **Form text is sized and shaded with Tailwind utilities**, at the size of an input's text by default, with one muted shade chosen against the legibility check (ADR 0067).

## Out of scope

- The field frame drawn inside these containers (label, required marker, help text, errors, ARIA), the form element and form-wide errors, `FormHelper` settings, the package's Tailwind source file and its translatable text: FS-001. Django's own fields and hidden fields: FS-002.
- Layout objects that decorate one field (inline radios and checkboxes, uneditable, inline and multi-widget fields): FS-004.
- Tabs, accordion, modal and alert, and a `Div` drawn as a tab's pane: FS-005.
- Choosing a size, colour or variant for buttons from Python: FS-006. A class given to one button still reaches it.
- A formset's forms drawn as fieldset panels, with a legend for each and forms that collapse (`StackedForms`, `TablePanel`): FS-007.
- Buttons and text inside a joined group, and the deprecated field with buttons: FS-011. Fields in a toolbar: FS-020.
- The legibility check and its known exceptions: FS-026. Replacing one template, and the template list: FS-027. The demo project and its pages: FS-028.
- Keeping layouts written for another template pack working: a developer moving from another pack adapts their layouts from this package's documentation (G10, rejected).
- Form views and form page templates, which belong to django-mvp.

## Code

- `mvp_forms/layout.py` (`Fieldset`, `FormText`; `FormActions` and `StrictButton` passed through from `crispy_forms.bootstrap`)
- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`daisyui_classes`, `UPSTREAM_ONLY_CLASSES`, `daisyui_button`, `DrawnButton`, `daisyui_shown`, `daisyui_layout_object`)
- Templates in `mvp_forms/templates/daisyui/`: `layout/div.html`, `layout/row.html`, `layout/column.html`, `layout/fieldset.html`, `layout/multifield.html`, `multifield.html`, `layout/form_text.html`, `layout/baseinput.html`, `layout/button.html`, `layout/buttonholder.html`, `layout/formactions.html`, `inputs.html`
- Tests: `tests/test_pack/test_structure.py`, `tests/test_pack/test_buttons.py`, `tests/test_pack/test_raw_content.py`, `tests/test_pack/test_documented_examples.py` (`TestDocumentedExamples`), `tests/test_layout.py` (`TestFieldsetOptions`, `TestFieldsetDescription`, `TestCollapsibleFieldset`, `TestFormText`), `tests/test_pack/test_independence.py` (`LAYOUT_UTILITIES`, `STATES`), and the legibility check in `tools/legibility/`, which measures those states
- Demo: `demo/docs/crispy-forms/layout-objects/fieldsets.md`, `form-text.md` and `rows-columns.md`; `demo/examples/layout_objects/` (`fieldsets.py`, `collapsible_fieldsets.py`, `form_text.py`, `form_text_sizes.py`, `rows_columns.py`, `buttons.py`)
- README: "Layout objects", "Collapsible fieldsets and descriptions", "Form text", and the paragraphs on buttons, `HTML` and `Hidden`
- ADRs: `docs/adr/0008-layouts-use-django-crispy-forms-own-layout-objects.md`, `0009-flex-utilities-arrange-rows-and-button-bars.md`, `0010-class-names-written-for-other-packs-are-dropped.md`, `0066-a-fieldset-is-a-panel-that-can-collapse.md`, `0067-form-text-is-sized-and-shaded-with-tailwind-utilities.md`
