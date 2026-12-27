# FS-011 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/decisions.md (the opening, D1, D6 to D10, D13 to D18, D20, D22, D23 and D25; the opening, D1, D10, D20 and D25 are also FS-010's, and D20 FS-028's for its demo findings; D2 to D5, D11, D12, D21 and D24 are FS-010's, and D19 FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/spec.md (Clarifications, the opening and the two questions on joined groups; the three on floating labels are FS-010's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/004-field-decorating-layout-objects/decisions.md (D2, D4, D6, D8, D13, D14 and D21; D21 is also FS-004's; the rest is FS-004's and FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/004-field-decorating-layout-objects/spec.md (Clarifications, the questions on escaping attached text, on the buttons of a field with buttons and on `input_size`; the other two are FS-004's)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old file it came from, named in its topic's opening line: 011 (floating labels and joined inputs) or 004 (the layout objects that decorate a field). A D-number in research.md refers to the decisions section of the same old specification and topic in [decisions.md](decisions.md). 011's sections on floating labels alone (research R1, R3 and R4; decisions D2 to D5, D11, D12, D21 and D24; three of the planning notes) are in FS-010 (floating labels); D19, about the demo project alone, is in FS-028. 004's sections on inline choices, the uneditable field, the inline field, the multi-widget field and `wrapper_class` are in FS-004 (layout objects that decorate one field), and D10 and D17 in FS-028. Within these sections FS-006 names the specification of size, colour and variant (011 and 004 called it FS-007), FS-003 the buttons a layout draws, and FS-001 and FS-002 the field frame and Django's own fields, as they do now. Numbers such as #7, #94 and #224 are this repository's issues and pull requests.

## The reading of the request

From 011. Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
maintainer was not available for questions on this feature, so every reading of the issue below
was made without him and is his to overturn when he reviews the specification.

Records under `docs/adr/` are written alongside the code they explain. Each decision says here
which record it went to, or why it has none.

### D1. The reading of the issue was confirmed without the maintainer

**Chosen:** the feature is read as two parts. First, a developer states in Python that a field is
drawn with daisyUI's floating label, once for a form or for one field, in the place where a size,
a colour and a variant are stated. The label stays tied to the input, and the required marker,
help text and errors are kept. Second, a developer names several fields in a layout to be drawn as
one daisyUI join under one label, such as a country code beside a phone number. Each joined field
stays a field of its own, with its own accessible name, help text, errors and cleaned value. Both
parts take the size, colour and variant choices of FS-006. A form that states neither is drawn as
before. The feature serves G9 and is one of two slices of R7. Rating and range inputs are #86.

**Why:** the issue is one paragraph and the roadmap item one sentence, and neither conflicts with
this reading. Each gap it fills is recorded as its own decision below.

**ADR:** none. This is the record of how the specification was written, not a constraint on the
code.

### D10. No sketch before the build

**Chosen:** the feature is built without a prototype stage.

**Why:** both parts are stock daisyUI components placed in a form by a statement in Python. The
only pages added are demo pages that list states, which follow the pattern of the existing ones.

**ADR:** none. It decides how the feature was built, and nothing in the code depends on it.

## Joining is a layout object of the package's

From 011.

### D6. Joining is a layout object the package defines

**Chosen:** several fields are joined by naming them together in the form's layout (FR-012). The
specification does not name the class.

**Rejected:**

- An argument on the existing per-field statement. Joining is a statement about several fields at
  once, in an order, with a label of its own. ADR 0019 reserved that statement for one field or
  one button.
- Reusing a layout object django-crispy-forms ships. `MultiField` is already drawn as a fieldset
  of whole fields, each in its own frame, and `Div` with a class of `join` would put every field's
  frame, label and errors inside the join. `FieldWithButtons` takes one field. None of them can
  mean "these inputs, joined" without changing what it draws today.
