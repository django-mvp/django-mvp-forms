# FS-010: Floating labels

**Serves**: G9 (daisyUI's other form components, such as rating, range, floating label and joined inputs, are reachable from a layout), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A developer with a dense form, a sign-in box, a filter bar or an address block, can have its labels drawn as daisyUI's floating label, which sits inside the field while it is empty and moves to the field's edge once the field is focused or holds a value. They state it in Python, `label="floating"`, once for the whole form in `FormChoices` or for one field in `Choice`, the same two ways a size or a colour is stated (FS-006), and write no template and no class. It takes effect through `{{ form|crispy }}` and `{% crispy %}`, with or without a layout, and in every form of a formset drawn stacked. A field the pack draws as one input, textarea or select floats; every other field is passed over when the statement is the form's, and refused with an error when it names that field. A person filling in the form still has the label tied to its input, sees the label and the required marker in an empty field, keeps an ordinary label on a disabled field, and gets the same help text, errors and cleaned data as with ordinary labels. The rest of the field frame is FS-001's.

## User stories

### US-1 — A developer gives a form's fields, or one field, a floating label — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A sign-in form states `FormChoices(label="floating", fields={"notes": Choice(label=None)})`: its email, password and country fields float, its notes keep the ordinary label, and its remember-me checkbox is drawn as before.

**Acceptance scenarios**

1. **Given** a form that states nothing about floating labels, **When** the pack draws it, **Then** every field is drawn exactly as it is without this feature.
2. **Given** a field for which a floating label is stated, by name in `FormChoices(fields=...)` or with `Choice("name", label="floating")` in a layout, **When** the pack draws the form, **Then** the field is drawn inside one `<label class="floating-label">` holding a `<span>` with the label and the required marker, then the input, and no other label is drawn for it.
3. **Given** a form that states `label="floating"`, **When** the pack draws it, **Then** every field drawn as one input, textarea or select floats, and every other field, such as a checkbox, is drawn as it is without the statement, and nothing raises.
4. **Given** a form that states a floating label and a field that states `label=None`, **When** the pack draws the form, **Then** that field has its ordinary label and the others float; a layout's `Choice` wins over the field's entry by name, and the entry over the form's statement.
5. **Given** a form drawn with no layout through `{{ form|crispy }}`, or through `{% crispy form %}`, **When** it states a floating label for the form or for one field by name, **Then** the statement takes effect.
6. **Given** a formset whose form states a floating label, for the form or for one field by name, **When** the pack draws it stacked, **Then** every form draws the field floating; **Given** a formset drawn as a table, **When** the pack draws it, **Then** no floating label is drawn and nothing raises.
7. **Given** an empty input or textarea with a floating label and no placeholder of the developer's own, **When** the pack draws it, **Then** its placeholder is the label's text, followed by ` *` when the field is required; a select is given no placeholder, and a placeholder the developer set on the widget is kept as written.
8. **Given** a disabled field for which a floating label is stated, disabled by its form field, by its widget's `disabled` attribute or by `UneditableField`, **When** the pack draws it, **Then** it is disabled, has its ordinary label and no placeholder, and nothing raises; a read-only field floats.
9. **Given** a form whose helper turns labels off, or a field with no label text, **When** a floating label is stated, **Then** nothing floats: with labels off no label is drawn and the input is named by an `aria-label`, and a field with no label is drawn as any field with none.
10. **Given** a floating field whose label holds markup, **When** the pack draws it, **Then** the label is escaped inside the floating label and is plain text in the placeholder.
11. **Given** a form with floating labels, **When** it is posted from its drawn inputs, **Then** it cleans to the same data as with ordinary labels.

### US-2 — A person fills in a field with a floating label — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** an empty field with a floating label, **When** a person looks at it, **Then** it shows the label's text inside the field, followed by the required marker when the field is required, and once the field is focused or holds a value the label sits at its edge, with the marker, and the marker is never shown twice.
2. **Given** a field with a floating label, **When** a person activates the label, **Then** focus moves to the input, and **When** a person using assistive technology reaches the input, **Then** it is named by the label and announced as required when it is.
3. **Given** a required field with help text, drawn with a floating label after it failed validation, **When** a person reads it, **Then** the help text and the error are drawn below the field, outside the floating label, each tied to the input, and the input is marked invalid.
4. **Given** a disabled field for which a floating label is stated, **When** a person looks at it, **Then** they can still see its label.

### US-3 — A developer is told when a floating label cannot be drawn — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a floating label stated by name, or with a `Choice` in a layout, for a field that cannot float, such as a checkbox, a toggle, a radio or checkbox group, a file input, a multi-widget field, a date drawn as three selects, a rating or a range, **When** the form is drawn, **Then** it raises `InvalidChoice` with `kind="label"`, nothing allowed and the field as `target`.
2. **Given** a floating label stated by name for a field drawn with attached text, with joined buttons, by `InlineField`, or as a member of a `Join`, **When** the form is drawn, **Then** it raises `InvalidChoice` naming the field; the form's statement passes such a field over.
3. **Given** a name other than `floating`, stated for a field or for the form, **When** the form is drawn, **Then** it raises `InvalidChoice` with `floating` as the name allowed, naming the field, or no field when the form stated it.
4. **Given** `label="floating"` in a `Choice` around a button, **When** the form is drawn, **Then** it raises `InvalidChoice` naming the button.
5. **Given** a hidden field, **When** a floating label is stated for it, **Then** it takes nothing and nothing raises.

### US-4 — A developer's floating-label fields take the form's size, colour and variant — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form with a size, a colour or a variant stated for its inputs, **When** the pack draws an input, a textarea and a select with floating labels, **Then** each takes every one of them, every name the tables hold included, exactly as with an ordinary label.
2. **Given** a floating field with a size, colour or variant of its own, by name or in a layout, **When** the pack draws it, **Then** its own wins over the form's, for that field alone, and a field that undoes a kind carries none of it.
3. **Given** a floating field in error with a colour in force, **When** the pack draws it, **Then** it carries its error modifier and no colour.
4. **Given** any size, colour and variant FS-006 offers, **When** the pack draws a floating label with them, **Then** every class it writes is one daisyUI's CDN build defines.

## Behaviour

### Stating it

- A floating label is the fifth kind of choice, beside size, colour, variant and drawing: `label="floating"` on `FormChoices` for the form and on `Choice` for one field, by name in `FormChoices(fields=...)` or around the field in a layout. `None` is the ordinary label and undoes the form's statement for one field. `Modifiers.labels` holds the one name and its class as a literal (ADR 0036). It follows the order every choice follows: a `Choice` in the layout, then the field's entry by name, then the form's (FS-006).
- `FieldInput.resolve_label` decides when the input is built, so a mistake is raised from the tag: a name not in `Modifiers.labels` raises `InvalidChoice`; a field that cannot float raises when the statement is its own and is passed over when it is the form's. `DrawnButton.resolve_modifiers` refuses a label stated around a button. `InvalidChoice` and the rules for what is refused and passed over are FS-006's.

### Which fields float

- `FieldInput.can_float` is true for a field drawn as one `input`, `textarea` or `select`, that is not a group or a multi-widget, has no attached text and no joined buttons, is not drawn by `InlineField`, and is not a member of a `Join`. A rating and a range are not inputs as the pack draws them, so they do not float. Search, telephone and colour inputs are drawn as `input` and float.
- `FieldInput.is_floating` is false, and the ordinary label is drawn, for a disabled field (`FieldInput.is_disabled`: the form field's `disabled`, the widget's own `disabled` attribute unless it is `False`, or the `disabled` option `UneditableField` passes), with the helper's labels off, and for a field with no label text. A field disabled only by a `<fieldset disabled>` around it is not detected; the README says to give it `Choice(label=None)`.
- A formset drawn as a table includes the field template with labels off, so nothing floats there (FS-007).
- A textarea inside a `PrependedText` has no attached text to draw, so it floats.

### How it is drawn

- `daisyui/field_body.html` draws `<label for="…" class="floating-label">` holding a `<span>` with the label and `daisyui/required_marker.html`, then the input, and `daisyui/frame.html` draws no other label for the field. The help text and the errors follow, outside the label, from `daisyui/field_messages.html`, with the input's `aria-describedby` and `aria-invalid` unchanged. The floating label does not carry `label_class` (https://github.com/django-mvp/django-mvp-forms/issues/347).
- daisyUI hides the floating label while an input or a textarea shows its placeholder, so `FieldInput.requires_placeholder` gives an input or a textarea with no placeholder of its own the label's plain text as one, and `FieldInput.placeholder_text` adds ` *` when the field is required. Once the label has moved to the edge, daisyUI hides the placeholder, so the marker shows once in either state. The marker on the label is hidden from assistive technology and the input carries `required`; a placeholder is exposed as written, so a screen reader that reads it out may read the marker too, which the README says. A select has no placeholder, and its label sits at the edge from the start.
- daisyUI makes a floating label transparent when the input inside it is disabled, and the pack defines no class of its own to undo that, so a disabled field keeps its ordinary label (ADR 0036, ADR 0003).
- The label is escaped as every label is; in the placeholder it is plain text (`FieldInput.label_text`).
- A floating field takes the same size, colour, variant and error modifier it takes with an ordinary label; daisyUI sizes the floating label's text from the input's, textarea's or select's size class.
- `floating-label` is in daisyUI's class lists, so a floating label draws on daisyUI's CDN install with no build step and no script. The legibility check reads the floating label's text as text on the page's own colour (FS-026).
- The demo project shows it on its Floating labels page, in its Modifiers group (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **A floating label is a choice**, stated where a size, a colour and a variant are stated, for a form and for one field, so a form drawn without a layout can float its labels and a dense form states it once (ADR 0036).
- **It is spelt `label="floating"`**, a name from a table with `None` as the ordinary label, so it merges, inherits, is undone and is refused as the other kinds are.
- **Only a lone input, textarea or select floats**; stated for the form the choice passes the rest over, stated for one of them it raises, as ADR 0020 has it for any choice.
- **An empty field shows the label's text as its placeholder, and a disabled field keeps its ordinary label**, because that is how daisyUI shows the label in place and hides it on a disabled input.
- **A floating label does not combine with attached text, joined buttons, an inline field or a joined group**, because daisyUI documents a floating label in none of them.
- **A floating label stated around a button raises**, as a drawing around a button does.

## Out of scope

- The rest of the field frame (help text, errors, the required marker, ARIA) and labels turned off by the helper: FS-001. Which widgets are drawn as an input, a textarea or a select: FS-002.
- `InlineField` and `UneditableField`: FS-004. `FormChoices`, `Choice`, size, colour and variant, and what is refused and passed over: FS-006. A formset drawn stacked or as a table: FS-007. Ratings and ranges: FS-009.
- Joined groups, whose members never float, and the deprecated attached text and field with buttons: FS-011.
- The legibility check: FS-026. Replacing one template: FS-027. The demo project and its pages: FS-028.

## Code

- `mvp_forms/choices.py` (`Choice`, `FormChoices`, `Modifiers.labels`, `InvalidChoice`)
- `mvp_forms/templatetags/daisyui.py` (`FieldInput.resolve_label`, `can_float`, `is_floating`, `is_disabled`, `requires_placeholder`, `placeholder_text`, `label_text`; `DrawnButton.resolve_modifiers`)
- Templates in `mvp_forms/templates/daisyui/`: `field_body.html`, `frame.html`, `field_messages.html`, `required_marker.html`
- Tests: `tests/test_pack/test_floating_labels.py`, `tests/test_templatetags/test_daisyui.py` (`TestFieldInputLabel`, `TestFieldInputLabelDrawings`), `tests/test_pack/test_independence.py` (the floating states)
- Demo: `demo/docs/crispy-forms/modifiers/floating-labels.md`; `demo/examples/modifiers/floating_labels.py`, `demo/examples/modifiers/floating_field.py`
- README: "Floating labels", and the floating label in "What is refused and what is passed over"
- ADRs: `docs/adr/0036-a-floating-label-is-a-kind-of-choice.md`
