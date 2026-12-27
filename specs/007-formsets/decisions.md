# FS-007 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/006-formsets/decisions.md (all of it but D17, the demo pages' wiring, which is FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/006-formsets/spec.md (Clarifications, every question)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 006 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 006 (formsets drawn stacked or as a table). Its sections about the demo project alone (research R11; decisions D17) are in FS-028 (the demo project and its documentation pages). Within these sections FS-001, FS-002 and FS-003 name the specifications that are now FS-001 (the template pack), FS-002 (Django's own fields drawn as daisyUI) and FS-003 (arranging a form). Numbers such as #5, #6, #10 and #13 are this repository's issues and pull requests. The old specification's sixth story, the panels, came after these sections were written; its record is ADR 0068.

## The reading of the request

From 006. The reading of issue #10 this specification was written from, and the choices made where the issue
was silent. The maintainer handed the specification over on 2026-10-03, so each of these was
settled from the repository's own documents and is open to veto on the pull request.

### D1: The reading of the request

A formset handed to the pack through django-crispy-forms draws whole: every form, the management
form, every hidden field and every error. The developer picks stacked or table in Python. The pack
draws and nothing more. Adding and removing rows in the browser, the view that builds and saves the
formset, and the page around it stay with django-mvp or the host project. The feature serves G1 and
is the whole of roadmap item R4. It depends on #6 for the checkbox the delete input is drawn with,
and through #6 on #5 for every other input, label and field error.

**ADR:** none. This restates the issue and the README's scope section.

### D7: Scope limits taken without asking

- Nested formsets are out of scope.
- The table layout assumes every form has the same fields. A formset whose forms differ draws
  correctly when stacked.
- The pack draws forms in the order the formset yields them and never reorders from the order
  inputs.
- Buttons on the helper belong to #7. Size, colour and variant belong to #11 and #12.
- How the table behaves on a narrow screen, where help text sits and whether an empty table shows
  its headings are judged by eye at build time, because the testing standard gives appearance no
  test.

**ADR:** none. Each is a boundary of this feature and none constrains later work.

### D8: The glossary changes with this feature

CONTEXT.md lists formset among the words this package does not use and says an issue needing it is
probably filed in the wrong repository. The README, G1 and roadmap item R4 all say the pack draws
formsets, and the maintainer confirmed that on 2026-10-03. The glossary is the document out of
step, so the feature's build defines formset, stacked layout and table layout there and keeps the
line between drawing a formset and handling one (FR-021).

**ADR:** none. A correction to a document, not a decision about structure.

### D9: No prototype before the build

Both layouts are assembled from daisyUI's stock table and the inputs issues #5 and #6 already
define. Nothing here needs a new design, so the feature goes to planning without a prototype
round. The appearance points in D7 are looked at on the demo pages when the build is reviewed.

**ADR:** none. A process choice for this feature only.

## Choosing the layout, and a helper's layout

From 006.

### Clarifications (006, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 006 files linked above.

- Q: How does a developer choose between the stacked and the table layout? → A: In Python, on the helper passed with the formset, using the setting django-crispy-forms already documents for choosing a formset's template. With no choice made, the formset draws stacked. There is no project-wide setting.
- Q: Does a layout set on the helper apply to a formset? → A: In the stacked layout, yes: it is applied to each form in turn, as django-crispy-forms does. In the table layout, no: the columns are the form's visible fields in the form's own order.

### D2: The layout is chosen with the helper setting crispy-forms already has

The issue says "either one after another or as a table" and does not say how a developer chooses.
django-crispy-forms already documents a helper attribute for selecting a formset's template, and
its own packs use it to offer a table. The README says matching crispy-forms' documented behaviour
wins over inventing a new one, and Article III rules out a new abstraction without a second use.
So the pack adds no setting, no template tag argument and no helper subclass. Stacked is the
default because it is what crispy-forms draws when nothing is chosen, and it is the only layout
available when a formset is drawn without a helper.

**ADR:** docs/adr/0017-a-formsets-layout-is-chosen-with-the-helpers-template.md

### D4: A helper's layout applies when stacked and not in the table

In the stacked layout each form is drawn as a single form, so a layout applies to each in turn. In
the table a layout object such as a fieldset or a row of columns has no meaning inside a table row.
The table templates crispy-forms users know take the form's visible fields in order and ignore the
layout, and the pack does the same.

**ADR:** none. It matches crispy-forms' behaviour, which the README already makes the rule.

### D14: A helper layout decides whether a delete or order input is drawn

