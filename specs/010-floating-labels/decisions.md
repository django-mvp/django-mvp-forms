# FS-010 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/decisions.md (D2 to D5, D11, D12, D21 and D24; D21 and D24 are also FS-011's; the opening, D1, D6 to D10, D13 to D18, D20, D22, D23 and D25 are FS-011's, and D19 FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/spec.md (Clarifications, the opening and the three questions on floating labels; the two on joined groups are FS-011's)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 011 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 011 (floating labels and joined inputs). Its sections on joined groups, and those that bear on both halves (the opening of research and decisions, the maintainer's planning notes, R2, R5 to R8, D1, D6 to D10, D13 to D18, D20, D22, D23 and D25), are in FS-011 (joined fields, and text or buttons attached to one field); D19, about the demo project alone, is in FS-028. D21 and D24 are here and also bear on FS-011. Within these sections FS-006 names the specification of size, colour and variant (011 called it FS-007), and FS-001 and FS-008 name the template pack and the toggle and switch drawings, as they do now. Numbers such as #15, #70 and #94 are this repository's issues.

The opening of 011's decisions, D1 (the reading of the issue, both halves), D10 (no sketch), D20 (the review of the plan) and D25 (the code review), each of which also bears on floating labels, are in FS-011's decisions.md.

## A floating label is a kind of choice

From 011.

### Clarifications (011, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 011 files linked above.

Five ambiguities were found while the specification was written. The maintainer was not available to answer, so each was
resolved from the issue, the roadmap item, the goals, the constitution and the decision records.
Longer rationale is in `decisions.md`.

- **Q: Is a floating label stated for one field, for a whole form, or both?**
  A: Both. It is a choice, stated where a size, a colour and a variant are stated: once for a
  form, and for one field, with the field's own statement winning. A dense form wants it
  everywhere, and one field must be able to opt out. Recorded as FR-001 and FR-002.

### D2. A floating label is a choice, stated for a form and for one field

**Chosen:** a floating label is stated where FS-006's choices are stated and follows their order:
the field's own statement wins over the form's, and a field can undo the form's (FR-001, FR-002).

**Rejected:**

- A layout object of its own that wraps a field. ADR 0019 says a later statement about one field
  is added to the existing statement and no second layout object is defined for it. A wrapper
  would also leave a form drawn without a layout unable to float a label.
- Per field only, as FS-008 did for a drawing. A drawing is rarely right for every boolean field
  of a form. A floating label is a decision about a form's density and is usually wanted on all
  of its fields, which is the "dense forms" the issue names.
- For the form only. One field with a long label, or one the developer wants to stand out, has to
  be able to opt out.

**Why defensible:** it reuses the one mechanism the pack already has, costs a developer nothing to
learn, and reaches both drawing paths.

**ADR:** docs/adr/0036-a-floating-label-is-a-kind-of-choice.md

### D11. The floating label is spelt `label="floating"`

**Chosen:** `Choice(label="floating")` and `FormChoices(label="floating")`. `None` is the
ordinary label and undoes the form's statement for one field. The class is held in
`Modifiers.labels`, written out as a literal.

**Rejected:** a boolean, `floating=True`. Every other kind of choice is a name from a table with
`None` as the ordinary drawing and `INHERIT` as the default, and `Choice.over` merges them all
the same way. A boolean would be the one kind with three states spelt `True`, `False` and
`INHERIT`. A name also leaves room for another label daisyUI may add.

**Why defensible:** the spec says an unknown value for the label raises "as it does for an
unknown size", which presumes a set of names.

**ADR:** docs/adr/0036-a-floating-label-is-a-kind-of-choice.md

### D12. A floating label stated around a button raises

**Chosen:** `Choice(Submit(...), label="floating")` raises `InvalidChoice` with nothing allowed,
as a drawing around a button does.

**Why:** a `Choice` in a layout is checked against everything it holds (ADR 0020, FS-008 D15).
Passing a button over would make the label the one kind that a `Choice` in a layout does not
check.

**Revisit if:** developers wrap whole sections, button bar included, to float their labels, and
the error turns out to be in the way.

**ADR:** none. It applies an existing rule to the new kind.

## Which fields float

From 011.

### Clarifications (011, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 011 files linked above.

- **Q: Which fields can take a floating label?**
  A: A field the pack draws as a daisyUI input, textarea or select. A checkbox, a toggle, a radio
  or checkbox group, a file input, a multi-widget field and a date drawn as three selects have
  nowhere for the label to float. Stated for the form, the choice passes those over. Stated on
  one of them by name, it raises. Recorded as FR-003 and FR-011.

### D3. Which fields take a floating label, and what happens to the rest

**Chosen:** a field the pack draws as a daisyUI input, textarea or select (FR-003). Stated for the
form, the choice passes every other field over. Stated on one such field by name, it raises
(FR-011).

**Why:** daisyUI 5's floating label is a wrapping label holding a span and the input. Its rules
react to an `input` or a `textarea` showing its placeholder, and a select inside it shows the
label at its edge at all times. A checkbox, a radio or checkbox group and a toggle have their
label beside them. A file input, a multi-widget field and a date drawn as three selects have no
single box for the label to sit on.

Passing over for the form and raising for one named field is the rule ADR 0020 already set for a
choice that an input has no modifier for. A form-wide choice has to be usable on a form that
mixes kinds of field, and a choice on one named field that can never apply is a mistake.

**ADR:** docs/adr/0036-a-floating-label-is-a-kind-of-choice.md

### D5. A floating label does not combine with another decoration

**Chosen:** a field with attached text, with buttons joined to it, drawn inline or drawn as a
member of a joined group does not take a floating label. The form's statement passes it over, and
a statement on that field raises (FR-010, FR-011).

