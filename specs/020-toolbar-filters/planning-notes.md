# FS-020 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/022-toolbar-dropdown/planning-notes.md (all of it: the opening, "The prototype", "The look is ported, never redrawn", "The shared pieces", "Duplication to remove", "Left open by the prototype", "The Cotton component" and "Depends on")

The maintainer's notes for research and planning, in his words, grouped by topic: each note was written on one topic and keeps its own heading. Each keeps its own references, which are to the old 022 files linked above: `research.md` there is [research.md](research.md) here, and the D-numbers are the sections of [decisions.md](decisions.md). Numbers such as #292, #295, #296 and #299 are this repository's issues. The demo files named under "The look is ported, never redrawn" are the demo project's (FS-028).

From 022.

Things to consider when this feature is planned. Each one is answered by name in `research.md`.

## The prototype

This feature was prototyped before it was specified, and the maintainer has seen and approved it.
Branch `prototype-toolbar-dropdown`, its `PROTOTYPE.md` at the root, part "2. The toolbar dropdown
(#292)". Its screens and the decisions recorded under "Sam's decisions and design rules" are agreed.

## The look is ported, never redrawn

These files are copied from the prototype into `main` at the same paths, then cleaned to the
repository's standards. The plan names each one, and a plan that redraws a screen the prototype has
fails the design review:

- `mvp_forms/templates/daisyui/layout/toolbar_dropdown.html`: the button, its `btn-active` and
  `toolbar-dropdown-chosen` state, the indicator dot, the chevron, the panel, its title, body and
  foot, the phone sheet
- `mvp_forms/layout.py` (`ToolbarDropdown`, `_chosen`)
- `demo/examples/layout_objects/toolbar_dropdown.py`: the demo form and its 20 sites
- `demo/examples/views.py` (`ToolbarListExampleView`) and `demo/examples/urls.py`: the three
  example routes
- `demo/templates/demo/examples/toolbar_list.html`: the list under the toolbar, extending the base
  example template once #295 has moved the open-list code
- `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md` and its entry in `index.md`

A shared piece that swaps in an existing helper keeps the prototype's measured look.

Before the change is merged, every screen this feature owns is compared with the prototype at 390 and 1280
wide, signed out: `/examples/toolbar-dropdown/` with nothing chosen and then each panel open,
`/examples/toolbar-dropdown-chosen/` with its four dots and the Category and Country panels open,
`/examples/toolbar-dropdown-error/` with the Measured button in error and its panel open, and
`/crispy-forms/layout-objects/toolbar-dropdown/`.

## The shared pieces

**The value count** (`_chosen` in `mvp_forms/layout.py`). Check `mvp_forms.choices` and the counted
Tom Select (`TomSelectMultiple(counted=True)`) for a count that already exists before keeping a new
one.

**The size table** (`ToolbarDropdown.sizes`). The pack already resolves sizes through
`Modifiers.resolve("size", …)` and `SIZE_PLACEHOLDER` in `mvp_forms/choices.py`. Use that, so a
`Choice` size around the dropdown reaches its button, never a new size table.

**A Tom Select list leaving a scroller.** `tomselect.css` already lets an open list out of
`.modal-box` and `.overflow-x-auto`. The panel body's rule
(`.mvp-toolbar-dropdown-body:has(.ts-wrapper.dropdown-active)`) belongs in that list.

## Duplication to remove

The `<style>` block is written once per dropdown. It ships once, in a stylesheet. Article XIV says
the pack's own templates need no stylesheet and define no classes of their own, so how it ships
needs a decision record (`decisions.md`, D7).

The class `toolbar-dropdown-chosen` is promised to projects, and Article XI says class names in the
markup are not part of the public API. The decision record that settles the stylesheet says so for
this class.

Apply and Clear repeat their handler in `onpointerdown` and in `onclick`. Write each handler once.

Inline handlers, and Apply submitting the form, need an ADR beside ADR 0014, which allows inline
handlers only where HTML has no mechanism and says a control the pack draws never submits the form.

## Left open by the prototype

Acting on pointer-down means a scroll that starts on Apply would apply on a touch screen. With #295's
open list the panel no longer shrinks under the press, so the plain click may be enough.

Anchor positioning in older Firefox was not checked. Check it against the browsers daisyUI supports.

The new strings ("Clear", "Apply", the count read to screen readers, "has an error") are not yet in
the locale files.

## The Cotton component

The maintainer ruled on 2026-12-10: the template route is a django-cotton component this package
ships, `<c-toolbar-dropdown>`, under `mvp_forms/templates/cotton/`. A developer passes it one bound
field, or several with a label, plus size and alignment, and gets the same button and panel as
`ToolbarDropdown`. No public template tag. Whatever Python the component needs (the set count, the
error state, the size) is internal to the package and promised to no one. Projects without
django-cotton get the feature through `ToolbarDropdown`. django-mvp's list toolbar uses this
component and adds none of its own (https://github.com/django-mvp/django-mvp/issues/858).
django-cotton is a test or development dependency only, if the tests need it.

## Depends on

#299, the change to Article XIII that allows Cotton components under `templates/cotton/`, lands
first as its own fix. #295, the Tom Select list that stays open as a widget option, built in parallel as a fix. The demo's
Category and Country panels use it. Removing the inline filter row example is #296, after this
merges.
