# FS-004: Layout objects that decorate one field

**Serves**: G2 (Every layout object django-crispy-forms ships can be used, including tabs, accordion, modal, alert and prepended or appended text), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A developer who writes a `Layout` for a form can change how one field is presented without changing what the field is. They wrap the field's name in one of five layout objects django-crispy-forms ships: `InlineRadios` or `InlineCheckboxes` to lay a short group of choices along a line, `UneditableField` to show a value that cannot be changed, `InlineField` to draw a field with no visible label in a compact form, and `MultiWidgetField` to give each part of a multi-widget field attributes of its own. The pack draws each one as daisyUI markup in the field's usual frame: the field keeps its label (or, for an inline field, a name assistive technology reads), its required marker, help text and errors, still tied to its input, and the form posts and cleans to the same data it would without the layout object, except that a browser leaves an uneditable field's disabled input out. A person filling in the form finds a group of choices that wraps when it runs out of room and is announced as one group, and an inline field whose label is its placeholder and its name. The field frame is FS-001's and the fields are FS-002's. Text or buttons attached to one field, once django-crispy-forms' `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons`, are now a joined group of one field (FS-011).

## User stories

### US-1 — A developer lays a short group of choices along a line — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A survey form draws its yes, no and unsure radios side by side with `InlineRadios("answer")`, and three extras as `InlineCheckboxes("extras")`.

**Acceptance scenarios**

1. **Given** a radio field wrapped in `InlineRadios`, or a multiple-choice checkbox field wrapped in `InlineCheckboxes`, **When** the form is drawn, **Then** every choice is a radio or checkbox input sharing the field's name, inside a `<label>` of its own tied to it by `for`, and the options sit in one `<div class="flex flex-wrap gap-4">` drawn by `daisyui/widgets/inline_group.html`, where the same field without the layout object is drawn one option under another.
2. **Given** an inline group, **When** the form is drawn, **Then** it has the frame a group has without the layout object: one `<fieldset>` with one `<legend>`, the required marker on a required field, the help text drawn once, and the fieldset described by the help text and the error.
3. **Given** a bound form whose inline group failed validation, **When** the form is drawn, **Then** one error element is drawn and describes the fieldset, as for the group drawn one option under another, and a valid group carries no error modifier and no error element.
4. **Given** initial or submitted values for an inline group, **When** the form is drawn, **Then** exactly those options are checked, and the form cleans to the same data as the group drawn without the layout object.
5. **Given** an option the widget disables, a disabled field, choices with named groups, or markup in an option label or a group name, **When** the group is drawn inline, **Then** the option is disabled, every option of the disabled field is disabled, each named group sits under its name, and the markup is escaped, as FS-002 draws them.
6. **Given** a widget that names a template or an option template of its own, **When** it is drawn inline, **Then** it is drawn by its own template.
7. **Given** a field with no choices, or a field that is not a group such as a text field, wrapped in an inline layout object, **When** the form is drawn, **Then** the first is drawn with its frame and no option, and the second as it is drawn without the layout object.
8. **Given** an inline layout object given `css_class` or another attribute, `wrapper_class` or `template=`, **When** the form is drawn, **Then** the class and the attribute are on every option, the wrapper class is on the frame's outer element and on that field's frame alone, and the developer's template draws the field.

### US-2 — A person answers a group of choices laid along a line — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** an inline group with many options or long labels, **When** a person reads the form on a narrow page, **Then** the options wrap onto further lines, and none is cut off or pushed out of the form.
2. **Given** an inline group, **When** a person using assistive technology reaches it, **Then** its options are announced as one group named by the field's label, with its help text and any error.

### US-3 — A developer shows a value the person filling in the form cannot change — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A profile form shows the account number it was given with `UneditableField("account")`, beside fields the person can edit.

**Acceptance scenarios**

