# FS-020 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/022-toolbar-dropdown/decisions.md (all of it: the opening and D1 to D17)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/022-toolbar-dropdown/spec.md (Clarifications: those of 2026-12-10, their opening and all six questions)

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old 022 files linked above (the toolbar dropdown for filter fields). The old specification is named by its number, 022. Within these sections FS-004 and FS-005 name the specifications that are FS-004 (layout objects that decorate one field) and FS-005 (tabs, accordion, modal and alert) now as well; ADR numbers are the files under `docs/adr/`; Article numbers are the repository's `CONSTITUTION.md`; #295, #296 and #299 are this repository's issues. The old folder's `plan.md` and `tasks.md` stay there at the source commit and are not carried over. The decisions were written before `ToolbarInline` and `apply_on_change` were added to the same specification (old US4 and US5), which have no sections of their own here; the closing "Where the code differs" says what they changed.

## The reading of the request

From 022.

Rationale too long to inline in `spec.md`, and every place the issue and the prototype were silent
and a reading was chosen. Each says whether the maintainer ruled on it. The self-resolved ones are
his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (022, 2026-12-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 022 files linked above.

The reading of the feature comes from the issue and from the prototype on the
`prototype-toolbar-dropdown` branch, whose screens and the maintainer's decisions on them are
agreed. Reading the request for gaps then found six ambiguities. Each was resolved from the issue, the
prototype, the goals, the constitution and the decision records. Longer rationale is in
the decisions below.

### D1. It is a feature, with three stories

**Chosen:** a developer gains a way to put any filter field in a toolbar behind a dropdown button,
from a `Layout` (US-1) or from a template (US-2), and a person filtering a list gains a row of
buttons they filter through (US-3).

**Why:** work is a feature when someone gains a new way to do something, and no existing
specification holds this one. FS-005 covers django-crispy-forms' own container objects and FS-004
decorates a single field. Wrapping one field or several, the size, the alignment, the set state,
the error state and the class a project styles are all settings and variants of the developer's one
thing, so they are scenarios under US-1. The `<c-toolbar-dropdown>` component is a story of its
own because a developer sets out to use it on pages with no `Layout`, which US-1 cannot reach. What a developer lays out and
what a person then does with it are never merged.

**Self-resolved.**

**ADR:** none — it is the shape of the work.

### D10. No roadmap item

**Chosen:** the specification cites none.

**Why:** the roadmap's layout object items (R2, R3) cover django-crispy-forms' own objects and R7
daisyUI's other form components, all delivered. A layout object of the package's own fits none of
them, and Article XV exempts only fields and widgets from the roadmap.

**Self-resolved.** The roadmap has a gap here, left for the maintainer to fill or leave.

**ADR:** none — it records that no roadmap item applies.

## The layout object: what it holds, its size and its alignment

From 022.

### Clarifications (022, 2026-12-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 022 files linked above.

- **Q: Where does the button's size come from when the dropdown states none?**
  A: As for every other button the pack draws: its own size wins, then the size of a `Choice`
  around it, then the size stated for the form, and otherwise daisyUI's ordinary size. Recorded as
  FR-004.

### D4. Where the button's size comes from

**Chosen:** the dropdown's own size wins, then a `Choice` around it, then the size stated for the
form, then daisyUI's ordinary size.

**Why:** ADR 0021 says a form's size reaches every input and button the form draws, and ADR 0039
applies the same order to the buttons a container draws for itself. A toolbar dropdown's button is
one more such button, and a row of small filters inside `Choice(size="sm")` should not need a size
written on each dropdown.

**Self-resolved.**

**ADR:** none — it follows ADR 0021 and ADR 0039.

### D8. A dropdown none of whose fields the form has draws nothing

**Chosen:** a field the form lacks is treated as django-crispy-forms treats one in any other layout
object, and a dropdown left with no field draws nothing.

**Why:** an empty button that opens an empty panel would be a control that does nothing, and
django-crispy-forms already decides whether a missing field is an error through
`CRISPY_FAIL_SILENTLY`. Checked against the installed django-crispy-forms, whose `render_field`
warns or raises on that setting.

**Self-resolved.**

**ADR:** none — it follows what django-crispy-forms already decides for a missing field.

## What a set filter and a filter in error show

From 022.

### Clarifications (022, 2026-12-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 022 files linked above.

- **Q: How does a filter show that it is set, and what does a screen reader hear?**
  A: A mark on the button's corner that never changes the button's width, the button drawn in its
  active state, and a class on it the pack never styles, so a project can give a set filter a look
  of its own. A screen reader hears the button's label and how many values are chosen. A count
  drawn on the button was tried in the prototype and dropped. Recorded as FR-008 to FR-010.

- **Q: What counts as set?**
  A: A field counts as set when the value it is drawn with is not empty, whether that value came
  from the request or from the field's initial value. A multiple-choice field counts each value
  chosen, a field of two parts counts once when either part holds a value, and a choice whose
  value is empty, such as "Any", counts as not set. Recorded as FR-008.

### D2. What counts as set

**Chosen:** a field counts as set when the value it is drawn with is not empty, whether that value
came from the request or from the field's initial value. A multiple-choice field counts each value,
a field of two or more parts counts once when any part holds a value, and a choice whose value is
empty, such as "Any", counts as not set.

**Why:** the mark tells a person what the list is filtered by, and what the form will send is what
it is drawn with. A filter with an initial value is in force on the first page, so marking it is
true. Counting each part of a range separately would say "2 chosen" for one range, which is one
filter. This is the prototype's reading.

**Self-resolved.**

**ADR:** none — it follows from the spec's reading of a set value.

### D5. The set mark, the error mark and what a screen reader hears

**Chosen:** a set filter's button is drawn in daisyUI's active state with daisyUI's indicator on its
corner and carries the class `toolbar-dropdown-chosen`, which the pack never styles. A screen reader
hears how many values are chosen. A filter in error is drawn in the error state with an error
indicator, marked invalid, and never also as set.

**Why:** these are the maintainer's decisions on the prototype: a count drawn on the button widened
it or overlapped its neighbour and was dropped, the indicator is daisyUI's own with no positioning of
the pack's, and a tinted variant is the project's to choose. An error outranks a set value because
the person has to act on it.

**Self-resolved** (the screen reader count and the error outranking the set mark; the rest is the
maintainer's).

**ADR:** docs/adr/0077-a-set-toolbar-dropdowns-button-carries-a-class-a-project-may-style.md

### D13. `toolbar-dropdown-chosen` is promised to projects

**Chosen:** the class on a set dropdown's button is part of the markup contract, listed with the
other classes a project may style. The package draws nothing from it and keeps the name for as long
as it keeps the template. The README names it.

**Why:** Article XI says class names inside the markup are not part of the public API, and a project
can only give a set filter its own look through a class the package promises. The maintainer asked
for the class so the pack keeps no styling a project should own.

**Ruled by the maintainer** (prototype decisions, 2026-12-10).

**ADR:** docs/adr/0077-a-set-toolbar-dropdowns-button-carries-a-class-a-project-may-style.md

## Applying, clearing and closing the panel

From 022.

### Clarifications (022, 2026-12-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 022 files linked above.

- **Q: What applies a change: only Apply, or closing the panel too?**
  A: Apply sends the form. Closing the panel with a value changed sends it as well, so a person who
  chooses and presses outside is not left with a filter that looks chosen and was never applied.
  Closing it with nothing changed sends nothing. Clear empties only that panel's fields and sends
  the form. Recorded as FR-012 and FR-013.

### D3. Closing the panel with a change sends the form

**Chosen:** Apply sends the form. Closing the panel by Escape or a press outside sends it too when a
value changed, and does nothing when none did. Clear empties only its own panel's fields and sends
the form.

**Why:** a person who chooses a value and presses outside would otherwise see their choice in the
panel next time while the list is not filtered by it. Sending on every close, changed or not, would
reload the page for a person who only looked. Clearing every filter in the row from one panel would
surprise a person who meant to clear one. This is the prototype's reading, which the maintainer has
seen.

**Self-resolved.**

**ADR:** docs/adr/0078-a-toolbar-dropdowns-panel-sends-the-form-through-inline-handlers.md

### D14. Inline handlers, written once, and Apply submits the form

**Chosen:** the panel's behaviour beyond opening and closing is inline handlers on its own elements,
each written once. A toggle handler remembers the form's data when the panel opens and sends the
form when it closes with different data. The Clear handler empties the panel's fields, a Tom Select
control's chosen values included, then sends the form. The Apply control is a submit button. A press
on Clear or Apply acts on pointer-down and the same handler serves the click, so a keyboard press
acts once. There is no script file. A page whose policy forbids inline handlers still opens and
closes the panel, and loses closing-with-a-change, Clear and the pointer-down action; the README
says so and how a host project restores them, as it does for the modal and the alert.

**Why:** ADR 0014 allows an inline handler only where HTML has no mechanism and says a control the
pack draws never submits the form. HTML has no mechanism for sending a form when a popover closes or
for emptying one panel's fields, and an Apply that sends the form is the feature. A script file would
break the promise that daisyUI alone is enough. ADR 0041 already says a policy forbidding inline
handlers is the host project's to open.

**Self-resolved.**

**ADR:** docs/adr/0078-a-toolbar-dropdowns-panel-sends-the-form-through-inline-handlers.md

## The panel's stylesheet and the sheet on a phone

From 022.

### Clarifications (022, 2026-12-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 022 files linked above.

- **Q: Does the developer load anything new on the page?**
  A: No. A page that draws the dropdown needs nothing the developer adds: no stylesheet and no
  script beyond what daisyUI and the pack already ask for. Recorded as FR-019.

### D7. Nothing for the developer to add to the page

**Chosen:** the dropdown needs no stylesheet and no script the developer adds. Whatever it needs
reaches the page by the pack's own doing, once however many dropdowns the page draws.

**Why:** the pack promises that daisyUI alone is enough (ADR 0014, Article XIV), and the prototype
works with nothing added. It writes its rules once per dropdown, which the hand-over lists as
duplication to remove.

**Self-resolved.**

**ADR:** docs/adr/0076-the-toolbar-dropdowns-rules-are-one-stylesheet-linked-after-the-first-dropdown.md

### D9. A narrow screen is below daisyUI's `sm` width

**Chosen:** the panel becomes a sheet below the width at which daisyUI's `sm` prefix starts, and hangs
under its button from there up.

**Why:** the prototype switches at 40rem, which is the `sm` breakpoint of the Tailwind build daisyUI
uses, so the switch lines up with every other responsive change on a daisyUI page.

**Self-resolved.**

**ADR:** none — it follows the Tailwind build's `sm` breakpoint.

### D12. The panel's rules ship as one stylesheet, linked after the first dropdown

**Chosen:** the rules no daisyUI class or documented utility carries (anchoring the popover to its
button, the sheet below `sm`, the `::backdrop` and the room a Tom Select list needs) are one
stylesheet the package ships, `mvp_forms/static/mvp_forms/toolbar-dropdown.css`. Its classes all
start `mvp-toolbar-dropdown`, and it names no daisyUI class. The panel's spacing, sizes, overflow,
borders and the sheet's handle are Tailwind utilities on its elements. It names no colour of its own: every colour is a daisyUI theme
variable. The first dropdown a page render draws writes the link straight after itself, and a later
dropdown in the same render writes none. A page with no dropdown gets no link. Everything the
panel's surface needs that daisyUI has stays a daisyUI class on the element.

daisyUI's popover `dropdown` (with `dropdown-end`) anchors a `[popover]` element to its button with
`position-area`, as the stylesheet does from `sm` up. The panel does not use it. Below `sm` the panel
is a sheet across the foot of the screen, so every property the class sets would be overridden, which
restyles a daisyUI component, and the class adds a fade and scale the approved prototype does not
have. The stylesheet keeps its own anchored popover.

**Why:** the prototype wrote its rules inside every dropdown. The constitution's amended rule for
the package's own interactive layout objects and components (issue 304) allows one stylesheet for
what daisyUI classes and documented utilities cannot express, with theme colours only, linked after
the first control it styles and on no page without one. The link is written by the template, so a
page needs nothing added (FR-019). The rule that lets a Tom Select list out of the panel's scroller
is a rule about Tom Select, so it sits in `tomselect.css` with the modal's and the table's.

**Self-resolved.**

**ADR:** docs/adr/0076-the-toolbar-dropdowns-rules-are-one-stylesheet-linked-after-the-first-dropdown.md

## The Cotton component

From 022.

### Clarifications (022, 2026-12-10)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 022 files linked above.

- **Q: How is the dropdown drawn from a template, and what does it draw?**
  A: With a django-cotton component the package ships, `<c-toolbar-dropdown>`, for projects that
  have django-cotton. It takes one bound field, or several with a label, and the same size and
  alignment the layout object takes, and draws the same button and panel. No template tag is made
  public for it: whatever Python it needs is the package's own and promised to no one. A project
  without django-cotton gets the feature through `ToolbarDropdown`. The fields must sit inside a
  form on the page for Apply and Clear to send it, as with the layout object. Recorded as FR-017
  and FR-018.

### D6. The template route is a Cotton component the package ships, with no public tag

**Chosen:** a django-cotton component, `<c-toolbar-dropdown>`, under `mvp_forms/templates/cotton/`,
taking one bound field, or several with a label, and the size and alignment the layout object takes,
drawing exactly what `ToolbarDropdown` draws. No template tag is made public for it: whatever Python
it draws through (the set count, the error state, the size) is internal and promised to no one.
Projects without django-cotton get the feature through `ToolbarDropdown`. django-mvp's list toolbar
uses this component and adds none of its own
(https://github.com/django-mvp/django-mvp/issues/858).

**Why:** the maintainer's ruling, 2026-12-10, replacing a first reading in which the package shipped
a public template tag and django-mvp wrapped it in a component of its own. One component in the
package keeps the markup in one place and gives django-mvp nothing to keep in step. Keeping the
Python internal leaves the package free to change it in any release, as ADR 0058 allows for every
tag but the two it names. Drawing the same markup keeps the look in one template. The component
adds no form of its own: the fields belong to the form the page puts around them.

**Ruled by the maintainer.**

**ADR:** docs/adr/0079-the-toolbar-dropdown-is-also-a-cotton-component.md

### D11. Article XIII is amended first, as its own fix

**Chosen:** the component depends on #299, which changes Article XIII so that the package may ship
django-cotton components under `mvp_forms/templates/cotton/` for projects that have django-cotton.
django-cotton never becomes a runtime dependency and the package never imports it. The template
pack's own templates stay plain Django templates. Every feature stays usable without Cotton through
django-crispy-forms layout objects, a component needs no twin outside Cotton, and not every feature
needs a component. django-cotton is a development and test dependency only, if the tests need it;
the demo already installs it with django-mvp.

**Why:** the maintainer's ruling, 2026-12-10. Article XIII as it stands forbids any template the
package distributes from using django-cotton, so US-2 cannot be built until it changes.

**Ruled by the maintainer.**

**ADR:** none — the amendment to Article XIII was its own pull request.

### D15. The component draws through the layout object

**Chosen:** `<c-toolbar-dropdown>` takes `field` (one bound field) or `fields` (a list or tuple of
bound fields of one form), `label`, `size`, `align` and `id`, and draws by building the same
`ToolbarDropdown` for the fields' form and rendering it. One internal template tag in
`mvp_forms/templatetags/daisyui.py` does so, drawing through a `FormHelper` layout's `render_layout` as every layout object is
drawn, and it is promised to no one. The stylesheet's link is written once per render of the page,
kept at the bottom scope of the render context, so two components on one page write one link. Given no bound field, a
field that is not bound, or fields of two forms, it raises an error that says what it needs.

**Why:** one drawing in one template keeps the layout object and the component identical by
construction (SC-005). The tag is internal under ADR 0058.

**Self-resolved.**

**ADR:** none — D6's record holds the component's name and what it takes.

### D17. The README's list of templates leaves out the Cotton component

**Chosen:** the list of replaceable pack templates in the README is checked against the templates the
package ships. The helper that lists the shipped templates skips `cotton/`, and the component's name
and what it takes are documented in the Toolbar dropdown section and on the documentation page.

**Why:** the list's columns name the context a replacement receives from the pack. A component receives
attributes from the page's own template, a different contract, and the component's name is promised in
D6. Listing it among the pack's templates would state the wrong contract.

**Self-resolved.**

**ADR:** none — local to how this repository's documentation test reads the list.

## The tests that list the package's files

From 022.

### D16. Two guard tests list the new stylesheet and template

**Chosen:** `tests/test_pack/test_independence.py` gains the stylesheet in its list of the package's
static files, one drawn state per kind of toolbar dropdown (so every pack template is drawn in some
state), the classes the toolbar dropdown's stylesheet owns, and three Tailwind utilities (`font-normal`,
`opacity-60`, `shadow-xl`) in the reviewed list of utilities the pack writes, and later the utilities
that carry the panel's spacing, sizes, overflow and sheet handle (`fixed`, `m-0`, `overflow-visible`,
`open:flex`, `px-4`, `pt-3`, `py-2`, `py-3`, `min-h-0`, `flex-auto`, `flex-none`, `flex-nowrap`,
`whitespace-nowrap`, `overflow-y-auto`, `border-t`, `mx-auto`, `mt-2`, `h-1.5`, `w-10`,
`text-[.875rem]`, `rounded-[999px]`, `max-sm:block`, `max-sm:min-h-11`, `max-sm:px-5`, `*:last:mb-0`,
`[&_fieldset:last-of-type]:mb-0`). The legibility reader's list of classes that paint
nothing gains the toolbar dropdown's six (`font-normal`, `opacity-60`, `shadow-xl`, `indicator-top`,
`indicator-end`, `btn-active`), those utilities and `bg-base-300`.

