# FS-010 research

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/research.md (R1, R3 and R4, and three of its answers to the planning notes written while specifying: the check against daisyUI's version, the frame's `show_labels`, and the formset drawn as a table; the rest is FS-011's)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 011 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 011 (floating labels and joined inputs). Its sections on joined groups, and those that bear on both halves (the opening of research and decisions, the maintainer's planning notes, R2, R5 to R8, D1, D6 to D10, D13 to D18, D20, D22, D23 and D25), are in FS-011 (joined fields, and text or buttons attached to one field); D19, about the demo project alone, is in FS-028. D21 and D24 are here and also bear on FS-011. Within these sections FS-006 names the specification of size, colour and variant (011 called it FS-007), and FS-001 and FS-008 name the template pack and the toggle and switch drawings, as they do now. Numbers such as #15, #70 and #94 are this repository's issues.

The research's opening, with the versions it was read against (Django 6.1.1, django-crispy-forms 2.7 and daisyUI 5.7.47), and its answers to the maintainer's planning notes are in FS-011's research.md.

## daisyUI's floating label

From 011: its answers to the planning notes on checking daisyUI's version and on the formset drawn as a table, then R1.

- **"Check each of these against the daisyUI version the pack pins."** Adopted, and each holds in
  5.7.47 (R1).
- **"Confirm that a form-wide floating label leaves the table unchanged."** Confirmed by reading
  (R7) and given a test.

### R1. daisyUI's floating label, as 5.7.47 defines it

Read from `https://cdn.jsdelivr.net/npm/daisyui@5.7.47/daisyui.css`.

- `.floating-label{display:flex;position:relative}` and `.floating-label>span{opacity:0;
  position:absolute;…}`. The label text is a direct child `<span>`. A span nested inside it, such
  as the required marker, is not matched by `>span` and is drawn inside it.
- The span is shown at the edge when
  `.floating-label:focus-within` or
  `.floating-label:not(:has(input:placeholder-shown,textarea:placeholder-shown))`. So while an
  `input` or a `textarea` shows a placeholder and has no focus, the span stays transparent and
  the placeholder is what is read. A `select` never matches `:placeholder-shown`, so its span is
  at the edge at all times. An input with no `placeholder` attribute never matches it either.
- `.floating-label:has(:disabled,[disabled])>span{opacity:0}`. A disabled input's floating label
  is never shown, whatever its value. This is the rule FR-007 answers.
- `.floating-label:has(.input-xs)` to `.floating-label:has(.input-xl)` set the span's font size
  and position, and the same rules exist for `select-*` and `textarea-*`. The label's text
  therefore follows the size of all three.

daisyUI's documented markup is a `<label class="floating-label">` holding a `<span>` and the
input, in that order. A label that contains its input names it, and the pack also writes `for`,
as it does on every label.

## Where a floating label is stated, and the frame that draws it

From 011: its answer to the planning note on the frame's `show_labels`, then R3 and R4.

- **"The frame draws the ordinary label from `drawn.show_labels`, and `InlineField` already
  offers the label as a placeholder. FR-005 and FR-006 probably reuse both."** Adopted in part.
  The placeholder rule is reused as it stands: `FieldInput.requires_placeholder` gains a second
  case. `show_labels` is not reused to hide the ordinary label, because it also decides whether
  the input is given an `aria-label`, and a field with a floating label has a label. The frame
  asks a new property, `drawn.is_floating` (R4).

### R3. Where a choice is stated and resolved today

- `Choice` (`mvp_forms/choices.py:323`) holds `size`, `color`, `variant` and `drawing`, each
  `INHERIT` by default. `Choice.over` merges one over another, each kind on its own.
- `FormChoices` (`choices.py:413`) holds the form's `size`, `color`, `variant`, the buttons' two
  and `fields`. `FormChoices.check` raises `InvalidChoice` for a form-wide name daisyUI lacks.
- `FieldInput.own_choice` (`templatetags/daisyui.py:181`) merges the layout's `Choice` over the
  one named for the field. `resolve_drawing` (`:197`) is the model for a kind that is not a row
  of the three tables: resolved in `__init__`, raising `InvalidChoice` with the field as target.
- `DrawnButton.resolve_modifiers` (`:639`) refuses a drawing stated around a button.
- Both drawing paths reach `FormChoices.lookup` (`choices.py:475`): the crispy tag through the
  context name `daisyui`, the filter through `form.helper`. A formset drawn stacked passes its
  helper's attributes into each form's context the same way, so a new attribute of
  `FormChoices` reaches every path with no further work.

### R4. The frame

`daisyui/field.html` and each decorating layout object's template call `daisyui_field` and
include `daisyui/frame.html`, which includes `daisyui/field_body.html` (ADR 0023).

- The frame draws the ordinary label when `field.label and drawn.show_labels and not
  drawn.is_single_checkbox` (`frame.html:14`).
- `field_body.html` already has three shapes for the input: a single checkbox in its label, an
  input inside the attached-text wrapper, and the bare input. A floating label is a fourth.
- `FieldInput.requires_placeholder` (`daisyui.py:517`) offers the label's plain text as the
  placeholder of an unlabelled input or textarea, unless the widget has one.
- `FieldInput.requires_aria_label` names the input when `show_labels` is off.
- A field is disabled for one of three reasons: the form field's `disabled`, which Django writes
  as the attribute; the `disabled` option `UneditableField` passes; or `disabled` in the
  widget's own attributes.
