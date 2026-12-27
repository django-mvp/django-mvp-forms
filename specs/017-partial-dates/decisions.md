# FS-017 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/016-partial-date-field/decisions.md (the opening and D1 to D20 but D18; D18, about the demo pages alone, is FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/016-partial-date-field/spec.md (Clarifications: the openings of its three dated groups and all fifteen questions)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 016 files linked above (partial date field). A D-number in research.md refers to the decisions section of the same number in [decisions.md](decisions.md), and a numbered planning note to the note of the same number in [planning-notes.md](planning-notes.md). D18, about the demo project alone, is in FS-028 (the demo project). The research answers the lines of the old folder's `sketch.md`, which stays there at the source commit and is not carried over. Within these sections FS-016 names the input masks specification, which 016 called FS-015, and R10 and the first clarification name what was changed then in that specification's old file, `specs/015-input-mask-widgets/spec.md`. FS-004 still names the drawing of a multi-widget field.

## The reading of the request

From 016.

Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
maintainer confirmed the reading of the feature on 2026-10-09. Everything below that he did not
rule on directly is his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

## A field, its options and its widgets

From 016.

### Clarifications (016, 2026-10-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

The maintainer reviewed the prototype and asked for three things, and stated how the Python side
should be shaped.

- **Q: How does a developer ask for the year as a select?**
  A: By naming a third widget. It is the three-part widget with a select for the year, and it
  takes no options of its own. The years it offers come from the earliest and latest dates stated
  on the field. Recorded as FR-039 and FR-040.

- **Q: Where does a developer state the options: on the field or on the widget?**
  A: On the field, all of them. There is one field, and a widget is named and nothing more. The
  field tells whichever widget it has the maximum resolution and the earliest and latest dates, so a
  developer changes from one widget to another by changing one name. Recorded as FR-041.

- **Q: Can a developer leave the day out altogether?**
  A: Yes, and this was already so: a maximum resolution of month. It is User Story 4.

- **Q: What is the option for the highest resolution called?**
  A: `max_resolution`. The maintainer named the option when he approved the prototype.

### Clarifications (016, 2026-10-10, before the merge)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

The maintainer walked the finished pages and asked for three things.

- **Q: What are the two options that state how much of a date a field takes called?**
  A: `min_resolution` and `max_resolution`. A date has a resolution of year, month or day, and
  the field states the lowest and the highest it accepts.

### D1. A field, with two widgets beside it

**Chosen:** one form field that owns the rule for what a partial date is, and two widgets a
developer may name on it. With no widget named the field uses a plain text input.

**Why:** the rule has to hold on the server whichever widget drew the input, and whether or not a
script ran. A widget cannot own it, because a widget does not validate. Keeping the default a
plain text input means a form can use the field with no script at all, and the masked widget
stays a choice the developer makes knowing the page must load IMask.

**Confirmed by the maintainer** as to the field and the two widgets. The plain default is
self-resolved.

**ADR:** docs/adr/0048-a-field-owns-the-rule-and-every-option.md

### D6. Precision is stated on the field, and the widgets follow it

**Chosen:** the coarsest and finest precision are options of the field. Each widget reads the
finest from the field it is on.

**Why:** the limit is a rule about the data, so it belongs with validation. Stating it again on
the widget would let the two disagree.

**Confirmed by the maintainer** as to a minimum precision and turning off the day. Where the
options live is self-resolved.

**ADR:** docs/adr/0048-a-field-owns-the-rule-and-every-option.md

### D8. Every option on the field, and three widgets that take none

**Chosen:** `coarsest`, `resolution`, `min_value` and `max_value` are keywords of the field. The
widgets take `attrs` only. The year select is a third widget, `PartialDateSelect`, and not an
option of the three-part widget. This supersedes what D1, D2 and D6 say of two widgets and of the
finest precision being all that crosses to a script.

**Why:** the maintainer asked for one field with a swappable widget, so changing widget has to be
a change of one name.

**Ruled by the maintainer**, 2026-10-10, including the name `resolution`.

