# FS-009 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/010-rating-and-range-inputs/decisions.md (the opening, D1 to D18, D21 and D22; D18 is also FS-028's for DR-001, on the demo page of the boolean drawings; D19 and D20 are FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/010-rating-and-range-inputs/spec.md (Clarifications: the opening and all five questions)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 010 files linked above (rating and range inputs). A D-number in research.md refers to the decisions section of the same number in [decisions.md](decisions.md). D19 and D20, about the demo project alone, are in FS-028 (the demo project); old 010's User Story 4, range inputs with a low and a high end, had no section in these files and is FS-014. Within these sections FS-006 names the specification of size, colour and variant (010 called it FS-007), FS-008 the drawings of a boolean field, and FS-001 and FS-002 the field frame and Django's own fields, as they do now. Numbers such as #47, #86 and #90 are this repository's issues and pull requests.

## The reading of the request

From 010. Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
maintainer was not available for questions on this feature, so every reading of the issue below
was made without him and is his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### D1. The reading of the issue was confirmed without the maintainer

**Chosen:** the feature is read as follows. A developer says in Python, for one field at a time,
that a single-choice field is drawn as daisyUI's rating or that a number field is drawn as
daisyUI's range. A form that says nothing is drawn as before. A rating and a range keep the label,
required marker, help text, errors and disabled state of a normal field, submit the same data as
the field's ordinary drawing, and take the size and colour choices of FS-006. The feature serves
G9 and is one of the two slices of R7. Floating labels and joined inputs stay with #87.

**Why:** the issue is three sentences and the roadmap item is one, and neither conflicts with this
reading. Each gap it fills is recorded as its own decision below.

**ADR:** none. This is the record of how the specification was written, not a constraint on the
code.

### D9. No sketch before the build

**Chosen:** the feature is built without a sketch for the maintainer to look at first.

**Why:** it places two stock daisyUI components inside the field frame the pack already draws, and
adds one demo page of the kind every earlier feature added. Nothing in it needs a new design.

**ADR:** none — a choice about how this feature was built, not about the code.

### D10. Nothing under `.github/` changes

**Chosen:** the feature needs no workflow change. It adds no dependency and no supported version,
and the test matrix stays as it is.

**ADR:** none — it states that nothing changes.

## A rating and a slider are drawings of the field

From 010.

### Clarifications (010, 2026-10-03)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 010 files linked above.

Five ambiguities were found while the specification was written. The maintainer was not available to answer, so each was
resolved from the issue, the roadmap item, the goals, the constitution and the decision records.
Longer rationale is in `decisions.md`.

- **Q: How does a developer say that a field is a rating or a range?**
  A: As a drawing, the choice FS-008 introduced for boolean fields. It is stated for one field at
  a time, in the same two places: around the field in a layout, and by the field's name for a form
  with no layout. The package adds no field class and no widget class for it, and the developer
  changes neither on their form. Recorded as FR-001 and FR-002.

- **Q: Which fields can be drawn as a rating, and which as a range?**
  A: A rating is for a single-choice field: one whose widget is Django's select or radio group and
  which holds one value. A range is for a number field: one whose widget is Django's number input.
  A multiple select, a checkbox group and a null-boolean select are not single-choice fields here.
  Recorded as FR-004 and FR-005.

### D2. A rating and a range are drawings, not widgets, fields or layout objects

**What was ambiguous:** the issue says "from Python" and G9 says "reachable from a layout".
Neither says what the developer writes.

**Chosen:** a rating and a range are two more drawings, stated the way FS-008 states a toggle: with
a `Choice` around the field in a layout, or by the field's name in `FormChoices(fields=...)`
(FR-001, FR-002). The glossary's entry for a drawing, which today says only a boolean field takes
one, is widened when the feature is built (FR-026).

**Rejected:**

- A `Rating` widget and a `Range` widget shipped by the package. Article XV says fields and
  widgets arrive when a real project needs one and never through the roadmap. A widget would also
  make the developer change their form's fields to change how they look, which is what G4 and G9
  exist to avoid.
- Two new layout objects, such as `Rating("score")`. ADR 0019 says the package defines one layout
  object, and that a later statement for one field is an argument of `Choice`. A layout object
  would also be unreachable for a form drawn without a layout.
- Detecting the component from the widget, so that a number input with `type="range"` becomes a
  daisyUI range with nothing stated. ADR 0002 says the pack never reads an input's type to decide
  how to draw.

**Why defensible:** it is the mechanism the pack already has for "draw this field another way",
it works with and without a layout, and it combines with size and colour on one statement, which
the issue asks for.

