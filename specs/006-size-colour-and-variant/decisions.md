# FS-006 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/007-size-colour-variant/decisions.md (all of it; D20 is also FS-028's for its demo finding DR-007)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/007-size-colour-variant/spec.md (Clarifications, every question)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 007 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 007 (size, colour and variant chosen from Python). It has no section about the demo project alone; the demo finding DR-007 in D20 is also FS-028's (the demo project and its documentation pages). Within these sections FS-001, FS-002 and FS-003 name the specifications that are now FS-001 (the template pack), FS-002 (Django's own fields drawn as daisyUI) and FS-003 (arranging a form), FS-004 names the layout objects that decorate one field, and FS-007 names the formsets, which the old text called FS-006. Numbers such as #8, #11 and #15 are this repository's issues and pull requests. The reasoning for stating a drawing through `Choice` is in FS-008's [decisions.md](../008-checkbox-toggle-and-switch/decisions.md) (its D10, D11, D15 and D19) and [research.md](../008-checkbox-toggle-and-switch/research.md) (its R2 and R5), and for a floating label in FS-010's.

## The reading of the request

From 007. Decisions taken while the specification was written, with the reasoning that is too long to
carry in `spec.md`. Each was settled without a question to the maintainer and is open to veto on
the specification's pull request.

Decisions marked *record candidate* meet the bar in `docs/adr/README.md` (durable, architectural,
non-obvious). They are written up under `docs/adr/` when the feature is built, so the record lands
with the code it explains.

## Size for inputs and buttons, colour and variant for each

From 007.

### Clarifications (007, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 007 files linked above.

- Q: Does one statement of colour or variant for the form apply to its buttons as well as its inputs? → A: No. Size is stated once and reaches both. Colour and variant are stated for the inputs and, separately, for the buttons, because a form with ghost inputs seldom wants ghost buttons and the two do not share the same variants.

### D1. Size is stated once for the form. Colour and variant are stated for inputs and for buttons separately

**What was ambiguous.** The request says a form's "inputs and buttons are small, or ghost, or a
given colour". Read literally, one statement of colour or variant would reach both.

**Chosen.** One size covers inputs and buttons. Colour and variant are held twice: once for the
form's inputs, once for its buttons.

**Why.** Size is the one choice that always wants to match across a form. Colour and variant do
not: a form with ghost inputs rarely wants ghost buttons, and a submit and a reset button drawn in
the same colour as every input says nothing about which is which. The variants also differ.
daisyUI gives inputs one (ghost) and buttons several, so a single statement could only ever name
the ones they share. The roadmap's wording for R5, "the same choices for buttons", reads as the
same three kinds of choice, which this keeps.

**Revisit if.** Real forms turn out to state the same colour and variant for both nearly every
time.

**ADR:** docs/adr/0021-size-is-shared-colour-and-variant-are-held-twice.md

### D16. The keyword is `color`

**Chosen.** `color`, `button_color`. The prose of the documentation says colour.

**Why.** FR-005 has the developer write daisyUI's names, and daisyUI's documentation, like CSS
and the rest of the Python the developer writes, spells it `color`.

**ADR:** docs/adr/0020-choices-are-daisyuis-names-from-a-closed-table.md

### D19. A button given a colour drops the default `btn-primary`

**Chosen.** When a colour resolves for a `Submit`, the `btn-primary` django-crispy-forms writes by
default is left out. One the developer passed as `css_class` is kept. With no colour resolved
nothing changes.

**Why.** The same reasoning as D14: two colour modifiers on one element leave the result to the
order of daisyUI's rules.

**ADR:** docs/adr/0021-size-is-shared-colour-and-variant-are-held-twice.md

## Where a choice is stated

From 007.

### Clarifications (007, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 007 files linked above.

- Q: Does singling out one field require the form to have a layout? → A: No. A form drawn without a layout can still state a choice for one field, and a form with a layout can state it where the field is placed.

### D5. The choice works under the crispy filter as well as the crispy tag, and with or without a layout

**What was ambiguous.** The request does not say where the choice is written. The obvious home for
a per-form statement in django-crispy-forms is the form's helper, which the crispy filter does not
use the way the tag does. The obvious home for a per-field statement is the field's entry in a
layout, which a form without a layout does not have.

**Chosen.** The specification fixes the outcome and leaves the mechanism to planning: a form-wide
choice takes effect under both the filter and the tag (FR-007), and one field can be singled out
without listing the others (FR-012).

