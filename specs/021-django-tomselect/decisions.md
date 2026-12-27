# FS-021 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/014-django-tomselect-support/decisions.md (all of it: the opening and D1 to D15)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/014-django-tomselect-support/spec.md (Clarifications: their opening and all five questions)

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old 014 files linked above (django-tomselect support). Within these sections FS-026 names the specification of legibility under every theme (014 called it FS-012), and "013" the support-window specification that ADR 0080 retired. The decisions were taken before the pack linked the stylesheet itself (ADR 0074) and before the package's own Tom Select widgets were drawn by the same stylesheet (ADR 0055); the section that closes this file says where the code now differs. The sketch and the plan some sections name are the old folder's `sketch.md` and `plan.md`, which stay there at the source commit with its `tasks.md` and are not carried over.

## The reading of the request

From 014.

Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (014)

Five ambiguities were found while the specification was written. Each was resolved from what the maintainer said when the
feature was agreed, the goals, the constitution and the decision records. Longer rationale is in
`decisions.md`.

## The stylesheet: shipped, linked, scoped and checked

From 014.

### Clarifications (014)

- **Q: Tom Select builds its control and its dropdown in the browser, under class names of its
  own. The pack ships no stylesheet. How can the control be made to match?**
  A: The package ships a stylesheet, `tomselect.css`, for django-tomselect's controls and nothing
  else. The developer adds it to their own pages. The pack never loads it, and neither does the
  widget. Each third-party package supported later gets a stylesheet of its own, and there is
  never one stylesheet for all of them. Article XIV is amended to allow this. Recorded as FR-001
  to FR-006.

- **Q: Against which themes is legibility checked?**
  A: daisyUI's `light` and `dark`. The check over every shipped theme that FS-026 runs for the
  pack's own markup is not extended to this stylesheet. Recorded as FR-014.

### D1. The package ships a stylesheet, and the developer loads it

**What was ambiguous:** Article XIV says the pack ships no stylesheet and defines no class. Tom
Select builds its control in the browser under class names of its own, so there is no template of
the pack's to put daisyUI classes on.

**Chosen:** the package ships `tomselect.css`, for django-tomselect's controls only. The developer
adds it to their pages. The pack and the widget never load it. Each third-party package supported
later gets a stylesheet of its own, never a shared one. This is the maintainer's ruling, given
when the feature was agreed.

**Why:** a stylesheet the widget loaded would arrive on pages whose owner never chose it, and one
shared stylesheet would grow with every package supported and be paid for by projects that use
none of them. Article XIV is amended and not waived: the pack's own templates still define no
class and need no stylesheet.

**ADR:** docs/adr/0042-one-optional-stylesheet-for-each-supported-package.md

### D2. Legibility is checked under `light` and `dark` only

**Chosen:** the stylesheet's pairings are held to FS-026's contrast standard under daisyUI's
`light` and `dark` themes. The check over every shipped theme is not extended to it. This is the
maintainer's ruling.

**Why:** the stylesheet names no colour of its own (FR-004), so under any other theme it draws
what that theme's variables give a stock control. A shortfall there is the theme's, and ADR 0034
already says how one of those is handled.

**ADR:** docs/adr/0043-a-supported-packages-stylesheet-is-checked-under-light-and-dark.md

### D7. The stylesheet may reach a box that holds an open control

**What was ambiguous:** FR-003 first said every rule applies only inside a control or its
dropdown. The approved sketch needs three rules that do not: one hides django-tomselect's status
element, and two let a modal box and a table's scroller overflow while a dropdown in them is open.

**Chosen:** FR-003 names those three. A page with no control is still drawn exactly as before.

**Why:** the maintainer approved the screens that need them, and SC-004 is the promise the
requirement exists to keep.

**ADR:** none. The scope test's list of exceptions is the record.

### D8. Article XIV is amended in its own pull request

**Chosen:** the amendment FR-006 asks for is made in a pull request of its own, which merges
before this one. The README sentences and the decision records change here.

**Why:** the constitution says a rule is changed in its own pull request and then the work is
done.

**ADR:** none. The constitution's own footer records the amendment.

### D13. FR-004's radius and border width are the frame's