**ADR:** docs/adr/0030-each-kind-of-field-has-its-own-drawings.md

It records that a drawing is no longer a boolean field's alone, and that each kind of
field has its own set of drawings. It amends ADR 0022.

### D11. Which drawings a field takes is decided by its widget, in one table

**Decision:** `FieldInput` holds the drawings each kind of widget takes: the three of a boolean
field for a `CheckboxInput`, `rating` for a select or a radio group that holds one value, `range`
for a `NumberInput`, and none for anything else. A drawing stated for a field has to be among its
own, and the error carries them as the names allowed.

**Why:** FR-021 asks the error to say which drawings the field can take. Before this feature the
answer was all three or none, so the widget was checked first and the name second. With five
drawings over three kinds of field, one rule replaces the two checks.

**Revisit if:** a drawing applies to more than one kind of field.

**ADR:** docs/adr/0030-each-kind-of-field-has-its-own-drawings.md

### D3. A stated drawing may change the element drawn, and never what is submitted

**What was ambiguous:** ADR 0002 says the pack never changes an input's type. A range is an input
of type `range`, and a rating is a group of radio inputs even when the field's widget is a select.

**Chosen:** a rating may be stated for a field whose widget is a select or a radio group, and a
range for a field whose widget is a number input (FR-004, FR-005). The pack draws the element the
drawing needs. What the form submits, validates and cleans to is unchanged (FR-007, FR-012).

**Rejected:**

- Requiring `RadioSelect` for a rating and `NumberInput(attrs={"type": "range"})` for a range.
  A Django `ChoiceField` is a select unless told otherwise, so "draw a choice field as a rating"
  would need two changes in two places, one of them on the field. It would also split the
  statement between the widget and the `Choice`.
- Accepting any widget and trusting the developer. A rating of a multiple select or a range of a
  text input submits something the field cannot clean.

**Why defensible:** the reason behind ADR 0002 is that the input type decides what the browser
submits, and that a setting about appearance must not change it. A select and a radio group submit
the same value for the same choice, and a number input and a slider submit the same number. The
developer also asked for the drawing by name, which is the opening ADR 0002 itself leaves when it
says "unless the developer writes" otherwise.

**ADR:** docs/adr/0031-a-stated-drawing-may-set-the-element-drawn.md

It amends ADR 0002: the pack sets a type only for a drawing the developer stated,
and only where the submitted value is the same.

### D12. A rating is drawn through a radio group made for the draw

**Decision:** a radio group stated as a rating is drawn through a shallow copy of its widget
that names the pack's rating template. A select stated as a rating is drawn through a
`RadioSelect` built for that draw from the select's attributes and choices. A number input stated
as a range is drawn through a shallow copy whose input type is `range`. The form's own widget is
never written to.

**Why:** a rating is radio inputs, and Django's `RadioSelect` already gives each option the
widget's attributes, an id of its own and `checked`. A `Select` gives its options none of them
and withholds `required` when its first choice has a value. Building a radio group from the
select reuses Django's behaviour in place of re-creating it on a copy of the select. Passing
`type` as an attribute to a number input would write the attribute twice.

**Rejected:** copying the select and overwriting the four class attributes that make it behave
as a radio group. It leaves `use_required_attribute` as the select's.

**Revisit if:** a project needs a select subclass's own `create_option` to reach a rating.

**ADR:** docs/adr/0031-a-stated-drawing-may-set-the-element-drawn.md

## The rating's stars, the clearing input and their names

From 010.

### Clarifications (010, 2026-10-03)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 010 files linked above.

- **Q: A choice field can hold an empty choice, such as the blank first option of an optional
  select. What is it in a rating?**
  A: The way to clear the rating. It is never drawn as a star. A field with no empty choice offers
  no way to clear a rating once one is picked. Recorded as FR-009.

### D5. An empty choice clears the rating and is never a star

**What was ambiguous:** an optional choice field usually has an empty first choice. Drawn as a
star, a five-point scale would show six.

**Chosen:** a choice with an empty value is drawn as daisyUI's own means of clearing a rating, and
not as a star (FR-009). A field with no empty choice offers no way to clear it.

**Rejected:** dropping the empty choice. An optional rating could then never be undone once
picked, which a select and a radio group both allow.

**For the build to check:** daisyUI draws every star as filled when no input of the group is
checked. FR-008 requires a rating with no value to show no star as picked, including on a required
field with no empty choice. The plan has to find how to do that with stock daisyUI, and should not
assume the markup of the radio group is enough.

**ADR:** none. It is how one template treats one case.

### D13. A rating with nothing picked needs no markup beyond daisyUI's

