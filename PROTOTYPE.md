# Prototype: a toolbar dropdown for filter fields

Record: https://github.com/django-mvp/django-mvp-forms/issues/294 · Request: https://github.com/django-mvp/django-mvp-forms/issues/292

This branch is a reference and is never merged.

## The features

There is one entry. Sam asked for issue #292 to be resolved, and showed this prototype first.

**A developer puts any filter field in a toolbar behind a button the same size as the others.**

- Stories:
  - wrap one field (`ToolbarDropdown("status")`)
  - wrap several fields under one label (`ToolbarDropdown("after", "before", label=…)`)
  - match the row's button size (`size=`) and open from the end edge (`align="end"`)
  - see what is chosen (a daisyUI indicator dot on the button's top end corner, without changing its width; a screen reader hears how many are chosen) and see an error without opening the panel
  - apply with Apply, by closing the panel after a change, or clear one panel's fields
  - use it on a phone, where the panel is a sheet across the foot of the screen
- Screens: `/examples/toolbar-dropdown/`, `/examples/toolbar-dropdown-chosen/`,
  `/examples/toolbar-dropdown-error/`, and the docs page
  `/crispy-forms/layout-objects/toolbar-dropdown/`
- Models: none
- Depends on: nothing new. It reads the bound field's value and errors and renders the wrapped
  layout with `form_show_labels` on.

Resolve work outside this package, listed separately: django-mvp's list toolbar draws a
`widget`-kind field straight into the row at `w-44`
(`mvp/templates/cotton/mvp/page/list/filters/field.html`). Once this ships it can draw that kind
through `ToolbarDropdown` instead. That is django-mvp's change.

## The shared pieces

- **The value count** (`_chosen` in `mvp_forms/layout.py`). The rebuild should check
  `mvp_forms.choices` and the counted Tom Select (`TomSelectMultiple(counted=True)`) for a count
  that already exists before keeping its own.
- **The size table** (`ToolbarDropdown.sizes`). The pack already resolves sizes through
  `Modifiers.resolve("size", …)` and `SIZE_PLACEHOLDER`. The rebuild uses that, so a `Choice`
  size around the dropdown reaches its button.
- **Tom Select inside a scrolling box.** `tomselect.css` already lets an open list out of
  `.modal-box` and `.overflow-x-auto`. The panel body needs the same rule, so it belongs in
  that list in `tomselect.css`, not in this template.

## Duplication to remove

- The `<style>` block is written once per dropdown. It should ship once.
- Apply and Clear repeat their handler in `onpointerdown` and in `onclick`.

## The look

| File | Carries | Lands in `main` at |
|---|---|---|
| `mvp_forms/templates/daisyui/layout/toolbar_dropdown.html` | the button, its indicator dot, chevron, the panel, the foot, and the panel's CSS | same path. The CSS moves to a stylesheet the pack ships, or into `tomselect.css`'s neighbour |
| `mvp_forms/layout.py` (`ToolbarDropdown`, `_chosen`) | what the template is given | same file |
| `demo/examples/layout_objects/toolbar_dropdown.py` | the demo form and its 20 sites | same path |
| `demo/templates/demo/examples/toolbar_list.html` | the list under the toolbar | same path |
| `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md` | the docs page | same path |

Screens to compare, each at 390 and 1280 wide, signed out:

- `/examples/toolbar-dropdown/`: nothing chosen, then each panel open
- `/examples/toolbar-dropdown-chosen/`: four buttons with dots, the Category panel open with its list
- `/examples/toolbar-dropdown-error/`: the Measured button in the error colour, its panel open

## The data model

None.

## Sam's decisions and design rules

- 2026-12-10: Sam asked to see a prototype before the full resolve run.
- 2026-12-10: Tom Select fields in a panel use the version whose list stays open, so the panel never grows when the field is focused and no floating list with its shadow sits over the panel. The panel's own rules that grew it for a floating list are removed.
- 2026-12-10: A count badge on the button's corner was tried and dropped: it overlapped the next button and was louder than the Search button.
- 2026-12-10: A button with a value chosen carries daisyUI's standard indicator: an `indicator-item indicator-top indicator-end status` dot on its corner. An error is the red outline with a `status-error` dot. No custom positioning CSS, and no button styling the project should own (no soft or tinted variant). No button changes width.

## Decided on my own

- The count is kept for screen readers only ("2 chosen").
- Labels always show inside the panel.
- Closing the panel after a change applies it, and closing it unchanged does nothing.
- Apply and Clear act when the pointer goes down, because an open Tom Select list closes on the
  same press and the panel shrinks under the pointer.
- The demo's Tom Select fields use the open-list version (Sam, 2026-12-10).

## Faked or skipped

- The open list is page code, not the package's: `demo/templates/demo/examples/toolbar_list.html` extends `tom_select_open_list.html` for its style and script. A project that wants it in a toolbar panel copies that code, as the Tom Select page says. Whether the pack ships it is for the rebuild.

- The panel's CSS repeats in every instance.
- The handlers are long inline scripts. ADR 0014 allows inline handlers only where HTML has no
  mechanism, and the rebuild weighs a small script against it.
- Anchor positioning in older Firefox is not checked.
- Touch-down applies on a touch screen, so a scroll that starts on Apply would apply.
- No tests, and the new strings are not in the locale files.
- No ADR. Submitting from a pack control departs from ADR 0014 ("never submits the form"),
  so the rebuild needs one.

## What it replaces

`demo/examples/custom_widgets/filter_toolbar.py` and its section of the Tom Select page show a
filter row with every widget drawn inline. Once this ships, that section should point to the
toolbar dropdown page or be removed. Nothing is dropped from the database.
