# Prototype: a toolbar dropdown for filter fields

- Record: https://github.com/django-mvp/django-mvp-forms/issues/294
- Requests: https://github.com/django-mvp/django-mvp-forms/issues/292 (the toolbar dropdown) and
  https://github.com/django-mvp/django-mvp-forms/issues/295 (the Tom Select list that stays open,
  as a widget option)

This branch is a reference and is never merged. Its first commit, the update of django-mvp,
django-mvp-sphinx and django-flex-menus, is its own pull request to `main`:
https://github.com/django-mvp/django-mvp-forms/pull/293.

## The work

In this order. #295 adds a story to the Tom Select widgets specification (FS-017). #292 gives
developers a new way to lay out filter fields that no specification holds yet, so it is specified
as FS-022 and built as a feature. The dependency update in
https://github.com/django-mvp/django-mvp-forms/pull/293 merges first.

### 1. The Tom Select list that stays open, as a widget option (#295)

**A developer keeps a Tom Select field's list open under its search box by passing an option,
not by copying page code.**

- Stories:
  - `TomSelect(open_list=True)` and `TomSelectMultiple(open_list=True)` keep the list open, at the
    height `--open-list-height` sets
  - `open_list="fill"` takes the room there is
  - a select already marked `data-open-list` keeps working
- Screens: the Tom Select page's "A list that stays open" examples
  (`/examples/tom-select-open-list/`, `/examples/tom-select-open-list-fill/`), and the Category
  and Country panels of `/examples/toolbar-dropdown/`
- Models: none
- Moves the style and script in `demo/templates/demo/examples/tom_select_open_list.html` into
  `mvp_forms/static/mvp_forms/tomselect.css` and `tomselect.js`, which the widgets already load.
- In the prototype this is still page code: `toolbar_list.html` extends
  `tom_select_open_list.html` for it.

### 2. The toolbar dropdown (#292)

**A developer puts any filter field in a toolbar behind a button the same size as the others.**

- Stories:
  - wrap one field (`ToolbarDropdown("status")`)
  - wrap several fields under one label (`ToolbarDropdown("after", "before", label=…)`)
  - match the row's button size (`size=`) and open from the end edge (`align="end"`)
  - see which filters are set: daisyUI's indicator dot on the button's corner, without the
    button changing width. A screen reader hears how many values are chosen
  - see an error without opening the panel: a red outline and a red dot
  - style a set filter its own way through the `toolbar-dropdown-chosen` class
  - apply with Apply, or by closing the panel after a change, or clear one panel's fields
  - use it on a phone, where the panel is a sheet across the foot of the screen
  - draw the same dropdown straight from a template with the package's `<c-toolbar-dropdown>`
    Cotton component, passing it a bound field (or several with a label, size and alignment).
    Projects without Cotton get the same through `ToolbarDropdown`. Depends on #299
- Screens: `/examples/toolbar-dropdown/`, `/examples/toolbar-dropdown-chosen/`,
  `/examples/toolbar-dropdown-error/`, and the docs page
  `/crispy-forms/layout-objects/toolbar-dropdown/`
- Models: none
- Depends on: #295 for the demo's Tom Select fields. Nothing in the layout object itself needs it.

### 0. Allow Cotton components (#299)

Article XIII amended before FS-022 builds. A fix.

### 3. Remove the inline filter-row example

Once #292 has merged: `demo/examples/custom_widgets/filter_toolbar.py` and its section of the Tom
Select page go, and that section points to the toolbar dropdown page. Its own issue, built as a
fix, not a story of #292.

### 4. django-mvp: draw list filters in the toolbar dropdown

