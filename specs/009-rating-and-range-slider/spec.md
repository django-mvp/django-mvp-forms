# FS-009: Rating and range slider

**Serves**: G9 (daisyUI's other form components, such as rating, range, floating label and joined inputs, are reachable from a layout), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A developer whose form has a field that holds one choice, such as a score from one to five, can have it drawn as daisyUI's star rating, and one whose form has a number field, such as a volume from 0 to 100, can have it drawn as daisyUI's range slider. Each is a drawing, stated for one field with `drawing="rating"` or `drawing="range"` in the same `Choice` that states the field's size and colour (FS-006): the developer writes no template and no class, and changes neither the field nor its widget. A rating is one bare radio input for each choice that has a value, with the empty choice as the way to clear it; a slider is one input of type `range` whose lowest value, highest value and step are the ones the field already declares. Both submit, validate and clean exactly as the field's ordinary drawing does, keep the label, required marker, help text, errors and disabled state of a normal field, take the form's size and colour or the field's own, and need no script. A drawing a field cannot take is refused with an error that names the field and says which drawings it takes. Range inputs with a low and a high end, two inputs and no slider, are FS-014.

## User stories

### US-1 — A developer draws a choice field as a rating — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A review form draws its score as stars: `FormChoices(fields={"score": Choice(drawing="rating")})` on the helper, or `Choice("comfort", drawing="rating")` in the layout.

**Acceptance scenarios**

1. **Given** a single-choice field with no drawing stated, **When** the pack draws the form, **Then** the field is drawn as the select or radio group it was.
2. **Given** a field whose widget is a `Select` or a `RadioSelect`, or a subclass of either that still uses Django's own templates, holding one value, with a rating stated in a layout or by the field's name, **When** the pack draws the form, **Then** it is drawn as an element with the class `rating` holding one `<input type="radio">` with the field's name for each choice that has a value, in the field's order, each carrying `mask mask-star-2` and none wrapped in a `<label>`.
3. **Given** a rating whose choices include one whose value is the empty string, **When** the pack draws it, **Then** that choice is not a star but the input that clears the rating, carrying `rating-hidden`, drawn before the stars whatever its place among the choices; a choice whose value is `0` is a star.
4. **Given** a bound form or an initial value, **When** the pack draws the rating, **Then** the input of the held value is checked.
5. **Given** a rating whose field holds no value, **When** the pack draws it, **Then** no star is checked, and the clearing input is checked when the field has one.
6. **Given** a rating whose choices are in named groups, **When** the pack draws it, **Then** every choice is a star in the field's order and no group name is drawn.
7. **Given** a single-choice field with no choices drawn as a rating, **When** the pack draws it, **Then** it is drawn with its frame and no input.
8. **Given** a model choice field drawn as a rating, **When** the pack draws it, **Then** its choices are read when the form is drawn and its empty label is the clearing input.
9. **Given** a rating, **When** the form is posted with a star picked, **Then** the form's cleaned data holds the value of that star's choice, the same as when that choice is picked in the field's ordinary drawing.
10. **Given** an optional rating with an empty choice, **When** the form is posted with the clearing input picked, **Then** the form's cleaned data holds the field's empty value.
11. **Given** a rating, **When** the pack draws it, **Then** the inputs are in a `<fieldset>` whose `<legend>` holds the field's label and the required marker a required radio group carries, and each star has an `aria-label` holding its choice's label as plain text, the clearing input the empty choice's label, unless the widget gives the input one.
12. **Given** a form that draws no labels, **When** the pack draws a rating, **Then** the fieldset is named by an `aria-label` holding the field's label, and each star keeps its own.
13. **Given** a field with help text, or a required rating left empty in a bound form, **When** the pack draws it, **Then** the help text and the errors are drawn and describe the fieldset, each star of the field in error is `aria-invalid`, and no star of a field that is not in error is; a select drawn as a rating does not repeat the description on each star.
14. **Given** a disabled field drawn as a rating, **When** the pack draws it, **Then** every input of the rating is disabled.
15. **Given** a class or an attribute set on the field's widget, **When** the pack draws it as a rating, **Then** it is on every input of the rating, the clearing input included.
16. **Given** a select and a radio group with the same choices, both drawn as a rating, **When** the pack draws the form, **Then** they draw the same inputs; the form's own widget is not changed, and the form drawn twice gives the same markup.
17. **Given** a form with two single-choice fields and a rating stated for only one, **When** the pack draws the form, **Then** only that field changes.
18. **Given** a formset whose helper states a rating for a field, **When** the pack draws the formset stacked or as a table, **Then** every form draws that field as a rating, and no two forms share an id or an input name.
19. **Given** a rating inside a `Row`, a `Fieldset`, a `Tab` or an `AccordionGroup`, or inside `InlineRadios`, **When** the pack draws the form, **Then** the rating is drawn as it is outside one.
20. **Given** a layout object that attaches text, such as `PrependedText`, around a field drawn as a rating, **When** the pack draws the form, **Then** the rating is drawn and no text is attached.
21. **Given** a form with a rating, **When** the pack draws it through `{{ form|crispy }}` or `{% crispy form %}`, **Then** the rating is the same, and no script is drawn.

### US-2 — A person rates by picking a star — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a rating with nothing picked, **When** a person reads the page, **Then** every star is dimmed and none shows as picked.
2. **Given** a rating, **When** a person picks a star, **Then** that star and the ones before it show as picked and the ones after it stay dimmed.
3. **Given** an optional rating with a star picked, **When** a person clears it and submits the form, **Then** the form receives the field's empty value.
4. **Given** a rating, **When** a person using assistive technology reaches it, **Then** it is one group named by the field's label, each star is named by its choice's label, the group is described by the help text and the errors, and it is announced as required when the field is.
5. **Given** a disabled rating, **When** a person tries to pick a star, **Then** the rating does not change.
6. **Given** a page that loads daisyUI and no script of the pack's, **When** a person picks a star and submits the form, **Then** the value reaches the server.

### US-3 — A developer draws a number field as a range slider — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A settings form draws its volume as a slider: `volume = forms.IntegerField(min_value=0, max_value=100, step_size=5)` with `Choice("volume", drawing="range")`.

**Acceptance scenarios**

1. **Given** a number field with no drawing stated, **When** the pack draws the form, **Then** the field is drawn as the number input it was.
2. **Given** a field whose widget is a `NumberInput` or a subclass of one, such as an `IntegerField`, a `FloatField` or a `DecimalField` that is not localised, with a range stated in a layout or by the field's name, **When** the pack draws the form, **Then** it is one `<input type="range">` with the field's name and id and the class `range`.
3. **Given** a number field that declares `min_value`, `max_value` and `step_size`, drawn as a range, **When** the pack draws it, **Then** the input's `min`, `max` and `step` are the ones Django writes for them.
4. **Given** an integer field that declares no limit, drawn as a range, **When** the pack draws it, **Then** the pack writes no `min`, `max` or `step` and raises nothing.
5. **Given** a slider, **When** the form is posted with a number, **Then** the form's cleaned data holds it, the same as when that number is typed into the field's ordinary drawing.
6. **Given** a bound form or an initial value, **When** the pack draws the field as a range, **Then** the held value is the input's `value`.
7. **Given** a slider, **When** the pack draws it, **Then** the label's `for` is the input's id; **Given** a form that draws no labels, **When** the pack draws it, **Then** the input is named by an `aria-label` holding the field's label.
8. **Given** a field with help text, or a field that failed validation, **When** the pack draws it as a range, **Then** the help text and the errors are drawn and describe the input, the input of a field in error is `aria-invalid`, and a required field's label carries the required marker.
9. **Given** a disabled field drawn as a range, **When** the pack draws it, **Then** the input is disabled.
10. **Given** attributes and classes set on the field's widget, **When** the pack draws it as a range, **Then** they are kept, and the input fills its field unless a class set on the widget holds a width.
11. **Given** a form drawn with a slider, **When** the draw is over, **Then** the form's own widget is still a number input, the form drawn twice gives the same markup, and no script is drawn.
12. **Given** a form with two number fields and a range stated for only one, **When** the pack draws the form, **Then** only that field changes.
13. **Given** a formset whose helper states a range for a field, **When** the pack draws it stacked or as a table, **Then** every form draws a slider with an id of its own; **Given** such a field with an `initial` within its limits and on its step, **When** an extra form nobody touched is posted, **Then** Django passes it over as unchanged.
14. **Given** a layout object that attaches text, such as `PrependedText`, around a field drawn as a range, **When** the pack draws the form, **Then** the slider is drawn and no text is attached.
15. **Given** a form with a slider, **When** the pack draws it through `{{ form|crispy }}` or `{% crispy form %}`, **Then** the slider is the same; **Given** a slider inside a `Row`, a `Fieldset`, a `Tab` or an `AccordionGroup`, **When** the pack draws the form, **Then** the slider is drawn as it is outside one.

### US-4 — A person sets a number with a slider — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a slider, **When** a person drags it and submits the form, **Then** the number reaches the server and is cleaned as if it had been typed; the thumb moves only within the field's limits and in its step.
2. **Given** a slider whose field holds a value, **When** the page opens, **Then** the thumb rests at that value.
3. **Given** an optional field drawn as a range that holds no value, **When** a person submits the form without touching the slider, **Then** the form receives the position the browser placed the thumb at, because a slider always submits a number.
4. **Given** a slider, **When** a person using assistive technology reaches it, **Then** it is named by the field's label, described by the help text and the errors, and announced as required when the field is.
5. **Given** a disabled slider, **When** a person tries to move it, **Then** it does not move.
6. **Given** a page that loads daisyUI and no script of the pack's, **When** a person moves the slider and submits the form, **Then** the value reaches the server.

### US-5 — A developer's rating and slider take the form's size and colour — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form with a size stated for its inputs, **When** the pack draws a rating or a slider, **Then** a rating carries it on the element with the class `rating`, such as `rating-sm`, and a slider on its input, such as `range-sm`.
2. **Given** a form with a colour stated for its inputs, **When** the pack draws a rating or a slider, **Then** each star of a rating carries daisyUI's background colour class, such as `bg-primary`, and the clearing input does not, and a slider carries the range's colour, such as `range-primary`.
3. **Given** a field with its own size or colour, by its name or around it in a layout, in a form that states a different one, **When** the pack draws it as a rating or a slider, **Then** the field's own wins.
4. **Given** a field with a drawing, a size and a colour all stated for it, **When** the pack draws it, **Then** all three take effect.
5. **Given** a form with no size or colour stated, **When** the pack draws a rating or a slider, **Then** it carries no size or colour class and takes daisyUI's defaults.
6. **Given** a form that states a variant for its inputs, **When** the pack draws a rating or a slider, **Then** the variant is passed over for it and nothing is raised.
7. **Given** a rating or a slider with a variant stated on the field itself, **When** the pack draws the form, **Then** it raises `InvalidChoice` with the kind `variant`, nothing allowed and the field as `target`.
8. **Given** a rating or a slider with a colour in force and an error on the field, **When** the pack draws it, **Then** the chosen colour is left out, a rating's stars carry `bg-error` and a slider carries `range-error`, and the size still applies.
9. **Given** each size and colour FS-006 offers, **When** the pack draws a rating or a slider with it, **Then** it is written as the class of its row, and every class is one daisyUI's CDN build defines.

### US-6 — A developer is told when a field cannot be drawn as a rating or a slider — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a rating stated for a multiple select, a checkbox group, a null-boolean select, a text input, a number input or a boolean field, by name or in a layout, **When** the form is drawn, **Then** it raises `InvalidChoice` with the kind `drawing`, the field as `target` and, as `allowed`, the drawings that field takes, and the form is not drawn.
2. **Given** a range stated for a field whose widget is not a number input, a localised number field included, **When** the form is drawn, **Then** it raises `InvalidChoice` the same way.
3. **Given** a rating stated for a select or a radio group whose widget names a template of its own, **When** the form is drawn, **Then** it raises `InvalidChoice` naming the field, with nothing allowed.
4. **Given** one of a boolean field's drawings, such as `toggle`, stated for a single-choice field or a number field, **When** the form is drawn, **Then** it raises `InvalidChoice` with `rating` or `range` allowed.
5. **Given** a name that is not a drawing stated for a single-choice field or a number field, **When** the form is drawn, **Then** it raises `InvalidChoice` naming the field, with `rating` or `range` allowed.
6. **Given** a hidden field with a rating or a range stated, **When** the form is drawn, **Then** the field is a hidden input and nothing is raised.

## Behaviour

### Stating it

- A rating and a range are drawings, stated with `Choice(drawing="rating")` or `Choice(drawing="range")` around the field in a layout, or by the field's name in `FormChoices(fields=...)`, in the same `Choice` as the field's size and colour. How a drawing is stated, inherited, undone and refused is FS-006's; a form has no drawing of its own. `Modifiers.drawings` in `mvp_forms/choices.py` maps `rating` to daisyUI's `rating` and `range` to daisyUI's `range` (ADR 0030).
- Which drawings a field takes is decided by its widget, in `FieldInput.drawings_of` (ADR 0030): `rating` for a `Select` or a `RadioSelect` (`FieldInput.single_choice_widgets`), or a subclass, that holds one value, is not a `NullBooleanSelect` and still names its Django class's own `template_name` and `option_template_name`; `range` for a `NumberInput` or a subclass; a boolean field's three for a `CheckboxInput` (FS-008); nothing for any other widget. `FieldInput.resolve_drawing` checks the stated name against them when the input is built, and raises `InvalidChoice` with those names as `allowed`. A hidden field resolves no drawing.

### How a rating is drawn

- `FieldInput.widget` draws a rating through `FieldInput.rating_widget`: a radio group through a shallow copy of itself, a select through a `RadioSelect` made for that draw from the select's attributes and choices, carrying its `is_required` and `is_localized`. Either names `daisyui/widgets/rating.html` (`FieldInput.rating_template`), and the form's own widget is never written to (ADR 0031, ADR 0004).
- `FieldInput.rating_context` adds to the copy's context `rating_class`, the component and its size (`FieldInput.rating_class`), and `inputs`: the choices whose value is the empty string first, then the stars in the field's order. `FieldInput.name_input` gives each input the developer's classes, then `rating-hidden` (`FieldInput.clearing_class`) for the clearing input or `mask mask-star-2` (`FieldInput.star_classes`) and the colour or the error colour (`FieldInput.star_modifiers`) for a star, and sets its `aria-label` to the choice's label as plain text (`FieldInput.plain_text`) unless one is already set. The template draws a `<div>` with the widget's id and `rating_class`, holding one bare `<input type="radio">` for each, with its attributes through `daisyui/widgets/attrs.html`.
- A rating is a group to the frame whatever its widget (`FieldInput.is_group`), so `daisyui/frame.html` draws it as a fieldset with a legend, as it draws a radio group (FS-001, FS-002). For a select drawn as a rating (`FieldInput.is_select_rating`), `FieldInput.render` builds the attributes itself and leaves out the `aria-describedby` Django would add to each input, unless the developer set one on the widget.
- daisyUI 5 dims every star and lights a checked input and the ones before it, so a group with nothing checked shows no star as picked, and the clearing input, drawn first and transparent, lights nothing when checked. daisyUI gives a disabled rating no look of its own: its stars cannot be picked and look as they did.
- A rating is fixed-size (`FieldInput.fixed_size`) and never widened. It cannot be a member of a joined group (FS-011), takes no floating label (FS-010) and holds no attached text.

### How a slider is drawn

- A range is drawn through a shallow copy of the field's widget whose `input_type` is `range`, by Django's own `django/forms/widgets/input.html`, so it writes every attribute Django wrote on the widget, `min`, `max` and `step` from `min_value`, `max_value` and `step_size` included, and the `step` a `FloatField` or a `DecimalField` gets when none is declared (ADR 0031). The pack adds no limit of its own; with none, the browser's own apply, 0 to 100 in steps of 1.
- The input carries `range` and `w-full`, unless a class the developer set starts with `w-`, and fills its field as a number input does (ADR 0007).
- A slider has no empty state: an optional number field drawn as a range is never submitted empty, and in a formset an extra form whose range field has no `initial` counts as changed. The README says to leave a field a person may skip as a number input, and to give a formset's field an `initial`. The pack refuses neither.
- A slider shows no number beside it and no step marks under it, and there is no vertical slider; https://github.com/django-mvp/django-mvp-forms/issues/90 asks whether the pack should offer a readout and step marks. A rating uses daisyUI's ordinary star, one input for each choice: no half stars and no other shapes.

### Size, colour and error

- `Modifiers.sizes` has a `rating` row (`rating-xs` to `rating-xl`) and a `range` row (`range-xs` to `range-xl`); `Modifiers.colors` has a `rating` row of daisyUI's background classes, `bg-neutral` to `bg-error`, written out in full, and a `range` row, `range-neutral` to `range-error` (ADR 0032). `Modifiers.variants` has neither, so `Modifiers.resolve` passes a form's variant over and raises for a field's own (FS-006).
- A rating's size is on the element that holds the stars and its colour on each star, never on the clearing input. A slider's are both on its input.
- A field in error is drawn without the chosen colour and with `FieldInput.error_modifiers`' entry for its component: `bg-error` on each star, `range-error` on a slider (ADR 0032, ADR 0021). Its size still applies.
- Every daisyUI class a rating or a slider writes is in daisyUI's CDN build and in the class lists under `tests/data/`, so it draws on daisyUI's documented CDN install with no build step.

### What the pack adds

- No text: a star is named by its choice's label and the clearing input by the empty choice's, so nothing is left to translate. No script and no stylesheet.
- `daisyui/widgets/rating.html` is one of the pack's public templates, listed in the README's table with what it is handed: `widget`, which holds `rating_class` and `inputs` (ADR 0029; replacing it is FS-027). A slider adds no template.

### Where the demo shows it

- The demo project shows a rating and a slider, with their sizes, colours, states and a form that posts, on its Rating and range page (Special fields; FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **A rating and a slider are drawings of a field**, stated in the same `Choice` as its size and colour, not widgets, fields or layout objects, so a developer changes how a field looks without changing the field, with a layout or without one (ADR 0030).
- **Which drawings a field takes is decided by its widget, in one table**, and an error lists the field's own, so a developer who writes `toggle` on a select is told it takes `rating`.
- **A stated drawing may change the element drawn, and never what is submitted** (ADR 0031): a select drawn as a rating is drawn through a radio group made for the draw, and a number input as a slider through a copy whose type is `range`.
- **A rating's colour is daisyUI's background class on each star**, and so is its error colour, because daisyUI's rating has no colour modifier (ADR 0032).
- **The empty choice clears the rating and is never a star**, and it is drawn first, because daisyUI lights every star before a checked input.
- **A slider takes its limits from the field and adds none**, and refuses nothing for a field with no limits or an optional one.
- **No value readout, no step marks, no half stars, no other shapes and no vertical slider.**
- **A star is named by its choice's label**, and the pack adds no word of its own.

## Out of scope

- `Choice`, `FormChoices`, how a drawing, a size and a colour are stated, inherited and refused, and `InvalidChoice`: FS-006. A boolean field's checkbox, toggle and switch: FS-008.
- The field frame, its label, help text, errors and required marker: FS-001. The select, the radio group and the number input as Django draws them: FS-002.
- Layout objects that arrange a form: FS-003. `InlineRadios` and the other layout objects that decorate one field: FS-004. Tabs, accordion, modal and alert: FS-005. Formsets: FS-007.
- Floating labels, which a rating and a slider cannot take: FS-010. Joined groups and attached text, which cannot hold them: FS-011.
- Range inputs with a low and a high end: FS-014. The scale widget, a row of segments: FS-015.
- Whether stars and a slider's track and thumb can be read under every theme: FS-026. Replacing the rating's template: FS-027. The demo project and its pages: FS-028.

## Code

- `mvp_forms/choices.py` (`Modifiers.drawings`; the `rating` and `range` rows of `Modifiers.sizes` and `Modifiers.colors`; `Modifiers.resolve`; `InvalidChoice`)
- `mvp_forms/templatetags/daisyui.py` (`FieldInput` with `drawings_of`, `single_choice_widgets`, `resolve_drawing`, `widget`, `rating_widget`, `rating_context`, `name_input`, `rating_class`, `star_modifiers`, `rating_template`, `star_classes`, `clearing_class`, `error_modifiers`, `fixed_size`, `is_group`, `is_select_rating`, `plain_text`)
- Templates: `mvp_forms/templates/daisyui/widgets/rating.html`, `daisyui/widgets/attrs.html`, `daisyui/frame.html`
- Tests: `tests/test_pack/test_rating.py` (`TestRating`, `TestRatingKeepsWhatARadioGroupHas`, `TestRatingAmongOtherFields`, `TestRatingMistakes`, `TestRatingSizeAndColour`), `tests/test_pack/test_range.py` (`TestRange`, `TestRangeKeepsWhatANumberInputHas`, `TestRangeAmongOtherFields`, `TestRangeMistakes`, `TestRangeSizeAndColour`), `tests/test_templatetags/test_daisyui.py` (`TestFieldInputRating`, `TestFieldInputRange`), `tests/test_choices.py` (`TestModifiersRatingAndRange`), `tests/test_pack/test_documented_examples.py` (`TestReadmeRating`, `TestReadmeRange`, `TestReadmeRatingAndRangeSizeAndColour`), `tests/test_pack/test_independence.py` (the rating and range states, `TestModifierTables`), `tests/template_surface.py`; forms in `tests/forms.py` (`RatingsForm`, `RangesForm`)
- Demo: `demo/docs/crispy-forms/special-fields/rating-and-range.md`; `demo/examples/special_fields/rating_and_range.py`
- README: "Rating and range", the `daisyui/widgets/rating.html` row in "The templates"
- `CONTEXT.md`: "Drawing", "Single-choice field", "Rating", "Number field", "Range"
- ADRs: `docs/adr/0030-each-kind-of-field-has-its-own-drawings.md`, `0031-a-stated-drawing-may-set-the-element-drawn.md`, `0032-a-ratings-colour-is-a-class-on-each-star.md`