**Chosen:** "every colour, radius, border width and field size from the theme" is read as the
frame of the control, of a tag and of the dropdown. The loading ring and the dropdown's spinner
are shapes with a stroke of their own. The test holds colour only.

**Why:** a ring's stroke is not a border the theme sizes. The maintainer approved both on screen.

**ADR:** none. A reading of one requirement, local to this feature's test.

## What the support covers

From 014.

### Clarifications (014)

- **Q: Which of django-tomselect's widgets are covered?**
  A: The four that draw a select: single and multiple, each for a model-backed field and for a
  field with plain choices. The token widget, which draws a search filter and not a select, is
  not. Recorded as FR-007.

- **Q: What does "tagging" mean here?**
  A: A control that holds several values, shows each as a tag a person can remove, and offers to
  add a value that is typed and does not exist yet. django-tomselect already provides the
  behaviour. This feature draws it. Recorded as FR-016 to FR-019.

### D4. Attached text, joined buttons and joined groups are left as they are

**Chosen:** this feature does not say what the pack draws when a django-tomselect control is put
inside a layout object that attaches text or joins fields. The README says these are not
supported.

**Why:** the maintainer ruled them out of this feature. Fixing a behaviour for them now would be
specifying something nobody has asked for.

**ADR:** none. Nothing is decided here beyond leaving the pack as it is.

### D15. A floating label is left as it is, like attached text

**What was found:** the specification said a floating label stated for the form is passed over
for these controls. The pack floats a label on any select, and it cannot tell a django-tomselect
select from another without either importing django-tomselect or changing the rule for every
widget that names a template of its own.

**Chosen:** the edge case is brought into line with D4. A floating label is not supported for
these controls, the README says so, and the pack draws what it drew before.

**Why:** the maintainer ruled floating labels out of this feature. A pack-wide change to which
widgets float would reach projects that have nothing to do with django-tomselect.

**ADR:** none. The README's list of what is not supported is the record.

### D6. Two plugins are covered, and the rest wait for a request

**Chosen:** the support covers the clear button and the remove button. The dropdown header, the
dropdown footer, the search input inside the dropdown and checkboxes beside the options are not
covered. This is the maintainer's ruling, given when he approved the specification.

**Why:** the first two stories cannot be delivered without those two. Every other plugin is
styled when a project needs it, which is how the package takes on fields and widgets in general
(Article XV).

**ADR:** none. The README's list of covered plugins is the record.

### D5. The supported django-tomselect releases sit outside the declared Django and daisyUI versions

**What was ambiguous:** 013, the support-window specification since retired by ADR 0080, declares the versions of Django, django-crispy-forms and daisyUI
the package supports and promises a period for each new release. Nothing said whether a supported
third-party package joins that declaration.

**Chosen:** it does not. The README names the django-tomselect releases the support is tested
against, with no period promised.

**Why:** G12 is aspirational and the package is complete without it. A promise to follow another
optional package's releases within a fixed time would make the window depend on something most
host projects do not install.

**ADR:** none. The README's statement is the record.

## Grouping

From 014.

### Clarifications (014)

- **Q: django-tomselect draws a group heading in the dropdown, but has no setting that says which
  group an option fetched from the server belongs to. Who fills that gap?**
  A: This package does, in its support for django-tomselect. A developer names the group of each
  option in one documented place and writes no template. Recorded as FR-020 to FR-023.

### D3. Grouping is added here, though it is behaviour and not look

**What was ambiguous:** django-tomselect draws a group heading but has no setting that tells Tom
Select which group an option fetched from the server belongs to. Supplying one goes beyond
drawing.

**Chosen:** this package supplies it, as part of its support for django-tomselect. The maintainer
asked for grouping by name and confirmed that it must work without a template of the developer's.

**Why:** every project that needs groups carries the same small template today. The way it is
supplied is for the plan. Whatever the plan chooses must touch django-tomselect only through
places it offers for the purpose, and is retired if django-tomselect gains a setting of its own.

**ADR:** docs/adr/0044-grouping-is-added-by-extending-django-tomselects-template.md

## Starting a control that htmx swaps in

From 014.

### D10. htmx start-up is django-tomselect's setting, set once