**ADR:** docs/adr/0048-a-field-owns-the-rule-and-every-option.md

### D9. The field tells its widget through `get_bound_field`

**Chosen:** the field sets `resolution`, `min_value` and `max_value` on its widget when a form
first reads the field. A widget is swapped before the form is first drawn or validated.

**Why:** a widget named in a form's `__init__` after the field was built would otherwise know
nothing. Research R3.

**Revisit if:** a project needs to swap a widget on a form that has already been validated.

**ADR:** docs/adr/0049-a-field-tells-its-widget-when-a-form-first-reads-it.md

### D19. The options are `min_resolution` and `max_resolution`

**Decision:** the least and most of a date a field accepts are `min_resolution` and
`max_resolution`. The error codes for a part that is not allowed are `month_not_allowed` and
`day_not_allowed`. No older name is kept as an alias, since nothing has been released.

**Why:** the maintainer walked the pages and said coarsest and finest do not read as words about
dates. The pair sits beside `min_value` and `max_value`.

**Ruled by the maintainer**, 2026-10-10, as to the words. The pair of names and the two codes are
self-resolved from what he proposed.

**ADR:** docs/adr/0048-a-field-owns-the-rule-and-every-option.md

## What the field accepts

From 016.

### Clarifications (016, 2026-10-09)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

The maintainer confirmed the reading of the feature before this was written: a field that returns
ISO text, two widgets, a resolution that only drops from the right, checks in the browser backed by
the same checks on the server, and no dependency on any partial date package. Five ambiguities
were then found while the specification was written. Each was resolved from that conversation, the goals, the constitution
and the decision records. Longer rationale is in `decisions.md`.

- **Q: Does the field accept `2021-3-4`, or only `2021-03-04`?**
  A: It accepts a month or day written with one digit and hands back the padded form. A person on
  a page without the script is typing into a plain text box, and refusing `2021-3-4` there helps
  nobody. The year is different: it must be four digits, because `21` could mean two different
  years. Whatever is accepted, what the form receives is always padded ISO text. Recorded as
  FR-003 and FR-004.

- **Q: A person types `2021-` into the masked input and moves on. Is that an error?**
  A: No. A hyphen with nothing after it is read as if it were not there, so `2021-` is the year
  2021 and `2021-03-` is March 2021. The hyphen is the mask's own doing as often as the person's.
  A value cut off inside a part, such as `202` or `2021-0`, is an error. Recorded as FR-005.

- **Q: Which calendar decides how long February is, and which years are allowed?**
  A: The one Python's own dates use: the Gregorian rules applied to every year from 0001 to 9999.
  Negative years, years beyond four digits and historical calendars are out of scope. Recorded as
  FR-002 and under Out of scope.

### D3. One-digit months and days are accepted and padded

**Chosen:** `2021-3-4` cleans to `2021-03-04`. A year must have four digits.

**Why:** on a page without the script a person types into a plain box and has no mask to pad for
them. The value is unambiguous, so refusing it is strictness with no benefit. A short year is
ambiguous and is refused. The maintainer's requirement is on what comes back, which is always
padded ISO text.

**Self-resolved.**

**ADR:** none. It is local to this field's parsing.

### D4. A trailing hyphen is ignored

**Chosen:** `2021-` is read as `2021`.

**Why:** a mask that places separators for the person can leave one at the end when they stop
after the year. Treating that as an error would punish the person for what the input did.

**Self-resolved.**

**ADR:** none. It is local to this field's parsing.

## The earliest and latest date

From 016.

### Clarifications (016, 2026-10-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

- **Q: Can a developer state an earliest and a latest date?**
  A: Yes, on the field. Each is a partial date or a Python date. The field enforces them and every
  widget follows them. This reverses the earlier ruling that left them to a validator. Recorded as
  FR-034 to FR-038.

- **Q: A year alone is submitted to a field whose earliest date is `1998-03-15`. Is `1998`
  accepted?**
  A: Yes. A partial date stands for every day it could be, and it is accepted when at least one of
  those days is allowed. `1998` could be a day after 15 March, so it passes. `1998-02` could not,
  so it fails. Recorded as FR-035.

