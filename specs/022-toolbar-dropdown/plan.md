# Plan: Toolbar dropdown for filter fields

**Branch**: `022-toolbar-dropdown` · **Spec**: [spec.md](spec.md) · **Research**: [research.md](research.md)

## Summary

One new layout object, `ToolbarDropdown`, in `mvp_forms/layout.py`, drawn by one new template,
`mvp_forms/templates/daisyui/layout/toolbar_dropdown.html`, and one stylesheet,
`mvp_forms/static/mvp_forms/toolbar-dropdown.css`, that the template links. One Cotton component,
`mvp_forms/templates/cotton/toolbar-dropdown.html`, draws the same dropdown for bound fields in a
template, through one internal tag that builds a `ToolbarDropdown` and renders it. One rule is added
to `tomselect.css`. Nothing else in the package changes, and every form with no toolbar dropdown is
drawn as before (FR-023).

The look comes from the approved prototype and is ported, never redrawn: the button, its active
state, the dot, the chevron, the panel with its title, body and foot, and the phone sheet keep the
prototype's markup and measured look, as do the demo form, its three routes, the list under the
toolbar and the documentation page. The behaviour behind them is rebuilt test-first.

## Python (`mvp_forms/layout.py`)

- `values_chosen(bound_field)`: how many values a person has chosen in one field, per FR-008. A
  multiple-choice field counts each value that is not empty, a slice or a list or tuple of parts
  counts once when any part holds a value, a boolean counts as one when true, anything else counts
  as one when its value is not empty, so an initial value of `0` counts as set (FR-008). It reads the value the field is drawn with, so a request and
  an initial value both count. It is a module-level function, not in `__all__`.
- `ToolbarDropdown(*fields, label=None, size=None, align="start", css_id=None, css_class=None,
  template=None, **kwargs)`, ported from the prototype. It raises `ValueError` when it holds no
  field or when `align` is neither `"start"` nor `"end"`. A size daisyUI does not have for a button
  raises `InvalidChoice`, at construction (checked against `Modifiers.names("size",
  Modifiers.button)`) and again at the draw (resolved).
- The button's size is `Modifiers.resolve("size", Modifiers.button, …)` with the object's own size
  (inherit when `None`), else the `Choice` the context holds, else the form's choices from
  `FormChoices.lookup(context, form)`. The prototype's `sizes` table is gone.
