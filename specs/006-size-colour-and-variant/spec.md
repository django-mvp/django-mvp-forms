# FS-006: Size, colour and variant chosen from Python

**Serves**: G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology), G6 (The pack works in any daisyUI project, with or without django-mvp)

daisyUI draws every input and button at one of several sizes, in one of its semantic colours, and in a variant such as ghost. A developer states the choice once, in Python, for the whole form, as a `FormChoices` set on the form's helper, and the pack works out what it means for each kind of input and for the buttons, so no class is written on any widget. One field or one button states its own with `Choice`, the package's layout object for it, which wins over the form's: around the field in a layout, or by the field's name for a form drawn without one. Size reaches inputs and buttons alike; colour and variant are stated for the inputs and, apart, for the buttons. The names are daisyUI's own, from a closed table: a name daisyUI does not have is refused with an error that says what is allowed, and a name that is real but means nothing for one kind of input is passed over for that kind when the form states it and refused when one field does. A form that states nothing is drawn exactly as it was. A person filling in the form still sees which field is wrong whatever colour was chosen. `Choice` and `FormChoices` are also where every later drawing choice is stated: a field's drawing (FS-008, FS-009) and a floating label (FS-010) are stated and refused through them, as this feature describes; what each drawing and label is, is its own feature's.

## User stories

### US-1 — A developer chooses a size, a colour and a variant once for every input in a form — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A dense settings form states `FormChoices(size="sm")` on its helper, and every input in it comes out small, whatever kind it is.

**Acceptance scenarios**

1. **Given** a form with a size stated for the form, **When** it is drawn, **Then** every visible input in it carries daisyUI's modifier for that size and its kind.
2. **Given** a form with a colour stated for its inputs, **When** it is drawn, **Then** every visible input in it carries that colour's modifier.
3. **Given** a form with a variant stated for its inputs, **When** it is drawn, **Then** every input whose kind has that variant carries it.
4. **Given** a form with all three stated, **When** one of them is changed and the form is drawn again, **Then** the other two are drawn as they were.
5. **Given** a form whose helper states nothing, **When** it is drawn, **Then** its markup is the same as for a form with no statement at all.
6. **Given** a form with a choice stated for the form, **When** it is drawn with `{{ form|crispy }}` and again with `{% crispy form %}`, **Then** the choice takes effect both times.
7. **Given** a form whose layout nests fields inside fieldsets, rows, tabs or any other layout object, **When** it is drawn with a choice stated for the form, **Then** every field takes the choice wherever it sits.
8. **Given** a form with a choice stated for the form, **When** it is drawn, **Then** its hidden inputs are unchanged.
9. **Given** a radio group, a checkbox group, a date drawn as three selects, or a file field holding a file, **When** the form states a size and a colour, **Then** every option and every select takes them, and the checkbox that removes the held file takes the size and the colour.
10. **Given** a disabled field, a read-only field, or a widget carrying the developer's own classes, **When** the form states a choice, **Then** the field takes it, stays disabled or read-only, and keeps the developer's classes, and its label, help text and error text are unchanged.

### US-2 — A developer gives one field a choice of its own — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A large search box at the top of an otherwise small form, or one input in a warning colour.

**Acceptance scenarios**

