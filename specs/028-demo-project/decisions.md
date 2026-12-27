# FS-028 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/001-text-inputs/decisions.md (D7, D20 and D21; D23, also FS-001's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/002-choice-boolean-file-inputs/decisions.md (D21; D8, also FS-002's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/003-structure-and-button-layout-objects/decisions.md (D8, D16, D18 and D20; D15 and D21, also FS-003's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/004-field-decorating-layout-objects/decisions.md (D10 and D17)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/005-container-layout-objects/decisions.md (D13 and D16; D8, D15 and D18, also FS-005's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/006-formsets/decisions.md (D17)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/007-size-colour-variant/decisions.md (D20, also FS-006's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/008-boolean-toggle-switch/decisions.md (D17)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/010-rating-and-range-inputs/decisions.md (D19 and D20; D18, also FS-009's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/decisions.md (D19; D20, also FS-011's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/012-legible-under-every-theme/decisions.md (D26; D12, the last finding of D21 and the first finding of D28, also FS-026's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/015-input-mask-widgets/decisions.md (D20, D23, D25 and D28; D21, also FS-016's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/016-partial-date-field/decisions.md (D18)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/021-country-controls/decisions.md (D9 and D10; D3, also FS-023's)

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old file named in its opening line ("From 001." is the old folder `001-text-inputs`, and so on, as linked above). The decisions were taken for the demo project as it was before its pages were rebuilt as Markdown with live examples (https://github.com/django-mvp/django-mvp-forms/pull/202); the forms, views, pages and tests they name were removed or replaced then, and the section that closes this file says what the demo does now. Sections marked "also" another specification are kept there too, because they bear on the feature as well as on its demo page. Where a section names an old folder's `plan.md`, `tasks.md` or `sketch.md`, that file stays in the old folder at the source commit and is not carried over.

## One page for each feature, and no prototype first

From 002. Also FS-002's.

### D8. One demo page, and no prototype before the build

**Ambiguous:** How many demo pages the feature adds, and whether its screens need to be agreed by
eye before it is built.

**Chosen:** One page showing every input in every state (FR-021). No prototype first.

**Why:** Every input is daisyUI's stock input, and the README settles a close call in favour of
stock markup, so there is no design of the pack's own to judge in advance. The demo page is there
for looking at the result.

**ADR:** none — local to this feature

From 003.

### D8. Demo pages use text fields only

**Decision:** The demo pages for this feature use the fields FS-002 draws.

**Why:** This feature depends on issue #5 and not on issue #6. Using a select or a checkbox on its demo pages would add a dependency the feature request does not have.

**ADR:** none — a demo arrangement

From 004.

### D10. One demo page for each kind of decoration

**Chosen:** six demo pages, one per user story, each showing its layout objects valid and with an
error (FR-030). The roadmap asks for a demo page for each, and a page per kind keeps each story's
page in the story that builds it.

**Rejected:** one page for all nine. It would be owned by no story and be finished only when the
last one is.

**ADR:** none. It concerns the demo project only.

From 005. Also FS-005's.

### D8. Four demo pages, and no prototype before the build

**Ambiguous:** the roadmap says "a demo page for each".

**Chosen:** one page each for tabs, accordion, modal and alert. Three of them can be submitted with invalid data to show the error case. No prototype stage: the markup is stock daisyUI and its structure is the documented one, so there is no new design to judge by eye.

**ADR:** none — a choice about the demo project and the order of work, which nothing downstream inherits.

From 012. Also FS-026's.

### D12. No sketch before the build

**Chosen:** the feature goes to the build without a prototype. The demo page gathers forms the
demo project already shows and adds a theme chooser, and the README section is text.

**ADR:** none. It is about how this feature was built, not about the pack

## Standalone pages on daisyUI's CDN install

From 001.

### D7. A standalone demo page beside the shell page

**Ambiguous:** the demo project runs on django-mvp's shell and its packaged stylesheet, which says nothing about whether the pack works from the CDN build.

**Chosen:** the demo offers the same form on a second page that takes its styling from daisyUI's CDN build alone.

**Why defensible:** it is the only place someone reviewing a change can see the "no build step" claim with their own eyes. The claim itself is checked by comparing emitted classes with the build, not by looking.

**ADR:** none. It concerns the demo project only.

From 004.

### D17. One standalone page for all six kinds

**Chosen:** six shell pages, as D10 has it, and one standalone page that draws the forms of all
six on daisyUI's CDN install alone, which is what SC-005 is checked against. FS-005 did the same
for its four.

**ADR:** none. It concerns the demo project only.

From 005.

### D13. One standalone demo page for all four

**Ambiguous:** FR-024 asks for one demo page for each of the four. The earlier features also gave
each page a twin outside the shell.

**Chosen:** four pages on the shell and one standalone page that draws all four forms.

**Why defensible:** the standalone page exists to show the four working on daisyUI's CDN install
alone (SC-003). One page shows that as well as four would, and the shell pages are the ones
FR-024 counts.

**ADR:** none — a choice about the demo project, which is not distributed.

### D16. Which form a standalone post belongs to (US2)

**Decision**: `ContainersStandaloneView.post` binds the accordion form when the post names the
accordion's submit button (`<prefix>-submit`) and otherwise binds the tabs form, as before. Each
shell page binds its own form on any post.

**Why**: the standalone page now holds two forms to post, and a browser sends the name of the
submit button that was pressed, so that name says which form was posted. The tests US1 wrote post
an empty body to the standalone page and expect the tabs form bound, so a body that names no
button keeps binding the tabs form rather than binding nothing. No registry or dispatcher: one
`if` for two forms.

**Revisit if**: US3 and US4 each add a posting form to the page, which makes three `if`s and is
the point to look again.

**ADR:** none — local to one view of the demo project.

From 011.

### D19. The demo's standalone pages are one per page

**Chosen:** `/floating-labels/standalone/` and `/joined-groups/standalone/`.

**Why:** each story then adds its own pages and no story edits another's template. FR-028 asks
that both be shown on a page that loads only the CDN install, and does not ask for one page.

**ADR:** none. Local to the demo project.

## The forms on the pages, and how they post

From 001.

### D20. The demo's submittable form is required, has help text and is novalidate

**Decision:** the submittable form on both pages is built with `required=True` and `with_help=True`, and its `<form>` carries `novalidate`.

**Why:** a form of optional fields only ever answers with the form-wide error, so someone reviewing a change would never see a field error from a submission. With required fields the browser would then refuse to send an empty form and no server-side error would show; `novalidate` hands validation to the server, which is the thing the page demonstrates. The five state forms are not forms of their own, they are drawn without a `<form>` element, so nothing on them can be submitted.

**Revisit if:** a later feature wants to show the browser's own validation beside the server's.

**ADR:** none — it concerns the demo project only.

### D21. The two pages share one view mixin and one test contract

**Decision:** `TextInputsMixin` builds the submittable form and a list of `{title, form}` states, and both views take it. The tests that hold for both pages live on `TextInputsPageContract`, which is not collected, and `TestTextInputsPage` and `TestStandaloneTextInputsPage` subclass it with their own `url_name` and the checks only that page can answer to.

**Why:** the two pages are asked to draw the same forms and keep the same promises, so one set of checks run twice is what makes them twins. The mixin and the contract each have two present users.

**Revisit if:** a third page needs the states drawn a different way.

**ADR:** none — it concerns the demo project and its tests only.

From 002.

### D21. The demo's per-state logic is one mixin, parametrised by the form

**Decision:** `StatesMixin` in `demo/views.py` holds the forms-per-state, the submittable form
and the post (which binds `request.FILES` as well as `request.POST`). `TextInputsMixin` and
`ChoiceInputsMixin` only name the form, the held values and the refused values. The choice page
adds a sixth state and its text input states by extending `build_states` and `get_context_data`.
The submittable form's hidden field starts at a value, so a visitor can get past it.

**Why:** Two page pairs need the same shape and the plan says the logic is shared, not copied.
A hidden input has no control to fill in, so a required one with no value would refuse every
submission.

**Revisit if:** a third page pair needs a different set of states.

**ADR:** none — local to the demo project, which is not distributed and which nothing inherits from

From 003.

### D16. The first layout objects page draws its form without the helper's form element

**Decision:** `LayoutObjectsForm` sets `form_tag` off and the demo page writes the `<form>`, its CSRF token and its submit button itself, as the text inputs page does. Both pages build the submittable form and the form that already fails from the one class, each with a prefix.

**Why:** The buttons that belong inside the helper's form element arrive in the next story. Until then the page needs a submit button, and the only place for one is the page. One class with a prefix keeps every id apart and repeats no layout.

**Revisit if:** The buttons story moves the submit button into the layout, at which point the submittable form draws its own `<form>`.

**ADR:** none — a demo arrangement, replaced by D18

### D18. The submittable form draws its own form element, and the extra demo forms are GET forms

**Decision:** `LayoutObjectsForm` keeps `form_tag` on for the form to submit, which now ends in a `FormActions`, and the page no longer writes a `<form>` or a submit button of its own. The form that already fails is built with `form_tag=False`, so its buttons are drawn with no form element. The helper-buttons form and the small `Row` layout use `form_method = "get"`, so submitting one only reloads the page and the view's `post` is not reached by them.

**Why:** D16 left the page writing the form until the buttons arrived. Two further submittable POST forms would need the view to tell which one was posted, which this story does not need. `novalidate` moves to `helper.attrs`, so an empty submit still comes back from the server with field errors.

**Revisit if:** A story needs the extra forms to post to the view.

**ADR:** none — a demo arrangement

### D20. The demo's MultiField takes email and a new phone field, and the Div keeps the note

**Decision:** `LayoutObjectsForm` gains a required `phone` text field. Its `MultiField` ("How to reach you", id `<prefix>-contact`) holds `email` and `phone`, and the `Div` now holds `note` alone.

**Why:** django-crispy-forms draws a field named twice twice, so the `email` the `Div` held could not also sit in the group, and a group of one field shows nothing about a shared label. A second text field keeps the demo to text fields (D8).

**Revisit if:** The demo form's fields change.

**ADR:** none — a demo arrangement

From 006.

### D17: The demo pages mark each formset's region with an id

**Decision:** each demo page wraps each of its two formsets in a `<div id="<prefix>-formset">`,
and the helper for a layout takes the formset's prefix to name its Submit button.

**Why:** the page tests need to scope "the formset that fails" and "the formset to submit"
without reading wording, and the pack gives a stacked formset's form-wide and formset-wide
errors the same `role="alert"` element. A region with an id says which formset an element is in;
a unit is then found as the smallest element holding one form's inputs and no other form's, so
the same test reads both layouts. A Submit named by the prefix keeps two helpers on one page
from repeating an id.

**Revisit if:** the pack gives a formset's container an id of its own.

**ADR:** none — demo wiring, not a decision about the pack.

From 010.

### D19. The demo's posting range is an optional field with an initial value

**Decision:** the range of the demo page's form that posts is an optional `IntegerField` with an
initial value, and the form is renamed `RatingAndRangeForm`. The range states of the page are a
form of their own, `RangeStateForm`, built beside the rating states.

**Why:** a slider always submits a number, so "required" says nothing a person can act on, and an
initial value is where the slider rests when the page opens. An optional field also leaves the
page's rating tests, which post stars alone, unchanged.

**Revisit if:** the maintainer decides the pack should do something about a range in an optional
field (#116).

**ADR:** none — a choice about the demo page.

From 015.

### D20. The demo's sentence about the price stays until the number story restores the field

**Decision:** the formset section's sentence on the Input masks page still names the price field
and its number widget, although the field is out of the form until the number story. Only the
article half of that sentence changed, to state the pattern `aa-0000`.

**Why:** the page's markup and wording are what the maintainer approved, and the number story puts
the field back as it was, so the sentence is true again when it does. Taking the sentence out
now would leave that story a template edit it does not list.

**Revisit if:** the number story is dropped or delivered separately from this one. Then the sentence
goes with the field.

**ADR:** none — local to this feature's build, and nothing downstream inherits it.

### D23. The regular expression's section of the demo restores its form with the view

**Decision:** `RegexMaskForm` is restored in `demo/forms.py` exactly as at the approved prototype,
with its three fields, labels and help text, and the view's list of widgets gains its entry again.

**Why:** the section's markup comes from the view's list, so the entry alone would have no form
to draw. `demo/forms.py` is not among the files planned for this change, and the instructions for
the change name the restoration of the form as part of it.

**Revisit if:** none.

**ADR:** none — local to this feature's build, and nothing downstream inherits it.

### D25. The quantity's help text names `min_value` and `max_value`

**Chosen:** the help text states the option under the name the widget takes.

**Why:** the help text exists to show how the field was written, so it follows the interface. It was left with the prototype's names while the story was built, since wording on the approved page was not for the person building the story to change, and corrected when the story was accepted. The difference from the approved page is listed in the pull request's account of what changed on screen.

**ADR:** none — local to the demo page.

### D28. The code field's help text names `max_value`

**Chosen:** the help text states the option under the name the widget takes.

**Why:** the help text exists to show how the field was written, so it follows the interface. It was left with the prototype's names while the story was built, since wording on the approved page was not for the person building the story to change, and corrected when the story was accepted. The difference from the approved page is listed in the pull request's account of what changed on screen.

**ADR:** none — local to the demo page.

From 015. Also FS-016's.

### D21. The demo loads IMask at an exact version with the integrity value of the published file

**Decision:** both demo pages and the README's example load
`https://cdn.jsdelivr.net/npm/imask@7.6.1/dist/imask.min.js` with an `integrity` of
`sha384-UO8YwPv//GjwHj93ZlwXcDNjv3BSxdBFUB2jtiOuL3d/a0kS9E8sYvHjTBkQI8u8` and `crossorigin`.

**Why:** the hash is that of the copy of 7.6.1 kept under `tests/data/`, which is the file the
npm package ships. No request was made to the CDN while building, so the hash is not read from
what the CDN serves.

**Revisit if:** a browser refuses the file on either page. Then the CDN's copy differs and the hash
is read from it.

**ADR:** none — local to this feature's build, and nothing downstream inherits it.

From 016.

### D18. The demo pages draw the formset's empty form once, as a row, from the view

**Decision:** `PartialDatesMixin` puts a second `SampleFormSet` in the context as `line`, whose
only form is the formset's `empty_form`, and both demo templates draw it with the table helper
inside a `<template>`. "Add a sample" copies that template's row and replaces `__prefix__` with the
form count. `demo/partial_date_views.py` is the one file changed outside those planned for the change.

**Why:** the table template lays out a formset's `forms`, and a template cannot hand it a single
form. Drawing the empty form through the same helper keeps the row's markup the same as the
rows already on the page, so what the page shows does not change, and a pristine row holds every
option, which the script takes for the full list.

**Revisit if:** the table helper learns to draw an empty form directly.

**ADR:** none — a demo page detail.

From 021.

### D9. The demo's labels name the field and the widget

**Chosen:** every demo field on the country screens is labelled with the field and widget it uses,
and its help text names the settings it shows.

**Why:** the maintainer's decision of 2026-11-27. The demo exists to show a developer what each
widget does, not to imitate a form.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

## The demo's tests

From 008.

### D17. The choices page draws a toggle, so that its test of every size still holds

**Decision:** the demo's `InputKindsForm`, the form of one field of every kind of input on the
choices page, gains a `toggle` field and states its drawing by name in the choices it is given.

**Why:** FS-006's `test_every_kind_of_input_is_drawn_at_a_stated_size` walks every row of
`Modifiers.sizes` and finds an input carrying each. The `toggle` rows added by the change that brought size and colour to a toggle add a row the choices
page did not draw, so the test failed. A toggle is now a kind of input that has a size, and the page
that shows one of each is the right place for it. The test is not edited.

**Revisit if:** the choices page is split by kind of input, or the test is changed to read the
drawings page too.

**ADR:** none — a change to the demo project, which is not distributed.

From 010.

### D20. The choices demo page's test looks for a size on the element that holds a rating

**Decision:** the test of the size, colour and variant demo page that checks every kind of input
is drawn at a stated size also looks at `div` elements. Nothing else in it changed.

**Why:** the test builds its cases from the size table and looks for each size's class on an
input, a select or a textarea. A rating's size is daisyUI's modifier of the element that holds
the stars (D4), so no drawing of a rating could satisfy it. The test still fails if the page
stops drawing any kind of input at a stated size.

**Revisit if:** a later kind of input carries its size somewhere else again, at which point the
test should ask the pack where.

**ADR:** none — a change to one test of the demo project.

From 012.

### D26. The Themes page draws its forms apart, and four demo forms exist for it

**Decision:** every form on the Themes page is drawn with no form element and no token, so
nothing on it posts. `ReadOnlyKindsForm`, `AlertColoursForm`, `LockedKindsForm` and
`UneditableChoicesForm` are added to `demo/forms.py`; the forms the demo already had are not
changed.

**Why:** the catalogue holds pairings that no earlier demo form draws: a disabled input in each
variant, an invalid uneditable checkbox or radio, and an alert in each colour. The page test
reads the page against the catalogue and names what is missing, so these are what it took to
empty that list.

**Revisit if:** the catalogue gains a state the page does not draw; the test says which.

**ADR:** none. Local to the demo project, which is not distributed

## The reviews' findings about the demo

Each review below is kept whole where it is also the feature's; its findings about the demo are among the rest.

From 001. Also FS-001's; CR-005 and CR-006 are the demo's.

### D23. Code review, 2026-10-03

One review of the whole feature. Verdict: approve, nothing critical or high. Four of the six
findings were fixed anyway, because each was small.

- **CR-001, fixed.** The error modifiers `input-error` and `textarea-error` were built from the
  component's name at run time, so a host project's own Tailwind build would never find them.
  They are now written out in `FieldInput.error_modifiers`, and the README tells such a project
  to scan the whole package and not only its templates.
- **CR-002, resolved by amending the specification (D25).** The standalone demo page loads
  Tailwind's browser build beside daisyUI's stylesheet, and the specification said "the CDN
  build alone". The page was right and the wording was behind the ruling in D9.
- **CR-003, fixed.** With labels off, only a label marked safe has its tags stripped and its
  entities read as characters. Any other label is named exactly as written.
- **CR-004, fixed.** The tag reads the helper's switches with the same comparison the templates
  use, so a switch set to `0` hides the label and names the input.
- **CR-005, fixed.** The demo tests find the submit button by its type, no longer pin which
  script the standalone page loads, and the shared test class has no docstring.
- **CR-006, declined.** The demo pages' own headings and prose are not wrapped for translation.
  The demo project is not distributed and has no catalogue, and its overview page is written the
  same way. The package adds no text of its own.

**ADR:** none — a record of the review; the rules it touched are in ADR 0003, 0005 and 0006.

From 003. Also FS-003's; the demo forms' prefixes and the row with no column on the demo page in D15, and the two demo strings and the note on `tests/test_demo.py` in D21, are the demo's.

### D15. What the review of the plan changed

The plan was read before any code, as a check on fit with the specification, on security and on structure. The review approved the plan. Nothing it found forced a change of approach. Its findings were applied as edits:

- The test of django-crispy-forms' documented examples names where each example comes from. Three do not parse as printed and are repaired by quoting a string. `MultiField` has none.
- Each demo form builds its own layout, and every id and button name carries the form's prefix. A form prefix does not reach a layout object's id.
- A layout object is built per form instance and never shared. django-crispy-forms stores a button's rendered value back on the object, so a second draw renders the first draw's output as a template again. The build is told to keep to this.
- `tests/settings.py` already lists the test template directory, so that edit was dropped.
- `ButtonHolder` accepts no attributes beyond an id and classes, so that case is tested on `FormActions` only.
- The demo gains a row that holds fields directly with no column, which is the form django-crispy-forms documents, so the maintainer sees it when confirming issue #18.

**ADR:** none — a record of plan edits, nothing a later feature inherits

### D21. What the code review found and what was done

A review read the whole diff against the specification. Verdict: approve. One medium and five low findings, all verified, and all fixed:

- **A `StrictButton` added to the form helper was drawn as a broken input (medium).** The helper's inputs were all drawn by the input template, which a `StrictButton` does not fit. It is now drawn by its own `render`, so it is the button a layout draws. The fix was made directly, because it is one tag, one template and four tests.
- **A helper-added button's value is not rendered as a template, and `template=` is ignored there (low).** Kept, because it is how django-crispy-forms treats helper inputs and it keeps a value escaped. The README now says so.
- **A helper holding only a `Hidden` drew an empty button container (low).** Hidden inputs are now drawn outside the container, and the container is drawn only when there is a button.
- **A developer's own class named `error`, `ctrlHolder`, `blockLabel` or `btn-inverse` is dropped (low).** Kept, per ADR 0010. The README now names the four.
- **The documented-examples test asserted nothing for the examples with no fields (low).** Each example now names an element that must be drawn once.
- **Two demo strings were not wrapped for translation (low).** Wrapped. The page titles follow the demo's existing practice and are left.

The edits to `tests/test_templatetags/test_daisyui.py` and `tests/test_demo.py` across this feature are additions of test classes and methods to files that existed before it, as D17 records for the class test.

**ADR:** none — a record of review fixes. How helper inputs are drawn is in ADR 0008

From 005. Also FS-005's; DR-007 in D15 and the alert page's description in D18 are the demo's.

### D15. Review of the plan, 2026-10-03: approve, findings applied

One review, from three angles, of the plan before any code. No critical or high finding.

- DR-001 (medium): no tab open when the first `Tab` is given `active=`. Applied: D14.
- DR-002 (medium): the first translatable strings need the base English catalogue Article VIII
  asks for. Applied: `mvp_forms/locale/en/LC_MESSAGES/django.po` is part of the changes that build the
  modal and the alert. (The catalogue itself arrived on main with FS-002 before the build began, so
  those two changes add to it.)
- DR-003 (low): `daisyui_invalid` had one caller. Applied: the modal template tests with `in`
  and the filter is dropped.
- DR-004 (low): `daisyui_tab_group` must not mark its input safe. Applied: `is_safe=True`.
- DR-005 (low): no test for a hidden field's error opening a tab or group. Applied: the tests of the tabs and of the accordion cover it.
- DR-006 (low): SC-005 traced nowhere. Applied: one sentence in the plan.
- DR-007 (low): the demo's posting forms need `novalidate` for the error case to be produced by
  hand. Applied: the plan and the change that adds the tabs demo page.
- DR-008 (low): invoker commands not weighed for closing a modal. Applied: research R8.

Watch items for the build: `Tab.render` strips the substring `active` from an inactive tab's
classes, so a test must not use a developer class containing it; a developer's own `active`
class is dropped from buttons and a `MultiField` as well, and the README says so.

**ADR:** none — a record of the review, not a decision. Its findings are in D14 and the records above.

### D18. Code review, 2026-10-03: approve, findings closed

One review read the whole diff against the specification. No critical or high finding.

- CR-001 (medium): a modal drawn open for an error is not modal to the browser, so the Escape
  key does not close it and the keyboard starts outside it, and the README did not say so.
  Closed by a code change and a README sentence: the dialog is drawn with `autofocus` when it is
  drawn open, so the keyboard starts inside it, and the README says the modal is closed with its
  close button and that Escape applies only to one opened with `showModal()`. Both were checked
  in a browser. US3 scenario 7 holds: the close button closes it either way.
- CR-002 (low): two modals left on the default `title_id` share a title id. Closed: the README
  says to give each its own.
- CR-003 (low): a `Tab` outside a `TabHolder` has no group. Closed: the README says a `Tab` is
  drawn only inside a holder.
- Notes applied: the CHANGELOG's accordion line, the alert page's description, and a clause in
  ADR 0015 on the group name differing between drawings.

The fixes were made directly: one attribute, two tests and a few sentences.

**ADR:** none — a record of the review. The `autofocus` rule is written into ADR 0016.

From 007. Also FS-006's; DR-007 is the demo's.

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

From 010. Also FS-009's; DR-001 is the demo's.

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

From 011. Also FS-011's; DR-004 and DR-005 are the demo's.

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

From 012. Also FS-026's.

### D21. The findings of the review of the plan

(The last of its findings; the rest are FS-026's.)

- The demo page's test reads the element holding the forms. The radios override the shell's own
  chooser on that page.

**ADR:** none. It is the record of a review.

### D28. The code review's findings

(The first of its findings; the rest are FS-026's.)

- The Themes page's test compared pairings by name alone, so one label stood for the tabs, the
  table header and the modal title. It now compares the kind of element with the pairing, and
  the page draws what that named as missing: a solid button in each colour, a disabled button,
  the link to a held file and a textarea with a placeholder. A modal draws nothing that another
  form on the page does not, so taking the modal off the page still passes; the reader has no
  kind for a modal.

## The demo project's other changes

From 021. Also FS-023's.

### D3. The stock select and django-countries' flag widget are untouched

**Chosen:** a django-countries field given no widget, or `CountrySelectWidget`, is drawn exactly
as today. The demo stops showing the flag beside the select, and the README's recipe for placing
it there is replaced by the country widgets. The pack still draws `CountrySelectWidget`'s select.

**Why:** the maintainer decided "the stock select stays as django-countries draws it". Removing
the demo field is the prototype's decision. Dropping the pack's drawing of a widget a host project
may use would break that project for no gain, so only the demo and the recipe go.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

From 021.

### D10. The demo project's other changes are not this feature

**Chosen:** the demo's documentation theme, its user model and the dependency upgrade the
prototype made are left to the separate work that carries them
([#274](https://github.com/django-mvp/django-mvp-forms/issues/274)). No success criterion is
measured on them, and the side-by-side check covers the three example screens.

**Why:** the prototype needed the upgrade to show its docs page in the new theme, but nothing in
the country controls depends on it.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

## Where the code differs

Checked against the code at the source commit. Each item names the old text that no longer matches, and what the demo does instead.

- **There are no standalone pages, and the demo is not on daisyUI's CDN install** (001 D7; 004 D17; 005 D13 and D16; 011 D19; 001 R7: "The standalone page extends nothing from django-mvp"; 003 R8; 006 R11; 012 R9: "The standalone page does the same on daisyUI's CDN install"; the answers of 008, 010 and 012 to the note on demo pages: "One page in two forms, in the shell and standalone"). Every page runs inside django-mvp's shell: daisyUI comes from django-mvp's stylesheet, and `demo/templates/base.html` adds Tailwind's browser build for the utilities the pack writes. The standalone pages, the old pages on the shell and their forms, views and templates were removed in 9ef9db5 ("Remove the old demo pages, their forms and templates", 2026-10-16) in https://github.com/django-mvp/django-mvp-forms/pull/202, which says "The standalone pages are gone" and, in the same pull request, took out of the specifications "the requirements for standalone pages, the Themes page and old addresses". Whether the pack needs no build step on a host page that loads daisyUI's CDN install is FS-001's, and is checked by comparing the classes the pack writes with daisyUI's class lists, as D7 already said, not by a page.
- **A page is Markdown with live examples, not a view and a menu entry** (001 R7: "A page needs a view, a route, a template extending `page_view.html`, a `MenuItem`, and an icon name registered in `EASY_ICONS`"; 002 R10). Each page is a Markdown file under `demo/docs/`, built by django-mvp-sphinx (`manage.py build_docs`) and served by `DocumentationApp` in `demo/mounted.py`; the sidebar is the pages' contents lists, and `demo/menus.py` declares nothing. `MVPTemplateView` is used nowhere. `EASY_ICONS` in `demo/settings.py` still registers 27 icon names of the old menu, among them `themes` for a page that is gone, and no page or template of the demo names them.
- **The forms built per state, and the mixins and contracts around them, are gone** (001 D20 and D21; 002 D21; 003 D16, D18 and D20; 006 D17; 010 D19; 015 D23; 016 D18; 012 D26). `TextInputsMixin`, `StatesMixin`, `ChoiceInputsMixin`, `TextInputsPageContract`, `LayoutObjectsForm`, `ContainersStandaloneView`, `PartialDatesMixin`, `SampleFormSet`, `RegexMaskForm`, `InputKindsForm`, `ReadOnlyKindsForm`, `RangeStateForm`, `demo/views.py`, `demo/forms.py` and `demo/partial_date_views.py` exist nowhere in `demo/` or `tests/`. Each example is now one form class in its own file under `demo/examples/`, with one route in `demo/examples/urls.py` on `ExampleView`, `FormsetExampleView`, `StoredFilesExampleView` or `ToolbarListExampleView` (`demo/examples/views.py`), and an example that should show its errors on arrival opens already sent (`sent_empty`, `sent_data`, or a form's `sent` class method). PR 202 records the change of aim under "Deviations": "The pages show each feature and the states that matter for it, not every state of every input as the old pages did."
- **The Standard fields example is required, carries help text and is `novalidate`, but shows no form-wide error** (001 D20; old 001 FR-032). `StandardFieldsForm` in `demo/examples/standard_fields.py` has eight required fields and help text on one, and `demo/templates/demo/examples/plain_form.html` writes `novalidate`. It has no `clean`, so no form-wide error can come back; US-5 keeps that as a story not built.
- **The layout objects pages draw neither `MultiField` nor `Hidden`, and do not keep to text fields** (003 D8 and D20; 003 R8). No file under `demo/examples/` uses `MultiField` or `Hidden` (US-8). The Fieldsets example draws checkboxes (`OrderForm` in `demo/examples/layout_objects/fieldsets.py`).
- **The formset examples have no ordering, no form-wide or formset-wide error, and no region ids** (006 D17 and R11: "Deletion and ordering are on", "already bound to data that fails all three ways"). `formset_factory` is called with `can_delete=True` and without `can_order` in `demo/examples/formsets/stacked.py`, `table.py` and `collapsible.py`, and the sent-back data in `table.py` and `collapsible.py` (`sent_back`) fails one field. Each formset is the only one in its frame, so nothing marks a region. US-10 keeps ordering and the three kinds of error as a story not built.
- **The range on the Rating and range page is required** (010 D19: "an optional `IntegerField` with an initial value"). `ReviewForm.volume` in `demo/examples/special_fields/rating_and_range.py` is `forms.IntegerField(min_value=0, max_value=100, step_size=5, initial=50)`, required by default, with no help text.
- **The Input masks page has no formset section, no price field and no code field, and the quantity's help text names no option** (015 D20, D25 and D28). `demo/examples/custom_widgets/number_mask.py` holds an amount and a quantity; the quantity's help text reads "Whole numbers from 0 to 100. Anything larger becomes 100.", and `min_value` and `max_value` are seen in the file shown beside the form. D23's form is `AccountForm` in `demo/examples/custom_widgets/regex_mask.py`. `demo/templates/demo/examples/masked_form.html` loads `imask@7.6.1` with its `sha384` integrity value, as D21 and R9a say.
- **No partial date, coordinate, mask or Tom Select example is in a formset or a modal** (016 D18; 018 "What already exists", its row "Demo page, formset and modal", which names `demo/partial_date_forms.py` and `demo/partial_date_views.py`, both removed in 9ef9db5). The way D18 adds a row, copying the empty form from a `<template>` and replacing `__prefix__`, is now in `characters_left_formset.html` and `choice_formset.html`, the two examples with a formset whose rows can be added (US-11). US-12 keeps the formset and the modal for the other widgets as a story not built. The Coordinate fields page describes `PointField`'s output differently from the code (https://github.com/django-mvp/django-mvp-forms/issues/356).
- **The tests that D17 of 008, D20 of 010 and D21 of 001 describe are gone** (008 D17: "FS-006's `test_every_kind_of_input_is_drawn_at_a_stated_size`"; 010 D20; 001 D21; 012 D26 and the findings of D21 and D28 on the Themes page's test). `git log -S` shows `test_every_kind_of_input_is_drawn_at_a_stated_size` removed in ed0ba7e ("Test the demo through its built pages and live examples, and describe it as it now is", 2026-10-16). `tests/test_demo.py` now builds the pages and checks, in eight tests (three classes, four of them run once per page or per example), that the build gives no warning, that each page is served and linked from the sidebar, that every example is shown on a page, that each example draws a form and answers a post of nothing, and that the sign-in page renders and a seeded account can sign in. No demo test checks a size, a colour, a state or the catalogue; the size, colour and variant page draws two sizes and two colours (US-7).
- **The Themes page, its `theme-controller` radios and its four forms are gone; the shell's switch offers four themes** (012 R9, the last paragraph of R2, D26, and the findings of D21 and D28; old 012 FR-020 and SC-005: "under any shipped theme"). PR 202: "The theme switch in the top bar changes the page and every example on it, so the Themes page is gone." `MVP_CONFIG["theme"]["choices"]` in `demo/settings.py` is `["light", "dark", "corporate", "dracula"]`, set when the package was scaffolded (ce0cdc8, 2026-10-03) with the comment "so what this package renders can be looked at light and dark without editing a setting", and each example frame follows a choice through the `storage` listener in `demo/templates/demo/examples/base.html`. The pinned daisyUI ships 35 themes (FS-026). The old specification of themes, as PR 202 left it, asks for any shipped theme; nothing later settles whether four is the demo's intent, so the specification states what the switch offers and takes no side. No page draws every form state the legibility catalogue draws; the catalogue is `tests/legibility/catalogue.py`, read by the suite (FS-026).
- **The demo's other changes that D10 of 021 set aside have landed** (021 D10; 021 "Packages brought up to date"). https://github.com/django-mvp/django-mvp-forms/issues/274 is closed, by https://github.com/django-mvp/django-mvp-forms/pull/279 ("Upgrade django-mvp-sphinx to 0.11.1 and style the docs pages with daisyUI", 2026-11-27): the demo has its own user model, `demo.User`, `demo/docs/conf.py` names daisyUI's theme for the pages, and `pyproject.toml` now names `django-mvp>=0.45.4` and `django-mvp-sphinx>=0.12.0` among the development dependencies.
- **The django-countries page no longer shows django-countries' flag beside the select** (021 D3, its demo half). `demo/examples/third_party/countries.py` uses no `CountrySelectWidget`, and each field is labelled by the field and widget it uses (D9).
- **The demo no longer selects `crispy_tailwind`** (001, the answer on the demo's pack). `CRISPY_TEMPLATE_PACK` is `daisyui` and `crispy_tailwind` appears nowhere in `demo/` or `tests/`.
- **The django-tomselect page shows one example** (old 014 FR-030, which FS-021's research and D12 call "the demo page"). `demo/docs/third-party-support/django-tomselect.md` shows `ResearchForm` (`demo/examples/third_party/tomselect.py`), with no stock select or text input beside it, no states, sizes, colours or variant, and no modal, table formset or form fetched with htmx; US-14 keeps them as a story not built.
