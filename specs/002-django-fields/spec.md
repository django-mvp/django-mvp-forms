# FS-002: Django's own fields drawn as daisyUI

**Serves**: G1 (Any Django form or formset draws as correct daisyUI markup with no per-form work), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

Every widget in `django.forms` is drawn by the pack as daisyUI's own input for the job, inside the frame of FS-001, with no layout and no change to the form. Text-like inputs and textareas are daisyUI inputs and textareas, selects are daisyUI selects, a boolean field is a checkbox inside its label, a field's options shown at once are a radio or checkbox group named by the field's label, and a file field is a file input that shows the file it holds. A hidden field is carried with nothing shown, and an error on it joins the form-wide errors. A field marked disabled is drawn unavailable in every one of its inputs, and a text input marked read-only keeps the browser's own read-only state. In a form with labels off, a select shows its field's label inside its frame. The parts of a multi-widget are each drawn as their own kind, and joined into one control when they read as one value. A developer's own attributes and subclasses are respected throughout, and the form's widgets are never written to.

## User stories

### US-1 — A developer's text-like fields draw as daisyUI inputs with no layout — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A developer adds the package to a project that loads daisyUI, selects the pack, and renders an existing form. Every text-like field comes out as a daisyUI input or textarea with its label. The developer wrote no layout and changed nothing on the form.

**Acceptance scenarios**

1. **Given** a form holding text, email, URL, number, password, date, time and date-time fields, **When** it is drawn through the filter, **Then** each is drawn as a daisyUI `input`.
2. **Given** a field that uses a textarea, **When** the form is drawn, **Then** it is drawn as a daisyUI `textarea`.
3. **Given** a form drawn through the filter, **When** the same form is drawn through the tag with no layout, **Then** each field is drawn the same way.
4. **Given** a bound form, **When** it is drawn, **Then** each input holds the value Django would have put in it, and a password input holds none unless its widget is set to show it.
5. **Given** a widget with attributes of the developer's own, such as a placeholder, a class, another input type or a row count, **When** the field is drawn, **Then** each is on the input beside what the pack adds.
6. **Given** a template that asks for one field with `|as_crispy_field`, **When** it renders, **Then** that field is drawn as it is inside the whole form.
7. **Given** a form holding a field whose widget the pack does not cover, **When** the form is drawn, **Then** that field still appears in its place with its label, help text and errors, without a daisyUI class, and nothing raises. **Given** a form with no fields, **When** it is drawn, **Then** nothing is drawn for them and nothing raises.
8. **Given** fields using Django's `SearchInput`, `TelInput` and `ColorInput`, **When** the form is drawn, **Then** each is a daisyUI `input` that keeps the input type its widget declares and holds its value.
9. **Given** a date, time or date-time field, **When** it is drawn, **Then** its input type is the one its widget declares, a text input by Django's default; the pack never changes an input's type.

### US-2 — A developer's choice field draws as a select — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a single-choice field, **When** the form is drawn with no layout, **Then** the field is a daisyUI `select` offering every choice, with its label tied to the select.
2. **Given** a single-choice field holding a value, **When** the form is drawn, **Then** that choice is picked. **Given** a value no longer among the choices, **When** the form is drawn, **Then** nothing is wrongly picked.
3. **Given** a multiple-choice field holding several values, **When** the form is drawn, **Then** it is a multiple select with every one of those values picked.
4. **Given** choices divided into named groups, **When** the form is drawn, **Then** each choice sits under its group's name.
5. **Given** a select submitted with an invalid value, **When** the form is drawn again, **Then** the error is shown with the field and tied to the select.
6. **Given** a boolean field that allows "unknown", **When** the form is drawn, **Then** it is a select offering all three.
7. **Given** a date field drawn as three selects by `SelectDateWidget`, **When** the form is drawn, **Then** each part is a daisyUI `select` named Year, Month or Day, set side by side, and the field has one legend, one help text and one set of errors.
8. **Given** a choice field with no choices, **When** the form is drawn, **Then** its label and an empty select are drawn and nothing breaks.