1. **Given** a form with a size stated for the form and a different size stated for one field, **When** it is drawn, **Then** that field is drawn at its own size and the rest at the form's.
2. **Given** a form with a size and a colour stated for the form and only a colour stated for one field, **When** it is drawn, **Then** that field takes its own colour and the form's size.
3. **Given** a form that states nothing for the form and a choice for one field, **When** it is drawn, **Then** only that field changes.
4. **Given** a form with a colour stated for the form and `None` stated as one field's colour, **When** it is drawn, **Then** that field carries no colour modifier and keeps the form's size.
5. **Given** a form drawn without a layout, **When** one field is named in `FormChoices(fields=...)` with a `Choice`, **Then** that field takes it and no other field had to be listed.
6. **Given** a form with a layout, **When** a field is wrapped in a `Choice` where it is placed, or with `helper["search"].wrap(Choice, size="lg")`, **Then** that field takes it.
7. **Given** a `Choice` holding a `Row`, a `Fieldset` or another layout object, **When** the form is drawn, **Then** every field inside it takes the choice and a field after it does not.
8. **Given** a `Choice` inside another `Choice`, **When** the form is drawn, **Then** the inner one wins for each kind it states and the outer one's holds for the rest.
9. **Given** a field named in `fields` and also wrapped in a `Choice` in the layout, **When** the form is drawn, **Then** the `Choice` in the layout wins over the entry in `fields`, which wins over the form's, each kind on its own.

### US-3 — A developer gives a form's buttons their size, colour and variant — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A form made small has small buttons without saying so twice, and its buttons can take a colour and a variant of their own.

**Acceptance scenarios**

1. **Given** a form with a size stated for the form, **When** it is drawn, **Then** every `Submit`, `Reset`, `Button` and `StrictButton` in its layout, and every button added with `helper.add_input`, carries that size.
2. **Given** a form with `button_color` or `button_variant` stated, **When** it is drawn, **Then** every button takes it and no input does.
3. **Given** a form with `color` or `variant` stated for its inputs, **When** it is drawn, **Then** no button takes it.
4. **Given** a form with choices stated for its buttons and one button wrapped in a `Choice` with a different colour, **When** it is drawn, **Then** that button takes its own and the others keep the form's, and `None` in the `Choice` undoes the form's button colour for it.
5. **Given** a `Submit` and a colour resolved for it, **When** it is drawn, **Then** it carries that colour and not the `btn-primary` django-crispy-forms gives it by default; a `btn-primary` the developer passed as `css_class` is kept.
6. **Given** a form that states nothing, **When** it is drawn, **Then** its buttons are drawn as FS-003 draws them, with their own classes, id and attributes.
7. **Given** a `Hidden` in a layout or added to the helper, **When** the form states a choice, **Then** the hidden input is unchanged.
8. **Given** a page that names its form something other than `form`, **When** it draws the form with `{% crispy contact_form %}`, **Then** the buttons still take the form's choices.

### US-4 — A developer is told when a choice is wrong, and a choice that does not apply is passed over — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A mistyped size is reported with the names allowed, never drawn as a class that does nothing; a ghost variant on a form that also holds a checkbox leaves the checkbox as it is.

**Acceptance scenarios**

1. **Given** a size, colour or variant stated for the form's inputs that is not one of daisyUI's, **When** the form is drawn, **Then** `InvalidChoice` is raised, carrying the kind, the value stated and the names allowed.
2. **Given** a `button_color` or `button_variant` daisyUI does not have, **When** the form is drawn with `{{ form|crispy }}`, which draws no button, **Then** `InvalidChoice` is still raised.
3. **Given** the same mistake made on one field, by name or in a layout, or on one button, **When** the form is drawn, **Then** the error also names that field, or that button by its name or a `StrictButton`'s content, as its target.
4. **Given** a variant stated for the form that one kind of input does not have, such as `ghost` on a form holding a checkbox, **When** the form is drawn, **Then** inputs of that kind are drawn without it, the others take it, and nothing is raised.
5. **Given** that variant stated on the checkbox field itself, **When** the form is drawn, **Then** `InvalidChoice` is raised, naming the field.
6. **Given** a choice stated for the form and a field whose widget the pack draws with no daisyUI component, **When** the form is drawn, **Then** the field is passed over. **Given** the same choice stated on that field, **When** the form is drawn, **Then** `InvalidChoice` is raised.
7. **Given** a `Choice` in a layout holding several fields and buttons, **When** it states a variant one of them lacks, **Then** `InvalidChoice` is raised for that one.
8. **Given** a name in `FormChoices(fields=...)` that is no field of the form, **When** a field of the form is drawn, **Then** `UnknownField` is raised, listing the names.
9. **Given** a helper whose `daisyui` attribute is not a `FormChoices`, `None` included, **When** a field of its form is drawn, **Then** `TypeError` is raised. **Given** a page variable named `daisyui` that is not a `FormChoices`, **When** the form is drawn, **Then** it is ignored and the form's own statement still applies.
10. **Given** any accepted combination of size, colour and variant, **When** the form is drawn, **Then** every class the pack adds for an input or a button is one daisyUI's full CDN build defines.