**Why.** R1 promises both ways of drawing a form. A statement that silently did nothing under one
of them would be a trap. A layout that exists only to single out one field would have to name
every other field too, which is the repetition this feature is meant to remove.

**Left to planning.** Where each statement is written and what it is called. It has to be
reachable by the pack's plain Django templates and must not need django-mvp.

**ADR:** docs/adr/0019-a-choice-is-stated-on-the-helper-and-by-one-layout-object.md

### D11. The form's choices are one attribute on its helper, `helper.daisyui`

**What was open.** D5 left where the form-wide statement is written to planning.

**Chosen.** `helper.daisyui = FormChoices(...)`. Under the crispy tag the value reaches every
template through the context, because django-crispy-forms passes a helper's own attributes into
it. Under the crispy filter, which never reads a helper, the pack reads `field.form.helper`. The
statement is set on the helper instance, because django-crispy-forms passes instance attributes
into the context and not class attributes.

**Why.** A button in a layout is drawn before the form is in the context, so an attribute on the
form cannot reach it. The helper's attributes can. One constructor refuses a keyword it does not
know, where a plain attribute per choice (`helper.size`) would let a misspelt name do nothing.
Research R2 has the options weighed.

**Revisit if.** django-crispy-forms stops passing a helper's own attributes into the context.

**ADR:** docs/adr/0019-a-choice-is-stated-on-the-helper-and-by-one-layout-object.md

### D12. One layout object, `Choice`, states a choice for what it holds

**What was open.** How one field or one button states its own choice. ADR 0008 says the package
defines no layout classes and names this feature as the reason to look again.

**Chosen.** `Choice("search", size="lg")` and `Choice(Submit("save", "Save"), color="accent")`.
It places itself in the context while it renders what it holds. Holding nothing, the same class
is the value in `FormChoices(fields={"search": Choice(size="lg")})`, which is how a form drawn
without a layout singles out one field.

**Why.** `Field` and the button classes turn every keyword argument into an HTML attribute, so
they cannot carry it. Subclassing each would add five names that shadow upstream ones, which is
what ADR 0008 ruled out. One wrapper adds one name and leaves every upstream object as documented.

**Revisit if.** django-crispy-forms gives layout objects a way to carry arguments a template
pack can read.

**ADR:** docs/adr/0019-a-choice-is-stated-on-the-helper-and-by-one-layout-object.md

### D18. A `Choice` applies to everything inside it, and an inner one wins

**Chosen.** A `Choice` may hold several fields, buttons or containers. A `Choice` inside another
is merged over it, each of the three kinds separately. One `color` on a `Choice` is the input's
colour for a field inside it and the button's for a button inside it.

**Why.** It falls out of placing the choice in the context, and refusing it would take code.

**ADR:** docs/adr/0019-a-choice-is-stated-on-the-helper-and-by-one-layout-object.md

### D6. A field can undo the form's choice

**What was ambiguous.** "Override" could mean only "pick a different value".

**Chosen.** A field can also ask for the pack's ordinary drawing for one of the three choices
(FR-011).

**Why.** Colour and variant have no value that means "none" in daisyUI's names, so without this a
form-wide colour could never be switched off for one field.

**ADR:** none — one argument's meaning, recorded with D13

### D13. `None` on a field means the pack's ordinary drawing

**Chosen.** An argument of `Choice` that is left out inherits. `None` asks for no modifier
(FR-011). The default is a module constant, `INHERIT`, that a developer never has to write.

**Why.** `color=None` reads as "no colour", and Python needs some default that is not `None` to
tell the two apart.

**ADR:** none — one argument's meaning, documented in the README and on the class

### D8. No project-wide default

**Chosen.** Out of scope. A choice is per form and per field, as G4 says.

**Why.** Nothing in the request or the roadmap asks for it, and a host project can already share
one statement across its forms in ordinary Python. It can be added later without changing anything
specified here.

**ADR:** none — out of scope, nothing was built

## Names, mistakes and what is passed over

From 007.

### Clarifications (007, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 007 files linked above.

- Q: What happens when a choice has no meaning for one kind of input, such as a ghost variant on a checkbox? → A: That input is drawn without it and nothing is reported. A choice for the whole form has to be usable on a form that mixes kinds of input.
- Q: What happens when the developer writes a name daisyUI does not have? → A: It is refused with an error that names the choices allowed. Nothing is drawn with a class that does nothing.

