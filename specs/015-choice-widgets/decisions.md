# FS-015 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/019-choice-widgets/decisions.md (all of it)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/019-choice-widgets/spec.md (Clarifications: the lead paragraph and every question)

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old 019 files linked above. A D-number in research.md or planning-notes.md refers to the decisions section of the same number in [decisions.md](decisions.md), and "planning note 3" to the third section of [planning-notes.md](planning-notes.md). The old specification is named by its number: 019 (choice widgets drawn as a scale, pills, chips or cards). It has no section about the demo project alone; the row of research's last table on the demo page, the README and the catalogue is also FS-028's (the demo project and its documentation pages). Within these sections FS-009 names the rating, which the old text called FS-010. `plan.md` names the old 019 plan, which is not carried over. #250 is this repository's issue that asked for the feature.

## The reading of the issue

From 019. Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
reading of the feature was taken from issue #250 and resolved without a round of questions, so
every decision below is self-resolved and the maintainer's to overturn when he reviews the
specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (019, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 019 files linked above.

The reading of the feature was settled before this was written: seven widgets, the settings each
takes, and what is left out. Reading the request for gaps then found eight ambiguities. Each was resolved
from the issue, the goals, the constitution and the decision records. Longer rationale is in
the decisions below.

### D1. It is a feature

**Chosen:** a new feature with a specification of its own. After it, a developer can draw a choice field as a scale, pills,
chips or cards by naming a widget, and a person filling in a form can answer by tapping large
choices and unfold the ones not on show. No spec describes either.

**ADR:** none — local to this feature, nothing downstream inherits it

## Widgets, and what they are called

From 019.

### Clarifications (019, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 019 files linked above.

- **Q: Widgets, or drawings stated with `Choice` as the rating is?**
  A: Widgets, as the issue asks. Each layout has settings of its own (the words at the ends of a
  scale, a card's description and icon, the choices that stay on show), and a widget is where
  Django puts settings like these. A drawing takes none. Recorded as FR-001.

- **Q: What are the widgets called?**
  A: `ScaleSelect`, `PillSelect`, `PillSelectMultiple`, `ChipSelect`, `ChipSelectMultiple`,
  `CardSelect` and `CardSelectMultiple`, in `mvp_forms.widgets`. They follow Django's
  `RadioSelect` and `CheckboxSelectMultiple`, which they stand in for, and the package's own
  `TomSelect` and `TomSelectMultiple`. A scale holds one value, so it has no multiple widget.
  Recorded as FR-001.

### D2. Seven widgets, not drawings

**Chosen:** `ScaleSelect`, `PillSelect`, `PillSelectMultiple`, `ChipSelect`,
`ChipSelectMultiple`, `CardSelect` and `CardSelectMultiple`, subclasses of `RadioSelect` and
`CheckboxSelectMultiple`.

**Why:** the issue asks for widgets. Each layout has settings of its own, and a drawing stated with
`Choice` carries none, so a drawing would need a second way to state them. Naming the classes after
Django's `*Select` widgets and the package's `TomSelect` keeps one naming pattern across the
package. A scale is a single-choice question by nature, so it has no multiple form.

**ADR:** none — widgets beside Django's own are the package's ordinary shape

### D3. Pills and chips are separate widgets

**Chosen:** two widgets, as the issue lists them. A pill is for a short set of short labels, laid
out in a row that wraps. A chip is a larger target that shows a long label in full and can fold
the rarely used choices away.

**Why:** they answer different questions. Merging them would give the pill a fold it never needs
and the chip a size setting to make it a pill.

**ADR:** none — follows from D2, local to this feature

## Clearing a single choice

From 019.

### Clarifications (019, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 019 files linked above.

- **Q: How is a single choice cleared?**
  A: By the field's own empty choice, as for a rating. A choice whose value is the empty string is
  not drawn as a segment, a pill, a chip or a card among the others. It is drawn after them as the
  way to say "none", and choosing it submits the field empty. A field with no empty choice offers
  no way to clear it. No script is needed, and a second tap on a chosen choice does nothing
  special. Recorded as FR-007.

### D4. A single choice is cleared by the field's own empty choice

**Chosen:** a choice whose value is the empty string is drawn after the others as the way to say
"none", on every single-choice widget. No hidden input and no second-tap script.

**Why:** it is how the pack's rating already clears (FS-009), it is how Django already writes an
optional choice, it is visible and reachable by keyboard, and it needs no script. A second tap
that clears is invisible to a person who does not know it is there, and needs a script on every
widget that offers it.

**ADR:** none — it follows the rating's rule

## The fold

From 019.

### Clarifications (019, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 019 files linked above.

- **Q: How does a developer say which choices stay on show?**
  A: By naming their values, for a chip or a card widget. The rest are folded behind a "More
  options" button. The values can be named when the widget is made or in the form's
  `__init__`, since which choices matter often depends on who is filling in the form. A chosen
  choice is always on show, whether or not it was named. Naming none shows every choice. Recorded
  as FR-011 to FR-015.

- **Q: Which part needs a script, and what happens without it?**
  A: Only the fold. The package ships one script for it, named in the media of the chip and card
  widgets. Every choice is drawn in the same row or grid, and the folded ones are marked. Without
  the script every choice is on show and the button that would show the folded ones stays hidden.
  What the script adds is that it hides the marked choices and shows the button, and the button
  shows them again in place.
  The scale and the pill widgets need no script. Recorded as FR-016 to FR-020.

### D5. The fold is by named values, and a chosen choice is never folded

**Chosen:** a developer names the values that stay on show, when the widget is made or on the
form's copy of it in `__init__`. Every chosen choice is on show as well. A value the field does
not offer is passed over.

**Why:** the choices that matter usually depend on the person (the ones they use most), which is
known only when the form is built. A count would fold by position, which says nothing about which
choices matter. Model choices change with the data, so an unknown value is not an error.

**ADR:** none — local to this feature, nothing downstream inherits it

### D6. Only the fold needs a script, and it is an addition

**Chosen:** one script, named in the media of the chip and card widgets, which keeps a choice
chosen inside the fold on show when the fold closes and keeps the count true. Without it the fold
is a native disclosure that opens and closes, and every choice is reachable.

**Why:** the pack's promise is that its own templates need no script. The input mask, partial
date, Tom Select and image widgets already ship one each, named in their media, so a project that
uses none of them never loads one. Following the same rule keeps the scale and pills script-free.

**ADR:** docs/adr/0070-choice-layouts-are-widgets-whose-size-and-colour-the-pack-resolves-into-their-context.md

### D13. The fold is a native details element

**Chosen:** one `details` with a `summary` for every chip and card widget, single or multiple. The
script only moves a chosen choice out of a closed fold and rewrites the count.

**Why:** the disclosure, its keyboard operation and its open state for assistive technology come
from the browser, and without the script every folded choice is still reachable (FR-018).

**ADR:** none — local to this feature, nothing downstream inherits it

## Cards, names and groups

From 019.

### Clarifications (019, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 019 files linked above.

- **Q: Where does a card's icon come from?**
  A: From the developer, as markup they hand the widget for each choice, such as an inline SVG or
  an icon tag their project already draws. The package names no icon set and gains no dependency.
  Text that is not marked safe is escaped. Recorded as FR-010.

- **Q: What happens to grouped choices?**
  A: The group names are not drawn, and the choices are drawn in the field's order, as a rating
  draws them. A grouped list of choices is a select's way of organising a long list, and these
  widgets organise one by folding instead. Recorded as FR-006.

### D7. A card's icon is markup the developer gives

**Chosen:** markup per choice value, drawn as given when marked safe and escaped otherwise.

**Why:** the package depends on no icon set, and must work in any daisyUI project (G6). Markup
lets a project use whatever icons it already draws.

**ADR:** none — local to this feature, nothing downstream inherits it

### D8. Group names are not drawn

**Chosen:** choices in named groups are drawn in the field's order with no headings, as a rating
draws them.

**Why:** grouping and folding are two ways of organising a long list, and drawing both inside one
fold would make a person open a fold to scan headings. A developer who needs headings uses the
pack's checkbox or radio group.

**ADR:** none — follows the pack's existing rule for groups, nothing new to inherit

### D14. A choice is named by its label through `aria-label`

**Chosen:** the scale, pills and chips draw each choice as an input drawn as `btn`, named by an
`aria-label` holding the label as plain text, as daisyUI documents a join of radio buttons.

**Why:** it is daisyUI's own markup and needs no wrapper. If a browser fails to wrap or tick a label
drawn this way, the build falls back to a `label` holding a hidden input and records it here.

**ADR:** none — local to this feature, nothing downstream inherits it

## Size, colour, variant and drawing

From 019.

### Clarifications (019, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 019 files linked above.

- **Q: Which choices do the widgets take?**
  A: The form's and the field's size and colour, as every input does. They take no variant: a
  variant stated for the form is passed over for them, and one stated on the field raises
  `InvalidChoice`, as for a rating. No drawing can be stated for a field with one of these
  widgets. Recorded as FR-021 to FR-023.

### D9. Size and colour, no variant, no drawing

**Chosen:** the widgets take the form's and the field's size and colour. A variant stated for the
form is passed over; one stated on the field raises `InvalidChoice`. A drawing stated for the field
raises `InvalidChoice`.

**Why:** the size and colour of any form component can be set from Python (G4). A variant would
change how an unchosen choice looks, and the layouts depend on chosen and unchosen choices being
told apart at a glance, so it is left out as it is for the rating. A drawing would replace the
widget the developer chose.

**ADR:** none — it follows the rating's rule

### D12. The widgets name their own component and the tag resolves from it

**Chosen:** each widget carries the name of the component it is drawn as (`choice-button` for the
scale, pills and chips, `choice-card` for cards). The tag reads that name before it matches the
widget's class, so a subclass of `RadioSelect` is no longer a `radio`. Size and colour come from
two new entries in the existing tables, and the resolved classes are written onto each option in
the widget's own context.

**Why:** the class match would give these inputs the `radio` class and the modifiers of a radio,
which draws a native radio mark inside a button. The rating already resolves into its context for
the same reason.

**ADR:** docs/adr/0070-choice-layouts-are-widgets-whose-size-and-colour-the-pack-resolves-into-their-context.md

### D16. Existing tests edited for the new modifier entries

The colour entries for the scale, pills, chips and cards are Tailwind state utilities. `TestModifierTables` and the legibility catalogue's table test split an entry on whitespace and accept each name in `LAYOUT_UTILITIES`, and the legibility reader's silent list names the utilities until the measurement pairings are added. No assertion was weakened: each still fails for a class that is neither daisyUI's nor a named utility.

**ADR:** none — covered by the feature's decision record

## The look

From 019.

### D10. The look is the agreed one, within daisyUI's markup

**Chosen:** the build keeps to the look already agreed for the four layouts, described in
`planning-notes.md`, using daisyUI's classes and Tailwind's utilities only.

**Why:** the README's scope rules out a stylesheet of the pack's own, and stock daisyUI markup wins
over custom styling when the two conflict.

**ADR:** none — local to this feature, nothing downstream inherits it

## What stays out

From 019.

### D11. Out of scope

Reordering choices in the browser, folding by count, a second tap that clears, hiding the other
choices once one is chosen (daisyUI's filter does that, and a question needs its choices in view),
an icon set, and icons on pills, chips or the scale. Each can be a request of its own if a project
needs it.

**ADR:** none — a list of what is left out, nothing downstream inherits it

## Review of the plan

From 019.

### D15. Corrections from the review of the plan

The scale's end words name the first and last inputs through `aria-labelledby`, since `aria-label` is the visible text of an input drawn as `btn`. The colour entries for the two components are Tailwind state utilities, so the class test accepts names in `LAYOUT_UTILITIES`, and the decision record extends ADRs 0003 and 0020. A card's mark takes the existing `radio` or `checkbox` tables. The widget writes its own `aria-label`. The `fixed_size` entries and the inline-layout contingency are dropped. Quiet text starts at `text-base-content/90`.

**ADR:** none — recorded in the feature's decision record

## Where the code differs

Checked against the code at the source commit. What the sections above say and the code no longer does:

- **The fold is a button in the row, not a disclosure (D6, D13; research "Planning notes answered" 1 and 2, and the rows "The fold's disclosure" and "The fold's script" of "What already exists"; planning note 1's chips and cards, and planning note 2's last bullet).** As first built, in pull request #255, the folded choices sat in a native `details` under the row or grid, whose summary carried a count. Pull request #264, which closed #259 to #263, replaced it, and ADR 0070 was rewritten to say so: "A button in the same row as the choices reads as one more choice, where a disclosure drawn under them reads as a separate control and moves the choices a person has already found when it opens." Every choice is now drawn in the one row or grid in the field's order, a folded one carries `data-choice-folded`, and a `<button type="button">` with `hidden` and `data-choice-more` follows the choices, drawn as a chip for chips and as a card-shaped tile for cards, holding a plus sign and "More options" or the developer's `fold_label`, with no count (`mvp_forms/templates/mvp_forms/widgets/chips.html`, `cards.html`; `FoldedChoices.get_context` in `mvp_forms/widgets.py`). The context keys `fold_open`, `fold_count`, `fold_custom`, `fold_one` and `fold_other` went with it.
- **What the script does (D6, D13; research "What already exists", "The fold's script").** `mvp_forms/static/mvp_forms/choice-fold.js`, 77 lines with its comments, hides on load the marked choices that are not chosen and shows the button; a click on the button shows them in place, removes it and moves the focus to the first choice shown. It listens for `click` on the document and watches added content with a `MutationObserver`; it does not listen for `toggle` or `change`, and keeps no count. A chosen choice loses its mark rather than being moved out of a fold.
- **Who names the inputs (research "Planning notes answered" 3; the row "Resolving the empty choice and naming inputs" of "What already exists").** The widget names its own inputs, as D15 records: `ChoiceLayout.create_option` writes an `aria-label` holding the label as plain text (`ChoiceLayout.plain_text`), and `ScaleSelect.get_context` adds the ends through `aria-labelledby`. A card's input has no `aria-label`, because the card's `label` holds it. The pack's `FieldInput.choice_context` (`mvp_forms/templatetags/daisyui.py`) adds only the resolved classes, and `name_input` is not reused. The empty choice is found by `ChoiceLayout.get_context`, not by the rating's `rating_context`.
- **The chip fallback (research "Planning notes answered" 2; D14).** No fallback was needed: a chip is an input drawn as `btn` with an `aria-label` (`ChipSelect.input_classes`), and its long label wraps (`tests/test_choice_fold_e2e.py::TestLongLabels`).
- **The look of a card (planning notes 1 and 2).** A card is drawn on `base-100` with a `base-300` edge, `card card-border bg-base-100 border-base-300`, since daisyUI's `card-border` draws its edge in `base-200`, the colour of the package's fieldsets, and a card whose input is disabled is faded (`has-disabled:opacity-60`) (`mvp_forms/templates/mvp_forms/widgets/card_option.html`; #264). A card whose label is empty draws no name line, so its description stands alone (#329, `changelog.d/20261225_01_a-card-with-no-label-draws-no-name-line.md`).
- **The mark of a card at its start.** `mark="start"` (`CardChoices`, US-3 of the old specification) came with #264, after these sections were written. It draws the mark, then the text, then the icon (`card_option.html`). The README's "Settings" table and the demo's Choice widgets page say it draws the mark, the icon and then the text.
- **The legibility reader (D16).** "the legibility reader's silent list names the utilities until the measurement pairings are added": the pairings are added. `tests/legibility/reader.py` gives the state utilities a paint, and `tests/test_legibility/test_catalogue.py::TestCatalogueChoiceWidgets` measures a chosen choice button and a chosen card in every colour.