- A widget. A `MultiWidget` joins the parts of one field. The issue asks to join several fields,
  each validated and cleaned on its own.

**Why defensible:** the request cannot be met without something in the layout that names several
fields. Stating it there keeps it out of the form class and beside the other arrangement
decisions.

**ADR:** docs/adr/0037-fields-are-joined-by-a-layout-object-of-the-packs.md

### D13. A member is drawn by django-crispy-forms' own `Field` with a template of the pack's

**Chosen:** `Join` builds a `Field` for each member, gives it the member template, and renders
it through `render_field`, inside the accumulated `Choice` when the member is wrapped in one.

**Rejected:**

- Signalling a member through the template context and letting `daisyui/field.html` draw it.
  The join has to keep hidden inputs out of its children, so it must draw members one by one
  and know which is which. A context flag draws them as one string.
- Calling the widget directly from `Join.render`. It would copy what `render_field` does:
  recording the field as rendered, applying a `Field`'s attributes, and reporting a name the
  form lacks.

**ADR:** docs/adr/0037-fields-are-joined-by-a-layout-object-of-the-packs.md

### D22. A group's members are a small named type

**Chosen:** `Join.members()` returns a list of `Member`, a frozen dataclass holding the field's
`name`, the `attrs` of the `Field` that held it and the `Choice` around it.

**Why:** the plan said one entry per name with the attributes and the choice. A named type reads
better than a tuple of three, and the glossary already has the term.

**ADR:** none. It is a detail of the layout object, covered by its record.

### D18. A joined group's members are checked when drawn, and the error is `InvalidMember`

**Chosen:** a new error, `InvalidMember(ValueError)`, carrying `member`: the field's name, or the
class name of a layout object the group cannot hold.

**Rejected:** reusing `InvalidChoice`. It carries a kind, a value and the names allowed, none of
which a field that cannot be joined has.

**ADR:** docs/adr/0037-fields-are-joined-by-a-layout-object-of-the-packs.md

## One label, and each member keeps the rest

From 011.

### Clarifications (011, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 011 files linked above.

Five ambiguities were found while the specification was written. The maintainer was not available to answer, so each was
resolved from the issue, the roadmap item, the goals, the constitution and the decision records.
Longer rationale is in `decisions.md`.

- **Q: When several fields are joined, whose label, help text and errors are drawn?**
  A: The group has one label, which the developer gives it. Each field keeps its own label as
  its input's name for assistive technology, and keeps its own help text and errors, drawn once
  with the group and tied to its own input. Each field is still validated and cleaned on its
  own. Recorded as FR-014 to FR-018.

### D7. One label for the group, and each member keeps the rest

**Chosen:** the group has one visible label, given by the developer, and is framed as the pack
frames any group of inputs (FR-014). Each input is named by its own field's label for assistive
technology (FR-015). Each member's help text and errors are drawn once with the group and tied to
that member's input (FR-016). The group's label carries the required marker when any member is
required (FR-017).

**Rejected:**

- Drawing every member's label above its input. The inputs are joined edge to edge, and separate
  labels above them is the row of columns the pack already draws.
- Taking the group's label from the first member. A country code and a phone number are together
  "Phone", which is neither field's label.
- One shared set of errors with no tie to an input. ADR 0005 keeps Django's ids, and Django
  writes each input's description itself. Tying every error to its own input costs nothing and
  tells a person which part is wrong.

**Why defensible:** it is what ADR 0011 and ADR 0027 already do for a group and for the parts of
a multi-widget field: one legend, and a name on each part.

**ADR:** docs/adr/0037-fields-are-joined-by-a-layout-object-of-the-packs.md

### D15. The group's label is escaped

**Chosen:** `Join(label=...)` is text and is escaped.

**Why:** ADR 0025 draws a developer's text as markup only where django-crispy-forms documents it
as markup. `Join` is this package's own, so nothing documents it that way. Escaped text can also
serve as the fieldset's `aria-label` when the helper turns labels off.