**Chosen:** the README tells a host project that swaps forms in with htmx to set `use_htmx` in
django-tomselect's default configuration. The package changes nothing to make it automatic.

**Why:** it is what django-tomselect provides for the purpose, and FR-026 allows what
django-tomselect already asks for.

**ADR:** none. The README's section is the record.

## What stays django-tomselect's, and how the support is tested

From 014.

### D11. Three behaviours of django-tomselect are recorded and left alone

**Chosen:** typed text staying in a multiple control after a pick, the message an empty required
control gives, and the Tab key stopping inside an open dropdown are each an issue in this
repository. Nothing here patches them.

**Why:** the specification's assumptions say this package does not patch django-tomselect's
scripts.

**ADR:** none. The three issues are the record.

### D14. A field with no help text is described by an element that is not there

**Chosen:** recorded, not fixed. django-tomselect writes `aria-describedby` naming a help-text
element whether or not the field has help text. The pack's own value wins on a field in error.
It joins the behaviours of D11 as an issue in this repository.

**Why:** the attribute is django-tomselect's to write.

**ADR:** none. The behaviour is django-tomselect's, and the issue is the record.

### D9. Nothing in the suite runs a browser

**Chosen:** the suite holds the pack's markup, the stylesheet's structure and its contrast. What
a browser does with the rules was measured once during the sketch and is checked by hand by the maintainer
at review.

**Why:** the repository has no browser tests and its workflow installs none. Adding one for a
feature that serves an aspirational goal would cost every later change a slower suite.

**ADR:** none. Local to this feature.

### D12. No test that a state has a rule

**Chosen:** the suite does not hold a table of states and the selectors that draw them. The review of
the plan found that such a test can fail only when someone removes a rule on purpose, which the
testing standard calls a change detector.

**Why:** the states are on the demo page and are checked by hand at review. The legibility test still
fails when a rule it reads a colour from goes.

**ADR:** none. Local to this feature's tests.

## Where the code differs

Checked against the code at the source commit. Each item names the old text that no longer matches, and what the code does instead.

