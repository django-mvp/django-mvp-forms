# FS-004 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/004-field-decorating-layout-objects/decisions.md (the opening, the reading of the issue, D1, D3, D5, D7, D9, D11, D12, D15, D16, D18 to D20, D22 and D23; the reading of the issue, D7, D11, D12, D19 and D20 are also FS-011's, and D16 FS-002's; D2, D4, D6, D8, D13, D14 and D21 are FS-011's, and D10 and D17 FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/004-field-decorating-layout-objects/spec.md (Clarifications, the questions on the uneditable field and the inline field; the other three are FS-011's)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 004 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 004 (the layout objects that decorate a field). Its sections on attached text and the field with buttons (research R2, R3 and R9; decisions D2, D4, D6, D8, D13, D14 and D21, and the clarifications on escaping attached text, on the buttons of a field with buttons and on `input_size`) are in FS-011 (joined fields, and text or buttons attached to one field), where those layout objects are now deprecated. Its sections about the demo project alone (decisions D10 and D17) are in FS-028 (the demo project and its documentation pages). Within these sections FS-001, FS-002, FS-003 and FS-005 name the specifications that are now FS-001 (the template pack: the field frame), FS-002 (Django's own fields drawn as daisyUI), FS-003 (arranging a form, its buttons included) and FS-005 (tabs, accordion, modal and alert). Numbers such as #5, #8 and #21 are this repository's issues and pull requests.

## The reading of the request, and how the layout objects are drawn

From 004. The reading of issue #8 this specification was written from, the assumptions made where the issue
is silent, and the reasoning too long to put in `spec.md`. Nobody was asked while it was written,
so every entry is a choice the maintainer can overrule on the pull request.

### The reading of the issue

Issue #8 asks for a layout to be able to change how one field is presented. django-crispy-forms
ships nine layout objects that do that: `PrependedText`, `AppendedText`, `PrependedAppendedText`,
`InlineCheckboxes`, `InlineRadios`, `FieldWithButtons`, `UneditableField`, `InlineField` and
`MultiWidgetField`. The feature is the pack drawing each of them as daisyUI markup for a developer
who places them in a `Layout`. The field keeps its label, required marker, help text and errors,
tied to the input, and the form submits what it would have submitted anyway. Each of the six kinds
of decoration gets a demo page, and the nine are listed in the README's public surface.

It serves G2, because these are layout objects django-crispy-forms ships and G2 names prepended
and appended text outright, and G3, because every one of them rearranges a label, a help text or
an error and could break the tie to the input while doing so.

The inputs belong to #5 and #6, the buttons to #7, and size, colour and variant to #11. Tabs,
accordion, modal and alert are #9. Joined inputs in general and floating labels are roadmap
item R7.

### D1. The nine layout objects are django-crispy-forms' own classes

**Chosen:** a layout imports these classes from django-crispy-forms and the pack supplies only how
they are drawn (FR-023).

**Rejected:** shipping our own classes with the same names. That gives a developer two imports for
one thing and makes every django-crispy-forms release a compatibility question. The constitution
(Article III) asks for no wrapper without a second use, and Article XIV asks the pack to match
documented django-crispy-forms behaviour.

**ADR:** none. It follows from Articles III and XIV, and whether the pack ships any class of its
own is decided where the first one is needed, not here.

### D12. A layout object decorates a field through options on the tag that draws it

**Chosen:** each of the six templates django-crispy-forms asks for is two lines: it calls
`daisyui_field` with an option naming the decoration, then includes the one frame. `FieldInput`
and the frame's body draw the decoration (plan, *One frame, told how the field is decorated*).

**Rejected:** a frame per layout object. Six copies of the label, required marker, help text and
error handling would drift, and ADR 0006 exists to prevent that.

**Rejected:** template inheritance with a block for the input. A value set by a tag inside a
block is gone when the block ends, so a child template could not say how the input is drawn.

**ADR:** docs/adr/0023-a-layout-object-decorates-a-field-through-the-tag.md

### D7. A layout object on a field it does not suit still draws the field

**Chosen:** prepended text on a checkbox, inline radios on a field with no choices, and similar
mismatches draw a usable field and never drop it (FR-025). What the decoration looks like in
those cases is deliberately not promised.

**Rejected:** raising an error. django-crispy-forms does not, and a layout that works with another
pack would fail here for a reason the developer cannot see in the documentation.

**Rejected:** specifying the result for each mismatch. There are many, none is a case anyone asks
for, and each would become a test that only records a choice.

**ADR:** none. It is local to this feature.

### D19. The crispy filter does not draw a layout, so the spec's edge case was wrong

The specification's last edge case said the crispy tag and the crispy filter draw these layout
objects the same way. They cannot. `{{ form|crispy }}` in django-crispy-forms 2.7 renders the
form's fields one by one and never reads the helper's layout
(`crispy_forms/templatetags/crispy_forms_filters.py:48-61`), so no layout object of any kind is
drawn through it. The review of the plan found this before any code was written (DR-001).

