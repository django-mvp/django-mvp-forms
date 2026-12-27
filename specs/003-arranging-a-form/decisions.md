# FS-003 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/003-structure-and-button-layout-objects/decisions.md (all of it but D8, D16, D18 and D20, which are about the demo project alone and are FS-028's; D15 and D21 are also FS-028's for their demo findings)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/003-structure-and-button-layout-objects/spec.md (Clarifications, every question)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 003 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 003 (the structure and button layout objects). Its sections about the demo project alone (research R8; decisions D8, D16, D18 and D20) are in FS-028 (the demo project and its documentation pages). Within these sections FS-001 and FS-002 name the specifications that are now FS-001 (the template pack: the field frame, the form element and the form wrapper) and FS-002 (Django's own fields drawn as daisyUI). Numbers such as #5, #7 and #18 are this repository's issues and pull requests.

## The reading of the request, and what is in it

From 003. Decisions taken while writing this specification without a maintainer in the loop. Each one filled a gap the feature request (issue #7) left open. Any of them can be overturned by editing `spec.md` before the build starts.

Decisions marked **ADR: yes** are durable, architectural and non-obvious. Each gets a record under `docs/adr/` when the feature is built.

### The reading of issue #7 this specification is written from

A developer who writes a `Layout` can arrange fields with django-crispy-forms' structural layout objects, put raw HTML between them, and end the form with buttons, and the pack draws each of those as daisyUI markup. Fields inside them are drawn by FS-001. Objects that change how a single field is presented are issue #8, tabs and the other containers are issue #9, and choosing size, colour and variant from Python is issue #11. The feature serves G2, because these are most of the layout objects django-crispy-forms ships, and G3, because a group of fields has to be announced as a group and a field must not lose its label or errors by being arranged.

### Clarifications (003, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 003 files linked above.

- Q: The request names "submit, reset and plain buttons". Which django-crispy-forms layout objects does that cover? → A: `Submit`, `Reset`, `Button` and `StrictButton`. `Button` and `StrictButton` are both plain buttons, one drawn as an input and one as a button element with content of its own. `Hidden` is covered here too: the roadmap lists it with the buttons and no other feature request owns it.
- Q: Does a developer import these layout objects from this package or from django-crispy-forms? → A: From django-crispy-forms. Layout code written from its documentation works with the pack unchanged, and this feature adds no layout classes of its own.
- Q: `MultiField` is a documented layout object that no feature request names. Is it in or out? → A: In. It groups fields under one shared label, which makes it a structural object, and leaving it out would leave a documented layout object with nothing to draw it.

### D1. Layouts use django-crispy-forms' own layout classes

**Decision:** A developer imports `Fieldset`, `Row`, `Submit` and the rest from django-crispy-forms. This feature supplies templates for them and adds no layout classes of its own.

**Why:** The constitution's Article XIV says that where django-crispy-forms documents how a layout object behaves, the pack matches it. Shipping parallel classes would give every object two names and make the documentation of the upstream package wrong for this pack. Article III rules out a wrapper with no second use.

**Revisit if:** A later feature, most likely the size, colour and variant choices in issue #11, needs an argument the upstream classes cannot carry.

**ADR:** docs/adr/0008-layouts-use-django-crispy-forms-own-layout-objects.md

### D2. `Hidden` and `StrictButton` are in this feature

**Decision:** "Plain buttons" covers both `Button` and `StrictButton`. `Hidden` is drawn here as well.

**Why:** The roadmap's R2 lists "submit, reset, plain and hidden buttons". Issue #7 names the first three and no other feature request names `Hidden` or `StrictButton`, so leaving them out would leave two documented layout objects with no owner. `Hidden` is built on the same base as `Submit` upstream, and `StrictButton` is a button.

**Revisit if:** The feature for issue #8 claims `StrictButton` because a field with buttons is where it is most used. One of the two specifications then drops it.

**ADR:** none — a question of which feature owns three objects, settled once they are drawn

### D3. `MultiField` is in this feature

**Decision:** `MultiField` is drawn here, as the lowest-priority story.

**Why:** It is a documented layout object that groups fields under one label, which makes it structural. CONTEXT.md says the pack is complete when every documented layout object has a template, and G2 is an Essential goal. No feature request names it.

**Revisit if:** The maintainers decide `MultiField` is legacy and the pack should not carry it. The story can be removed without touching the other three.

**ADR:** none — a question of scope, as D2

### D7. No size, colour or variant choices here

**Decision:** This feature draws buttons with daisyUI's button and passes through any class the developer gives a single button. It offers no way to set a size, colour or variant for all buttons at once.

**Why:** That is issue #11, which depends on this feature. Passing a class through is upstream behaviour and costs nothing.

**ADR:** none — a limit of scope, owned by the feature for issue #11

### D9. No prototype before the build

**Decision:** The feature is built without a prototype stage for the maintainer to look at first.

**Why:** The markup is stock daisyUI and the structure is the one upstream documents, so there is little design to judge. The demo pages are reviewed when the feature is.

**ADR:** none — a process choice for this feature only

### How the specification was produced

The spec number, directory and branch were fixed in advance because several specifications were being written at the same time, so the files were written from the specification template by hand and no script chose a number.

The clarification scan was run against the draft and answered from the repository's own documents. Its six questions and answers are in `spec.md` under Clarifications. Categories with nothing to resolve: data model (the feature has none), performance and scale, observability, and compliance.

## Rows, columns and button bars

From 003.

### Clarifications (003, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 003 files linked above.

- Q: What does a `Row` do when its `Column`s are given no classes? → A: It still arranges them as columns, side by side where the page is wide enough. Classes the developer gives a `Row` or a `Column` are added to the drawn container, so the developer can change the arrangement.

### D4. A `Row` arranges its columns with no classes from the developer

**Decision:** The specification requires that a `Row` whose `Column`s have no classes still arranges them as columns, and that this works on a page loading only what FS-001 requires of a host project. Classes the developer supplies are added to the drawn container. How the pack achieves it is left to planning.

**Why:** A `Row` that does nothing until the developer adds utility classes would not serve G1's "no per-form work" in spirit, and would not match what a developer coming from the upstream documentation expects. The mechanism is not a specification matter, and it is constrained by the ruling that the pack keeps to daisyUI's standard classes. daisyUI has no column component, so the mechanism is an open question, filed as issue #18.

**Revisit if:** Issue #18 concludes that no arrangement is possible within daisyUI's own classes. FR-005 and acceptance scenario 8 of the first story would then change to say the containers carry the developer's classes and nothing more.

**ADR:** docs/adr/0009-flex-utilities-arrange-rows-and-button-bars.md

### D14. A row is a flex container and a column takes an equal share

**Decision:** `Row` is drawn with `flex flex-col gap-4 md:flex-row` and `Column` with `flex-1 min-w-0`. `ButtonHolder`, `FormActions` and the helper's buttons are drawn with `flex flex-wrap gap-2 mt-4`. The developer's classes are added after these.

**Why:** daisyUI has no component for either job, and ADR 0003 allows a Tailwind utility for layout in that case. Flex gives equal columns for any number of them without counting, and every one of these utilities is in django-mvp's packaged stylesheet as well as in Tailwind's browser build. A grid with automatic columns would have stacked on a django-mvp page. This is the working answer to issue #18.

**Revisit if:** The maintainer picks another option on issue #18, or daisyUI gains a layout component.

**ADR:** docs/adr/0009-flex-utilities-arrange-rows-and-button-bars.md

### D17. The class test's list and states grow with each story

**Decision:** Each story adds parametrised states and layout utility names to `tests/test_pack/test_independence.py`, a test file that existed before this feature. The check that guards existing tests flags those edits, and they are accepted.

**Why:** ADR 0003 says a feature that needs a layout utility adds it to that test by name. The edits add cases and names. No existing assertion is changed or removed.

**ADR:** none — a note on how one test file is maintained, already covered by ADR 0003

## Groups

From 003.

### D11. A field inside a `MultiField` keeps its own errors

**Decision:** Each field in a `MultiField` is drawn by the field frame, with its own label, help text and errors. The group does not collect its fields' errors at the top.

**Why:** The Bootstrap packs gather the errors above the group and drop each field's own. FR-008 and the fourth story's second scenario require an error to stay tied to its field, and ADR 0006 puts every input inside the one frame.

**Revisit if:** A host project needs the gathered form. It can pass `field_template` to the `MultiField`.

**ADR:** none — it follows from ADR 0006, which puts every input inside the one field frame

## Buttons, hidden inputs and the class names dropped

From 003.

### Clarifications (003, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 003 files linked above.

- Q: django-crispy-forms also lets a developer add buttons to the form helper without writing a layout. Are those covered? → A: Yes. A button draws the same way wherever it was declared. Placing those buttons at the end of the form belongs to the form wrapper that FS-001 delivers.

### D5. Buttons added to the form helper draw the same as buttons in a layout

**Decision:** A `Submit` added with the helper's `add_input` is drawn by the same template as one in a layout. Where those buttons are placed in the form is FS-001's.

**Why:** Upstream documents both ways of declaring a button. The button template belongs with the buttons. The form wrapper that loops over helper-added buttons belongs with the form.

**Revisit if:** FS-001's specification does not cover helper-added buttons at all. That placement would then need an owner.

**ADR:** none — superseded in part by D10, which places the buttons

### D10. Buttons added to the form helper are placed by this feature

**Decision:** The form wrapper gains one include, `daisyui/inputs.html`, after the fields and inside the form element. It draws each button the helper holds with the same template a button in a layout uses.

**Why:** D5 expected FS-001's form wrapper to place these buttons and said the placement would need an owner if it did not. FS-001 was delivered without it, and its own decisions say buttons belong to this feature. The second story's seventh scenario cannot pass unless something draws them, so the owner is this feature.

**Revisit if:** A later feature needs the helper's buttons somewhere other than after the fields.

**ADR:** none — one include in the form wrapper, recorded here and in the README

### D12. A hidden input has no class and no id

**Decision:** `Hidden` is drawn as an input with its type, name, value and any attributes passed as keyword arguments. The `hidden` class and the generated id django-crispy-forms gives it are not written.

**Why:** `hidden` is not a daisyUI class and does nothing on an input that is already hidden. The Bootstrap packs leave both out, and Article XIV says the pack matches documented behaviour. A developer who needs an id passes `id=` as a keyword.

**Revisit if:** Never, short of django-crispy-forms changing it.

**ADR:** docs/adr/0010-class-names-written-for-other-packs-are-dropped.md

### D13. Class names written for other packs are dropped by name

**Decision:** A filter in the pack's template library, `daisyui_classes`, removes `btn-inverse`, `ctrlHolder`, `blockLabel` and `error` from a class string, and removes repeats. Button and `MultiField` templates pass django-crispy-forms' class strings through it. The buttons keep `btn` and `btn-primary`, which django-crispy-forms writes itself and daisyUI defines.

**Why:** django-crispy-forms joins its own default classes and the developer's into one string, so a template cannot tell them apart. Its defaults were written for Bootstrap and uni-form. Three of the four buttons already come out as daisyUI buttons. Subclassing the layout objects to change the defaults is ruled out by D1.

**Revisit if:** django-crispy-forms changes the classes it writes. The button tests fail when it does.

**ADR:** docs/adr/0010-class-names-written-for-other-packs-are-dropped.md

### D19. A hidden input is drawn from `flat_attrs` alone, with no id of any kind

**Decision:** In `layout/baseinput.html` the `class` and `id` attributes are written only when the input type is not `hidden`. A `Hidden` is drawn with type, name, value and `flat_attrs`. An id the developer wants arrives as `id=` in the keyword arguments. A `css_id` or `css_class` given to a `Hidden` is not drawn, because django-crispy-forms stores the generated id in the same attribute as a given one, so the template cannot tell them apart.

**Why:** django-crispy-forms writes `hidden` as the class and `hidden-id-<name>` as the id. The first is no daisyUI class and the second repeats on a page that draws two forms with the same hidden name.

**Revisit if:** A host project needs `css_id` honoured on a hidden input.

**ADR:** none — decided at D12

## Escaping

From 003.

### Clarifications (003, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 003 files linked above.

- Q: Is the content of an `HTML` object, a `Fieldset` legend or a `StrictButton` escaped? → A: No. The developer wrote it, and it is treated as template source, as django-crispy-forms documents. Values it pulls from the page context are escaped the way Django escapes any template variable.

### D6. Developer-written content is not escaped, context values are

**Decision:** The content of an `HTML` object, a `Fieldset` legend, a `MultiField` label and a `StrictButton` is treated as template source and drawn as written. Values it reads from the page context are escaped by the template layer.

**Why:** This is upstream's documented behaviour, and the content is written by the developer in Python, not typed by a person using the host project. Article V requires that interpolated values go through the template layer, which this keeps.

**Revisit if:** Never, short of upstream changing it.

**ADR:** none — django-crispy-forms' documented behaviour, kept as it is

## Review of the plan and of the code

From 003.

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

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **The package now has layout classes of its own for this feature** (Clarification Q2: "this feature adds no layout classes of its own"; D1: "adds no layout classes of its own"). `mvp_forms.layout.Fieldset` subclasses django-crispy-forms' `Fieldset` and adds `description`, `collapsible` and `open` (ADR 0066), and `mvp_forms.layout.FormText` is the package's own (ADR 0067). The old specification's FR-018 and its fifth and sixth stories were amended to say so; the clarification and D1 were not. `mvp_forms.layout` also passes `FormActions` and `StrictButton` through unchanged from `crispy_forms.bootstrap` (its `__all__`), and the README tells a developer to import them from there, where R1 and ADR 0008 say they are imported from `crispy_forms.bootstrap`. Both imports give the same class. ADR 0008's status line names its amendment by ADR 0019 and ADR 0037 (`Choice` and `Join`) and not ADR 0066 or ADR 0067; https://github.com/django-mvp/django-mvp-forms/issues/355 covers the back-pointers.
- **Buttons take a size, colour and variant from Python** (D7: "It offers no way to set a size, colour or variant for all buttons at once"). `daisyui_button` (`mvp_forms/templatetags/daisyui.py`) resolves the choices stated with `FormChoices` and `Choice` for every button `layout/baseinput.html` and `layout/button.html` draw, and `DrawnButton.css_class` leaves out the `btn-primary` a `Submit` is given when another colour resolved (R2: "`Submit` | `btn btn-primary`"). That is FS-006, as D7 expected.
- **Eight class names are dropped, not four** (R2 and D13: "`btn-inverse`, `ctrlHolder`, `blockLabel` and `error`"). `UPSTREAM_ONLY_CLASSES` (`mvp_forms/templatetags/daisyui.py`) also holds `tab-pane`, `active` and `alert-block` (the containers, FS-005) and `uneditable-input` (FS-004), and `daisyui_classes` drops all eight from a button's and a `MultiField`'s class string. The README's Buttons section names seven and leaves out `uneditable-input`.
- **A fieldset is drawn as a panel** (R5: "A `Fieldset` is drawn as a `<fieldset>` with daisyUI's `fieldset` class"). `layout/fieldset.html` adds `bg-base-200 border-base-300 rounded-box border p-4 mb-4`, as daisyUI's fieldset documentation composes it (ADR 0066, #226). A collapsible fieldset is drawn with a visually hidden checkbox before its legend, and `Fieldset.render` (`mvp_forms/layout.py`) hands the template three names django-crispy-forms does not: `fieldset_id`, `fieldset_in_error` and `fieldset_open`. It writes them with `context.update` and does not pop them, so siblings drawn after it can read them (https://github.com/django-mvp/django-mvp-forms/issues/347).
- **The pack writes one piece of text in this feature** (R9: "None. Legends, labels and button text are the developer's. No `locale/` directory is needed"; the old assumption "This feature adds no wording of its own"). A collapsible fieldset holding a field in error draws "Contains a field with an error", translated, for assistive technology (`layout/fieldset.html`), and `mvp_forms/locale/` exists for the package's text as a whole (FS-001).
- **Form text is rendered as a template; a fieldset's description is not** (R7 lists `HTML`, a legend and a `StrictButton`'s content as the text rendered as a template). `FormText.render` renders its text with `Template(...).render(context)`, so markup in it is drawn and a context value in it is escaped (ADR 0067). A `Fieldset`'s `description` is drawn through the same template, `layout/form_text.html`, as a plain value, so markup in it is escaped and it reads nothing from the context. The README advises escaping a person's text before putting it into form text; escaping leaves `{{ }}` and `{% %}` in place, which then run (https://github.com/django-mvp/django-mvp-forms/issues/345). The demo's Form text page describes the description differently from the code (https://github.com/django-mvp/django-mvp-forms/issues/356).
- **Issue #18 is closed** (planning notes: "This is the working answer to issue #18, which stays open for the maintainer to confirm"; research "Planning notes, answered", R4 and D14). The maintainer confirmed option 1, Tailwind utilities limited to layout, and the issue was closed on 2026-10-18. ADR 0009 still says it stays open.
- **The helper's buttons are drawn by more than the form wrapper** (R3 and D10: "The wrapper gains one include, `daisyui/inputs.html`"). `daisyui/whole_uni_form.html`, `daisyui/whole_uni_formset.html` and `daisyui/table_inline_formset.html` each include `daisyui/inputs.html`, so a formset's helper buttons are drawn the same way (FS-007). Inside it, `daisyui_shown` leaves out hidden inputs, which are drawn before the container, and a `StrictButton` added to the helper is drawn through `daisyui_layout_object`, as D21 records.
- **The class test names more utilities** (R6 and D17 list nine). `LAYOUT_UTILITIES` in `tests/test_pack/test_independence.py` also names the utilities later features added; the collapsible fieldset's parts and `text-base` came with ADR 0066 and ADR 0067.
- **The ids a collapsible fieldset writes can repeat inside one form** (D15: "every id and button name carries the form's prefix"; ADR 0066: the ids start with the `css_id` or the legend made into a slug, and the form's prefix). Two collapsible fieldsets with the same legend in one form share their toggle's id, and a legend with no Latin letters becomes an empty slug, so all such fieldsets share `fieldset-toggle` (https://github.com/django-mvp/django-mvp-forms/issues/335). The forms of a formset do get different ids, as the old FR-029 asks.
