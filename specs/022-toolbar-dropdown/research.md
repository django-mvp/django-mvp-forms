# Research: Toolbar dropdown for filter fields

The full investigation is written when the feature is planned. This file holds, for now, what the
specification assumes already works, checked against `main` before the specification was put up for
review.

## Assumptions checked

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
  `mvp_forms/widgets.py`, and its count is drawn in the browser by the stylesheet. Whether its count
  can be shared with the dropdown's is the plan's to answer (planning notes, "The value count").
- **The prototype's screens are served.** `/examples/toolbar-dropdown/`,
  `/examples/toolbar-dropdown-chosen/`, `/examples/toolbar-dropdown-error/` and
  `/crispy-forms/layout-objects/toolbar-dropdown/` answer on the prototype branch. None of them
  exists on `main`, so FR-021 adds them.
- **The layout objects' docs index describes django-crispy-forms' own classes only.**
  `demo/docs/crispy-forms/layout-objects/index.md` says each object there is crispy's own class.
  Adding the toolbar dropdown's page changes that sentence too (FR-021).
