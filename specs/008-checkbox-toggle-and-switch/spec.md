# FS-008: Booleans drawn as a checkbox, toggle or switch

**Serves**: G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A developer with a form of boolean fields, "Remember me", "Email me about replies", "Publish this record", says in Python, one field at a time, whether each is drawn as a checkbox, a toggle or a switch. They state it as a `drawing` in a `Choice`, around the field in a layout or by the field's name, in the same place and the same way as the field's size and colour (FS-006), and write no template and no class. A toggle and a switch are both daisyUI's toggle, the same checkbox input with another class; a switch also tells assistive technology it is a switch that is on or off, where a toggle stays a checkbox that is checked or not. The form posts and cleans exactly as it does with checkboxes, the pack adds no script, and a field that states no drawing is drawn exactly as it was. A person filling in the form gets from a toggle or a switch everything a checkbox gives them: the label names it and changes it, its help text and errors are read with it, a required one is marked and a disabled one cannot be changed. A toggle and a switch take the form's size and colour and the field's own, like any input. A drawing the pack cannot honour is refused with an error naming the field.

## User stories

### US-1 — A developer chooses how a boolean field is drawn — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`Choice("publish", drawing="switch")` in a layout, or `FormChoices(fields={"notify": Choice(drawing="toggle")})` for a form without one.

**Acceptance scenarios**

1. **Given** a boolean field with no drawing stated, **When** the form is drawn, **Then** the field is the checkbox FS-002 draws, and stating `drawing="checkbox"` draws the same markup.
2. **Given** a boolean field stated as a toggle, **When** the form is drawn, **Then** its input carries daisyUI's `toggle` class in place of `checkbox`, and no `role`.
3. **Given** a boolean field stated as a switch, **When** the form is drawn, **Then** its input carries `toggle` and `role="switch"`, which replaces a `role` written in the widget's own attributes.
4. **Given** a form with a toggle and a switch, **When** it is posted with one on and the other off, **Then** it cleans to `True` and `False`, exactly as with checkboxes.
5. **Given** a bound or initial value of `True`, **When** the field is drawn in any of the three drawings, **Then** it is checked, and a bound `False` is not.
6. **Given** any of the three drawings, **When** the field is drawn, **Then** it is one `<input type="checkbox">` with the field's name, and the pack adds no script.
7. **Given** a form with two boolean fields and a drawing stated for one, or a `Choice` with a drawing around some fields of a layout, **When** it is drawn, **Then** only the fields it was stated for change.
8. **Given** a field whose widget is a subclass of Django's `CheckboxInput`, **When** a drawing is stated for it, **Then** it takes the drawing.
9. **Given** a drawing stated on a formset's helper, by name or in its layout, **When** the formset is drawn stacked or as a table, **Then** every row draws that field so.
10. **Given** a boolean field in error drawn as a toggle or a switch, **When** the form is drawn, **Then** its input carries `toggle-error` as a checkbox carries `checkbox-error`.

### US-2 — A person uses a toggle or a switch as they would a checkbox — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a boolean field drawn as a toggle, **When** a person using assistive technology reaches it, **Then** it is announced as a checkbox, checked or not checked. **Given** one drawn as a switch, **When** they reach it, **Then** it is announced as a switch, on or off.
2. **Given** a toggle or a switch, **When** a person activates its label, **Then** its state changes, and the label names it to assistive technology.
3. **Given** a toggle or a switch with help text, **When** a person using assistive technology reaches it, **Then** the help text is read with it.
4. **Given** a required boolean field left off and submitted, **When** the form comes back, **Then** the toggle or switch is marked invalid and its error is read with it; one that is not in error carries no error mark.
5. **Given** a required boolean field drawn as a toggle or a switch, **When** a person reads its label, **Then** it shows the required marker, and an optional one does not.
6. **Given** a disabled boolean field drawn as a toggle or a switch, **When** a person tries to change it, **Then** nothing happens.
7. **Given** a page that loads no script from the pack, **When** a person turns a toggle or a switch on and submits, **Then** the value reaches the server.
8. **Given** a form drawing no labels, **When** a person using assistive technology reaches a toggle or a switch, **Then** it is named by an `aria-label` holding its label.

