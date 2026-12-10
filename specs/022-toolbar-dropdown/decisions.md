# Decisions: Toolbar dropdown for filter fields

Rationale too long to inline in `spec.md`, and every place the issue and the prototype were silent
and a reading was chosen. Each says whether the maintainer ruled on it. The self-resolved ones are
his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

## D1. It is a feature, with three stories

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

## D2. What counts as set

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

## D3. Closing the panel with a change sends the form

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

## D4. Where the button's size comes from

**Chosen:** the dropdown's own size wins, then a `Choice` around it, then the size stated for the
form, then daisyUI's ordinary size.

**Why:** ADR 0021 says a form's size reaches every input and button the form draws, and ADR 0039
applies the same order to the buttons a container draws for itself. A toolbar dropdown's button is
one more such button, and a row of small filters inside `Choice(size="sm")` should not need a size
written on each dropdown.

**Self-resolved.**

**ADR:** none — it follows ADR 0021 and ADR 0039.

## D5. The set mark, the error mark and what a screen reader hears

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

## D6. The template route is a Cotton component the package ships, with no public tag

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

## D11. Article XIII is amended first, as its own fix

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

## D7. Nothing for the developer to add to the page

**Chosen:** the dropdown needs no stylesheet and no script the developer adds. Whatever it needs
reaches the page by the pack's own doing, once however many dropdowns the page draws.

**Why:** the pack promises that daisyUI alone is enough (ADR 0014, Article XIV), and the prototype
works with nothing added. It writes its rules once per dropdown, which the hand-over lists as
duplication to remove.

**Self-resolved.**

**ADR:** docs/adr/0076-the-toolbar-dropdowns-rules-are-one-stylesheet-linked-after-the-first-dropdown.md

## D8. A dropdown none of whose fields the form has draws nothing

**Chosen:** a field the form lacks is treated as django-crispy-forms treats one in any other layout
object, and a dropdown left with no field draws nothing.

**Why:** an empty button that opens an empty panel would be a control that does nothing, and
django-crispy-forms already decides whether a missing field is an error through
`CRISPY_FAIL_SILENTLY`. Checked against the installed django-crispy-forms, whose `render_field`
warns or raises on that setting.

**Self-resolved.**

**ADR:** none — it follows what django-crispy-forms already decides for a missing field.

## D9. A narrow screen is below daisyUI's `sm` width

**Chosen:** the panel becomes a sheet below the width at which daisyUI's `sm` prefix starts, and hangs
under its button from there up.

**Why:** the prototype switches at 40rem, which is the `sm` breakpoint of the Tailwind build daisyUI
uses, so the switch lines up with every other responsive change on a daisyUI page.

**Self-resolved.**

**ADR:** none — it follows the Tailwind build's `sm` breakpoint.

## D10. No roadmap item

**Chosen:** the specification cites none.

**Why:** the roadmap's layout object items (R2, R3) cover django-crispy-forms' own objects and R7
daisyUI's other form components, all delivered. A layout object of the package's own fits none of
them, and Article XV exempts only fields and widgets from the roadmap.

**Self-resolved.** The roadmap has a gap here, left for the maintainer to fill or leave.

**ADR:** none — it records that no roadmap item applies.

## D12. The panel's rules ship as one stylesheet, linked after the first dropdown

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

## D13. `toolbar-dropdown-chosen` is promised to projects

**Chosen:** the class on a set dropdown's button is part of the markup contract, listed with the
other classes a project may style. The package draws nothing from it and keeps the name for as long
as it keeps the template. The README names it.

**Why:** Article XI says class names inside the markup are not part of the public API, and a project
can only give a set filter its own look through a class the package promises. The maintainer asked
for the class so the pack keeps no styling a project should own.

**Ruled by the maintainer** (prototype decisions, 2026-12-10).

**ADR:** docs/adr/0077-a-set-toolbar-dropdowns-button-carries-a-class-a-project-may-style.md

## D14. Inline handlers, written once, and Apply submits the form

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

## D15. The component draws through the layout object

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

## D16. Two guard tests list the new stylesheet and template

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

## D17. The README's list of templates leaves out the Cotton component

**Chosen:** the list of replaceable pack templates in the README is checked against the templates the
package ships. The helper that lists the shipped templates skips `cotton/`, and the component's name
and what it takes are documented in the Toolbar dropdown section and on the documentation page.

**Why:** the list's columns name the context a replacement receives from the pack. A component receives
attributes from the page's own template, a different contract, and the component's name is promised in
D6. Listing it among the pack's templates would state the wrong contract.

**Self-resolved.**

**ADR:** none — local to how this repository's documentation test reads the list.