In the stacked layout a helper layout is applied to each form, and django-crispy-forms draws only
the fields a layout names, plus hidden ones. A laid-out formset therefore shows a delete or order
input only when the layout names `DELETE` or `ORDER`. The pack does not add them back, because
the README makes django-crispy-forms' documented behaviour the rule, and the README says what to
write.

**Why**: matching django-crispy-forms. **Revisit if**: a developer reports the omission as a
surprise.

**ADR:** none — django-crispy-forms' own behaviour, stated in the README.

## The table

From 006.

### Clarifications (006, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 006 files linked above.

- Q: In the table layout a field's label sits in the column heading, away from the inputs. How do the inputs stay named for assistive technology? → A: Every input in a table row keeps a programmatic name and description of its own, taken from its field's label and help text, even though the label is shown once per column.

### D3: In the table, labels are column headings and every input is still named

A table with a visible label in every cell repeats itself, and a table with labels only in the
headings leaves each input unnamed for a screen reader. G3 does not allow the second. So the label
is shown once per column and each input carries a programmatic name and description of its own. How
that is done in markup is a planning question.

**ADR:** none. It follows from G3 and binds only the table template.

### D10: In the table, a form's own errors sit in its row's first cell

D5 left a cell or a row of its own to planning. A row of its own would mean a form with an error
takes two rows, which breaks the one structural promise the specification makes about the table,
one body row per form, at the moment a script reading the rows needs it. So a form's form-wide
errors, and its hidden fields' errors with them, are drawn in the row's first cell ahead of the
field, in an element whose id is the form's prefix followed by `_errors`, and the row names that
element with `aria-describedby`. The form's hidden fields sit in the same cell.

**Why**: FR-005 and FR-011 together. **Revisit if**: a look at the drawn table finds the first cell too
narrow to read an error in.

**ADR:** docs/adr/0018-in-a-table-every-form-is-exactly-one-row.md

### D11: A formset with no forms draws no table

The specification leaves whether an empty table shows its headings to the build. Headings with no
rows would have to come from `formset.empty_form`, which the pack otherwise never touches, and an
empty table says nothing. The management form, any formset-wide error and the helper's buttons
are still drawn, so the page submits as a valid empty formset.