### US-3 — A developer's boolean field draws as a checkbox — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a boolean field, **When** the form is drawn with no layout, **Then** the field is a daisyUI `checkbox` inside its own label, which is tied to it, so activating the label ticks the box.
2. **Given** a boolean field whose value is true, **When** the form is drawn, **Then** the box is ticked. **Given** false, **When** the form is drawn, **Then** it is not.
3. **Given** a required boolean field submitted unticked, **When** the form is drawn again, **Then** the error is shown with the field, tied to the checkbox, and the box carries `checkbox-error`.
4. **Given** a boolean field with help text, **When** the form is drawn, **Then** the help text is shown with the field and tied to the checkbox.

### US-4 — A developer shows a field's options at once, as a radio group or a checkbox group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a single-choice field shown with `RadioSelect`, **When** the form is drawn, **Then** every choice is a daisyUI `radio` inside a label of its own tied to it, and only one can be picked.
2. **Given** a multiple-choice field shown with `CheckboxSelectMultiple`, **When** the form is drawn, **Then** every choice is a daisyUI `checkbox` inside a label of its own tied to it, and any number can be ticked.
3. **Given** either kind of group, **When** assistive technology reaches it, **Then** its options are announced as one group named by the field's label, which is the legend of a `<fieldset>`, or its `aria-label` when the form draws no labels.
4. **Given** a group whose field holds a value, **When** the form is drawn, **Then** exactly the options matching it are picked.
5. **Given** a group submitted with an invalid value, **When** the form is drawn again, **Then** the error is shown once for the group, the group is described by it, and every option carries `radio-error` or `checkbox-error`.
6. **Given** a required checkbox group, **When** a person ticks one option and submits, **Then** the browser does not hold the form back for the others.
7. **Given** choices divided into named groups, **When** the form is drawn, **Then** each option sits under its group's name in a nested `<fieldset>`. **Given** an attribute a widget sets on one option, **When** the form is drawn, **Then** it stays on that option.

### US-5 — A person using assistive technology hears that a required group of options is required — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/346

A required checkbox group carries no `required` on its options, rightly, since the browser would then demand every box. Today nothing else says the group is required, so a person using a screen reader is not told.

**Acceptance scenarios**

1. **Given** a required checkbox group, **When** assistive technology reaches it, **Then** the group is announced as required.
2. **Given** any group in a form that sets `use_required_attribute = False`, **When** assistive technology reaches it, **Then** the group is announced as required.
3. **Given** a required radio group whose options carry `required`, **When** it is reached, **Then** it is announced as required once, and not twice.

### US-6 — A developer's file field draws as a file input — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a file field, **When** the form is drawn with no layout, **Then** it is a daisyUI `file-input` with its label tied to it.
2. **Given** an optional file field holding a file, **When** the form is drawn, **Then** it shows a link to the current file, a removal checkbox in a label of its own, and the file input to choose a replacement.
3. **Given** a required file field holding a file, **When** the form is drawn, **Then** the current file is linked, no removal checkbox is offered, and the input is not `required`, so the form can be sent without another file.
4. **Given** a file widget that allows several files, **When** the form is drawn, **Then** the input keeps `multiple`.
5. **Given** a file the form rejects, **When** the form is drawn again, **Then** the error is shown with the field, tied to the input, and the input carries `file-input-error`.
6. **Given** a file name holding markup, **When** it is drawn, **Then** it is shown as text.

### US-7 — A developer's hidden field is carried without being seen — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a hidden field, **When** the form is drawn with no layout, **Then** its value is in the form and no frame, label, marker, help text or space is drawn for it.
2. **Given** a `MultipleHiddenInput` holding several values, **When** the form is sent, **Then** every value arrives.
3. **Given** a hidden field submitted with an invalid value, **When** the form is drawn again, **Then** its error is shown in the form-wide alert, worded by Django as "(Hidden field name) message" and escaped. With errors off it is not drawn.
4. **Given** a form whose only fields are hidden, **When** it is drawn, **Then** no visible field is drawn and the form still sends its values.