### US-3 — A developer's boolean field takes the form's size and colour, whichever way it is drawn — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form with a size stated for its inputs, **When** a boolean field is drawn as a toggle or a switch, **Then** it carries that size as `toggle-xs` to `toggle-xl`.
2. **Given** a form with a colour stated for its inputs, **When** a boolean field is drawn as a toggle or a switch, **Then** it carries that colour as `toggle-neutral` to `toggle-error`.
3. **Given** a boolean field with its own size or colour, by name or in a layout, in a form that states a different one, **When** it is drawn as a toggle or a switch, **Then** the field's own wins.
4. **Given** a drawing, a size and a colour all stated for one field, **When** it is drawn, **Then** all three take effect together.
5. **Given** a form that states no size or colour, **When** a toggle or a switch is drawn, **Then** it carries no size or colour modifier.
6. **Given** a toggle or a switch, **When** it is drawn with any size and colour, **Then** no `checkbox` modifier is written on it, and every class written is one daisyUI's CDN build defines.
7. **Given** a toggle or a switch in error on a form with a colour stated, **When** it is drawn, **Then** it keeps `toggle-error` and its size, and is drawn without the colour.
8. **Given** a variant stated for the form, **When** a toggle or a switch is drawn, **Then** the variant is passed over. **Given** a variant stated on that field itself, **When** it is drawn, **Then** `InvalidChoice` is raised, as for a checkbox.

### US-4 — A developer is told when a drawing cannot be honoured — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a name that is not one of the three stated for a boolean field, by name or in a layout, **When** the form is drawn, **Then** `InvalidChoice` is raised with the kind `drawing`, the field as its target and `checkbox`, `toggle` and `switch` as the names allowed.
2. **Given** a toggle, a switch or a checkbox stated for a field that is not a boolean field, such as a text field, a checkbox group or a null-boolean select, **When** the form is drawn, **Then** `InvalidChoice` is raised with the kind `drawing`, naming the field, with the drawings that field takes as the names allowed.
3. **Given** a `Choice` stating a drawing around a button, **When** the form is drawn, **Then** `InvalidChoice` is raised with nothing allowed and the button as its target.
4. **Given** a hidden boolean field with a drawing stated, by name or in a layout, **When** the form is drawn, **Then** it is a hidden input and nothing is raised.
5. **Given** `None` or `INHERIT` as the drawing, **When** any field is drawn, **Then** nothing is stated and nothing is raised; `None` undoes a drawing stated around it.

## Behaviour

### Stating the drawing

- A drawing is the `drawing` argument of `Choice`, merged as size, colour and variant are (FS-006, ADR 0019): a `Choice` in a layout wins over the one named in `FormChoices(fields=...)`, a `Choice` that leaves it out takes the one around it, and `None` is the ordinary drawing. `FormChoices` has no drawing, so a form cannot state that all its boolean fields are toggles; each is named or wrapped.
- `FieldInput.resolve_drawing` (`mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py`) checks the drawing when the `daisyui_field` tag builds the input, before the modifiers, because the component they are for depends on it. `FieldInput.drawings_of` gives a `CheckboxInput` or a subclass of one the three names in `FieldInput.boolean_drawings`; other widgets take a rating or a range (FS-009) or nothing (ADR 0030). A name the field does not take raises `InvalidChoice` with the kind `drawing`, the field's name as `target`, and those names as `allowed`. A hidden field resolves no drawing. A drawing named in `fields` for a field the layout leaves out is never looked at, because it is checked only when its field is drawn.
- `DrawnButton.resolve_modifiers` refuses a drawing in a `Choice` around a button.

### What a toggle and a switch are

- `Modifiers.drawings` maps `checkbox` to the component `checkbox` and both `toggle` and `switch` to `toggle` (ADR 0022). `FieldInput.component` follows the drawing, so the class written is `toggle` in place of `checkbox`, and `FieldInput.attrs` adds `role="switch"` for a switch. Both reach the widget through `BoundField.as_widget` for one render, so the widget is not written to and the input stays `type="checkbox"` with the field's name (ADR 0002, ADR 0004). The role the pack adds wins over a `role` in the widget's own attributes.
- `FieldInput.is_single_checkbox` counts a toggle as a single checkbox, so the frame draws it inside its own label exactly as a checkbox, with the label tie, required marker, help text, errors and disabled state (FS-001, FS-002). No template in the pack reads the drawing. `FieldInput.fixed_size` holds `toggle`, so a toggle is never widened with `w-full`.
- Neither drawing adds text to the page, so there is nothing to translate; the state is announced from the input's `checked` and, for a switch, its role.