- `render` keeps the prototype's order: the names of the form's fields the object holds at any
  depth, the bound fields, the label (the given one, else the first bound field's label, else
  empty), the set count, the error flag, the panel id (the given one, else the slug of the form's
  prefix, the first field's name and `dropdown`), the fields drawn with `form_show_labels` pushed
  on. With no field the form has, it returns an empty string (FR-002). The count and the error flag
  are read from the bound fields. A dropdown in error draws no set state (FR-011).
- The first dropdown a render draws writes the stylesheet link; later ones in the same render do not
  (D12). The mark that says it has been written is kept at the bottom scope of the context's render
  context (`render_context.dicts[0]`), which lasts for the whole render of the page, however many
  templates it renders, and never beyond it. A scope above the bottom is new for every template
  rendered, so a mark kept there is lost at each Cotton component.
- Every name has no leading underscore. Docstrings follow
  `docs/contributing/standards/code-documentation.md`.

## The template and the stylesheet

- `toolbar_dropdown.html` is a plain Django template (Article XIII). It draws what the prototype
  draws: the wrapper with the daisyUI indicator, the button (`btn`, the size, `btn-active` and
  `toolbar-dropdown-chosen` when set, `btn-error btn-outline` and `aria-invalid` when in error), the
  words read to a screen reader, the chevron, the dot, then the popover panel (role `group`, named by
  the label, the title when there are several fields, the body, the foot with Clear and Apply).
  The anchor name stays the one inline `style`, since it is per instance. The `<style>` block is
  gone; the template links `toolbar-dropdown.css` once (D12).
- `toolbar-dropdown.css` holds the prototype's rules with every class renamed to
  `mvp-toolbar-dropdown…` where it is not already, written once. It uses only theme variables for
  colour, uses no colour literal, and styles nothing that is not the panel or its button.
- `tomselect.css` gains the panel body's rule beside the modal's and the table's, so an open Tom
  Select list is not cut off by the panel's scroller (FR-015).

## Behaviour (D14)

Inline handlers on the panel's own elements, each written once, ported from the prototype and
shortened: a toggle handler on the panel that notes the form's data when it opens and sends the form
when it closes with different data; a Clear handler that empties the panel's fields, a Tom Select
control's chosen values included, and sends the form; Apply as a submit button. A press on Clear or
Apply acts on pointer-down, and the same handler serves the click so a keyboard press acts once.
Closing after Clear or Apply does not send the form a second time. The panel opens, closes on Escape
and closes on an outside press through the popover attribute with no script (FR-012, FR-020).

## The component (D6, D15)

- `mvp_forms/templates/cotton/toolbar-dropdown.html` takes `field` or `fields`, `label`, `size`,
  `align` and `id`, and calls one internal tag, `daisyui_toolbar_dropdown`, in
  `mvp_forms/templatetags/daisyui.py`. The tag builds `ToolbarDropdown(*names, …)` for the fields'
  form and draws it through `FormHelper(layout=Layout(dropdown)).render_layout(form, context,
  template_pack)`, because django-crispy-forms' `render_field` reads `form.crispy_field_template`,
  which only `render_layout` sets. Calling the object's `render` directly raises `AttributeError`. It is not listed as public under ADR 0058.
- It raises an error that says what it needs when given no bound field, something that is not a
  bound field, or fields of more than one form.
- No module imports django-cotton. The independence test already allows `templates/cotton/`.
- Fields drawn in the component's own context, which holds none of the page's crispy variables,
  are drawn with the pack's defaults, which is what the layout object draws when no helper says
  otherwise.

## Constitution and the record

- Article XIV: the stylesheet follows the amended rule for the package's own interactive layout
  objects and components (issue 304). The pull request is marked ready only on a branch that
  carries that amendment. ADR (next free number on origin/main, re-read at the push) records the
  stylesheet's contract.
- Article XI: `toolbar-dropdown-chosen` is promised to projects, in its own ADR (D13), and named in
  the README.
- ADR beside 0014 and 0041 for the inline handlers and Apply sending the form (D14).
- Article XIII: the component sits under `templates/cotton/`, django-cotton stays a development
  dependency, and nothing the package imports needs it (FR-018).
- Article VIII: Clear, Apply, "has an error" and the plural count are `gettext` strings in
  `mvp_forms/locale/`.

## Documentation and the demo

- `demo/examples/layout_objects/toolbar_dropdown.py`, `demo/examples/views.py`
  (`ToolbarListExampleView`), `demo/examples/urls.py`, `demo/templates/demo/examples/toolbar_list.html`,
  `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md` and its entry in `index.md`: the
  prototype's files, ported. The Category and Country panels use `open_list` on their widgets. The
  index's sentence that every object there is crispy's own is rewritten to say the toolbar dropdown
  is the package's.
- README: a Toolbar dropdown section under Layout objects (arguments, set and error marks, the
  `toolbar-dropdown-chosen` class, what a policy forbidding inline handlers loses, the browsers that
  anchor the panel), the template's row in the template list, the component's name and what it takes,
  and the stylesheet that comes with it. CHANGELOG `Unreleased`: an Added entry for the layout object
  and one for the component. `CONTEXT.md` gains the terms under Key Entities (FR-024). The docs page
  documents the component too.
- Each documentation change lands in the story that introduces the name: the layout object's in
  US1, the component's in US2.

## The tests

- `tests/test_pack/test_toolbar_dropdown.py` (US1): one test class per acceptance scenario group:
  the field is drawn inside a panel and the button is named by its label; two fields with a label
  make one button and one panel named alike; labels show in the panel when the form hides them; size
  from the object, from a `Choice` around it and from the form's choices; alignment; the three
  errors; the set state and `toolbar-dropdown-chosen`; id, classes, attributes and the built id with
  a prefix; a `Choice` inside; a host template; a missing field and a dropdown with none; the set
  count for every kind of value in FR-008, from the request and from the initial value; the error
  state excludes the set state; the words read to a screen reader name how many values are chosen
  (FR-010); an initial value of `0` counts as set; one stylesheet link for two dropdowns and none for no dropdown;
  forms with no dropdown drawn as before.
- `tests/test_pack/test_toolbar_dropdown_stylesheet.py`: the stylesheet holds no colour literal and
  every class it styles starts `mvp-toolbar-dropdown` or is a daisyUI class it does not restyle.
- `tests/test_toolbar_dropdown_e2e.py` (US3, Chrome): opening, Escape and outside press; Apply sends
  the form with every filter; closing with a change sends it and closing with none does not; Clear
  empties one panel and keeps the others, Tom Select values included; the sheet below `sm` and the
  hanging panel above it; keyboard order and open; an open Tom Select list not cut off; the set and
  error marks present on load and the button's width unchanged by a value.
- `tests/test_pack/test_toolbar_dropdown_component.py` (US2): the component's markup equals the layout
  object's for one field and for two, size, alignment and label take effect, each refusal raises,
  and a template without django-cotton installed is outside the test project's scope: the
  independence test proves nothing the package imports needs it.
- `tests/test_demo.py` covers the new routes answering.
- Mutations are run before the review (S5). No test asserts wording, a colour, a width or a class
  used only for looks.

## Constraints kept

No leading-underscore names. Line length 88. No compatibility aliases. No test of text content,
layout or widths. Plain templates for the pack and a Cotton component only under `templates/cotton/`.
`.github/` untouched. Documents read as current state.
