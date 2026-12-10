# Decisions: Toolbar dropdown for filter fields

Rationale too long to inline in `spec.md`, and every place the issue and the prototype were silent
and a reading was chosen. None of these was ruled on by the maintainer. Each is his to overturn when
he reviews the specification.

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
thing, so they are scenarios under US-1. The template tag is a story of its own because a developer
sets out to use it on pages with no `Layout`, which US-1 cannot reach. What a developer lays out and
what a person then does with it are never merged.

**Self-resolved.**

**ADR:** none. It is the shape of the work.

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

**ADR:** none expected.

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

**ADR:** yes. Apply and closing the panel send the form, which ADR 0014 says a control the pack draws
never does, and the behaviour needs inline handlers or a script, which ADR 0014 allows only where
HTML has no mechanism. The build writes a record beside ADR 0014 that says why a filter panel is the
exception.

## D4. Where the button's size comes from

**Chosen:** the dropdown's own size wins, then a `Choice` around it, then the size stated for the
form, then daisyUI's ordinary size.

**Why:** ADR 0021 says a form's size reaches every input and button the form draws, and ADR 0039
applies the same order to the buttons a container draws for itself. A toolbar dropdown's button is
one more such button, and a row of small filters inside `Choice(size="sm")` should not need a size
written on each dropdown.

**Self-resolved.**

**ADR:** none expected; it follows ADR 0021 and ADR 0039.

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

**ADR:** yes. The class `toolbar-dropdown-chosen` is a class name promised to host projects, and
Article XI says class names in the markup are not part of the public API. The build records that
this one is.

## D6. The template tag takes bound fields and draws the same markup

**Chosen:** one tag, taking one or more bound fields and the label, size and alignment the layout
object takes, drawing exactly what the layout object draws for the same fields. It is public, beside
`daisyui_field` and `daisyui_button`.

**Why:** the maintainer added this story at the split so that django-mvp's `c-mvp.toolbar-dropdown`
component can draw through it, which means its name and arguments must be stable across patch
releases (ADR 0058). Drawing the same markup keeps the look in one template. The tag adds no form
of its own: the fields belong to the form the page puts around them.

**Self-resolved.**

**ADR:** yes. ADR 0058 lists the public tags, and this adds one.

## D7. Nothing for the developer to add to the page

**Chosen:** the dropdown needs no stylesheet and no script the developer adds. Whatever it needs
reaches the page by the pack's own doing, once however many dropdowns the page draws.

**Why:** the pack promises that daisyUI alone is enough (ADR 0014, Article XIV), and the prototype
works with nothing added. It writes its rules once per dropdown, which the hand-over lists as
duplication to remove.

**Self-resolved.**

**ADR:** yes, and possibly a constitution amendment. Article XIV says the pack's own templates need
no stylesheet and define no classes of their own, and a popover anchored to its button that becomes
a sheet on a phone needs rules no daisyUI class carries. How those rules reach the page, and whether
Article XIV is amended, is the plan's to settle and the maintainer's to approve.

## D8. A dropdown none of whose fields the form has draws nothing

**Chosen:** a field the form lacks is treated as django-crispy-forms treats one in any other layout
object, and a dropdown left with no field draws nothing.

**Why:** an empty button that opens an empty panel would be a control that does nothing, and
django-crispy-forms already decides whether a missing field is an error through
`CRISPY_FAIL_SILENTLY`. Checked against the installed django-crispy-forms, whose `render_field`
warns or raises on that setting.

**Self-resolved.**

**ADR:** none.

## D9. A narrow screen is below daisyUI's `sm` width

**Chosen:** the panel becomes a sheet below the width at which daisyUI's `sm` prefix starts, and hangs
under its button from there up.

**Why:** the prototype switches at 40rem, which is the `sm` breakpoint of the Tailwind build daisyUI
uses, so the switch lines up with every other responsive change on a daisyUI page.

**Self-resolved.**

**ADR:** none.

## D10. No roadmap item

**Chosen:** the specification cites none.

**Why:** the roadmap's layout object items (R2, R3) cover django-crispy-forms' own objects and R7
daisyUI's other form components, all delivered. A layout object of the package's own fits none of
them, and Article XV exempts only fields and widgets from the roadmap.

**Self-resolved.** A possible gap in the roadmap, for the maintainer.

**ADR:** none.