1. **Given** a field wrapped in `UneditableField` and a form with a value for it, **When** the form is drawn, **Then** the input shows the value, carries the `disabled` attribute and keeps its component class, and its label and help text are drawn and tied to it as for any other field.
2. **Given** an uneditable select, single checkbox, textarea, or radio or checkbox group, **When** the form is drawn, **Then** the select shows its value and is disabled, the checkbox stays checked and is disabled, the textarea shows its value and is disabled, and every option of the group is disabled.
3. **Given** an uneditable field with no value, **When** the form is drawn, **Then** it is drawn empty and disabled, and nothing raises.
4. **Given** an uneditable field whose value holds markup, **When** the form is drawn, **Then** the value is escaped.
5. **Given** a field that is required and not declared disabled in the form class, wrapped in `UneditableField`, **When** the form is submitted from its drawn inputs, **Then** the browser leaves the disabled input out and the field fails with Django's `required` code; **Given** a field declared `disabled=True` in the form class, **When** the form is submitted with another value, **Then** the form keeps the initial value.
6. **Given** a form drawn with `UneditableField`, **When** it has been drawn, **Then** the form field and its widget are not disabled, and the same field drawn without the layout object is editable.
7. **Given** an uneditable field, **When** the form is drawn, **Then** the class `uneditable-input` that django-crispy-forms writes for other template packs is not drawn, a class of the developer's own beside it is, a class of theirs named `active` on an input is still drawn, `wrapper_class` reaches the frame's outer element, and `template=` draws the developer's template.

### US-4 — A developer draws a field with no visible label in a compact form — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A search bar's query field is wrapped in `InlineField("query")`, so it is drawn with no label above it and its label as its placeholder.

**Acceptance scenarios**

1. **Given** a text field wrapped in `InlineField`, **When** the form is drawn, **Then** the frame holds no `<label>` for it, the input keeps its component class and carries an `aria-label` equal to the field's label, and a `placeholder` equal to it as well; a textarea gets the placeholder too.
2. **Given** an inline field whose widget sets its own `placeholder` or `aria-label`, **When** the form is drawn, **Then** the widget's own is kept.
3. **Given** an inline field whose label is marked safe, **When** the form is drawn, **Then** the label reaches the placeholder and the `aria-label` as plain text; **Given** one with no label, **When** the form is drawn, **Then** it has neither.
4. **Given** a single checkbox wrapped in `InlineField`, **When** the form is drawn, **Then** it keeps its `<label>` with the checkbox inside it.
5. **Given** an inline select or radio group, **When** the form is drawn, **Then** it gets no placeholder; the select is named by an `aria-label`, and the group by an `aria-label` on its fieldset, with no legend.
6. **Given** a bound form whose inline field failed validation, **When** the form is drawn, **Then** the error element is drawn and describes the input, the input is `aria-invalid` and carries its error modifier, and there is still no label; a valid field has no error element.
7. **Given** an inline field with help text, **When** the form is drawn, **Then** the help text is drawn and describes the input.
8. **Given** an inline field beside a field that is not inline, **When** the form is drawn, **Then** the other field keeps its label, and the next field drawn keeps its label too.
9. **Given** an inline field given `css_class` or another attribute, `wrapper_class` or `template=`, **When** the form is drawn, **Then** the class and the attribute are on the input, the wrapper class on the frame's outer element, and the developer's template draws the field.
10. **Given** a form with inline fields, **When** it is drawn and submitted, **Then** each input has the name and value of the undecorated field, the form cleans to the same data, and the widget's own attributes are unchanged.

### US-5 — A person fills in a compact form of inline fields — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** an empty inline text field with no placeholder of the developer's own, **When** a person looks at it, **Then** it shows the field's label as its placeholder.
2. **Given** an inline field, **When** a person using assistive technology reaches it, **Then** it is announced by the field's label, with its help text and any error.

### US-6 — A developer gives each part of a multi-widget field its own attributes — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

An event form's start is a `SplitDateTimeField`, and `MultiWidgetField("starts", attrs=({"placeholder": "2026-10-03"}, {"class": "mine"}))` gives the date part a placeholder and the time part a class.

