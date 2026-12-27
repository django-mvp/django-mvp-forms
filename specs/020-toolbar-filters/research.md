# FS-020 research

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/022-toolbar-dropdown/research.md (all of it: the opening, "Assumptions checked", "The planning notes, answered" and "What already exists")

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old 022 files linked above (the toolbar dropdown for filter fields). The old specification is named by its number, 022. ADR numbers are the files under `docs/adr/`; Article numbers are the repository's `CONSTITUTION.md`; #298 is this repository's pull request of that number. The old folder's `plan.md` and `tasks.md` stay there at the source commit and are not carried over. A D-number in research.md refers to the decisions section of the same number in [decisions.md](decisions.md), and each answer under "The planning notes, answered" names its note in [planning-notes.md](planning-notes.md). The research was written before `ToolbarInline` and `apply_on_change` were added to the same specification (old US4 and US5); [decisions.md](decisions.md) closes with where the code now differs.

## Where the research started

From 022.

What the specification assumes already works, checked against `main`, then the answers to the
planning notes, the prototype's pieces and what already exists.

## Assumptions checked

From 022.

- **A form that hides labels in the row is honoured field by field.** `daisyui_field` reads
  `form_show_labels` from the context (`mvp_forms/templatetags/daisyui.py`), so the dropdown can push
  it back on for the fields in its panel (FR-003). Checked by reading the code.
- **A `Choice` around a layout object reaches what it holds.** `Choice.render` places itself in the
  context under `daisyui_choice`, merged over any `Choice` around it, and draws what it holds
  (`mvp_forms/choices.py`). `daisyui_button_size` already reads a `Choice` from the context and the
  form's choices through `FormChoices.lookup`. So a dropdown's button can take the size of a
  `Choice` around it and of the form (FR-004). Checked by reading the code.
- **A size is resolved and checked in one place.** `Modifiers.resolve("size", …)` raises
  `InvalidChoice` for a size daisyUI does not have, and `write_size` writes a size on any button
  marked with `SIZE_PLACEHOLDER` (FR-004). Checked by reading the code.
- **The Tom Select stylesheet already lets an open list out of a scroller.** `tomselect.css` holds
  `.modal-box:has(.ts-wrapper.dropdown-active)` and `.overflow-x-auto:has(.ts-wrapper.dropdown-active)`,
  the list the panel body joins (FR-015). Checked by reading the stylesheet.
- **A missing field is django-crispy-forms' to decide.** The installed `crispy_forms/utils.py`
  `render_field` warns and passes a missing field by, or raises when `CRISPY_FAIL_SILENTLY` is off
  (Edge Cases, D8). Checked by reading the installed source.
- **django-cotton is already in the development environment.** `demo/settings.py` lists
  `django_cotton` in `INSTALLED_APPS`, and `uv.lock` holds it through django-mvp, a development
  dependency. The test settings inherit the demo's, so US-2's tests can draw the component without a
  new dependency (FR-018). Checked by reading the settings and the lock file.
- **No template under `mvp_forms/templates/cotton/` exists yet.** The package's templates are
  `daisyui/`, `django_tomselect/`, `controlled_vocabularies/` and `mvp_forms/` (FR-017). Checked by
  listing the directory.
- **The counted Tom Select keeps a count of its own.** `TomSelectMultiple(counted=True)` exists in
  `mvp_forms/widgets.py`, and its count is drawn in the browser by the stylesheet from the
  options chosen. It has no Python count to share (see "The value count" below).
- **The prototype's screens are served.** `/examples/toolbar-dropdown/`,
  `/examples/toolbar-dropdown-chosen/`, `/examples/toolbar-dropdown-error/` and
  `/crispy-forms/layout-objects/toolbar-dropdown/` answer on the prototype branch. None of them
  exists on `main`, so FR-021 adds them.
- **The layout objects' docs index describes django-crispy-forms' own classes only.**
  `demo/docs/crispy-forms/layout-objects/index.md` says each object there is crispy's own class.
  Adding the toolbar dropdown's page changes that sentence too (FR-021).

## The planning notes, answered