**ADR:** none. ADR 0025 already decides it.

### D17. Help text and errors move to a template of their own

**Chosen:** `daisyui/field_messages.html` draws a field's help text and error element.
`daisyui/field_body.html` includes it, and so does the joined group, once per member.

**Why:** FS-001 left them inline "until a second template needs them". The joined group is that
template, and two copies of the ids ADR 0005 fixes would drift.

**ADR:** none. ADR 0029 already makes every template public, and the README's list records it.

## What a group holds

From 011. D21, on ratings and ranges, which a group cannot hold, is in FS-010's decisions.md.

### Clarifications (011, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 011 files linked above.

- **Q: What may a joined group hold?**
  A: Fields the pack draws as a daisyUI input or select, and buttons. Anything else named in it,
  such as a checkbox, a textarea or another layout object that draws a frame of its own, raises an
  error naming it. The maintainer settled the buttons under #94, so that daisyUI's own lead example
  of a join, a select, a text input and a button in one piece, can be drawn. Recorded as FR-013,
  FR-021 and FR-030 to FR-033.

### D8. A joined group holds inputs and selects, and no buttons

**Chosen:** a member is a field the pack draws as a daisyUI input or select (FR-013). Anything
else raises (FR-021). Buttons are not accepted.

**Why:** these are the two kinds ADR 0026 already joins. A textarea, a file input, a checkbox and
a group of options are not shown joined in daisyUI's documentation. Raising, where
`PrependedText` draws the field undecorated, is deliberate: a decoration on one field can be
dropped and leave a usable field, and a group whose member cannot be joined has no sensible
drawing left.

Buttons are left out because the issue asks to join fields, and `FieldWithButtons` exists for a
field with buttons. A group of fields ending in a button is a likely later ask, and daisyUI's own
first example of a join is one. It is filed as #94 for the maintainer.

**ADR:** none. It is a boundary of this feature.

## Where the group's attributes go, widths and sizes

From 011.

### D14. The developer's id, class and attributes go on the join element

**Chosen:** on the `<div class="join">`, and not on the fieldset around it.

**Why:** `join-vertical` only works on the element that carries `join`, and the spec's
assumptions say that is how a developer stacks a group. `FieldWithButtons` already puts them
there (ADR 0026).

**ADR:** docs/adr/0037-fields-are-joined-by-a-layout-object-of-the-packs.md

### D16. An input member fills the group and a select member is as wide as its options

**Chosen:** a member drawn as an input takes `flex-1` and one drawn as a select takes `w-auto`,
in place of `w-full`. A width the developer wrote on the member is kept and the pack adds
neither. `w-auto` is added to the class test by name.

**Why:** research R6. Equal shares is what a `Row` of columns already gives.

**Revisit if:** #16 or #18 rules on which layout utilities the pack may write.

**ADR:** docs/adr/0037-fields-are-joined-by-a-layout-object-of-the-packs.md

### D9. Sizes inside a joined group follow FS-006, and one size is not enforced

**Chosen:** each member takes the choices in force for it under FS-006 (FR-023). A size stated
for the form or around the group reaches every member. A member's own size still wins for that
member.

**Rejected:** forcing one size on a group, or raising when members differ. ADR 0026 says a joined
group takes one size, and #15 is open on exactly how far that goes for attached text and buttons.
This specification is told not to settle #15, so it keeps FS-006's order and names the issue.

**ADR:** none. It follows FS-006 as built.

## Review of the plan and of the code

From 011.

### D20. The findings of the review of the plan, and what was done with each

One review, from three angles, verdict approve. Nothing was critical or high.

- **DR-001 (medium):** the templates of the joined group were added one change before a state drew
  them, which the replacement check refuses. The state moves to the change that adds the
  templates.