**Acceptance scenarios**

1. **Given** `MultiWidgetField` with a sequence of attribute sets, **When** the form is drawn, **Then** each part carries the set for its position; with a single set, every part carries it; with fewer sets than parts, the remaining parts carry none and nothing raises.
2. **Given** a part given `{"type": "hidden"}`, **When** the form is drawn, **Then** it is drawn as a hidden input with neither a class nor a name of the pack's.
3. **Given** a multi-widget field, **When** the form is drawn, **Then** each part is drawn as the daisyUI component of its kind, `input` for the parts of a split date and time, with a class given to one part kept beside the pack's.
4. **Given** a multi-widget field, **When** the form is drawn, **Then** its frame is one `<fieldset>` with one `<legend>`, one help text and one error element, described by them, and each part has an `aria-label`: Date and Time for a split date and time, the field's label for the parts of any other multi-widget, and one given through `MultiWidgetField` is kept.
5. **Given** a field that fails validation, **When** the form is drawn, **Then** every part carries the error modifier and not the colour; a field that passes carries none.
6. **Given** a size, colour or variant stated for the form, or a `Choice` around the layout object, **When** the form is drawn, **Then** it reaches every part, the `Choice` winning over the form's.
7. **Given** a form drawn with `MultiWidgetField`, **When** it is drawn, twice or after a deep copy, **Then** the markup is the same each time, the form's widget and its parts carry nothing of the pack's, and the form cleans to the same data as without the layout object, before and after it is drawn.
8. **Given** `MultiWidgetField` on a field with one widget, **When** the form is drawn, **Then** the field is drawn with the attributes; **Given** `wrapper_class` or `template=`, **When** the form is drawn, **Then** the wrapper class is on the frame and the developer's template draws the field.

## Behaviour

### How a layout object decorates a field

- django-crispy-forms asks for a template under the pack for each of these layout objects. Each of the pack's is two lines: it calls `daisyui_field` with an option naming the decoration, `inline=True` (`layout/radioselect_inline.html`, `layout/checkboxselectmultiple_inline.html`), `disabled=True` (`layout/uneditable_input.html`) or `unlabelled=True` (`layout/inline_field.html`), then includes the one frame, `daisyui/frame.html` (ADR 0023). `MultiWidgetField` asks for no template of its own: it draws through `daisyui/field.html`.
- django-crispy-forms writes `css_class` and other attributes given to a layout object onto the field's widget before the template runs, so they reach the input, or every option of a group. `wrapper_class` is read from the context by `daisyui_field` and written by the frame on its outer element after `fieldset`; it works on a plain `Field` too (ADR 0024). `template=` draws the developer's template in place of the pack's.
- A layout object given a field it does not suit draws a usable field and never drops it: an inline layout object on a field that is not a group draws the field undecorated. A hidden field is drawn as its hidden input alone. A name the form lacks is left to django-crispy-forms and its `CRISPY_FAIL_SILENTLY` setting.
- `{{ form|crispy }}` draws a form's fields one by one and never reads the helper's layout, so none of these layout objects is drawn through the filter; they are drawn by `{% crispy %}`.
- Every class these templates write is daisyUI's, or one of the Tailwind utilities `flex`, `flex-wrap` and `gap-4` named in `LAYOUT_UTILITIES` in `tests/test_pack/test_independence.py`, so the forms draw on daisyUI's CDN install with no build step. The colours are the theme's.
- `InlineRadios`, `InlineCheckboxes`, `UneditableField` and `InlineField` are imported from `mvp_forms.layout`, which passes them through unchanged from `crispy_forms.bootstrap`, so either import gives the same class (ADR 0065). `MultiWidgetField` is imported from `crispy_forms.layout`; `mvp_forms.layout` does not hold it.

### Choices in a line