**Decision:** the pack writes daisyUI's ordinary rating markup and nothing more for a field with
no value. This settles the point D5 left for the build.

**Why:** in daisyUI 5 every star starts dimmed, and only a checked input and the ones before it
are raised (research R2). An unchecked group therefore shows no star as picked. The concern in D5
came from daisyUI 4, which dimmed the stars after the checked one.

**Revisit if:** daisyUI changes which stars it dims.

**ADR:** none — it is how stock daisyUI behaves, and the pack decides nothing.

### D17. The clearing input is drawn first, whatever its place among the choices

**Decision:** the input for an empty choice is drawn before the stars even when the field lists
the empty choice last. The stars keep the field's order.

**Why:** the review of the plan found that daisyUI raises every star before the checked input. A
field with no value has its empty choice checked, so a clearing input drawn after the stars
would show them all as picked, against FR-008. FR-006 orders only the choices that have a value.

**Revisit if:** daisyUI changes which stars it raises.

**ADR:** none — local to the rating's template.

### D15. A star is named by its choice's label, and the pack adds no text

**Decision:** each star's `aria-label` is the label of its choice, and the clearing input's is
the label of the empty choice. The pack adds no word of its own for either drawing, so FR-024 is
met with nothing to translate.

**Why:** FR-011 asks for the choice's label. A word such as "Clear" for the empty choice would be
text the developer did not write, in place of the empty label they did.

**Revisit if:** the maintainer wants the clearing input named by the pack when the empty label is
Django's row of dashes.

**ADR:** none — local to this feature's one template.

### D16. A select drawn as a rating is described once, by its fieldset

**Decision:** the stars of a select drawn as a rating do not carry the `aria-describedby` Django
adds to a widget that is not a fieldset. The fieldset names the help text and the errors, as it
does for a radio group. One the developer set on the widget is kept.

**Why:** Django decides it from the form's own widget, which is still a select. Left alone, a
screen reader would read the help text on every star, and a select and a radio group stated as
the same rating would be drawn differently.

**Revisit if:** Django lets a caller say for one render whether the widget is a fieldset.

**ADR:** none — it follows ADR 0011, which frames a group as a fieldset that carries the
description.

## Size, colour and error

From 010.

### Clarifications (010, 2026-10-03)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 010 files linked above.

- **Q: daisyUI's rating has sizes and no colour modifier. How does a rating take a colour?**
  A: Through daisyUI's own colour classes on the stars, which is how daisyUI's documentation
  colours a rating. They are in daisyUI's CDN stylesheet, so the pack still defines no class of its
  own. A range has daisyUI's colour modifiers and takes them like any input. Recorded as FR-018 and
  FR-022.

### D4. A rating's colour is daisyUI's colour class on each star

**What was ambiguous:** the issue asks for "the same size and colour choices as every other
input". daisyUI's rating has size modifiers and no colour modifier.

**Chosen:** a rating takes the colour through daisyUI's colour classes on its stars, such as
`bg-primary`, which is how daisyUI's own documentation colours a rating (FR-018, FR-022). The
`Modifiers` colour table gains a row for the rating whose values are those classes, written out in
full. A range has `range-primary` and the rest and takes them like any input.

**Rejected:**

- No colour on a rating, with the form's colour passed over and a field's own colour raising. It
  keeps strictly to component modifiers, and it fails the issue's one explicit ask.
- An arbitrary Tailwind colour utility. ADR 0003 allows utilities for layout only.

**Why defensible:** the eight `bg-` classes for daisyUI's semantic colours are in daisyUI's CDN
stylesheet, and `tests/data/daisyui-classes.txt` lists them. So they pass the pack's own test of
what it may write, they follow the host project's theme, and they need no build step. daisyUI
wrote them for its own colours.

**For the build to check:** a rating in error has no error modifier of daisyUI's. FR-020 asks only
that the chosen colour is left out and that the group is marked invalid. Whether the stars also
take the error colour is for the plan.

**ADR:** docs/adr/0032-a-ratings-colour-is-a-class-on-each-star.md

### D14. A rating in error draws its stars in the error colour

**Decision:** a rating in error leaves the chosen colour out and writes `bg-error` on each star.
A range in error takes `range-error`. This settles the point D4 left for the plan.

**Why:** every other input the pack draws carries an error modifier of its component, and a
radio takes `radio-error`. A rating has no modifier of its own for a colour, so the error colour
is written the way its chosen colour is (D4). FR-020 then holds as it does elsewhere: the error
is the only colour the field shows.

**Revisit if:** daisyUI gives the rating an error modifier.