**Chosen:** the edge case in `spec.md` is reworded to say what happens, with a dated note, and
the test that would have compared the two is dropped from the change that built attached text. No requirement or acceptance
scenario changes. No approval was asked for before the build on this feature, so the amendment is recorded here and
reported with the pull request.

**ADR:** none. It corrects one sentence of this specification.

### D11. No sketch before the build

**Chosen:** the feature is built without a prototype stage. Every decoration is drawn from stock
daisyUI markup, the README says stock markup wins over custom styling, and the only new pages are
demo pages that nobody outside the project sees.

**ADR:** none. It is about how this one feature is delivered.

### D18. Build order

The stories were built one at a time, six in sequence on one branch, because every story edits
the same shared files (plan, *Story order*).

**ADR:** none. It is about how this one feature is delivered.

## The uneditable field

From 004.

### Clarifications (004, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 004 files linked above.

- Q: Does an uneditable field send its value when the form is submitted? → A: No. django-crispy-forms
  documents `UneditableField` as drawing a disabled field, and a browser leaves a disabled input
  out of the submission. The pack matches that. A form that needs the value kept declares the field
  disabled in the form class, which is Django's own mechanism. See FR-015 and FR-016.

### D3. An uneditable field is drawn disabled, and its value is not submitted

**Chosen:** `UneditableField` draws the input disabled with its current value (FR-015). The
documentation says the browser leaves the value out and that a form which needs it declares the
field disabled in the form class (FR-016).

**Rejected:** drawing it read-only so the value is still submitted. django-crispy-forms documents
this layout object as rendering a disabled field, and Article XIV says to match that. Read-only
also means nothing on a select, a checkbox or a radio, so the result would differ by widget. A
value that comes back from the browser is also not a protected value: only declaring the field
disabled in the form stops a changed value being accepted, and a read-only input would suggest
otherwise.

**Rejected:** drawing the value as plain text with no input. It would leave the label tied to
nothing, and it would not be what django-crispy-forms documents.

**ADR:** none. It is the documented behaviour of one layout object.

### D23. UneditableField writes `disabled`

The plan has `UneditableField` pass `disabled` to the widget for one render (plan, *Uneditable
field*). ADR 0013 said the pack writes no attribute for the state. The review of the plan asked for the
record to be amended (DR-006).

**ADR:** docs/adr/0028-uneditable-field-writes-disabled.md

## The inline field

From 004.

### Clarifications (004, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 004 files linked above.

- Q: An inline field has no visible label. Does it still show its errors? → A: Yes. The label is
  the only thing an inline field gives up, and it stays available to assistive technology. Errors
  and help text are drawn and tied to the input as for any other field. See FR-018 and FR-019.

### D5. An inline field gives up its visible label and nothing else

**Chosen:** `InlineField` draws no visible label, keeps the label as the input's accessible name,
offers it as the placeholder when the widget has none, and still draws errors and ties help text
to the input (FR-017 to FR-019). A single checkbox keeps its label beside it (FR-020).

**Rejected:** matching the templates other packs ship, which draw no errors for an inline field.
A person would submit the form and see nothing wrong, and G3 would not hold. django-crispy-forms
does not document that omission as behaviour, so Article XIV does not bind the pack to it.

**Rejected:** using the placeholder as the only name for the input. A placeholder disappears when
the person types and is not a reliable accessible name.

**ADR:** none. It is local to one layout object and follows from G3.

## `wrapper_class`

From 004.

### D15. The frame takes `wrapper_class` from the context

**Chosen:** the tag reads `wrapper_class` and the frame writes it as a class on its outer
element (research R5). FR-024 requires it and django-crispy-forms offers no other route.

**Rejected:** honouring it only for `PrependedText`, `AppendedText` and `PrependedAppendedText`,
the three that always supply it. The other five that document it would ignore it without a word.

**ADR:** docs/adr/0024-the-frame-takes-a-wrapper-class.md

## Multi-widget fields

From 004.

### D9. How a multi-widget field draws without a layout object is not this feature's

**Chosen:** this feature adds the per-part attributes of `MultiWidgetField` and requires each part
to be drawn as the pack's input for its kind (FR-021, FR-022). Drawing a multi-widget field in a
plain form is assumed to belong to #5 and #6, which cover the widgets Django ships.

#21 settled both this and `MultiField`, the Bootstrap 3 container django-crispy-forms still
ships: a multi-widget field is drawn part by part under #5 and #6, and `MultiField` is drawn by #7.

On main, earlier features do not class or name the parts of a multi-widget field, so this
feature does, for every multi-widget field, with or without the layout object (D16).
`MultiWidgetField` draws through the ordinary field template, so the two cannot be separated.

**ADR:** none. It is a boundary between features.