- **DR-002 (medium):** a name the form lacks would have raised out of the joined group where
  django-crispy-forms only logs it. The plan leaves such a name to django-crispy-forms and a
  test covers it.
- **DR-003 (low):** the research said daisyUI sizes a floating label's text for inputs only. It
  sizes it for selects and textareas too, so the README says nothing about a limit.
- **DR-004 (low):** the demo shows a read-only member as well as a disabled and a hidden one.
- **DR-005 (low):** the demo shows a joined group at every colour and in the variant.
- **DR-006 (low):** a field disabled only by a disabled fieldset around it is not detected. The
  tag cannot see the layout around a field. The README says to undo the floating label there.

Watch items carried into the build: a textarea inside `PrependedText` has no attached text and
so floats; the README's example of a joined group matches the one the test draws; the docstrings
say which `join` and which `label` they mean; the pull request pastes the command and result of the
comparison for SC-003.

**ADR:** none. It records a review, and each remedy is in the plan or the tasks.

### D25. The code review's findings, and what was done with each

One review, verdict approve. Nothing was critical, high or medium. All six low findings were
remedied.

- **RV-001:** a group's label marked safe was written unescaped into the fieldset's `aria-label`
  when labels are off. `Join.label_text` gives the label as plain text, as `FieldInput.label_text`
  does for a field, and the template writes that.
- **RV-002:** a widget attribute `disabled=""` was not seen as disabling the field. The pack now
  follows Django's own rule: an attribute is written unless its value is `False`.
- **RV-003:** nothing held the legend's required marker to "any member". A test now draws a
  group whose required member is not the first.
- **RV-004:** the README said the error for a floating label on a field with joined buttons names
  the field. Stated around the `FieldWithButtons` it names the first button, and the README says
  so.
- **RV-005:** a `Field` with a `wrapper_class` or a `template` was accepted in a group and the
  option dropped without notice. It now raises `InvalidMember`, as SC-008 asks.
- **RV-006:** the group copied the kinds of a `Choice` by hand. It now uses `Choice.over`, so a
  kind added later reaches members.

**ADR:** none. Each remedy is in the code, the tests or the README.

### D23. One import line changed in the suite's shared forms

**Chosen:** `tests/forms.py` imports `Field` beside `Layout`, for the joined forms the suite now
draws. No existing form and no existing assertion changed.

**ADR:** none. Local to the tests.

## Attached text and a field with buttons, now deprecated

From 004. These record how `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons` were specified and built. They are still drawn that way, with a deprecation warning, and a `Join` of one field replaces them.

### Clarifications (004, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 004 files linked above.

- Q: Is the text given to `PrependedText` and `AppendedText` escaped? → A: No. It is written by the
  developer in the layout, and django-crispy-forms documents that it may be markup, an icon for
  example. The pack draws it as given. Everything that comes from the form or from a person
  using it is escaped as usual. See FR-007 and FR-008.