### D10. A partial value is inside the limits when any day it could be is

**Chosen:** `1998` passes an earliest date of `1998-03-15`. `1998-02` does not.

**Why:** refusing `1998` would force a person who knows only the year to invent a month.

**Self-resolved**, shown to the maintainer with the prototype.

**ADR:** none — a rule of this one field, stated in the README.

### D11. The year list with an earliest date in the future

**Chosen:** with no latest date and an earliest date after this year, the list runs a hundred
years on from the earliest. FR-040 read to the letter ends the list at this year, which would
leave it empty.

**Self-resolved**, for the maintainer to overturn.

**ADR:** none — local to one widget's default.

## The masked input

From 016.

### Clarifications (016, 2026-10-09)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

- **Q: FS-016 says the package has no date widget, because IMask's date mask needs JavaScript
  functions that cannot be written in Python. How does a masked date input square with that?**
  A: FS-016's rule is about what a developer can state from Python, and it stands: the four mask
  widgets still take plain data only. This widget takes no mask from the developer at all. Its
  shape is fixed and the knowledge of the calendar lives in the package's own script. So it is a
  fifth widget beside the four, and FS-016's specification is brought up to date where it says no
  date widget exists. Recorded as FR-011, FR-012 and FR-031.

### Clarifications (016, 2026-10-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

- **Q: A masked input is drawn again holding a date its mask refuses, such as `2021-02-30` sent
  from a page with no script. What does it show?**
  A: What was sent, in full, beside the field's error. The mask is held off that input until the
  person has changed it to something the mask takes. Cutting the value to what fits would show
  the person a date they did not send. Self-resolved after the question was put to the maintainer
  twice with the prototype and left open. Recorded as FR-042.

### Clarifications (016, 2026-10-10, before the merge)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

- **Q: Does the masked input show the shape of a date?**
  A: Yes. While a person is in the input its open positions are shown in place as `YYYY-MM-DD`,
  and each is replaced as it is typed: `19YY-MM-DD`, `1998-0M-DD`. Outside the input it holds the
  partial date alone, and an empty one shows the shape as an ordinary placeholder. Recorded as
  FR-043 and FR-044.

- **Q: A digit deleted from the middle of a masked date could not be typed again without clearing
  the whole input. What should happen?**
  A: A digit is typed over in place. Typing writes over the position at the caret and moves
  nothing, so any digit of a date can be corrected where it stands, and typing over a selection
  writes over it from its start. Recorded as FR-045.

### D2. The masked date input does not reopen FS-016

**Chosen:** a fifth mask widget with a fixed shape and no mask option. The calendar rules are in
the package's script.

**Why:** FS-016 left out a date widget because IMask's date mask needs functions a developer
cannot write in Python. That reason is about a developer's options. Here the developer states
none, so nothing has to cross from Python to JavaScript but the finest precision. The four
existing widgets are untouched and still take plain data only.

**Self-resolved.** The maintainer asked for the behaviour: no month over 12, days that follow
the month.

**ADR:** docs/adr/0050-the-partial-date-mask-has-a-rule-of-its-own.md

### D12. The padding keeps IMask's range block subclass

**Chosen:** the month and day blocks subclass `IMask.MaskedRange` and override `_appendCharRaw`.

**Why:** IMask's published `prepare` and `prepareChar` options both lose part of the value when a
person changes the middle of a date. Research R1 has the cases.

**Revisit if:** IMask gains a published way to pad a range, or a new IMask version fails the
browser tests that pin this.

**ADR:** docs/adr/0050-the-partial-date-mask-has-a-rule-of-its-own.md

### D13. A masked input shows a refused value whole

**Chosen:** FR-042. The mask is held off an input whose value it would cut, until the person has
changed it to one the mask takes.

**Self-resolved** after the question was put to the maintainer twice and left open.

**ADR:** none — covered by the README and the browser test.

### D17. A change inside a masked date is put back, and a value put back is not padded

