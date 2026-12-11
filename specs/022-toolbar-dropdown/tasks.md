# Tasks — 022 Toolbar dropdown for filter fields

**Branch**: `022-toolbar-dropdown` · **Plan**: [plan.md](plan.md) · **Research**: [research.md](research.md) · **Spec**: [spec.md](spec.md)

Every task follows the red-green-refactor cycle of Article I: the tests are written and seen to
fail for the right reason, then the code is written. A task is done when its tests pass, the tree
is green and the work is committed. Documentation lands in the task that introduces what it
describes.

No test asserts wording, a colour, a width or a class used only for looks. A pack test asserts the
markup's structure and attributes. A browser test asserts what the page does and what the form
sends.

Code standards for every task: no leading-underscore names, methods, helpers, templates or
constants; line length 88; no compatibility aliases; docstrings per
`docs/contributing/standards/code-documentation.md`; no docstrings on tests; test structure per
`docs/contributing/standards/testing.md`. The pack's templates are plain Django templates; only
the component under `templates/cotton/` is Cotton. Everything under `.github/` does not change. A
document reads as current state. README links are absolute. The look files are ported from the
branch `prototype-toolbar-dropdown`, never redrawn.

## Order

**US1 → US3 → US2, sequential, in the feature worktree.** US3's behaviour is written into the
template US1 draws, and US2's component draws through US1's object.

---

## Phase 1: User Story 1 — A developer puts filter fields in a toolbar behind dropdown buttons (P1)

Issue: #300. Delivers FR-001 to FR-007, FR-009, FR-019, FR-021 to FR-024; SC-001, SC-002, SC-006.

### Group 1

- [ ] T001 [US1] `ToolbarDropdown`, its template and its stylesheet

**Files**: `tests/test_pack/test_toolbar_dropdown.py` (new),
`tests/test_pack/test_toolbar_dropdown_stylesheet.py` (new), `mvp_forms/layout.py`,
`mvp_forms/templates/daisyui/layout/toolbar_dropdown.html` (new),
`mvp_forms/static/mvp_forms/toolbar-dropdown.css` (new), `tests/forms.py`, `README.md`,
`CHANGELOG.md`

Plan, *Python*, *The template and the stylesheet*. The words read to a screen reader name how many
values are chosen (FR-010), and every button in the demo's row has the same height whatever it
holds (SC-002): each is one assertion in a test the task already writes. `values_chosen`, the class, its errors, the size
from three places, the set and error states and the class on a set button, the panel id, the
attributes, a missing field, a dropdown with none, labels in the panel, the link written once. The
inline handlers are not part of this task: Clear and Apply are plain buttons here. The README gains
the Toolbar dropdown section (arguments, the set and error marks, the `toolbar-dropdown-chosen`
class, the stylesheet) and the template's row in the template list, and the CHANGELOG its Added
entry, because the template list is checked against the templates and the documentation step is
checked at the end of every group.

### Group 2

- [ ] T002 [US1] The demo, the documentation page, the README, the changelog and the strings

**Files**: `demo/examples/layout_objects/toolbar_dropdown.py` (new), `demo/examples/views.py`,
`demo/examples/urls.py`, `demo/templates/demo/examples/toolbar_list.html` (new),
`demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md` (new),
`demo/docs/crispy-forms/layout-objects/index.md`, `CONTEXT.md`, `mvp_forms/locale/`

Plan, *Documentation and the demo*. The three example routes and the docs page as the prototype has
them, with the Category and Country panels on `open_list`. The terms in CONTEXT.md and the new
strings in the locale files. `tests/test_demo.py` already reads every page and example, so the new
ones are covered by it.

---

## Phase 2: User Story 3 — A person filters a list through the toolbar's dropdown buttons (P1)

Issue: #302. Delivers FR-008, FR-010 to FR-016, FR-020; SC-003, SC-004.

### Group 1

- [ ] T003 [US3] Apply, Clear and closing the panel, in the browser

**Files**: `tests/test_toolbar_dropdown_e2e.py` (new),
`mvp_forms/templates/daisyui/layout/toolbar_dropdown.html`

Plan, *Behaviour*. The panel's handlers, each written once. Apply sends the form, closing with a
change sends it, closing with none does not, Clear empties only its own panel's fields and sends
the form, one send per action, a keyboard press acts once.

- [ ] T004 [US3] The sheet, the open list, the keyboard and the marks, in the browser

**Files**: `tests/test_toolbar_dropdown_e2e.py`, `mvp_forms/static/mvp_forms/tomselect.css`,
`mvp_forms/static/mvp_forms/toolbar-dropdown.css`, `README.md`

Plan, *The template and the stylesheet*. The panel body's rule in `tomselect.css`. Below `sm` the
panel is a sheet and above it hangs under its button. An open Tom Select list is not cut off. The
keyboard reaches the fields, Clear and Apply in order, and Escape closes. The set and error marks
are there on load and the button keeps its width. The README says what a policy forbidding inline
handlers loses and which browsers anchor the panel.

---

## Phase 3: User Story 2 — A developer draws a toolbar dropdown in a template with `<c-toolbar-dropdown>` (P2)

Issue: #301. Delivers FR-017, FR-018; SC-005.

### Group 1

- [ ] T005 [US2] `<c-toolbar-dropdown>`

**Files**: `tests/test_pack/test_toolbar_dropdown_component.py` (new),
`mvp_forms/templates/cotton/toolbar_dropdown.html` (new), `mvp_forms/templatetags/daisyui.py`,
`tests/test_pack/test_independence.py`

Plan, *The component*. The markup equals the layout object's for one field and for two with a
label, size, alignment and label take effect, each refusal raises with what the component needs,
two components on one page write one stylesheet link,
and nothing the package imports needs django-cotton.

- [ ] T006 [US2] The component's documentation

**Files**: `README.md`, `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md`,
`demo/templates/demo/examples/toolbar_list.html`, `CHANGELOG.md`, `CONTEXT.md`

Plan, *Documentation and the demo*. The component's name and what it takes in the README and on the
documentation page, a live example of it in the demo, an Added entry in the CHANGELOG, the term in
CONTEXT.md.