### D2. The names are daisyUI's own, and the set is closed

**What was ambiguous.** Whether the developer writes the pack's own words (`small`, `large`) or
daisyUI's (`sm`, `lg`), and whether a name the pack does not know is passed through as a class.

**Chosen.** daisyUI's names, unchanged. A name outside daisyUI's set is refused with an error that
lists the allowed ones (FR-005, FR-020).

**Why.** The pack is limited to daisyUI's standard classes and modifiers so that a host page
loading the full CDN build needs no build step. Passing an unknown name through would emit a class
the build does not define, and the form would look unchanged with no error anywhere. A closed set
also means every class the pack can emit is known ahead of time, which is what a host project with
its own stylesheet build needs in order to include them. Using daisyUI's names means the
developer learns nothing new and the documentation they already read applies.

**Revisit if.** Host projects with custom daisyUI colours need to name them from Python.

**ADR:** docs/adr/0020-choices-are-daisyuis-names-from-a-closed-table.md

### D3. A form-wide choice that does not apply to a kind of input is passed over. The same choice on one field is an error

**What was ambiguous.** What to do with, say, a ghost variant on a form that includes a checkbox,
which has no ghost variant.

**Chosen.** Stated for the form: inputs of that kind are drawn without it and nothing is reported
(FR-021). Stated on that one field: an error (FR-022).

**Why.** A form-wide choice has to work on a form with mixed kinds of input, or it is useless on
most real forms. A choice made for one named field that can never apply is a mistake by the
developer, and the same reasoning as D2 says it should be loud.

**ADR:** docs/adr/0020-choices-are-daisyuis-names-from-a-closed-table.md

### D15. A mistake is reported when the form is drawn, as `InvalidChoice`

**Chosen.** Names are checked where they are resolved, which is the one place that knows the
field or the button. The error is `InvalidChoice`, a `ValueError` carrying `kind`, `value`,
`allowed` and `target`. `FieldInput` and `DrawnButton` resolve in `__init__`.

**Why.** A `Choice` in the by-name mapping is built before it knows its field, so a constructor
cannot name it (FR-020). Django's `{% if %}` swallows an exception raised inside `and`, `or` and
`not`, so the check must not wait for a property the frame reads (research R6).

**ADR:** docs/adr/0020-choices-are-daisyuis-names-from-a-closed-table.md

### D21. The form's own statement is checked as soon as it is found

**Chosen.** `FormChoices.lookup` checks the five form-wide names before it returns the statement.
A field's or a button's own choice is still checked where it is resolved (D15).

**Why.** The crispy filter draws no button, so a misspelt `button_color` was never resolved and
never reported under it. FR-020 asks for the report whichever way the form is drawn.

**ADR:** docs/adr/0020-choices-are-daisyuis-names-from-a-closed-table.md

## A field in error, and what the choices leave alone

From 007.

### Clarifications (007, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 007 files linked above.

- Q: Does a field with errors keep the colour chosen for it? → A: The field stays marked as in error. A chosen colour never hides that.

### D4. An invalid field stays marked as in error whatever colour is chosen

**What was ambiguous.** daisyUI marks an invalid input with its error colour. A colour chosen for
the form or the field competes with that.

**Chosen.** The error marking stays (FR-018). How the two are combined in the markup is for
planning.

**Why.** G3 is Essential and is about a person being able to tell which field is wrong. A
decorative colour must never remove that.

**ADR:** docs/adr/0021-size-is-shared-colour-and-variant-are-held-twice.md

### D14. A field drawn as in error does not get the chosen colour

**Chosen.** The error modifier is written and the colour modifier is not. Size and variant still
apply. With errors off the field takes its colour.

**Why.** Both classes set the same property, and which wins depends on the order of the rules in
daisyUI's stylesheet. FR-018 should not rest on that (research R5).

**ADR:** docs/adr/0021-size-is-shared-colour-and-variant-are-held-twice.md

### D7. Labels, help text and error text are untouched

**Chosen.** The choices change the input and the button only (FR-019).

**Why.** daisyUI defines size, colour and variant modifiers for inputs and buttons, not for the
text around them. Anything more would mean classes of the pack's own, which the constitution's
Article XIV rules out.

**ADR:** none — a boundary of the specification, nothing to build

### D17. The removal checkbox of a file field takes the size and the colour