### US-8 — A developer marks a field disabled or read-only — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a disabled text input, number input, date input, textarea, select, checkbox or file field, **When** the form is drawn, **Then** its input carries `disabled`, is in daisyUI's disabled state, is announced as unavailable, and still shows its value.
2. **Given** a disabled radio or checkbox group, **When** the form is drawn, **Then** every option is unavailable.
3. **Given** a disabled file field holding a file, **When** the form is drawn, **Then** the removal checkbox is unavailable too.
4. **Given** a widget with a `readonly` attribute, **When** the form is drawn, **Then** the attribute is on the input exactly as written.
5. **Given** a text input or textarea with `readonly`, **When** the form is drawn, **Then** it shows its value, cannot be edited, is announced as read-only, and its value is sent with the form; a disabled text input's is not.
6. **Given** a select, checkbox, radio or file input with `readonly`, **When** the form is drawn, **Then** the pack adds nothing to imitate a read-only state.
7. **Given** a password input that is disabled or read-only, **When** it is drawn, **Then** it shows no value. **Given** a text input that is both disabled and read-only, **When** it is drawn, **Then** it is drawn as disabled.

### US-9 — A developer's selects still name their field in a form with labels off — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A developer draws a row of filters with labels off, so each field takes no room above it. A text input can carry its name as a placeholder, but a select shows only its value, so the pack shows the field's label inside the select's frame.

**Acceptance scenarios**

1. **Given** a form with labels off, **When** a select is drawn, **Then** it sits in daisyUI's `select` frame, a `<label>`, with the field's label, escaped, in a `<span class="label">` before it, and the select is named by an `aria-label` holding the label.
2. **Given** the same form, **When** a Tom Select control of this package or of django-tomselect is drawn, **Then** the frame is a `<div>`, so a press inside it is not passed to the hidden select, and in a control of this package the input that takes focus is named by the label.
3. **Given** a control of this package in such a frame, with its script and stylesheet, **When** a person presses the label, **Then** the control opens, and picking options keeps it open.
4. **Given** a field drawn by `InlineField`, **When** it is a select, **Then** it shows its label in its frame too.
5. **Given** a select with text attached by a layout, with buttons joined to it, or that is a member of a `Join`, **When** labels are off, **Then** it keeps those and shows no label of its own.
6. **Given** a form with labels on, or a field with no label, **When** a select is drawn, **Then** nothing changes.

### US-10 — A developer's multi-widget field draws each part as its own kind, joined when they read as one value — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field whose widget is a `MultiWidget`, **When** it is drawn, **Then** each visible part is drawn as the component of its own kind, a hidden part has no class, and the field has one legend, one help text and one set of errors.
2. **Given** a multi-widget drawn through Django's own multi-widget template whose visible parts are all inputs or selects, **When** it is drawn, **Then** those parts sit inside one `<div class="join w-full">`, each part carries `join-item`, an input takes the rest of the row with `flex-1` and a select is as wide as its options with `w-auto`.
3. **Given** such a joined widget, **When** the form states a size or the field is invalid, **Then** the size and the error modifier reach every part.
4. **Given** such a widget with a hidden part, **When** it is drawn, **Then** the hidden part follows the join, outside it.
5. **Given** a multi-widget with a template of its own, or a visible part that is neither an input nor a select, **When** it is drawn, **Then** its parts are not joined.
6. **Given** a `SplitDateTimeWidget`, **When** it is drawn, **Then** its two inputs are named Date and Time. **Given** any other multi-widget, **When** it is drawn, **Then** each visible part is named by the field's label, unless it carries an `aria-label` of its own.

## Behaviour

### Which widget is drawn as what

- `FieldInput.components` (`mvp_forms/drawing.py`) maps a widget class to a daisyUI component, first `isinstance` match in order: `TextInput` (and so `DateInput`, `TimeInput`, `DateTimeInput`), `EmailInput`, `URLInput`, `NumberInput`, `PasswordInput`, `SearchInput`, `TelInput` and `ColorInput` to `input`; `Textarea` to `textarea`; `CheckboxInput` and `CheckboxSelectMultiple` to `checkbox`; `RadioSelect` to `radio`; `Select` (and so `NullBooleanSelect`, `SelectMultiple`) and `SelectDateWidget` to `select`; `FileInput` (and so `ClearableFileInput`) to `file-input`. A host project's subclass of one is drawn as its parent. Any other widget is drawn in the frame with no daisyUI class.
- The pack's class is passed to `BoundField.as_widget` for one render, beside the developer's own, and the widget is never written to (ADR 0004). `FieldInput.error_modifiers` holds the error modifier of each component, written out. Every component but the checkbox, the radio and the hidden input carries `w-full`; a width class of the developer's own replaces it (ADR 0007).
- The pack never reads or changes an input's `type` (ADR 0002). It draws only widgets in `django.forms`; widgets of `django.contrib`, such as the admin's, and of third-party packages it does not support, are drawn as any uncovered widget.