### US-5 — A developer states a field's drawing or label through the same `Choice` — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A boolean field drawn as a toggle, a select drawn as a rating, or a form whose labels float, are stated where its size and colour are.

**Acceptance scenarios**

1. **Given** a `Choice` with `drawing=` around a field in a layout, or by the field's name in `fields`, **When** the form is drawn, **Then** the field is drawn that way, and the `Choice` in the layout wins over the one in `fields`.
2. **Given** a `Choice` with `label=` around a field, or `FormChoices(label=...)` for the form, **When** the form is drawn, **Then** the field's own statement wins over the form's and `None` is the ordinary label.
3. **Given** a `Choice` that leaves `drawing` or `label` out, inside one that states it, **When** the form is drawn, **Then** it takes the outer one's, and `None` undoes it.
4. **Given** a `FormChoices`, **When** a developer looks for a form-wide drawing, **Then** there is none: it takes no `drawing` argument, and a drawing is stated one field at a time.
5. **Given** a `Choice` stating a drawing or a label around a button, **When** the form is drawn, **Then** `InvalidChoice` is raised with the kind `drawing` or `label`, nothing allowed, and the button as its target. **Given** a label stated for the whole form, **When** the form is drawn, **Then** its buttons pass it over.
6. **Given** a drawing or a label stated for a field that cannot take it, **When** the field is drawn, **Then** `InvalidChoice` is raised from the tag that builds the input, naming the field, with the kind `drawing` or `label`.

### US-6 — A person tells which field is wrong whatever colour the form is drawn in — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form with a colour stated for its inputs or for one field, and a field in error, **When** a person reads the form, **Then** the field in error shows only daisyUI's error colour, and keeps its size and variant.
2. **Given** that form drawn with errors turned off on the helper, **When** a person reads it, **Then** the field is not marked in error and shows the chosen colour.
3. **Given** a field in error on a form with any choice stated, **When** a person using assistive technology reaches it, **Then** it is announced as invalid and its message is read with it, exactly as on a form that states nothing.

## Behaviour

### Where the form's statement is written

- The form states its choices as one attribute of its helper instance, `helper.daisyui = FormChoices(...)`, with `FormChoices` from `mvp_forms.choices` (ADR 0019). Its keyword-only arguments are `size`, `color`, `variant`, `button_color`, `button_variant` and `label` (each `None` by default), `fields` (a `Choice` for a field, by the field's name) and `forms` and `table` (a formset's panels, FS-007). It refuses a keyword it does not know. It is set on the instance, because django-crispy-forms copies a helper's instance attributes into the template context and not its class attributes.
- `FormChoices.lookup` finds the statement for one draw: the context's `daisyui` when it is a `FormChoices`, which is how `{% crispy form %}` delivers it to every template, including a button drawn before the form is in the context; failing that, the `daisyui` attribute of the form's `helper`, which is how `{{ form|crispy }}`, which never reads a helper, delivers it to the fields. A context value under that name that is not a `FormChoices` is the page's own and is ignored, and so is one on a helper handed to the tag on its own; an attribute of `form.helper` that is not one raises `TypeError`. With `{% crispy form helper %}` the inputs still read `form.helper`, and the buttons only the helper that draws them. The README says to keep the statement on the helper the form carries.
- `lookup` calls `FormChoices.check`, which checks the five form-wide names and the label, so a misspelt `button_color` is reported by `{{ form|crispy }}` too. It raises `UnknownField` when `fields` names a field the form at hand does not have.

