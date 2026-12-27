# FS-019 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/017-tom-select-widgets/decisions.md (all of it: the opening and D1 to D8)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/017-tom-select-widgets/spec.md (Clarifications: those of 2026-10-11, their opening and all seven questions, and those of 2026-10-18, their opening and all five questions)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 017 files linked above (Tom Select widgets for choice fields). Within these sections FS-021 names the django-tomselect specification (017 called it FS-014). The widget for django-timezone-field, which joined the same specification later as its User Story 8, is FS-024; nothing below is about it. The old folder's `plan.md` and `tasks.md`, which D8 names, stay there at the source commit and are not carried over.

## The reading of the request

From 017.

Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
maintainer confirmed the reading of the feature on 2026-10-11. Everything below that he did not
rule on directly is his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

## Two widgets, the settings they take, and what they leave out

From 017.

### Clarifications (017, 2026-10-11)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 017 files linked above.

The maintainer confirmed the reading of the feature before this was written: two widgets, the
options they take from Python, what is left out, and that the feature has no sketch. Seven ambiguities
were then found while the specification was written. Each was resolved from that conversation, the goals, the
constitution and the decision records. Longer rationale is in `decisions.md`.

- **Q: What are the widgets called, and where do they live?**
  A: `TomSelect` and `TomSelectMultiple`, in `mvp_forms.widgets`, beside Django's `Select` and
  `SelectMultiple`, which they stand in for. Recorded as FR-001.

- **Q: Which of Tom Select's settings can be stated from Python?**
  A: A placeholder, a clear button, a remove button on each chosen value, and the largest number
  of values that may be chosen. These are the settings a short list needs and each is plain
  data. Anything else, including every setting that is a JavaScript function, is reached through
  the event the script sends with the Tom Select instance. Recorded as FR-006 to FR-009 and
  FR-022.

- **Q: Is there a limit on the number of options?**
  A: None is enforced. Every option the field has can be found by typing, however many there
  are. The README says the widgets suit a list short enough to send with the page, and names
  django-tomselect as the answer for a long one, since every option is written into the page each
  time the form is drawn. Recorded as FR-005 and FR-030.

- **Q: How does a developer mark one option as unavailable?**
  A: Django has no argument for that, and this feature adds none. A developer who needs it writes
  the `disabled` attribute on the option from a subclass, the way they would for a stock select.
  The control shows such an option and does not let it be chosen. Recorded as FR-011.

### D1. Two widgets, and no field

**Chosen:** `TomSelect` and `TomSelectMultiple`, widgets a developer names on any choice field.

**Why:** the feature changes how a choice is made in the browser and nothing about what a valid
choice is. Django's own choice fields already hold that rule, so a field of the package's would
duplicate them. Two widgets follow Django's `Select` and `SelectMultiple`, whose places they take.

**Confirmed by the maintainer.**

**ADR:** none — two widgets beside Django's own is the ordinary shape, nobody would ask why

### D3. Four settings from Python

**Chosen:** a placeholder, a clear button, a remove button on each chosen value, and the largest
number of values. Everything else is reached through the event.

**Why:** these are plain data and are what a short list needs. Carrying every Tom Select setting
would mean following its API, and many settings are functions that cannot be written in Python.

**Confirmed by the maintainer.**

**ADR:** docs/adr/0054-the-tom-select-widgets-bring-one-script-that-starts-controls.md

### D6. No way to mark an option unavailable from Python

**Chosen:** the control respects the `disabled` attribute on an option and the widgets add no
argument for writing it.

**Why:** Django's choice fields have no such argument either. A developer writes the attribute
from a subclass, as for a stock select. Inventing an argument here would give these two widgets a
feature Django's own select widgets lack.

**Self-resolved.** The reading suggested unavailable options could show greyed out, which this
delivers.

**ADR:** none — the widgets add nothing here, so there is nothing to explain later

## Tom Select comes with the widgets, and one stylesheet draws it

From 017.

### Clarifications (017, 2026-10-11)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 017 files linked above.