**Why**: the simplest thing that meets US1.6 in the table. **Revisit if**: django-mvp's row
adding needs the headings on the page before the first row exists (#13).

**ADR:** docs/adr/0018-in-a-table-every-form-is-exactly-one-row.md

## Where each error goes

From 006.

### Clarifications (006, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 006 files linked above.

- Q: Where does an error go when it belongs to one form but to no single field? → A: With that form: inside the form in the stacked layout, and in or directly beside that form's row in the table layout. Only errors that belong to the formset as a whole are shown apart from the forms, once.

### D5: Where each kind of error goes

The issue says errors sit "beside the row they belong to". A formset has three kinds. A field's
error goes with its input, as in a single form. A form-wide error goes with that form: inside it
when stacked, in or directly beside its row in the table. A formset-wide error belongs to no row,
so it is shown once, apart from the forms. Whether the table uses a cell or a row of its own for a
form-wide error is left to planning.

**ADR:** none. Placement inside one feature's templates.

## What the pack draws, and what it leaves to others

From 006.

### Clarifications (006, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 006 files linked above.

- Q: Does the pack draw a spare, empty form for a script to copy when a row is added? → A: No. Adding rows in the browser is outside this package. The pack guarantees only that each form is one distinguishable unit in the output: one container per form when stacked, one table row per form in the table.

### D6: No empty form and no promised script hooks

django-mvp has to add rows in the browser, and a script that does so usually copies a spare empty
form. Drawing one would put half of that behaviour in this package, which the maintainer ruled out.
The specification promises only that each form is one distinguishable unit. What django-mvp needs
beyond that could not be settled from this repository's documents, so it is filed as issue #13 and
does not block the feature.

**ADR:** none. The boundary is already Article XII. The open part is tracked in #13.

### D12: A formset's media is drawn once

The single-form template draws `form.media` when the helper asks for it. Included per form that
would repeat every script and stylesheet for every form, so the formset templates draw
`formset.media` once and include each form with media off.

**Why**: the same assets, once. **Revisit if**: never expected.

**ADR:** none — a detail of two templates that nothing downstream inherits.

### D13: A stacked form's container is a bare element

Each stacked form is drawn in a `<div>` of its own with no class, id or attribute, and a daisyUI
`divider` at the head of every one but the first. What a script needs to find a form's container
is the open question in #13, and nothing is promised ahead of its answer.

**Why**: D6. **Revisit if**: #13 settles on a hook.

**ADR:** none — deliberately promises nothing until issue #13 is answered.

### D18: The CSRF token is drawn whether or not the form element is

With `form_tag` off on a post formset, the token input is still drawn, outside any form the pack
draws. The single-form template has always done this, and so do the packs written for
django-crispy-forms: a developer who turns the form element off writes their own around the
output, and the token has to be inside it.

**ADR:** none — the single form's existing behaviour, kept the same for a formset.

## Reviews and checks

From 006.

### D15: Review of the plan, applied

One review read the plan from three angles and approved it with two medium and three low
findings. None forced a re-plan. Each was applied as an edit to the plan or the tasks:

- The table gets the same form-element test the stacked layout has (FR-016).
- The table's hidden fields and round trip are tested on a model and an inline formset too
  (SC-001).
- The management form is drawn field by field, so damaged management data shows the formset-wide
  error and not Django's own list beside it.
- The single form a formset's field is compared with is built the way Django builds a formset's
  forms, without the `required` attribute.
- The table's rows-and-columns class is written once, in one task.

**ADR:** none — a record of review edits, each already in the plan.

### D16: Additions to shared test files are accepted

The check for changed tests flags `tests/conftest.py` and `tests/test_pack/test_independence.py`
after each story. Every change there is an addition the tasks name: new fixtures, and new
states in the list of forms whose classes are checked. No existing test or assertion was altered.

**ADR:** none — a record of a check's outcome for this feature.

### D19: Code review, applied

One review read the finished branch and approved it with five low findings and no finding at
medium or above. All five were fixed, in one small task made directly because each was a sentence
or a test of a few lines: two README sentences (a layout naming `DELETE` on a formset whose extra
forms have none, and a deleted form's own field errors), and three tests (damaged management
data, escaping of a row's own error and a column heading, and no spare empty form). Each new test
was seen to fail with the template broken on purpose.

**ADR:** none — a record of review edits.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **Each stacked form is a fieldset panel, not a bare element** (D13: "Each stacked form is drawn in a `<div>` of its own with no class, id or attribute, and a daisyUI `divider` at the head of every one but the first"; R3: "the stacked template includes `display_form.html` once per form"; R10's `divider` row). Since pull request #231 (ADR 0068), `daisyui/uni_formset.html` draws each form with the tag `daisyui_stacked_form`, which renders `daisyui/display_form.html` for the form and draws it inside `daisyui/layout/fieldset.html` through `draw_panel`, as a `Fieldset` is drawn (FS-003). No divider is drawn. A collapsible panel's ids start with `<form prefix>-panel`; issue #13, on what django-mvp needs from the output, is still open.
- **The table is drawn inside a panel, by a fifth template** (R1: "The table is a fourth, reached only through `helper.template`"). `daisyui/table_inline_formset.html` is still the template a helper names, and it draws the table with the tag `daisyui_table_panel`, which renders `daisyui/table_inline_formset_table.html` inside a panel carrying `min-w-0` (`TablePanel.css_class`) and draws nothing for a formset with no forms (D11, ADR 0068). A replacement of `daisyui/table_inline_formset.html` that changed the table now needs to replace the second template (CHANGELOG).
- **The error text no longer carries `text-error`, and the formset's alert carries `text-base-content`** (R10: "`text-error` | a row's form-wide errors"; "`alert alert-error alert-soft` | formset-wide errors"). Since pull request #95, which made the pack legible under every theme (FS-026), a row's form-wide errors are drawn in `<div id="<prefix>_errors" role="alert">` with no class (`daisyui/table_inline_formset_table.html`), and `daisyui/errors_formset.html` writes `alert alert-error alert-soft text-base-content`. The table's header carries `text-base-content` too.
- **A table row's form-wide errors are named by the row alone** (R7 and D10: "the `<tr>` names that element with `aria-describedby`"). That is still what `daisyui/table_inline_formset_table.html` writes, and screen readers do not announce a description on a `<tr>`; https://github.com/django-mvp/django-mvp-forms/issues/346 proposes naming it from each input of the row as well.
- **A panel's legend is template source** (the panels came after these sections). `draw_panel` renders the legend with `Template(panel.legend).render(context)`, so a value a person typed must reach it through the context; https://github.com/django-mvp/django-mvp-forms/issues/345 covers the documentation.