**Why:** attached text is itself a wrapping label that holds the input (ADR 0026), and a floating
label is another. Two wrappers on one input is markup daisyUI does not document. An inline field
has no visible label by definition. Inside a join, the floating wrapper would be the joined child
in place of the input, which daisyUI does not document either. Article XIV says stock markup wins.

**Revisit if:** daisyUI documents a floating label inside a join or beside attached text.

**ADR:** docs/adr/0036-a-floating-label-is-a-kind-of-choice.md

### D21. A rating and a range take no floating label and cannot be joined

**Chosen:** a field drawn as a rating or as a range is not an input, a textarea or a select as
the pack draws them. The form's floating label passes it over, a floating label stated on it
raises `InvalidChoice` naming the field, and as a member of a joined group it raises
`InvalidMember` naming the field.

**Why:** rating and range inputs arrived on the main branch while this feature was being built.
A rating is a group of radio inputs and a range is a slider, and daisyUI documents neither
inside a floating label or a join. FR-003 and FR-013 already limit both parts to an input, a
textarea and a select, so this is the specification applied to two drawings it could not have
named.

**ADR:** none. It follows from the two records this feature writes.

## An empty field and a disabled one

From 011.

### Clarifications (011, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 011 files linked above.

- **Q: What does a person see in an empty field with a floating label, and in a disabled one?**
  A: daisyUI shows the input's placeholder while the field is empty, and shows the label once the
  field has focus or a value. So an empty field with no placeholder of the developer's own shows
  the label's text, followed by the required marker when the field is required, so someone
  scanning an empty form can see which fields are required. daisyUI hides the placeholder once
  the label has moved to the edge, where the label carries the marker, so the marker is never
  shown twice. A placeholder the developer set is kept as written. daisyUI hides a floating label
  on a disabled input, which would leave a disabled field with no visible label at all, so a
  disabled field keeps the ordinary label. Recorded as FR-006 and FR-007.

### D4. An empty field shows the label's text, and a disabled field keeps its ordinary label

**Chosen:** with no placeholder of the developer's own, an empty floating-label field shows the
label's text (FR-006). A placeholder the developer set is kept. A disabled field for which a
floating label is stated is drawn with the ordinary label (FR-007).

**Why:** this follows from what daisyUI 5 does, read from its stylesheet:

- while an input or textarea shows its placeholder, the floating label is transparent, and the
  placeholder is what a person sees;
- when the field has focus or a value, the placeholder fades and the label is shown at the edge;
- an input with no placeholder attribute never counts as showing one, so its label sits at the
  edge at all times;
- when the input is disabled, the label is transparent in every state.

The issue describes a label that "sits inside the input and moves up when it has a value". The
only way stock daisyUI gives that is a placeholder holding the label's text. `InlineField` already
offers the label as a placeholder and keeps one the developer set, so the same rule is used here.

The last point is the one that needs a requirement. A disabled field with a value would show no
label and no placeholder, so a person could not tell what it is. The pack cannot fix that with a
class of its own (Article XIV), so the field falls back to the ordinary label.

**Rejected:** raising when a floating label is stated on a disabled field. A field is often
disabled at run time, for one person and not another, and an error for that would be hostile.

**ADR:** docs/adr/0036-a-floating-label-is-a-kind-of-choice.md

## Legibility

From 011.

### D24. The contrast check reads a floating label as text on the page's own colour

**Chosen:** the table the contrast check reads classes from gains a row for `floating-label`,
whose text sits on a patch of the base colour over the input's border, and lists `w-auto` among
the classes that paint nothing. No pairing fell short under any theme, so the README's list of
known exceptions is unchanged.

**Why:** the check for legibility under every theme arrived on the main branch while this feature
was being built, and it refuses a class it has no row for.

**ADR:** none. ADR 0033 already says a class the pack writes gets a row.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **Line numbers have moved** (R3 and R4 cite `choices.py:323`, `:413` and `:475`, `daisyui.py:181`, `:197`, `:517` and `:639`, and `frame.html:14`). They were read at `1b5802d`. At the source commit `Choice`, `FormChoices`, `FieldInput.own_choice`, `FieldInput.resolve_drawing`, `FieldInput.resolve_label`, `FieldInput.requires_placeholder` and `DrawnButton.resolve_modifiers` are found by name in `mvp_forms/choices.py` and `mvp_forms/templatetags/daisyui.py`.
- **The frame's label test gained the floating case** (R4: the ordinary label is drawn "when `field.label and drawn.show_labels and not drawn.is_single_checkbox`"). `daisyui/frame.html` also asks `not drawn.is_floating`, and `daisyui/field_body.html` draws the fourth shape R4 foresaw: `<label class="floating-label">` holding a `<span>` with the label and the required marker, then the input. That is what this feature built.
- **The floating label carries no `label_class`.** Every other label the frame draws takes `label_class`; the `<label class="floating-label">` in `daisyui/field_body.html` does not. Nothing above decides this either way (https://github.com/django-mvp/django-mvp-forms/issues/347).
- **Search, telephone and colour inputs float** (the old edge case and the research's open questions leave them to #70). Since #167 (2026-10-11), `FieldInput.components` draws `forms.SearchInput`, `forms.TelInput` and `forms.ColorInput` as `input`, so they take a floating label like any text input.
- **The required marker in a placeholder is exposed to assistive technology** (D4 and Clarification Q3 say the marker is "never shown twice"). It is shown once on the page. `FieldInput.placeholder_text` writes `"<label> *"`, and the README says a screen reader that reads the placeholder out may read the marker too, while the marker on the label itself is hidden from it.