- **The pack links the stylesheet; the developer no longer loads it** (Clarification Q1: "The developer adds it to their own pages. The pack never loads it, and neither does the widget"; D1; R2: "Our file is in the page's head"). `FieldInput.stylesheet` in `mvp_forms/templatetags/daisyui.py` returns `<link rel="stylesheet" href="…/mvp_forms/tomselect.css">` for a django-tomselect widget, or a multi-widget with one among its parts, and `FieldInput.render` writes it straight after what django-tomselect draws. A page that drew django-tomselect's controls without the file had results it could not see or click, two carets on a single control and the status line showing, and packages that draw their fields with django-tomselect's widgets, such as django-controlled-vocabularies, never reach a developer with an instruction to load it ("Draw django-controlled-vocabularies' concept fields as the pack's own", 9ff6726, 2026-12-03; ADR 0074, which supersedes that part of ADR 0055; Article XIV amended in the same change). The old specification's FR-002 and User Story 1 already say the pack links it; the Clarification, D1 and the research predate the change.
- **The stylesheet draws every Tom Select control, not django-tomselect's alone** (FR-001: "for django-tomselect's controls only"; FR-006; Clarification Q1: "for django-tomselect's controls and nothing else"; ADR 0042). `mvp_forms/tomselect.css` also draws the controls of the package's own `TomSelect` and `TomSelectMultiple` widgets (FS-019), whose media names it (ADR 0055, which supersedes ADR 0042), and holds the toolbar dropdown's rules for a control in its panel (FS-020). The rule that each supported package has a file of its own and never shares one is unchanged. https://github.com/django-mvp/django-mvp-forms/issues/355 lists the old FR-001 and FR-006 as out of date.
- **Eighteen selectors reach outside a control, not three** (D7: "FR-003 names those three"). `NAMED_EXCEPTIONS` in `tests/tomselect_stylesheet.py` holds 18 selectors: the status element django-tomselect hides with `visually-hidden` (1); the boxes that show what overflows them while a dropdown inside is open, daisyUI's `.modal-box`, the scroller `.overflow-x-auto` and two rules on the body of a toolbar dropdown's panel (4); a daisyUI select frame around a control, four `.select:has(…)` rules and the select Tom Select hides inside one (5); a form and a fieldset around a list that fills its container (2); and the list of a select marked `data-open-list` (6). The last eight are FS-019's, the toolbar two FS-020's. `TestTheScopeOfTheStylesheet::test_every_selector_is_inside_a_control_or_a_named_exception` holds them, and a page with no control is still drawn as before.
- **Every selector inside a control starts with `html:root`, not `:root`** (R2). The stylesheet's opening comment says why: `html:root` "adds an element and a pseudo-class to selectors that otherwise match theirs class for class", as ADR 0042 and ADR 0055 record.
- **The suite runs a browser** (R7: "The suite renders templates in Python and has no browser"; D9: "Nothing in the suite runs a browser"). Tests marked `e2e` run in Chrome (ADR 0046). `tests/test_controlled_vocabularies_e2e.py` opens django-tomselect controls drawn for django-controlled-vocabularies' fields and checks that the list can be clicked, that a single control draws one caret, that the status line is hidden and that a select marked invalid draws its control in the error colour; `tests/test_tomselect_e2e.py::TestTheClearButtonWithTheStylesheet` checks a django-tomselect control's clear button, and `TestTomSelectComesWithTheMedia` and `TestAControlForEachSelect` check that django-tomselect's script and the package's own widgets live together on one page. What a dropdown does in a modal, in a table formset and in content htmx swaps in, tagging and grouping in the browser, are still not tested.
- **A module of the package imports django-tomselect** (FR-008; FR-032: "the package imports nothing from it"; R7; the README's "django-tomselect": "no module of the package imports it"). `mvp_forms/countries.py` imports `django_tomselect.app_settings` and `django_tomselect.autocompletes` inside a `try`, where django-tomselect is installed, for `CountryAutocomplete` and `country_config` (FS-023; ADR 0073). `SUPPORTED_PACKAGE_MODULES` in `tests/test_pack/test_independence.py` lets that one module import it, and `pyproject.toml`'s `tomselect` extra names `django-tomselect>=2026.6.2` for it. django-tomselect is still no dependency of the package without the extra, and no other module imports it.
- **The pack recognises a django-tomselect widget by the modules of its classes** (ADR 0053: "No module of the package recognises a supported package's class, by import or by name"). `FieldInput.is_django_tomselect` reads whether any class in the widget's MRO comes from a module starting `django_tomselect`, for the link and for `FieldInput.attached_tag` (9ff6726; ADR 0074 needs the pack to know the control). https://github.com/django-mvp/django-mvp-forms/issues/355 lists ADR 0053 among the records that state a reversed rule.
- **Text inside a control's frame is drawn in a `<div>`** (D4 and D15: the pack "draws what it drew before" for attached text and a floating label). Where the frame of a django-tomselect control holds text, its label in a form that draws no labels (FS-002) or text a layout attached (FS-011), `FieldInput.attached_tag` makes the element a `<div>` rather than a `<label>`, since a press in a label is passed to the select Tom Select has hidden (5ef4129, 9ff6726; FS-019). The README's "What is not supported" still lists attached text, joined buttons, a joined group and a floating label as unsupported.
- **The three behaviours of D11 and the attribute of D14 are issues, two of them closed** (D11, D14, R9). https://github.com/django-mvp/django-mvp-forms/issues/145 (typed text stays in a multiple control) and https://github.com/django-mvp/django-mvp-forms/issues/147 (Tab stops inside an open dropdown) are closed as not planned, the second because it could not be reproduced on Django 6.1. https://github.com/django-mvp/django-mvp-forms/issues/146 (a required control submitted empty reports an invalid choice) is open, and D14's `aria-describedby` naming a missing help-text element is recorded in https://github.com/django-mvp/django-mvp-forms/issues/148, beside the `{% tomselect_media %}` tag of R8. The README's "Tagging" states the first as Tom Select's default.
- **The releases tested sit beside a statement of tested versions that promises nothing** (D5, R8). ADR 0080 retired the support window D5 compares against: the README's "Tested versions" says what the suite runs on, and the README's "The release tested" says django-tomselect 2026.6.2, "which the development dependencies name as the least release", as `pyproject.toml` and `uv.lock` agree.