**Decision:** for the partial date kind only, `imask.js` reads the text after the caret in a
capturing `input` listener, before IMask's own listener runs. When IMask's result no longer
ends with that text, the value and selection recorded at `beforeinput` are given back. The value
is given back with the padding of `prepare` switched off for that one assignment, recorded in a
`WeakSet` keyed by the Masked instance that `prepare` receives. The branch of `prepare` that
passed a tail on unchanged is removed.

**Why:** IMask drops a typed character when the digits after it no longer fit and re-flows the
rest through blocks that pad and refuse, so an edit in the middle turned one date into another
that exists. Put back through `prepare` as it stood, a held `2021-1` was padded to `2021-01`,
which changed a part the person had not touched. The tail branch is unreachable under the rule:
a tail is a whole date with a one-digit part only for an edit at position 0, and the result then
cannot end with the text the edit left after it, so the value is put back whether the tail was
padded or not. Probed with the branch restored: every browser case gave the same value.

**Revisit if:** a newer IMask changes the order of its `input` listener against a capturing one,
or the maintainer wants selecting a part and typing a new one to work in the middle of a value.

**ADR:** none — a script detail inside the mask the earlier decision already covers.

### D20. The masked input shows its open positions and is typed over in place

**Decision:** FR-043 to FR-045. While a person is in the input its open positions are shown as
`Y`, `M` and `D`. Typing writes over the position at the caret and moves nothing. A deletion that
would move a digit of another part is not applied. Outside the input it holds the partial date
alone. The put-back restores the mask's own state and not the text shown, the caret goes to the
first open position on focus, and the range an edit may touch is as long as what was written.

**Why:** the maintainer asked for the placeholders, and found that a digit deleted from the
middle of a date could not be typed back. Typing over in place answers both.

**Revisit if:** a project needs the letters of the open positions in another language.

**ADR:** docs/adr/0050-the-partial-date-mask-has-a-rule-of-its-own.md

## The three-part widgets

From 016.

### Clarifications (016, 2026-10-09)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 016 files linked above.

- **Q: In the three-part widget a person has chosen the 31st and then changes the month to
  February. What happens to the day?**
  A: The day is cleared, and the same happens when the year changes and the 29th of February no
  longer exists. Moving it to the 28th would submit a date the person never chose. Recorded as
  FR-018.

### D5. A day that stops existing is cleared

**Chosen:** in the three-part widget, changing the month or year so the chosen day has no date
clears the day.

**Why:** the alternative is to move it to the last day of the new month, and then the form
submits a date nobody chose. For a scientific record a missing day is honest and a moved one is
not.

**Self-resolved.**

**ADR:** none. It is one behaviour of one widget.

### D7. The three-part widget brings its own small script and does not need IMask

**Chosen:** a second script, named in the form's media, for the days that follow the month.

**Why:** the behaviour has nothing to do with masking, and a project that wants only this widget
should not have to load IMask for it. It ships the way the mask script does, so the pack's own
templates still need none.

**Self-resolved.**

**ADR:** docs/adr/0051-the-three-part-widgets-bring-a-script-that-needs-no-imask.md

## How it is tested

From 016.

### D15. The template-list check learns the package's own widget template

**Decision:** `tests/template_surface.py` takes `mvp_forms/` beside `daisyui/` as a directory of
the package's templates, and counts `PartialDateInput.template_name` among those the form
renderer loads. Made directly at the end of US1, not as a change of its own: three lines in a test helper
and one in its test.

**Why:** the check refused any distributed template outside `daisyui/` and
`django_tomselect/`, and this is the first widget of the package that names a template.

**ADR:** none — a test helper following the code.

### D16. The limits are tested on the existing browser pages

**Decision:** the two browser-test forms, `MaskedPageForm` and `PartialDatePageForm`, each gain
fields with limits of `1998-03-15` and `2004-09` (`born_limited`, `limited_typed`,
`limited_listed`), and the limits tests use those. No new page or route.