**Chosen.** The pack resolves the checkbox's own size and colour modifiers and names them in the
context of the copy of the widget it draws. (First built as a filter over the file input's class
string; the code review found that it also mapped classes a developer wrote by hand, which changed
a form that states nothing. See D24.)

**Why.** SC-003 leaves no visible input at the ordinary size, and only the widget's final
attributes reach the pack's widget template (research R7). The checkbox is never marked in error,
as before: a file field drawn as in error gives it the size and no colour.

**ADR:** none — local to one widget template, and follows from the rule in docs/adr/0021-size-is-shared-colour-and-variant-are-held-twice.md that a choice reaches every visible input

## Boundaries with other features

From 007.

### D9. Attached text and attached buttons are not decided here

**Chosen.** Whether text prepended or appended to an input, and buttons attached to a field,
follow the field's size is left open and tracked in
[#15](https://github.com/django-mvp/django-mvp-forms/issues/15).

**Why.** Those layout objects belong to "Layout objects that decorate a field" (#8). Neither
feature depends on the other, so whichever is built second has to settle it, and specifying it
here would be specifying a sibling's behaviour.

**ADR:** none — a sibling's boundary, tracked in issue #15

### D22. A modal's close button and an alert's dismiss control take no choice

**Chosen.** They are drawn as "Tabs, accordion, modal and alert in a layout" (#9) left them.

**Why.** The specification's buttons are the ones a developer places in a layout or adds to the
helper. These two belong to their containers, arrived on main while this feature was being built,
and were not in front of the maintainer when the specification was approved. Whether they should
follow the form's size is an open question, filed as issue #77.

**ADR:** none — a boundary with a sibling feature, tracked in an issue

## How the feature was built, and its reviews

From 007.

### D10. No sketch before the build

**Chosen.** The feature goes straight to planning with no prototype stage.

**Why.** It adds no page design of its own. The inputs and buttons are stock daisyUI, and the demo
page is a catalogue of them inside the demo project's existing page frame.

**ADR:** none — about how this feature was built, not about the code

### D20. Review of the plan, 2026-10-03

One review, from three angles: approve, with four medium and three low findings and no high or
critical one. All seven were applied to the plan and tasks before any code was written.

- DR-001 (medium): the removal checkbox would have gained `checkbox-error` on a form that states
  nothing. The filter never maps `file-input-error` (D17).
- DR-002 (medium): comparing an empty statement with none does not prove SC-005. The changes for the
  inputs and for the buttons now compare every state's markup before and after each change.
- DR-003 (medium): a `Submit` given a colour would carry two colour modifiers (D19).
- DR-004 (medium): a class attribute on a helper subclass reaches inputs and not layout buttons.
  The statement is set on the instance, and the README says so (D11).
- DR-005 (low): a page variable named `daisyui` is treated as absent; only the helper's own
  attribute raises `TypeError`.
- DR-006 (low): the `class` attribute of a `StrictButton` is matched with its leading space.
  A watch item for the change that gave the buttons their choices.
- DR-007 (low): the demo's per-size and per-colour forms hold one input and one button.

**ADR:** none — a record of the review, each decision above carries its own verdict

### D23. Import lines of two earlier test files were edited

**Chosen.** Accepted. `tests/test_pack/test_choices.py` and
`tests/test_templatetags/test_daisyui.py` gained names in their import lines when later stories
added tests to them. No assertion and no test was changed.

**ADR:** none — a record of a check, not a decision about the code

### D24. Code review, 2026-10-03

One review, for correctness and fit with the specification: approve, with two medium and three low findings.
All five were closed in this pull request.

- COR-001 (medium): a `Submit` whose `field_classes` was replaced on the instance raised a bare
  `ValueError` once a colour resolved. The default colour is now removed only when it is there.
- COR-002 (medium): the removal checkbox followed a size or colour a developer had written by hand
  on the file widget, so a form that states nothing was not drawn as before. The checkbox now
  takes only what the pack resolved: `FieldInput` resolves the checkbox's modifiers and adds them
  to the context of the copy of the widget it draws (ADR 0012's copy). The filter is gone.
- COR-003 (low): a `Choice` holding several kinds is checked against each. Kept, and the README
  now says so. A `Choice` is a statement made on each thing it holds (FR-022).
- COR-004 (low): a name in `FormChoices(fields=...)` that is no field of the form now raises
  `UnknownField`. A misspelt name on an outer `Choice` that an inner one overrides is still not
  reported, because it is never resolved.
- COR-005 (low): the README now says which helper's attribute raises `TypeError`, and that the
  statement belongs on the helper the form carries.

**ADR:** none — a record of the review

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **`Choice` states five kinds, and `FormChoices` holds more than five names** (D12, D13 and D18: size, colour and variant, "each of the three kinds separately"; ADR 0019: "the one layout object this package defines"). `Choice` in `mvp_forms/choices.py` also takes `drawing` (FS-008, then FS-009 under ADR 0030) and `label` (FS-010), and `Choice.over` merges all five, each on its own. `FormChoices` also takes `label`, and `forms` and `table` for a formset's panels (FS-007, ADR 0068). The package has a second layout object of its own, `Join` (FS-011, ADR 0037, which ADR 0019's status line names). ADR 0019 does not point to ADR 0068; https://github.com/django-mvp/django-mvp-forms/issues/355 covers the missing back-pointers.
- **The tables hold more rows, and the class lists have moved** (R4: three kinds of input, "Every one of those 100 classes is in the list", read from `tests/data/daisyui-classes.txt` (5.7.47)). `Modifiers.sizes` has 11 rows, `Modifiers.colors` 12 and `Modifiers.variants` 5, counted in `mvp_forms/choices.py`: later features added `toggle` (FS-008), `rating` and `range` (FS-009), and `choice-button` and `choice-card` (FS-015; `choice-card` has a colour row and no size row). The rating's colours (`bg-primary` and the like) and the choice widgets' (`checked:` and `has-checked:` utilities) are Tailwind utilities, not daisyUI modifiers; `TestModifierTables` in `tests/test_pack/test_independence.py` checks every class in the tables against the class lists and leaves out the names in `LAYOUT_UTILITIES`. The lists are now `tests/data/daisyui-classes-5.0.txt` and `tests/data/daisyui-classes-5.8.txt`, the two daisyUI releases the suite tests (FS-001). `checkbox-ghost`, `radio-ghost` and `toggle-ghost` are in neither.
- **A mistake can be of five kinds** (R6 and D15: an error "that carries what was stated, the names allowed and the field or button"). `InvalidChoice.kind` is `"size"`, `"color"`, `"variant"`, `"drawing"` or `"label"`. `FormChoices.check` checks the form's label as well as its five form-wide names (D21), and `FormChoices.lookup` calls it.
- **The removal checkbox is no longer reached by a filter** (R7: "a filter in the pack's tag library turns the file input's class string into the checkbox's"; R1: the template writes "a literal `class="checkbox"`"). As D17 and D24 record, `FieldInput.removal_modifiers` resolves the checkbox's size and colour and `FieldInput.file_context` hands them to `daisyui/widgets/clearable_file_input.html` as `removal_class`, written after `checkbox`.
- **A modal's close button and an alert's dismiss control take the form's size** (D22: "They are drawn as … #9 left them"). Issue #77 was answered and closed: ADR 0039 has them take the size stated for the form, or by a `Choice` around the container, and no colour or variant. `Choice.render` writes its size on a waiting close button with `write_size` (`SIZE_PLACEHOLDER`), and `daisyui_sized` and `daisyui_button_size` (`mvp_forms/templatetags/daisyui.py`) write the form's. That is FS-005's.
- **Attached text and attached buttons follow the field's size** (D9: "left open and tracked in #15"). Issue #15 was answered and closed: ADR 0026 settles it, and `FieldWithButtons` and `Join` are FS-011's.
- **The parts of a split date and time take the choices** (R8: "`SplitDateTimeWidget` is drawn without a class … a form-wide choice passes over it and a choice stated on it alone is an error"). Each part of a multi-widget is drawn as the daisyUI component of its own kind and resolves the form's and the field's choices for that component (`FieldInput.decorate_part`), so a split date and time's two parts take them as inputs (FS-004).
- **A button added to the helper that draws itself is drawn by its own `render`** (R1: buttons added to a helper "are drawn by `daisyui/inputs.html` with the same two templates"). `daisyui/inputs.html` draws a `Submit`, `Reset` or `Button` through `layout/baseinput.html` and anything else, such as a `StrictButton`, through `daisyui_layout_object`, which draws it with `layout/button.html` (FS-003). Both take the form's choices through `daisyui_button`.
- **The context layer is pushed by a context manager** (R3: "`Choice.render` therefore pushes one layer and afterwards removes that layer by identity"). The same removal is now `Choice.placed_in`, which `Choice.render` uses.