- **Q: Who supplies Tom Select?**
  A: The package, decided in [#240](https://github.com/django-mvp/django-mvp-forms/issues/240).
  It ships a pinned copy of Tom Select's complete build and its stylesheet, and the widgets'
  media names them with the package's stylesheet and the script that starts each control, so a
  page that renders the form's media needs nothing else. A Tom Select the page already holds,
  django-tomselect's included, is kept. Recorded as FR-012, FR-016 to FR-021 and FR-025.

- **Q: The stylesheet `mvp_forms/tomselect.css` was shipped for django-tomselect, and ADR 0042
  gives each supported package a stylesheet of its own. Do these widgets get another?**
  A: No. That stylesheet styles Tom Select's own parts, and these widgets build the same parts.
  A control from this package and one from django-tomselect are drawn by the same rules and look
  the same on one page. The decision record is rewritten to say the stylesheet serves Tom Select
  controls from either source. Recorded as FR-012, FR-013 and FR-032.

### D2. The package ships Tom Select

**Chosen:** the package ships the widgets, one script, and a pinned copy of Tom Select's complete
build and its stylesheet with Tom Select's licence. The widgets' media names all of them, with the
package's stylesheet, and the copy runs only on a page that has no Tom Select yet. Decided by the
maintainer in [#240](https://github.com/django-mvp/django-mvp-forms/issues/240).

**Why:** django-mvp depends on this package, and a django-mvp page gets every other asset its
components need from the packages it installs. A widget that worked only after the project found,
pinned and loaded Tom Select was the exception, and a page without it showed a plain select. The
complete build is the one that registers every plugin the widgets name. django-tomselect's script
defines plugins of its own on its copy, so the package's copy keeps a copy the page already holds
rather than replacing it.

**ADR:** docs/adr/0054-the-tom-select-widgets-bring-one-script-that-starts-controls.md

### D4. One stylesheet for Tom Select controls from either source

**Chosen:** these widgets are drawn by `mvp_forms/tomselect.css`. The package ships no second
stylesheet.

**Why:** the stylesheet's rules are written against Tom Select's own parts. A second file would
repeat them and the two would drift, and a page using both kinds of control would load both. ADR
0042 says each supported package has a stylesheet of its own and that this one applies only to
django-tomselect's controls. Its purpose, that a project pays only for what it uses, still holds:
a project using either kind of control loads one file. A new record supersedes it to say so.

**Confirmed by the maintainer.**

**ADR:** docs/adr/0055-one-stylesheet-draws-tom-select-controls-from-either-source.md

## The script, and controls added later

From 017.

### Clarifications (017, 2026-10-11)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 017 files linked above.

- **Q: How does a control get started in a formset row added in the browser?**
  A: The script starts it, whichever script added the row, as the mask script does for a masked
  input. The developer and django-mvp write nothing. Recorded as FR-019.

### D5. The script starts controls added later

**Chosen:** a select added to the page after it has loaded gets a control with no script from the
developer, including a formset row copied from the empty form.

**Why:** the mask script already does this for masked inputs (ADR 0045), and a developer who has
both kinds of widget in one formset should not have to start one of them by hand. The reading put
to the maintainer said the script would give django-mvp a way to start a control. Starting it
without being asked covers that case and every other script that adds a row.

**Self-resolved.** It does more than the reading said and asks less of django-mvp.

**ADR:** docs/adr/0054-the-tom-select-widgets-bring-one-script-that-starts-controls.md

## A counted control

From 017.

### Clarifications (017, 2026-10-18)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 017 files linked above.

The maintainer asked for the control the demo drew from a subclass, a count in place of the
tags with a tick on each chosen option (issue #182), to be a setting of the multiple widget, and
settled the questions the issue raised. They are recorded in ADR 0057.

- **Q: Is it one setting for the whole control or one per plugin?**
  A: One, `counted`, on `TomSelectMultiple`. It turns on both `checkbox_options` and
  `dropdown_input`. Recorded as FR-034.

- **Q: How are the two words in the control translated?**
  A: They are settings of the widget, `none_text` and `count_text`, whose defaults, "Nothing
  selected" and "selected", are translated. Recorded as FR-035.

- **Q: Should Backspace in an empty search box go on removing the value chosen last?**
  A: Yes. Tom Select's default is kept. Recorded as FR-036.

- **Q: Does the single widget get the search box in its dropdown as well?**
  A: No. `TomSelect` is unchanged. Recorded as FR-034.

- **Q: Where are the rules that draw it?**
  A: In `mvp_forms/tomselect.css`, under Article XIV: every colour from the daisyUI theme.
  Recorded as FR-037.

## How the feature reached the code

From 017.

### D7. No sketch

**Chosen:** the feature goes to planning without a prototype.

**Why:** the control's look was drawn and approved for django-tomselect in FS-021, and FR-013
requires these controls to match it. The demo page is new but shows nothing that has not been
seen.

**Confirmed by the maintainer.**

**ADR:** none — local to this feature's process

### D8. Review of the plan, before any code

One review read the plan through three lenses. Verdict: changes requested. Every finding was
applied to `plan.md`, `tasks.md` and `research.md`.

- **ARCH-001 (high).** The plan amended Article XIV inside this pull request. The constitution
  says a rule is changed in a pull request of its own, before the work it affects. The amendment
  was taken out of the plan and opened as its own pull request, which merges first.
- **SPEC-001 (medium).** The module's text check refuses a lazy translation. The placeholder
  accepts one and it is turned into text when the widget is drawn.
- **SPEC-002 (medium).** Tom Select does not carry `aria-describedby` to the input that takes
  focus. The script copies it.
- **SEC-001 (low).** The script passes Tom Select only the three settings it knows from the
  attribute.
- **ARCH-002 (low).** The browser tests for groups and unavailable options were cut to two.
- **SPEC-003, SPEC-004 (low).** A missing glossary term and a clearer README sentence about the
  empty form.

**ADR:** none — a record of a review, nothing downstream inherits it.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **The package ships Tom Select; the host project does not load it** (R9: "Tom Select is not a Python package and is loaded by the host project"; R4: "A page that loads it has a Tom Select with both plugins, so the package's script needs nothing else there"). The research was written before the decision of https://github.com/django-mvp/django-mvp-forms/issues/240, which D2 and the Clarifications already record. `mvp_forms/static/mvp_forms/vendor/tom-select/` holds Tom Select 2.7.0's complete build, its stylesheet, its licence and a README naming the npm files and their SHA-256. The script is wrapped so that it runs only on a page with no `window.TomSelect`. `TomSelect.Media` (`mvp_forms/widgets.py`) names Tom Select's stylesheet, then `mvp_forms/tomselect.css`, then the copy, then `mvp_forms/tomselect.js`. The change came in "Ship Tom Select with the Tom Select widgets" (06b88aa, 2026-11-08), which rewrote the old spec and decisions and ADR 0054, and left research.md and the old `plan.md` as they were (https://github.com/django-mvp/django-mvp-forms/issues/355 lists the plan). Tom Select is still no Python dependency, as R9 says. `tests/data/tom-select-2.5.2.complete.min.js`, the copy R6 adds, is still kept with the tests (`TOM_SELECT` in `tests/test_tomselect_e2e.py`). ADR 0054 says the script is tested against the copy the package ships, and against that older copy for a page that loads its own Tom Select.
- **The widgets take eight settings, not four** (D3: "a placeholder, a clear button, a remove button on each chosen value, and the largest number of values. Everything else is reached through the event"). Both widgets also take `open_list` (added in "Offer the list that stays open as a Tom Select widget option", 416fcdb, 2026-12-10, https://github.com/django-mvp/django-mvp-forms/issues/295), and `TomSelectMultiple` also takes `counted`, `none_text` and `count_text` (762abf0, 2026-10-18; ADR 0057 and the Clarifications of 2026-10-18). `open_list` is written as its own attribute, `data-open-list`, and is not among the settings in `data-tom-select`. Every other Tom Select setting is still reached through the event.
- **The script reads five settings from the attribute, not three** (D8, SEC-001: "The script passes Tom Select only the three settings it knows from the attribute"). `SETTINGS` in `mvp_forms/static/mvp_forms/tomselect.js` names `placeholder`, `maxItems`, `plugins` and `lockOptgroupOrder`, and `settings` also reads `render.option` and `render.item`, which `template` turns into functions that escape each `${data.name}` they fill in. `lockOptgroupOrder` and the two templates came with the country controls (FS-023) in "Country controls with a flag in each option" (8e5e807, 2026-11-27), whose `FlaggedOptions.control_settings` (`mvp_forms/countries.py`) writes them. `TomSelect` and `TomSelectMultiple` still write only `placeholder`, `maxItems` and `plugins`. ADR 0054 and the README's "What the script does" and "What is not supported" still say the script reads three names and passes nothing else.
- **Eighteen named exceptions, not three** (R2: "Every selector in `mvp_forms/tomselect.css` is written against `.ts-wrapper`, `.ts-control` and `.ts-dropdown`, with three named exceptions"). `NAMED_EXCEPTIONS` in `tests/tomselect_stylesheet.py` now lists eighteen selectors that reach outside a control: the element django-tomselect announces a choice in; daisyUI's modal box, the body of a toolbar dropdown's panel (two) and the scroller around a table, each holding an open control; four rules for a daisyUI select frame that holds a control and text (the field's label in a form that draws no labels, or attached text) and one for the select Tom Select hides inside such a frame; two for a form and a fieldset around a list that fills its container; and six for the list of a select marked `data-open-list`, which sits beside its select. `tests/test_pack/test_tomselect_stylesheet.py::TestTheScopeOfTheStylesheet::test_every_selector_is_inside_a_control_or_a_named_exception` holds the stylesheet to that list.
- **The pack names `TomSelect` once** (R1: "The pack needs no change for the two widgets to be drawn as its own"). The select is still drawn as any select is (`forms.Select: "select"` in `FieldInput.components`, `mvp_forms/templatetags/daisyui.py`). Since 5ef4129 (2026-10-19), `FieldInput.attached_tag` makes the frame that holds attached text, or the field's label in a form that draws no labels, a `<div>` rather than a `<label>` for a `TomSelect`, a `TomSelectMultiple` or a django-tomselect control, because a press anywhere in a label is passed to the select Tom Select has hidden. The same commit made `tomselect.js` open the control when a person presses its frame, and "Open a Tom Select box on a press on its padding" (f50795a, 2026-12-22) made a press on the wrapper's own padding open or close it.
- **The script copies `aria-describedby` alone** (D8, SPEC-002: "Tom Select does not carry `aria-describedby` to the input that takes focus. The script copies it"). This is still all `apply` copies. A field in error carries `aria-invalid="true"` and a required one `required` on its select, and neither reaches the input that takes focus, so a screen reader is not told the field is invalid or required (https://github.com/django-mvp/django-mvp-forms/issues/338).