### Size and colour

- `Modifiers` holds a `toggle` row in `sizes` and `colors` and none in `variants` (ADR 0020), and `FieldInput.error_modifiers` maps `toggle` to `toggle-error`. So a toggle and a switch take the form's size and colour and the field's own; a variant is passed over for the form and refused on the field; and a field in error keeps `toggle-error` and drops the colour (ADR 0021).

### Where a drawing is honoured

- Everywhere a field's size and colour are: through `{{ form|crispy }}` and `{% crispy form %}`, inside any layout object, and in every form of a formset drawn stacked or as a table (FS-007).
- A null-boolean field, which Django draws as a select of three states, and a checkbox group, which is a multiple choice, are not boolean fields here and keep the drawing FS-002 gives them. The removal checkbox of a held file stays a checkbox.
- The demo project shows this feature on its Checkbox, toggle and switch page, in its Special fields group (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **A switch is daisyUI's toggle announced as a switch**: the one difference between the two that is behaviour, needs nothing beyond stock daisyUI, and matters to someone; a look of its own would need classes the pack would define (ADR 0022).
- **Checkbox is the default**, so a form that states nothing is drawn as before.
- **The drawing is chosen per field only**: a drawing is rarely right for every boolean in a form.
- **Only a field drawn by Django's single checkbox takes the three drawings**: a toggle has two states and cannot stand in for a null-boolean select, and a checkbox group is a multiple choice.
- **The drawing is a fourth argument of `Choice`**, stated where a field's size and colour are, as ADR 0019 requires of a later per-field statement.
- **A drawing the pack cannot honour raises `InvalidChoice`**, under the rule every choice follows (ADR 0020), and never falls back silently.
- **A toggle is a component of its own in the tables**, because daisyUI's toggle replaces the `checkbox` class and has modifiers of its own.
- **No template in the pack changes**: the drawing changes only the class and, for a switch, the role, which is what keeps everything a checkbox has.

## Out of scope

- The checkbox a boolean field is drawn as with no drawing stated, and the field frame around it: FS-001 and FS-002.
- `Choice`, `FormChoices`, size, colour and variant, and what is refused and passed over: FS-006.
- A rating and a range, the other drawings: FS-009. A toggle in a toolbar row: FS-020.
- The demo project's Checkbox, toggle and switch page: FS-028.
- A drawing stated for every boolean field of a form at once; toggles in a checkbox group; a look of the switch's own.

## Code

- `mvp_forms/modifiers.py` (`Modifiers.drawings`; the `toggle` rows of `Modifiers.sizes` and `Modifiers.colors`; `Choice` `drawing`)
- `mvp_forms/drawing.py` (`FieldInput.boolean_drawings`, `FieldInput.drawings_of`, `FieldInput.resolve_drawing`, `FieldInput.component`, `FieldInput.attrs`, `FieldInput.is_single_checkbox`, `FieldInput.fixed_size`, `FieldInput.error_modifiers`; `DrawnButton.resolve_modifiers`)
- Tests: `tests/test_pack/test_drawings.py` (`TestDrawings`, `TestDrawingKeepsWhatACheckboxHas`, `TestDrawingSizeAndColour`, `TestDrawingsInAFormset`, `TestDrawingMistakes`), `tests/test_choices.py` (`TestChoiceDrawing`, `TestModifiersDrawings`, `TestModifiersToggle`), `tests/test_templatetags/test_daisyui.py` (`TestFieldInputDrawing`, `TestDrawnButtonDrawing`), `tests/test_pack/test_independence.py` (`STATES`: a toggle and a switch through the filter and the tag, bound, in error, and with a size and a colour)
- Demo: `demo/docs/crispy-forms/special-fields/checkbox-toggle-switch.md`
- README: "Checkbox, toggle and switch"
- ADRs: `docs/adr/0022-a-switch-is-a-toggle-announced-as-a-switch.md`, `0030-each-kind-of-field-has-its-own-drawings.md`