- `FieldInput.inline_templates` draws a `RadioSelect` or a `CheckboxSelectMultiple` with `inline=True` through `daisyui/widgets/inline_group.html`, a `<div class="flex flex-wrap gap-4">`, in place of `daisyui/widgets/group.html`. Both include `daisyui/widgets/group_options.html`, so the options, their labels, their disabled state, named groups and escaping are the same as FS-002's group. The frame, the legend, the required marker, the help text and the errors are the group's own (FS-002), and an option is never widened.

### The uneditable field

- `UneditableField` passes `disabled` to the widget for that render only; the form field and its widget are not changed (ADR 0028, amending ADR 0013). The disabled look is daisyUI's, drawn from the attribute, and the input keeps its component class (`input`, `select`, `textarea`, `checkbox`). A group copies the attribute to every option.
- django-crispy-forms writes `uneditable-input` on the widget's class. `FieldInput.own_names` drops that one name (`UNEDITABLE_CLASS`) from an input's own classes and keeps every other, so a developer's `active` or `error` on an input is still drawn; `uneditable-input` is also in `UPSTREAM_ONLY_CLASSES`.
- The browser leaves a disabled input out of the submission. The README says that a form which needs the value kept declares the field disabled in the form class, which is Django's own mechanism.
- A field drawn uneditable keeps its ordinary label when a floating label is stated for it (FS-010).

### The inline field

- `InlineField` sets `unlabelled`: the frame draws no label, the input is named by an `aria-label` holding the label as plain text (`FieldInput.requires_aria_label`, `FieldInput.label_text`), and an input or a textarea whose widget has no `placeholder` is given the label as one (`FieldInput.requires_placeholder`). A widget's own `placeholder` or `aria-label` is kept. A single checkbox keeps its label. A group is named by an `aria-label` on its fieldset, with no legend.
- A select drawn with no label above it, an inline one included, shows its label as text inside its frame, because a select has no placeholder (FS-002, ADR 0061), and is named by an `aria-label` as well.
- The help text and the error element are drawn and described by the input as in any frame, and a failing input is `aria-invalid` and carries its error modifier.
- An inline field takes no floating label (FS-010).

### The multi-widget field

- A field whose widget is a `forms.MultiWidget` is drawn from a deep copy of the widget. On the copy each part is given its own class names, then the pack's component for its kind with the size, colour, variant and error modifier that apply to it, and an `aria-label` unless it has one or is hidden: `Date` and `Time`, translated, for a `forms.SplitDateTimeWidget`, and the field's label for any other multi-widget (`FieldInput.decorate_part`, ADR 0027). The form's own widget and its parts are never written to, so a form drawn twice gives the same markup.
- This holds with or without `MultiWidgetField`. django-crispy-forms applies its attribute sets to the parts before the template runs, by `zip`, so a short sequence leaves the later parts alone. The frame is the `<fieldset>` a group is drawn in (FS-002).
- The field itself resolves no size, colour or variant, because it has no component; each part resolves them for its own component, from the form and any `Choice` around the layout object (D22 in decisions.md).
- A part of a `SplitDateTimeField` made hidden cannot be drawn: django-crispy-forms swaps in the field's hidden widget, itself a multi-widget, and validation fails inside Django. The README says to give the whole field `widget=forms.SplitHiddenDateTimeWidget` instead.
- Which multi-widgets have their parts drawn as one daisyUI join is FS-002's (ADR 0063).

### Where the demo shows it