**ADR:** docs/adr/0032-a-ratings-colour-is-a-class-on-each-star.md

## The slider's limits, and what both leave out

From 010.

### Clarifications (010, 2026-10-03)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 010 files linked above.

- **Q: Where do a range's lowest value, highest value and step come from?**
  A: From what the field already tells its widget, and from attributes the developer set on the
  widget. The pack adds none of its own. Where the field states none, the browser's defaults for a
  slider apply. Recorded as FR-013.

### D6. A range takes its limits from the field and adds none

**What was ambiguous:** a slider needs a lowest value, a highest value and a step. The issue names
none.

**Chosen:** the limits are the ones Django already writes on the number input from the field's
`min_value`, `max_value` and `step_size`, plus any the developer set on the widget (FR-013). With
none, the browser's defaults for a slider apply. The pack does not refuse a range on a field with
no limits, and does not refuse one on an optional field, although a slider always submits a
number.

**Rejected:**

- Raising when the field declares no limits. The browser's defaults are a working slider, and the
  field still validates whatever arrives.
- Arguments for the limits on the drawing. The field already owns them, and a second place to
  state them could disagree with what the field validates.

**ADR:** none. It follows from ADR 0004: the pack adds its class and leaves the widget's own
attributes alone.

### D7. No value readout and no step marks on a range

**Chosen:** a range is the slider alone, with the field's frame around it. The specification
leaves out a number beside the slider and marks under it.

**Why:** daisyUI has no component for either. A live readout needs a script, and the pack ships
none, and #47 was answered without one (ADR 0041). Step marks in daisyUI's documentation are
plain elements laid out with utilities, which ADR 0003 allows only for layout where daisyUI has
nothing, and they would need a decision of their own.

**Open with the maintainer:** #90 asks whether the pack should offer either.

**ADR:** none. It is a boundary of this feature.

### D8. Half stars, other shapes and a vertical range are left out

**Chosen:** the rating uses daisyUI's ordinary star with one input for each choice. Half stars,
which daisyUI draws with two inputs for each star, its other mask shapes, and its vertical range
are not part of this feature.

**Why:** the issue names "a star rating and a range slider" and nothing more. Each of the three
would need a further statement from the developer, and Article II says to build what is needed
now.

**Revisit if:** a project asks for one.

**ADR:** none — a boundary of this feature; nothing later inherits it.

## The rating's template

From 010.

### D22. The rating's template is one of the pack's public templates

**Decision:** `daisyui/widgets/rating.html` is listed in the README's table of the pack's
templates, with what it draws and the names it is handed: `widget`, which also holds
`rating_class` and `inputs`. It is found through the form renderer, as the other widget templates
are. The helper that works out which templates the form renderer loads reads
`FieldInput.rating_template` beside the two tables it already reads, and the test that pins
that set gained the template.

**Why:** the feature that makes every pack template public merged while this one was being
built. Its own test fails for a template the README does not list, or lists with the wrong
route, so the new template had to join the list.

**Revisit if:** a later drawing adds a template, at which point the drawing templates may be
worth a table of their own on `FieldInput`.

**ADR:** none — it applies ADR 0029 to one more template.

## Review of the plan and of the code

From 010.

### D18. Review of the plan: what was applied and what is carried

**Decision:** all six findings were applied to the plan and the list of changes. None was declined.

- DR-001 (medium): the existing drawings demo page names its three drawings itself (plan, and the change that gave each field its own drawings).
- DR-002 (medium): the clearing input is drawn first (D17, plan, and the change that drew forms as a rating through the pack).
- DR-003 (low): the one existing test that pins the drawings table is named as extended (the change that gave each field its own drawings,
  and the one that drew the range).
- DR-004 (low): a star's `aria-label` is the choice's label as plain text (plan, and the change that gave each field its own drawings).
- DR-005 (low): empty means the empty string, and a choice with the value `0` is a star (plan,
  and the change that drew forms as a rating through the pack).
- DR-006 (low): a slider always submits a number, so an extra form of a formset that holds a
  range is always submitted as changed. The README says so (the change that drew the range), and the question of whether
  the pack should do anything about it is filed for the maintainer.

**Why:** each was verified against the code or the stylesheet in the review, and each remedy
is the edit the finding named.

**ADR:** none — a record of the review, not a constraint on the code.

### D21. Code review: what was fixed and what stands

**Decision:** three of the four findings were fixed and one stands as it is. All four were low.

- COR-001: a choice label that is lazy and marked safe was written into a star's `aria-label`
  unescaped. `FieldInput.plain_text` now reads the label before asking whether it is safe, and
  a test covers the lazy case.