**Why:** these tests enumerate the package exactly, so adding a template and a stylesheet turns them
red until they name them. Only additions; no assertion is weakened.

**Self-resolved.**

**ADR:** none — a test list that follows the files it guards.

## Where the code differs

What the code on `main` does where the sections above say otherwise, checked against the files named.

- **Five stories, not three** (D1: "it is a feature, with three stories"). Two were added to the same specification after it was built. `ToolbarInline`, `ToolbarItem` and `held_names(form)` in `mvp_forms/layout.py`, with `<c-toolbar-inline>` (`mvp_forms/templates/cotton/toolbar_inline.html`), came with https://github.com/django-mvp/django-mvp-forms/pull/313 ("Add ToolbarInline, for fields drawn in a toolbar row itself", issue https://github.com/django-mvp/django-mvp-forms/issues/312). `apply_on_change` came with https://github.com/django-mvp/django-mvp-forms/pull/329 ("Apply a toolbar dropdown's single choice on change, …", issue https://github.com/django-mvp/django-mvp-forms/issues/322). Neither has a decision section above. `spec.md` holds both, with what a developer lays out and what a person then does kept apart.
- **The component takes `apply_on_change` too** (D6, D15 and ADR 0079: it takes `field` or `fields`, `label`, `size`, `align` and `id`). `mvp_forms/templates/cotton/toolbar_dropdown.html` declares `apply_on_change` in its `<c-vars>` and passes it to `daisyui_toolbar_dropdown` (`mvp_forms/templatetags/daisyui.py`), which hands `bool(apply_on_change)` to `ToolbarDropdown`. The README's "Toolbar dropdown" names it. Why: pull request 329. ADR 0079's list was not updated. Because the tag calls `bool()` on what it is given, `apply_on_change="false"` written without a colon turns the behaviour on (https://github.com/django-mvp/django-mvp-forms/issues/347).
- **Closing the panel compares the panel's own fields, not the whole form** (D14: "A toggle handler remembers the form's data when the panel opens and sends the form when it closes with different data"; ADR 0078: "Closing the panel with a different form from the one it opened with sends the form"). The panel's `onbeforetoggle` handler in `mvp_forms/templates/daisyui/layout/toolbar_dropdown.html` collects the names of the elements inside the panel and keeps only those entries of the form's data, so a change made in another panel while this one is open does not send the form when this one closes. `tests/test_toolbar_dropdown_e2e.py::TestClosing::test_a_change_in_another_panel_while_open_sends_nothing` pins it. The README says "when a field in the form holds something other than it held when the panel opened". Why: the change that built the feature (https://github.com/django-mvp/django-mvp-forms/pull/297); no decision records the narrowing.
- **Clear leaves hidden fields and buttons alone** (D14: "The Clear handler empties the panel's fields"). The Clear button's handler skips elements whose type is `hidden`, `submit` or `button`, so a hidden field the developer put in a panel keeps its value (`TestClear::test_keeps_a_hidden_field_in_its_panel`).
- **A choice made with `apply_on_change` marks the panel as sent.** The panel's `onchange` handler sets `data-sent` before closing the panel, and the `onbeforetoggle` handler then sends nothing more, so a choice is sent once. The same mark is set by Apply and Clear (`TestAfterASend::test_closing_the_panel_after_a_press_sends_nothing_more`).
- **`values_chosen` counts more kinds of value than D2 names** (D2: a multiple-choice field counts each value, a field of two or more parts counts once, a choice whose value is empty counts as not set; research: "a function of about fifteen lines"). `values_chosen` in `mvp_forms/layout.py` also counts a range given as a `slice` once when either end holds a value, a yes/no field (`NullBooleanField`) when either answer is chosen, "No" as well as "Yes", a `BooleanField` only when it is true, and an initial `0` as set. `tests/test_pack/test_toolbar_dropdown.py::TestValuesChosen::test_it_counts_each_kind_of_value_once_as_the_form_will_send_it` lists each case, and the README's "Toolbar dropdown" names the yes/no field and the `0`. Why: pull request 297, which built the function.
- **The prototype's screens are on `main`, with more beside them** (research, "Assumptions checked": "None of them exists on `main`, so FR-021 adds them"). `demo/examples/urls.py` serves `toolbar-dropdown/`, `toolbar-dropdown-chosen/` and `toolbar-dropdown-error/`, and also `toolbar-dropdown-component/`, `toolbar-dropdown-apply-on-change/`, `toolbar-inline/`, `toolbar-inline-chosen/` and `toolbar-inline-error/`. The documentation pages are `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md` and `toolbar-inline.md`. The demo project is FS-028's.
- **Two Cotton components exist** (research, "Assumptions checked": "No template under `mvp_forms/templates/cotton/` exists yet"). `mvp_forms/templates/cotton/` holds `toolbar_dropdown.html` and `toolbar_inline.html`. `tests/template_surface.py` skips `cotton/` when it lists the pack's templates for the README's template list, as D17 decided, and `tests/test_pack/test_independence.py::TestDistributedFiles::test_no_template_outside_the_cotton_components_uses_cotton` keeps the pack's own templates plain.
- **The guard lists grew with `ToolbarInline`** (D16 lists what the toolbar dropdown added). Every class and utility D16 names is in `tests/test_pack/test_independence.py` (`TOOLBAR_DROPDOWN`, `LAYOUT_UTILITIES`) and in the list of classes that paint nothing in `tests/legibility/reader.py`. `ToolbarInline` added `TOOLBAR_INLINE` (`mvp-toolbar-inline`), the class a page finds the row by, and a drawn state for each toolbar object in the same test module.
- **The panel's anchor is two inline styles, not one.** The template's comment says "Only the anchor name is per instance, so it is the only inline style", but the button carries `style="anchor-name: …"` and the panel `style="position-anchor: …"`. Nothing above claims otherwise; under a policy that forbids inline styles the panel is no longer anchored to its button (https://github.com/django-mvp/django-mvp-forms/issues/339).
- **The planning notes' open questions are settled.** Pointer-down (planning notes, "Left open by the prototype") is kept and recorded in D14 and ADR 0078. Anchor positioning in older browsers is not assumed: the README says the panel hangs under its button only where the browser draws anchored popovers. The four strings ("has an error", "%(chosen)s chosen" with its plural, "Clear" and "Apply") are in `mvp_forms/locale/en/LC_MESSAGES/django.po`. The issues the planning notes depend on are closed: #299 on 2026-12-10, #295 on 2026-12-10 and #296 on 2026-12-11.