- The demo project shows these layout objects on its Inline choices page (Special fields), its State and Inline field pages (Modifiers) and its Multi-widget field page (Layout objects) (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **These are django-crispy-forms' own layout objects**, drawn by the pack; `mvp_forms.layout` passes four of them through unchanged so a form need not import from `crispy_forms.bootstrap`, and the package defines no class in their place (ADR 0065).
- **A layout object decorates a field through an option on the tag that draws it**, and the frame stays one template, so the label, required marker, help text and errors are written once (ADR 0023).
- **The frame takes `wrapper_class` from the context**, because django-crispy-forms offers no other route, and a class written inside an attribute and escaped can do no harm (ADR 0024).
- **An uneditable field is drawn disabled and its value is not submitted**, as django-crispy-forms documents; read-only would mean nothing on a select, a checkbox or a radio, and only a field declared disabled in the form protects its value (ADR 0028).
- **An inline field gives up its visible label and nothing else**: it is still named, its label becomes its placeholder, and its help text and errors are drawn, unlike other packs' templates.
- **A layout object on a field it does not suit still draws the field**, and what the decoration looks like then is not promised.
- **The parts of a multi-widget field are classed and named on a copy of the widget**, because a class passed to `as_widget` would replace each part's own class, which is what `MultiWidgetField` sets (ADR 0027).

## Out of scope

- The field frame (label, required marker, help text, errors, ARIA), the form element and `FormHelper` settings: FS-001. Django's own fields, groups of choices drawn one under another, disabled and read-only fields, a multi-widget field drawn without the layout object, the parts of a multi-widget drawn as one join, and a select's label shown in its frame: FS-002.
- Buttons and the structural layout objects, laying out a whole form in one line included: FS-003.
- Choosing a size, colour or variant from Python: FS-006. A floating label: FS-010.
- Text or buttons attached to one field, `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons` (deprecated), and fields joined into one group: FS-011.
- Fields drawn in a toolbar row with no label: FS-020. The legibility check: FS-026. Replacing one template: FS-027. The demo project and its pages: FS-028.
- Class names another pack understands passed in `css_class`: they carry no meaning here (G10, rejected).

## Code

- `mvp_forms/layout.py` (`InlineRadios`, `InlineCheckboxes`, `UneditableField`, `InlineField` passed through in `__all__`)
- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`daisyui_field`; `FieldInput` with `inline`, `disabled`, `unlabelled`, `wrapper_class`, `inline_templates`, `own_names`, `requires_placeholder`, `requires_aria_label`, `decorate_part`; `UNEDITABLE_CLASS`, `UPSTREAM_ONLY_CLASSES`)
- Templates in `mvp_forms/templates/daisyui/`: `layout/radioselect_inline.html`, `layout/checkboxselectmultiple_inline.html`, `layout/uneditable_input.html`, `layout/inline_field.html`, `widgets/inline_group.html`, `widgets/group_options.html`, `frame.html`, `field_body.html`
- Tests: `tests/test_pack/test_inline_groups.py`, `tests/test_pack/test_uneditable_field.py`, `tests/test_pack/test_inline_field.py`, `tests/test_pack/test_multi_widget.py`, `tests/test_pack/test_attached_text.py` (`TestWrapperClass`), `tests/test_pack/test_documented_examples.py` (`TestReadmeInlineChoices`, `TestReadmeUneditableField`, `TestReadmeInlineField`, `TestReadmeMultiWidgetField`), `tests/test_templatetags/test_daisyui.py` (`TestFieldInputMultiWidget`), `tests/test_pack/test_independence.py` (the states that draw these forms)
- Demo: `demo/docs/crispy-forms/special-fields/inline-choices.md`, `demo/docs/crispy-forms/modifiers/state.md`, `demo/docs/crispy-forms/modifiers/inline-field.md`, `demo/docs/crispy-forms/layout-objects/multi-widget-field.md`; `demo/examples/special_fields/inline_choices.py`, `demo/examples/modifiers/uneditable_field.py`, `demo/examples/modifiers/inline_field.py`, `demo/examples/layout_objects/multi_widget_field.py`
- README: "Layout objects that decorate a field", with "Choices in a line", "An uneditable field", "An inline field" and "A multi-widget field"
- ADRs: `docs/adr/0023-a-layout-object-decorates-a-field-through-the-tag.md`, `0024-the-frame-takes-a-wrapper-class.md`, `0027-the-parts-of-a-multi-widget-field.md`, `0028-uneditable-field-writes-disabled.md`, `0065-a-join-of-one-field-replaces-attached-text-and-field-with-buttons.md` (the pass-through imports)