- Q: Which feature draws the buttons in a field with buttons? → A: FS-003 (#7). This feature
  attaches whatever button layout objects the pack draws and does not define any. That makes #7 a
  dependency alongside #6. See FR-012.

- Q: `PrependedText` and `FieldWithButtons` accept an `input_size` argument holding another pack's
  class name. What does it do here? → A: Nothing is promised. The field is drawn and no error is
  raised. Choosing a size is FS-006 (#11). See FR-027.

### D2. Buttons attached to a field are drawn by FS-003, which makes #7 a dependency

**Chosen:** `FieldWithButtons` attaches whatever button layout objects the pack already draws
(FR-012). The issue's footer names only #6 as a dependency. #7 has to be added to it, because a
field with buttons cannot be shown or tested without a button.

**Rejected:** drawing `StrictButton` in this feature so that it needs only #6. Buttons are #7's
subject, and two features drawing buttons would disagree as soon as #11 gives buttons a size and a
colour.

#7 draws `StrictButton` along with the other buttons, which was settled in #21.

**ADR:** none. It is a boundary between two features, and nothing later inherits it.

### D4. Prepended and appended text is drawn as markup

**Chosen:** the text a developer passes to `PrependedText`, `AppendedText` and
`PrependedAppendedText` is drawn as given, markup included (FR-007). The documentation warns that
it must not be built from untrusted input (FR-008). Everything that comes from the form or from
submitted data is still escaped (FR-026).

**Rejected:** escaping it. django-crispy-forms documents that the text "can be HTML like", and an
icon in front of an input is the commonest use after a currency sign. Escaping would break that
and every layout written from its documentation. The text is written in Python by the developer,
in the same place they would write an `HTML` layout object, so it is on the trusted side of the
boundary in Article V.

**ADR:** docs/adr/0025-text-a-developer-writes-in-a-layout-is-drawn-as-markup.md

### D6. Attached text is tied to the input for assistive technology

**Chosen:** the prepended or appended text is announced with the field (FR-004). A currency sign
or a unit changes what the value means, so someone who cannot see it needs to hear it.

**Rejected:** leaving it as decoration. Other packs do, and a screen reader then reads an amount
field with no currency.

**ADR:** none. It is local to these three layout objects.

### D13. Attached text is daisyUI's label inside an input, and the wrapper is a label element

**Chosen:** the wrapper carries the component class, the width and the error modifier, and the
input inside is drawn bare. The wrapper is a `<label>`, so the text is part of the input's name
(research R2).

**Rejected:** `aria-describedby` with an id per text, and `join` with a separate element.
Reasons in research R2.

**ADR:** docs/adr/0026-attached-text-and-joined-buttons.md

### D14. Buttons joined to a field are left as they were drawn

**Chosen:** the pack puts `join` on the group and `join-item` on the input. The buttons are the
string django-crispy-forms already drew (research R3). daisyUI squares a button's joined corners
from the container alone.

**Rejected:** drawing each button again from a copy with `join-item`. A second render evaluates
already-rendered text as a template.

**ADR:** docs/adr/0026-attached-text-and-joined-buttons.md

### D8. `input_size` is accepted and means nothing yet

**Chosen:** `PrependedAppendedText` and `FieldWithButtons` accept `input_size`, as their
signatures in django-crispy-forms require, and this feature gives it no effect (FR-027).

**Rejected:** mapping it to a daisyUI size here. The argument holds another pack's class name, and
size chosen from Python is #11's subject. Whether attached text and buttons follow a field's size
is already raised in #15.

**ADR:** none. It defers to #11.

### D21. Attached text and attached buttons take the size of the field they are joined to

Issue #15 asked whether they should. The working answer, given on the maintainer's behalf while
this was being built: yes, so that a joined group reads as one control.

**Chosen:** the attached-text wrapper carries the field's size, colour and variant, and the
input inside it carries none. A button joined to a field takes the size stated for the form and
the size of a `Choice` around the `FieldWithButtons`. The parts of a multi-widget field each
take the choices for their own kind.

A size stated for one field by name reaches the input and not its buttons. django-crispy-forms
draws the buttons before the field, with nothing that says which field they belong to, and
drawing them again is ruled out (D14). The README says to state the size with `Choice` around
the `FieldWithButtons`, or for the form.

`input_size` still does nothing. It holds another pack's class name (D8).

**ADR:** docs/adr/0026-attached-text-and-joined-buttons.md

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **A group holds buttons** (011's Clarification on what a group may hold, as first written, and D8: "Buttons are not accepted"; ADR 0037's "Revisit if"). The maintainer settled #94: a `Join` holds a `StrictButton`, `Submit`, `Button` or `Reset` anywhere among its fields, alone or in a `Choice`, drawn by `render_field` with `daisyui_join` in the context so that `daisyui_button` adds `join-item` (`GroupButton`, `Join.draw`, `DrawnButton`; ADR 0059). A `Hidden` still raises. The clarification in 011's spec.md was amended to say so; D8 was not.
- **A group holds text** (D6, D13, D18, R5: a group holds names, `Field` and `Choice`). Since #221, an `HTML` in a group is drawn in its place as `<span class="input join-item w-auto">` with an input's size, colour and variant (`GroupText`, `daisyui/layout/join_text.html`; ADR 0064). `InvalidMember`'s message names buttons and `HTML` among what a group holds.
- **A group of one field is not a fieldset** (D7, D14 and D15 describe the group as framed with a `<fieldset>` and a `<legend>`, and ADR 0037 says so). Since #224, a `Join` whose one visible member is a field is drawn in that field's frame, `<div class="fieldset" id="div_<id>">`, with a `<label>` for its input, the join, and the field's help text and errors; the label is the group's `label`, which also becomes the input's `aria-label` unless the developer wrote one, or else the field's own (`daisyui/layout/join.html`, the `lone` branch; ADR 0065). The glossary in `CONTEXT.md` still says a joined group sits "in one fieldset whose legend is the group's label".
- **Attached text and `FieldWithButtons` are deprecated, and still drawn** (004's clarifications, D2, D4, D6, D8, D13, D14 and D21, and research R2, R3 and R9 describe them as current). `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons` are drawn exactly as those sections say, by `daisyui/layout/prepended_appended_text.html` and `daisyui/layout/field_with_buttons.html`, and `daisyui_field` calls `mvp_forms.deprecation.retiring_layout_object` each time, which raises a `DeprecationWarning` naming the `Join` in `RETIRING` that replaces it (ADR 0065). The warning says the pack stops drawing them "in the next minor version"; they were deprecated in 0.8.0 and are still drawn in 0.12.0 (https://github.com/django-mvp/django-mvp-forms/issues/336). They are imported from `crispy_forms.bootstrap`; `mvp_forms.layout` does not pass them through.
- **A `Join` attaches text beside the input, not inside its wrapper** (004 R2, D6, D13: the text is "part of the input's accessible name"). In a `Join` of one field the text is an item of the join next to the input, so it is not part of the input's name; the README says to put a unit in the field's label when it has to be announced. ADR 0065 records the loss and names it in "Revisit if".
- **A button joined by `Join` takes `join-item`; one joined by `FieldWithButtons` does not** (004 R3, D14). `FieldWithButtons` still leaves its buttons as django-crispy-forms drew them, with `join-item` on the input only. A `Join` draws each button itself and adds `join-item` after the classes of its choices (ADR 0059).
- **Search and telephone inputs can be joined** (011's edge case and the research's open questions leave them to #70). Since #167 (2026-10-11), `FieldInput.components` draws `forms.SearchInput`, `forms.TelInput` and `forms.ColorInput` as `input`, so `FieldInput.can_join` accepts them.
- **Messages under a group of several fields do not name their member.** Each member's help text and errors are drawn one after another under the join by `daisyui/field_messages.html`, tied to their own input by Django's ids, as D7 and D17 decided; on the page a sighted person cannot tell which box an error belongs to (https://github.com/django-mvp/django-mvp-forms/issues/346).
- **The join element is written three times** (R2: "The pack already draws one join"). `<div … class="join w-full …">` is written in `daisyui/field_body.html` for `FieldWithButtons` and twice in `daisyui/layout/join.html` (https://github.com/django-mvp/django-mvp-forms/issues/348).
- **ADR 0037 and ADR 0059 carry no "amended by" line** for ADR 0059 and ADR 0064, which amend them, and ADR 0064 none for ADR 0065; ADR 0026 does not say that ADR 0065 deprecates what it records (https://github.com/django-mvp/django-mvp-forms/issues/355). Two ADRs are numbered 0059; the one this feature cites is `docs/adr/0059-a-joined-group-holds-buttons-drawn-as-items-of-the-join.md`.