### The pack's own widget templates

- `FieldInput.templates` names a template of the pack's for `RadioSelect` and `CheckboxSelectMultiple` (`daisyui/widgets/group.html`, with `group_options.html`), `SelectDateWidget` (`daisyui/widgets/select_date.html`) and `ClearableFileInput` (`daisyui/widgets/clearable_file_input.html`). The widget is drawn from a shallow copy with `template_name` pointed at it, and only while the widget still names both of its class's templates (`template_name` and `option_template_name`); a subclass that names one of its own keeps it and gets the component class only (ADR 0012). The attribute loop is the pack's `daisyui/widgets/attrs.html`. These templates are loaded by the form renderer, so the pack needs one that loads Django templates; Django's `Jinja2` form renderer does not.
- A group's options are stacked with `flex flex-col gap-2`; a date's three selects are set in a row with `flex gap-2`, each named by the `daisyui_date_part` filter from the end of its name (`DATE_PARTS`), unless it carries an `aria-label`. The clearable file input stacks its link, removal label, Django's "Change" words and the input with `flex flex-col gap-2`, writes the words as a `<span>` and drops Django's `<br>`.

### Groups and single checkboxes

- When Django marks the widget as a group (`use_fieldset`), the frame is a `<fieldset>` with a `<legend>` and is described by the help text and errors (ADR 0011, FS-001). Django adds no `aria-describedby` to a group's options; its `aria-invalid` and `disabled` reach every option, and `aria-invalid` is removed with errors off (ADR 0085).
- The browser's required check follows Django: `CheckboxSelectMultiple` writes no `required`, a `ClearableFileInput` holding a file writes none, and every radio of a required `RadioSelect` carries it. `FieldInput` writes `aria-required` on a single input only. A required group whose drawn options carry no `required`, a checkbox group or any group in a form with `use_required_attribute = False`, says "required" in a visually hidden element at the end of its legend, or ends its `aria-label` with ", required" when labels are off (`FieldInput.announces_required`, US-5). A group whose options carry `required` is announced by them and gets neither.
- A single checkbox's label holds the checkbox, carries `for`, and takes the required marker.

### Hidden fields

- `daisyui/frame.html` draws a hidden field as its input alone, as Django draws it, disabled or not. `daisyui/errors.html` draws Django's `form.get_context.errors`, which holds each hidden field's errors after the form-wide ones, worded and translated by Django (FS-001).

### Disabled and read-only

- The pack adds no class and no attribute for either state (ADR 0013); `UneditableField` is the one case where it writes `disabled` (FS-004). Django writes `disabled`, and every daisyUI component the pack uses draws its disabled look from the attribute. `readonly` is the browser's, on text inputs and textareas only, and reaches the input as written. The browser does not send a disabled input, and Django takes the field's initial value instead.

### Selects with labels off

- `FieldInput.names_itself_inside` is true for a select, not a group, with a label, no attached text, no joined buttons and no place in a `Join`, in a form with labels off or drawn by `InlineField` (ADR 0061). `FieldInput.attached_tag` makes the frame a `<div>` for a `TomSelect`, `TomSelectMultiple` or django-tomselect control and a `<label>` otherwise. `mvp_forms/tomselect.js` opens a control when its frame is pressed and `mvp_forms/tomselect.css` fits it to the frame (FS-019).

### Multi-widgets