### `Choice`

- `Choice(*fields, size=, color=, variant=, drawing=, label=)` is a django-crispy-forms `LayoutObject` and the one the package defines for choices (ADR 0019; `Join` is the other layout object of the package's own, FS-011). Each argument defaults to `INHERIT`, the one value of the type `Inherit`, which inherits; `None` is the pack's ordinary drawing and undoes what is inherited.
- In a layout it draws what it holds, at any depth, with itself placed in the context under `daisyui_choice` (`Choice.context_name`), merged over any `Choice` around it by `Choice.over`, each of the five kinds on its own. The layer is pushed by `Choice.placed_in` and removed by identity, not by popping the top, because django-crispy-forms leaves layers of its own on the context; a field after the `Choice` sees none of it. A `Choice` holding a field, a button or a container applies to all of them, and one `color` is the input's colour for a field and the button's for a button.
- Holding nothing, a `Choice` is the value in `FormChoices(fields={"search": Choice(size="lg")})`. For one field the pack takes the `Choice` placed around it merged over the one named in `fields` (`FieldInput.own_choice`), and each kind either leaves at `INHERIT` falls back to the form's.
- A `Choice` holding a `Modal` also writes its size on the modal's close button; the close and dismiss buttons the containers draw for themselves take the size alone (FS-005, ADR 0039).

### Names and the classes they mean

- The names are daisyUI's own (ADR 0020): sizes `xs`, `sm`, `md`, `lg`, `xl`; colours `neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning`, `error`, with the keyword spelt `color`; the variant `ghost` for inputs, and `outline`, `dash`, `soft`, `ghost` and `link` for buttons. `md` is daisyUI's ordinary size and writes a class of its own.
- `Modifiers` in `mvp_forms/modifiers.py` holds three tables, `sizes`, `colors` and `variants`, each mapping a component to daisyUI's name and then to the class it means, written out as literal strings so a host project's Tailwind build finds them when it scans the package. This feature's rows are `input`, `textarea`, `select`, `file-input`, `checkbox`, `radio` and `btn`; a checkbox and a radio have no variant. Later drawings add rows: `toggle` (FS-008), `rating` and `range` (FS-009), `choice-button` and `choice-card` (FS-015). `Modifiers.names` is what a name is checked against: every name any input row has, or the button row's names for a button.
- Every class in this feature's rows is one daisyUI's CDN build defines, checked by `TestModifierTables` against the class lists under `tests/data/`. A row a later drawing adds may also write Tailwind utilities named in `LAYOUT_UTILITIES`, which the check leaves out.

### What an input takes

- `FieldInput` (`mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py`) resolves each kind with `Modifiers.resolve` when the `daisyui_field` tag builds it, so a mistake is raised from the tag and never swallowed by a template's `{% if %}`. The field's own statement wins when it is not `INHERIT`, the form's is used otherwise, and `None` from either means no class. The classes are passed to `BoundField.as_widget` for one render, so the widget is never written to (FS-001).
- Every visible input of a field takes them: each option of a radio or checkbox group and each select of a date through the widget's attributes, each part of a multi-widget by its own kind (FS-004), and the checkbox that removes a held file, which takes the size and the colour, resolved as `FieldInput.removal_modifiers` and handed to `widgets/clearable_file_input.html` as `removal_class` on the copy of the widget it draws. Classes written by hand on the file widget never reach that checkbox.
- A field drawn as in error keeps its error modifier and is drawn without the colour modifier; its size and variant still apply. With `form_show_errors=False` it is not drawn as in error and takes its colour (ADR 0021).
- Hidden inputs, labels, help text, error text, and the `required`, `disabled` and `readonly` attributes are never changed, and the developer's own classes are kept, each class written once.

### What a button takes

- `DrawnButton` resolves a button's size from `size`, and its colour and variant from `button_color` and `button_variant`, with a `Choice` around it winning. A `Submit`, `Reset` or `Button` takes them in `DrawnButton.css_class`; a `StrictButton` takes them inside the `class` attribute of its `flat_attrs`, found by its leading space so an attribute whose name ends in `class` is left alone. `daisyui_button` reads the statement from the context, so buttons take choices under `{% crispy form %}`, in a layout and when added with `helper.add_input`; `{{ form|crispy }}` draws no button.
- When a colour resolves for a `Submit`, the `btn-primary` its class gives it by default is left out; a `btn-primary` the developer gave as `css_class` is kept, and so is a colour set on the instance's `field_classes` in place of the class's own (ADR 0021). A hidden input takes nothing.

### What is refused and what is passed over

- A name outside a table raises `InvalidChoice`, a `ValueError` carrying `kind` (`"size"`, `"color"`, `"variant"`, `"drawing"` or `"label"`), `value`, `allowed` and `target`. `target` is the field's name, a button's name, or a `StrictButton`'s content when the statement was its own, and `None` when the form made it. It is checked when the form is drawn, not when the statement is built, because a `Choice` in `fields` does not know its field until then (ADR 0020).
- A choice stated for the form that a component has no modifier for is passed over for it; the same choice stated on that one field raises, with the component's names as `allowed`. A widget with no component is passed over for the form and refused for the field. A `Choice` in a layout is a statement on each thing it holds. A name an inner `Choice` overrides is never resolved, so it is never checked.
- `UnknownField`, a `KeyError` carrying `names`, is raised for a name in `fields` that is not a field of the form.

### Drawings and labels

- `Choice(drawing=...)` states how one field is drawn, and `FormChoices` has no drawing: a drawing is stated one field at a time. Which drawings a field takes is decided by its widget (ADR 0030): a boolean field's three (FS-008), a rating for a field that holds one choice and a range for a number field (FS-009). `FieldInput.resolve_drawing` checks it when the input is built and raises `InvalidChoice` with the kind `drawing`, naming the field, with the drawings that field takes as `allowed`. A hidden field takes no drawing and raises nothing.
- `label=` states a floating label, for the form in `FormChoices` or for one field in `Choice` (FS-010); `FieldInput.resolve_label` checks it.
- A button takes neither: a `Choice` around a button stating a drawing or a label raises `InvalidChoice` with nothing allowed and the button as `target` (`DrawnButton.resolve_modifiers`), and the form's label passes buttons over.

### What the pack needs from a host project

- Nothing beyond what FS-001 asks: the classes are daisyUI's, and the templates are plain Django templates with no django-mvp import. A host project with its own Tailwind build finds the classes in `mvp_forms/modifiers.py`.
- The demo project shows this feature on its Size, colour and variant page (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Size is stated once for inputs and buttons; colour and variant are held for each**, because size always wants to match across a form and colour and variant do not, and inputs and buttons do not share their variants (ADR 0021).
- **The form's statement is one `FormChoices` on the helper instance**, the one home every drawing path can read, including a button drawn before the form is in the context; a constructor refuses a misspelt keyword where a plain attribute would not (ADR 0019).
- **One layout object, `Choice`, states a choice for what it holds**, because django-crispy-forms turns a `Field`'s and a button's keyword arguments into HTML attributes, and subclassing each would shadow five upstream names. A later feature needing a per-field statement adds an argument to it (ADR 0019).
- **The names are daisyUI's, from a closed table written out in full**, so nothing reaches the page as a class that does nothing and a host project's Tailwind build finds every class (ADR 0020).
- **A form-wide choice that does not apply to a kind is passed over; the same choice on one field is an error**, so a form-wide choice works on a form that mixes kinds (ADR 0020).
- **A field in error is drawn without the chosen colour, and a coloured `Submit` without `btn-primary`**, so two colour modifiers never compete on one element (ADR 0021).
- **`None` is the ordinary drawing, and an argument left out inherits.**
- **No project-wide default**: a choice is per form and per field.
- **A container's own close and dismiss buttons take the form's size alone** (FS-005, ADR 0039).

## Out of scope

- How each input and button is drawn when nothing is stated: FS-001, FS-002 and FS-003. The parts of a multi-widget: FS-004.
- The close button of a `Modal` and the dismiss button of an `Alert`, and the size they take: FS-005.
- A formset's panels, stated as `FormChoices(forms=...)` and `FormChoices(table=...)`: FS-007.
- What each drawing is: a checkbox, toggle or switch, FS-008; a rating and a range, FS-009. A floating label: FS-010. Fields, text and buttons in a joined group, and attached text: FS-011. The choice widgets' rows: FS-015.
- Whether any combination of colours can be read under every theme: FS-026. The demo project and its Size, colour and variant page: FS-028.
- A default for every form in a host project set in one place, and stating a choice from a template.
- Custom daisyUI colours named from Python.

## Code

- `mvp_forms/modifiers.py` (`Modifiers` and its tables `sizes`, `colors`, `variants`, `drawings`, `labels`; `Modifiers.names`, `Modifiers.resolve`; `Choice`, `Choice.over`, `Choice.placed_in`; `FormChoices`, `FormChoices.check`, `FormChoices.lookup`; `INHERIT`, `Inherit`, `InvalidChoice`, `UnknownField`)
- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`FieldInput.own_choice`, `FieldInput.resolve_modifiers`, `FieldInput.resolve_drawing`, `FieldInput.resolve_label`, `FieldInput.removal_modifiers`, `FieldInput.add_file_context`, `FieldInput.error_modifiers`; `DrawnButton`, `DrawnButton.css_class`, `DrawnButton.flat_attrs`, `DrawnButton.default_color`; `daisyui_field`, `daisyui_button`)
- Templates in `mvp_forms/templates/daisyui/`: `layout/baseinput.html`, `layout/button.html`, `inputs.html`, `widgets/clearable_file_input.html`
- Tests: `tests/test_choices.py` (`TestModifiersTables`, `TestModifiersResolve`, `TestChoice`, `TestChoiceDrawing`, `TestChoiceLabel`, `TestChoiceRender`, `TestFormChoices`, `TestFormChoicesCheck`, `TestFormChoicesLabel`), `tests/test_pack/test_choices.py` (`TestFormWideChoices`, `TestFormWideChoicesOnAFieldInError`, `TestRemovalCheckboxOfAHandStyledFile`, `TestUnknownFieldNames`, `TestRemovalCheckboxOfAFileInError`, `TestFieldChoices`, `TestButtonChoices`, `TestMistakes`), `tests/test_templatetags/test_daisyui.py` (`TestFieldInputChoices`, `TestDaisyuiFieldChoices`, `TestFieldInputRemovalModifiers`, `TestDrawnButton`, `TestDrawnButtonDrawing`, `TestDrawnButtonLabel`, `TestDaisyuiButton`), `tests/test_pack/test_independence.py` (`TestModifierTables`, `STATES`)
- Demo: `demo/docs/crispy-forms/modifiers/size-colour-variant.md`
- README: "Size, colour and variant", "One field's own choice", "Buttons", "What is refused and what is passed over"
- ADRs: `docs/adr/0019-a-choice-is-stated-on-the-helper-and-by-one-layout-object.md`, `0020-choices-are-daisyuis-names-from-a-closed-table.md`, `0021-size-is-shared-colour-and-variant-are-held-twice.md`, `0030-each-kind-of-field-has-its-own-drawings.md`; `0039-a-containers-own-button-takes-the-forms-size-alone.md` is FS-005's