From 022.

- **The prototype: ported, never redrawn. Adopted.** The template, `ToolbarDropdown`, the demo form,
  the three example routes, the list template and the documentation page are copied from the
  prototype at the same paths and cleaned. Its sheet, button, dot and panel markup keep their
  measured look.
- **The value count. Not shared; a small function of its own.** The counted Tom Select's count is
  drawn in the browser by the stylesheet, from the options chosen. `mvp_forms.choices` has no count.
  The prototype's `_chosen` is kept as `values_chosen` in `mvp_forms/layout.py`, with no leading
  underscore.
- **The size table. Adopted.** The prototype's own `sizes` table is dropped. The button's size is
  resolved with `Modifiers.resolve("size", Modifiers.button, …)`, reading the layout object's own
  size, then a `Choice` around it in the context, then the form's choices, the same three steps
  `daisyui_button_size` takes. A size daisyUI does not have raises `InvalidChoice`.
- **A Tom Select list leaving a scroller. Adopted.** The panel body's rule joins the existing
  rules in `tomselect.css` that let an open list out of `.modal-box` and `.overflow-x-auto`
  (FR-015). It is a rule about a Tom Select control, so it belongs in that stylesheet.
- **The style block repeats in every instance. Adopted.** It moves to one stylesheet,
  `mvp_forms/static/mvp_forms/toolbar-dropdown.css`, linked straight after the first dropdown a
  page render draws (D12).
- **`toolbar-dropdown-chosen` under Article XI. Adopted** as a recorded promise (D13).
- **Apply and Clear repeat their handler. Adopted.** Each is written once (D14).
- **Inline handlers and Apply submitting the form against ADR 0014. Adopted** as an ADR (D14).
- **Pointer-down against click. Settled.** A press on Apply or Clear acts on pointer-down, because an
  open floating list closes on that press and the panel's scroller returns under the pointer. The
  keyboard acts through the click. One handler serves both (D14).
- **Anchor positioning in older browsers. Not assumed.** Where a browser lacks CSS anchor
  positioning, the popover still opens, closes and sends the form, and sits as a fixed box instead
  of hanging under its button. The README says the panel hangs under its button only where the
  browser draws anchored popovers. The build checks the panel in the Chrome the tests drive.
- **The new strings. Adopted.** "Clear", "Apply", "has an error" and the count read to screen
  readers are written into `mvp_forms/locale/` with the plural forms.

## What already exists

From 022.

| Piece | Where the search stopped |
|---|---|
| Button size resolution | This repo: `Modifiers.resolve`, `FormChoices.lookup`, `Choice.context_name` |
| Drawing each field in the panel | This repo: crispy's `render_field`, through `LayoutObject.get_rendered_fields` |
| Layout object base, field names at any depth | An installed package: `crispy_forms.layout.LayoutObject.get_field_names` |
| Open, close on Escape and outside press, backdrop | The browser: the `popover` attribute and `popovertarget` |
| Anchoring the panel to its button | The browser: CSS anchor positioning, `position-area`. daisyUI's popover `dropdown` and `dropdown-end` anchor the same way, and are not used (D12) |
| The set dot | daisyUI: `indicator`, `indicator-item`, `status status-primary` / `status-error` |
| The button states | daisyUI: `btn-active`, `btn-error`, `btn-outline` |
| The panel's surface | daisyUI and Tailwind utilities: `bg-base-100`, `shadow-xl`, `border` |
| Leaving a Tom Select list out of the panel's scroller | This repo: `tomselect.css` |
| The list that stays open in the demo | This repo: `open_list` on the Tom Select widgets (#298) |
| Counting chosen values | New code: a function of about fifteen lines, no counterpart exists |
| Panel layout rules (anchor, sheet, backdrop, scroller) | New code: a stylesheet, because no daisyUI class carries them (D12) |
| Close-with-change, Apply, Clear | New code: inline handlers, because HTML has no mechanism for them (D14) |
| Drawing the dropdown for bound fields in a template | New code: one Cotton component and one internal tag that builds a `ToolbarDropdown` (D6) |