- A multi-widget is drawn from a deep copy, on which `FieldInput.decorate_part` classes and names each visible part with the size, colour, variant and error modifier that apply (ADR 0027). `SPLIT_DATE_TIME_PARTS` names a split date and time's inputs. `FieldInput.joins_parts` joins the parts of a widget that still uses Django's `django/forms/widgets/multiwidget.html` and whose visible parts are all inputs or selects, drawing it with `daisyui/widgets/joined_parts.html` (ADR 0063). The split date and time, the partial date, the point, the range and the image input have templates of their own and are not joined. django-pint's `QuantityWidget` is the first widget this joins (FS-025). `MultiWidgetField` gives each part attributes of its own (FS-004).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **Every widget in `django.forms`, and only those**, is drawn as daisyUI's input for the job; a widget the pack does not cover keeps its place in the frame.
- **The pack never changes an input's type**; a developer who wants the browser's picker sets it on the widget.
- **Search, telephone and colour inputs are daisyUI inputs** like any other text input.
- **A widget template of the pack's is drawn through a copy of the widget**, and only while the widget still names its class's templates.
- **A group is framed as a fieldset with a legend**, Django's own markup and daisyUI's.
- **Required follows Django's rule for each widget**; the marker is always shown.
- **An error on a hidden field joins the form-wide errors**, in Django's own words.
- **Disabled and read-only are drawn from the attribute**; the pack does not imitate read-only where HTML has none.
- **A multi-widget's parts are drawn by kind**, and joined when they are inputs or selects drawn through Django's own template.
- **With labels off, a select shows its label in its frame**, because it has no placeholder to hold it.

## Out of scope

- The frame, the form element, form-wide errors and the helper settings: FS-001. The image input: FS-012.
- Choices in a line, `UneditableField`, `InlineField` and `MultiWidgetField`: FS-004. Size, colour and variant: FS-006. Delete and order inputs of a formset: FS-007. A boolean drawn as a toggle or switch: FS-008. Rating and range slider: FS-009. Floating labels: FS-010. Joined groups and attached text: FS-011.
- The package's own widgets: FS-012 to FS-019. Range inputs: FS-014. Partial dates: FS-017. The point widget: FS-018. Tom Select controls: FS-019. django-tomselect: FS-021. django-pint's quantity widget: FS-025.
- Replacing the pack's widget templates: FS-027. The demo project's pages: FS-028.
- Widgets of `django.contrib` packages and of third-party packages the package does not support.

## Code

- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`FieldInput`: `components`, `templates`, `error_modifiers`, `width`, `member_widths`, `joined_parts_template`, `template_name`, `widget`, `joins_parts`, `decorate_part`, `names_itself_inside`, `attached_tag`, `requires_aria_required`; `daisyui_field`, `daisyui_date_part`, `DATE_PARTS`, `SPLIT_DATE_TIME_PARTS`)
- `mvp_forms/templates/daisyui/widgets/`: `group.html`, `group_options.html`, `select_date.html`, `clearable_file_input.html`, `attrs.html`, `joined_parts.html`; `mvp_forms/templates/daisyui/frame.html`, `field_body.html`
- Tests: `tests/test_pack/test_inputs.py`, `test_choice_inputs.py`, `test_checkbox.py`, `test_file_inputs.py` (`TestFileInput`, `TestHeldFile`, `TestRejectedFile`, `TestOwnTemplate`), `test_hidden_inputs.py`, `test_states.py`, `test_unlabelled_selects.py`, `test_joined_parts.py`, `test_multi_widget.py` (`TestSplitDateTimeWithNoLayoutObject`); `tests/test_templatetags/test_daisyui.py` (`TestFieldInput`, `TestFieldInputTemplate`, `TestFieldInputFiles`, `TestFieldInputGroupDescription`, `TestFieldInputGroupedWidget`, `TestFieldInputDevelopersWidth`, `TestFieldInputMultiWidget`, `TestFieldInputUnlabelled`); `tests/test_tomselect_e2e.py` (`TestAControlWithNoLabelAboveIt`)
- README: "Template pack `daisyui`", "Disabled and read-only fields"
- ADRs: `docs/adr/0002-the-pack-never-changes-an-input-type.md`, `0004-inputs-are-drawn-without-writing-to-the-widget.md`, `0007-inputs-fill-their-container.md`, `0011-a-group-is-framed-as-a-fieldset.md`, `0012-widget-templates-through-a-copy-of-the-widget.md`, `0013-disabled-and-read-only-are-drawn-from-the-attribute.md`, `0027-the-parts-of-a-multi-widget-field.md`, `0061-a-select-with-no-label-above-it-shows-its-label-in-its-frame.md`, `0063-the-parts-of-a-multi-widget-are-joined.md`