**Why:** the pages already answer a post, carry initial values and bound entries through the
query string, and give the formset's empty form. A second page would repeat all of that for
three fields. The new fields are optional, so no existing test's post or error expectations
change.

**Revisit if:** a limits test needs a form the existing pages cannot draw, such as a resolution
of month with limits and a formset of its own.

**ADR:** none — a test fixture.

## Review of the plan

From 016.

### D14. Review of the plan

One review, three lenses, one round: changes requested. Applied: the padding decision above
(high), the mid-value cases and the refused change in the mask's browser tests, ASCII digits only in
the field, the month names under another language in the three-part widgets, a held value outside
the limits in the browser tests of the limits, the waiting input
recorded, and three README sentences. Carried as documentation: a limit is fixed when the form
class is defined. Whether a limit could be a callable is a question for the maintainer and is
not built.

**ADR:** none — a record of the review.

## Where the code differs

Checked against the code at the source commit.

- **The names of the options.** D6 speaks of the coarsest and finest precision, D8 names the field's keywords `coarsest`, `resolution`, `min_value` and `max_value`, research note 4 and R3 say the field sets `resolution` on its widget, and D9 says the same. The code follows D19 and the clarification of 2026-10-10 before the merge: `PartialDateField.__init__` (`mvp_forms/fields.py`) takes `min_resolution`, `max_resolution`, `min_value` and `max_value`, and `PartialDateField.get_bound_field` sets `max_resolution`, `min_value` and `max_value` on the widget, whose class defaults have the same names (ADR 0048, ADR 0049). The JSON that `PartialDateMaskInput.mask_options` writes still carries the maximum resolution under the key `resolution`.
- **Three widgets, not two.** The clarifications of 2026-10-09, D1, D2 and D6 speak of two widgets. D8 itself supersedes them: the code has `PartialDateMaskInput`, `PartialDateInput` and `PartialDateSelect`.
- **A masked date changed so that its day no longer exists.** The old specification's US2 scenario 8 read: "Given a full date typed, When the person goes back and changes the year or the month so that the day no longer exists and submits, Then the field reports an error." The mask refuses such a change instead, as FR-012, D17, D20 and ADR 0050 say: `hold` in `mvp_forms/static/mvp_forms/imask.js` puts the value back, and `validate` in `partialDate` refuses a year or month under which the typed day has no date. The field still refuses such a date when it is sent from a page without IMask.
- **How a change inside a masked date is put back.** D17 describes a capturing `input` listener that compares the text after the caret, a value put back through IMask's `prepare` with its padding switched off, and a `WeakSet` keyed by the masked instance. The code does what D20 says instead: `hold` records the mask's own state (`mask.masked.state`) and the selection at every `beforeinput`, and an ordinary `input` listener puts them back when the text outside the range the edit may touch has changed. `padPasted`, given as `prepare`, has no switch, and the only `WeakSet` in the script is `waiting`. Both descriptions came in with the same merge, c9f29f8, so D17's mechanism was replaced before it reached main.
- **The waiting input is no longer the partial date's alone.** R2 says the held-off mask "applies to the partial date mask only". `apply` in `imask.js` now holds off the `coordinate` kind in the same way (`takes`, `wait`), which FS-018 and ADR 0056 added. The four mask widgets of FS-016 are still not held off.
- **The placeholder and the open positions are not translated.** R8 says the field's messages and the three part names are translatable, and they are. The placeholder the masked input draws, from `SHAPES` in `mvp_forms/widgets.py`, and the letters `Y`, `M` and `D` the script shows in the open positions are not marked for translation (https://github.com/django-mvp/django-mvp-forms/issues/334).
- **The template-list check counts more than one widget's template.** D15 says `PartialDateInput.template_name` was the first of the package's widget templates the check counts. `tests/template_surface.py` now lists the templates of `ImageInput`, `PartialDateInput`, `CardSelect`, `ChipSelect`, `PillSelect`, `PointInput`, `RangeInput` and `ScaleSelect`, with `mvp_forms/` in `PACK_DIRECTORY` beside `daisyui/`.