### D16. The parts of a multi-widget field are classed and named on a copy

**Chosen:** a deep copy of the widget, each part given its component class after its own
classes and an `aria-label` when it has none: `Date` and `Time` for a split date and time, the
field's label otherwise (research R6).

**Rejected:** passing one class to `as_widget`. It replaces every part's own class, which is
exactly what `MultiWidgetField` exists to set.

**ADR:** docs/adr/0027-the-parts-of-a-multi-widget-field.md

### D22. A multi-widget field states no choice of its own, and its parts state theirs

**Decision:** `FieldInput` resolves no size, colour or variant for a field whose widget is a
`MultiWidget`, because it has no component. Each part resolves them for its own component when
the copy is classed, from the `choices` and `placed` the input keeps.

**Why:** resolving them for the field raised "this input has none" as soon as a `Choice` stated a
size around `MultiWidgetField`. What was asked for is that the choice reaches every part.

**Revisit if:** a multi-widget gets a component of its own, or a part's component has no
modifier for a choice the field states by name, which raises when the form is drawn.

A part of a `SplitDateTimeField` made hidden through `MultiWidgetField` cannot be drawn:
django-crispy-forms swaps in the field's hidden widget, which is itself a multi-widget, and
validation then fails inside Django. The tests use another multi-widget for a hidden part, and the
README says to hide the whole field.

**ADR:** docs/adr/0027-the-parts-of-a-multi-widget-field.md

## Review of the plan

From 004.

### D20. What the review of the plan changed

The plan was read against the specification, for security and for structure. Verdict:
approve. Applied:

- DR-001, medium: D19.
- DR-002, low: the inline arrangement is asserted by the widget template that drew it and by
  nothing else.
- DR-003, low: each of `inline`, `join`, `disabled` and `unlabelled` arrives in the change that
  gives it behaviour.
- DR-004, low: attached text and `join-item` never apply to a group, so a date drawn as three
  selects is drawn undecorated.
- DR-005, low: `uneditable-input` joins `UPSTREAM_ONLY_CLASSES` and an input drops that one name
  only. Running an input's classes through the whole set would drop a developer's own `active`
  or `error` from every input.
- DR-006, low: `UneditableField` writing `disabled` amends ADR 0013 and a sentence in the README.

**ADR:** none. It is a record of this feature's review.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **Four of the layout objects are imported from `mvp_forms.layout`, and `MultiWidgetField` is not** (D1: "a layout imports these classes from django-crispy-forms"; FR-023; the old summary: "The other five are imported from `mvp_forms.layout`, which passes them through unchanged"). `mvp_forms/layout.py` passes `InlineRadios`, `InlineCheckboxes`, `UneditableField` and `InlineField` through unchanged from `crispy_forms.bootstrap` (its `__all__`), so either import gives the same class, and the README imports them from `mvp_forms.layout` (ADR 0065). `MultiWidgetField` lives in `crispy_forms.layout`, not in `crispy_forms.bootstrap`, and `mvp_forms.layout` does not hold it, so `from mvp_forms.layout import MultiWidgetField` raises `ImportError`. The README and the demo import it from `crispy_forms.layout`. The old specification's sentence is https://github.com/django-mvp/django-mvp-forms/issues/355.
- **Four of the nine are deprecated** (the reading of the issue, D1, D7, D12, D19 and D20 count nine, and R1 calls the feature "six new templates"). `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons` are still drawn by `daisyui/layout/prepended_appended_text.html` and `daisyui/layout/field_with_buttons.html`, and `daisyui_field` warns through `mvp_forms.deprecation.retiring_layout_object` each time it draws one (ADR 0065). They are FS-011's. This feature draws the other five.
- **The parts of some multi-widgets are also joined** (R6, D16: each part is classed and named, and nothing is said about how they sit). A multi-widget drawn through Django's own multi-widget template whose visible parts are all inputs or selects is drawn by `daisyui/widgets/joined_parts.html` as one daisyUI join, each part taking `join-item` and a member's width (`FieldInput.joins_parts`, `FieldInput.decorate_part`; ADR 0063). That is FS-002's. A split date and time names a template of its own, so its parts are not joined.
- **An inline field on a select shows its label inside the select's frame** (R8: "A placeholder means something on an `input` and a `textarea` only. Other widgets get none"). Since ADR 0061, a select with no label above it, through `form_show_labels` or `InlineField`, draws its label as text inside its frame, because a select has no placeholder (`FieldInput.names_itself_inside`). It is still named by an `aria-label`. That is FS-002's rule; the README's "An inline field" section says only that a select is named by an `aria-label`.
- **A `Field` given a `wrapper_class` inside a `Join` raises** (R5: "`wrapper_class` on a plain `Field` now works too"). That holds everywhere but inside a joined group, where a member has no frame for it, and `Join.contents_of` raises `InvalidMember` (FS-011).