After a django-mvp-forms release that carries #292. django-mvp's list toolbar draws a
`widget`-kind field straight into the row at `w-44`
(`mvp/templates/cotton/mvp/page/list/filters/field.html`). It draws that kind through the toolbar
dropdown instead, through this package's `<c-toolbar-dropdown>`. django-mvp adds no component of
its own. django-mvp's pin on django-mvp-forms moves to the new release.
(https://github.com/django-mvp/django-mvp/issues/858)

## The shared pieces

- **The value count** (`_chosen` in `mvp_forms/layout.py`). Check `mvp_forms.choices` and the
  counted Tom Select (`TomSelectMultiple(counted=True)`) for a count that already exists before
  keeping a new one.
- **The size table** (`ToolbarDropdown.sizes`). The pack already resolves sizes through
  `Modifiers.resolve("size", …)` and `SIZE_PLACEHOLDER` in `mvp_forms/choices.py`. Use that, so a
  `Choice` size around the dropdown reaches its button.
- **A Tom Select list leaving a scroller.** `tomselect.css` already lets an open list out of
  `.modal-box` and `.overflow-x-auto`. The panel body's rule
  (`.mvp-toolbar-dropdown-body:has(.ts-wrapper.dropdown-active)`) belongs in that list.

## Duplication to remove

- The `<style>` block is written once per dropdown. It ships once.
- Apply and Clear repeat their handler in `onpointerdown` and in `onclick`.
- The open-list style and script are page code that every project copies. #295 makes them the
  widgets' own.

## The look

Port these, never redraw them. Each lands at the same path in `main`.

| File | Carries | Ported by |
|---|---|---|
| `mvp_forms/templates/daisyui/layout/toolbar_dropdown.html` | the button, its `btn-active` and `toolbar-dropdown-chosen` state, the indicator dot, the chevron, the panel, its title, body and foot, the phone sheet. The `<style>` block moves to a stylesheet the pack ships | #292 |
| `mvp_forms/layout.py` (`ToolbarDropdown`, `_chosen`) | what the template is given | #292 |
| `demo/examples/layout_objects/toolbar_dropdown.py` | the demo form and its 20 sites | #292 |
| `demo/examples/views.py` (`ToolbarListExampleView`), `demo/examples/urls.py` | the three example routes | #292 |
| `demo/templates/demo/examples/toolbar_list.html` | the list under the toolbar | #292, extending the base example template once #295 has moved the open-list code |
| `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md`, its entry in `index.md` | the docs page | #292 |
| `demo/templates/demo/examples/tom_select_open_list.html` | the open list's style and script | #295 moves them into `tomselect.css` and `tomselect.js` |

Screens to compare, at 390 and 1280 wide, signed out:

- `/examples/toolbar-dropdown/`: nothing chosen, then each panel open
- `/examples/toolbar-dropdown-chosen/`: four dots, the Category and Country panels open with their
  lists showing
- `/examples/toolbar-dropdown-error/`: the Measured button outlined in red with a red dot, its
  panel open showing the error
- `/crispy-forms/layout-objects/toolbar-dropdown/`: the three examples framed in the docs

## The data model

None.

## Sam's decisions and design rules

- 2026-12-10: Prototype before the full resolve run.
- 2026-12-10: A count badge on the button was dropped. Inside the button it widened it and
  reflowed the row. On the corner it overlapped the next button and drew the eye more than the
  Search button.
- 2026-12-10: A set filter shows daisyUI's standard indicator: an
  `indicator-item indicator-top indicator-end status status-primary` dot. No custom positioning
  CSS.
- 2026-12-10: No button styling the project should own, such as a soft or tinted variant. The
  pack keeps `btn-active` and gives the project the `toolbar-dropdown-chosen` class to style.
- 2026-12-10: Tom Select fields in a panel use the list that stays open, so the panel never grows
  when the field is focused and no floating list's shadow sits over it.
- 2026-12-10: The list that stays open becomes a widget option (#295), not page code each project
  copies. This goes further than #266, which asked for configuration only.

- 2026-12-10: Merge https://github.com/django-mvp/django-mvp-forms/pull/293 as part of this run.
- 2026-12-10: django-mvp's list toolbar uses the toolbar dropdown, at the end of the run.
- 2026-12-10: A `<c-toolbar-dropdown>` Cotton component developers use directly in templates by
  passing a form field, shipped by this package. No public template tag.
- 2026-12-10: Article XIII changes (#299): the package may ship Cotton components for projects that
  have django-cotton, never as a runtime dependency. Everything stays usable without Cotton through
  crispy-forms; not every feature needs a component, and a component needs no non-Cotton twin.

## Decided on my own

- Labels always show inside the panel, though the row hides them.
- Closing the panel after a change applies it. Closing it unchanged does nothing. Clear empties
  only that panel's fields and sends the form.
- Apply and Clear act when the pointer goes down, because an open floating list closes on the
  same press and could move them before the release.
- The count is kept for screen readers only ("2 chosen").

## Faked or skipped

Each is the work of #292 unless named.

- The panel's CSS repeats in every instance.
- The handlers are long inline scripts. ADR 0014 allows inline handlers only where HTML has no
  mechanism, and Apply submits the form, which ADR 0014 says a pack control never does. #292
  needs an ADR either way.
- Acting on pointer-down means a scroll that starts on Apply would apply on a touch screen. With
  #295's open list the panel no longer shrinks under the press, so the plain click may be enough.
- Anchor positioning in older Firefox is not checked.
- No tests, and the new strings are not in the locale files.
- The open list is page code until #295.

## What it replaces

- `demo/examples/custom_widgets/filter_toolbar.py` and its section of the Tom Select page show a
  filter row with every widget drawn inline. #292 points that section to the toolbar dropdown
  page, or removes it.
- #295 replaces the page code in the Tom Select page's "A list that stays open" section with the
  option.
- Nothing is dropped from the database.