- TST-001: a bare underscore used as an unpacking name in a test was given a name.
- TST-002: two tests asserted a width on a range. A width is appearance, so both were removed,
  with the test field only they read.
- COR-002: for a rating, `FieldInput.modifiers` and `css_class` hold the wrapper's size beside
  the star's error colour, although no element carries them together. Nothing the pack draws
  reads them for a rating, so it stands. Narrowing them would change what two of this
  feature's unit tests read for no change in what is drawn.

**Why:** the three fixed are a real defect and two breaches of the repository's own standards.
The fourth has no consequence on any page.

**Revisit if:** a project template reads `drawn.css_class` for a rating.

**ADR:** none — a record of the review.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **The line numbers in research R1, R6 and R8 have moved.** `Modifiers.drawings` is at `mvp_forms/choices.py:318` (R1 says 232), and `Modifiers.resolve` passes a form's variant over and raises for a field's own at lines 404 to 408 (R6 says 313 to 317). In `mvp_forms/templatetags/daisyui.py`, `FieldInput.resolve_drawing` is at line 311 (R1 says 196), a hidden field resolves no drawing at line 221 (153), the modifiers are resolved for the field's component at line 239 (167), `FieldInput.component` is at line 480 (272), `FieldInput.widget` at line 549 (314), `FieldInput.is_group` at line 879 (380) and `FieldInput.has_attached_text` at line 970 (465). What each line does is as the research says.
- **R1 describes the code before this feature.** Its `resolve_drawing`, which refused a drawing on any widget that is not a `CheckboxInput`, was replaced while this feature was built by the one rule D11 records: `FieldInput.drawings_of` (`daisyui.py:281`) gives the drawings each widget takes, and `resolve_drawing` checks the stated name against them (ADR 0030).
- **`removal_context` no longer exists** (R1). Since "Test and document the image input, and add its story to the file input spec" (d115632, 2026-10-19), the copy of a file input is wrapped by `FieldInput.file_context` (`daisyui.py:853`). The rating and the slider never used it: a rating's copy is wrapped by `FieldInput.rating_context`, and a slider's copy needs no wrapper.
- **The class list is two files** (the planning-note answer on classes, and D4: `tests/data/daisyui-classes.txt` with line numbers). Since "A stated support window" (#97, 4ba316b, 2026-10-04) there is one list for each daisyUI minor version tested, now `tests/data/daisyui-classes-5.0.txt` and `tests/data/daisyui-classes-5.8.txt`, so the line numbers no longer apply. Every daisyUI class this feature writes is in both; `w-full` is a layout utility (ADR 0007). The support window itself was retired by ADR 0080; the two lists remain (FS-001).
- **The daisyUI version tested is 5.8.3** (the research cites the stylesheet of 5.7.47). The suite was moved to 5.8.3 in "Test the pack against daisyUI 5.8.3" (#331). The rating's and the range's classes, and the opacity rules R2 quotes, are what the pack still relies on.
- **The package now ships widgets of its own** (D2 rejected "A `Rating` widget and a `Range` widget shipped by the package", citing Article XV). The rating and the slider are still drawings and no widget was added for either. Later features added the package's own widgets where a project needed them, as Article XV allows: `RangeInput`, `DateRangeInput` and `DateTimeRangeInput`, which draw a low and a high end as two inputs and are not a slider (FS-014), and the scale, pill, chip and card widgets (FS-015).
- **The formset question in D18 DR-006 was answered** ("the question of whether the pack should do anything about it is filed for the maintainer"). It was filed as #116 ("A range in a formset makes every extra form count as changed") and closed on 2026-10-04. The answer is in the README's "Rating and range": give the field an `initial` within its limits and on its step, and an extra form nobody touched is passed over as unchanged (`tests/test_pack/test_range.py::TestRangeAmongOtherFields::test_an_extra_form_left_alone_is_unchanged_when_its_range_has_an_initial_value`). The pack still refuses nothing for a range whose field has no `initial`.
- **COR-002 in D21 still stands.** For a rating, `FieldInput.modifiers` holds the size and the colour, and `FieldInput.css_class` adds `bg-error` for a field in error, but `FieldInput.attrs` writes no class on a rating (`daisyui.py:1046`), so nothing drawn reads them.
- **One test asserts less than its name says.** `tests/test_pack/test_rating.py::TestRatingSizeAndColour::test_a_variant_the_form_states_is_passed_over` checks that the wrapper still carries `rating`, not that no variant class is written, as the slider's test of the same name does (https://github.com/django-mvp/django-mvp-forms/issues/353).
