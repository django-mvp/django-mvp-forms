# FS-020: Filter fields in a toolbar

**Serves**: G9 (daisyUI's other form components, such as rating, range, floating label and joined inputs, are reachable from a layout), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology), G6 (The pack works in any daisyUI project, with or without django-mvp)

A list page's filter row is built from whatever each field draws: a select is one height, a Tom Select control another, a range two inputs, and the row reads as a jumble of controls rather than one bar of filters. A developer wraps each filter field, or several fields that make one filter, in a `ToolbarDropdown` from `mvp_forms.layout`. Each becomes a button named by the field's label, the same size as the other buttons in the row, with daisyUI's indicator dot on its corner when the filter is set and a red one when it is in error. Pressed, the button opens a popover panel holding the fields drawn exactly as the pack draws them anywhere else, the Tom Select controls of FS-019 and the low and high range inputs of FS-014 among them, with Clear and Apply at its foot; on a phone the panel is a sheet across the foot of the screen. The fields stay part of the filter form, so Apply sends every filter in the row and the query string, the back button and a shared link restore them. A filter a person sets without opening anything, such as a toggle, goes in the row itself with `ToolbarInline`, drawn with no label above it and no help text. Both are a `ToolbarItem`, whose `held_names(form)` tells a page which fields the toolbar holds. `apply_on_change=True` sends the form as soon as a dropdown's single choice is made. In a project that has django-cotton, `<c-toolbar-dropdown>` and `<c-toolbar-inline>` draw the same for bound fields in a template with no `Layout`. A page needs nothing added: the first dropdown links the one stylesheet the panel needs, and the panel's behaviour is inline handlers on its own elements.

## User stories

### US-1 — A developer puts filter fields in a toolbar behind dropdown buttons — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A row of site filters: `Layout(ToolbarDropdown("category"), ToolbarDropdown("status", align="end"), ToolbarDropdown("depth_from", "depth_to", label="Depth", size="sm"))`.

**Acceptance scenarios**

1. **Given** a field wrapped in a `ToolbarDropdown`, **When** the form is drawn, **Then** the field is drawn inside a popover panel the button opens, the button is named by the field's label, and the panel ends in a Clear button and a submit button.
2. **Given** two fields wrapped in one `ToolbarDropdown` with a label, **When** the form is drawn, **Then** one button named by that label opens one panel holding both fields, and the panel is named by the same label and shows it as its title; **Given** a panel holding one field, **When** it is drawn, **Then** it is named by the label and shows no title.
3. **Given** a `ToolbarDropdown` holding a layout object that holds fields, **When** the form is drawn, **Then** the fields it holds are found and drawn in the panel.
4. **Given** a form helper that hides labels in the row, **When** the form is drawn, **Then** each field inside a panel is still drawn with its label, help text and errors.
5. **Given** a `ToolbarDropdown` that states a size, **When** the form is drawn, **Then** its button carries that size, even inside a `Choice` that states another.
6. **Given** a `ToolbarDropdown` that states no size, inside a `Choice` with a size or in a form with a size stated for it, **When** the form is drawn, **Then** the button carries that size.
7. **Given** a `Choice` inside a `ToolbarDropdown`, **When** the form is drawn, **Then** the fields it holds inside the panel are drawn with that choice, as they are anywhere else.
8. **Given** a `ToolbarDropdown` with `align="end"`, **When** the form is drawn, **Then** its panel is marked to open from the button's end edge.
9. **Given** a `ToolbarDropdown` with no alignment, **When** the form is drawn, **Then** its panel opens from the button's start edge.
10. **Given** a `ToolbarDropdown` holding no field, or one with an alignment other than start or end, **When** it is constructed, **Then** a `ValueError` is raised naming what is wrong.
11. **Given** a `ToolbarDropdown` with a size daisyUI does not have for a button, **When** it is constructed or drawn, **Then** `InvalidChoice` is raised naming the size.
12. **Given** a `ToolbarDropdown` naming a field the form does not have beside one it has, **When** the form is drawn, **Then** the missing field is passed by as django-crispy-forms passes it in any layout object and the button is named by the field the form has; **Given** one holding none of the form's fields, **When** the form is drawn, **Then** it draws nothing.
13. **Given** a `ToolbarDropdown` with a value chosen in one of its fields, **When** the form is drawn, **Then** its button is drawn in daisyUI's active state with a dot on its corner and carries the class `toolbar-dropdown-chosen`, which the package draws nothing from.
14. **Given** a `ToolbarDropdown` with nothing chosen, **When** the form is drawn, **Then** its button carries neither the active state, the dot nor `toolbar-dropdown-chosen`.
15. **Given** a field drawn with a value that is not empty, whether from the request or from its initial value, an initial `0` included, **When** the form is drawn, **Then** the dropdown counts as set; a multiple-choice field counts each value chosen, a field of two or more parts counts once when any part holds a value, a yes/no field counts when either answer is chosen, a boolean counts when it is true, and a choice whose value is empty, such as "Any", counts as not set.
16. **Given** a `ToolbarDropdown` holding a field in error, **When** the form is drawn, **Then** its button is drawn in daisyUI's error state, outlined, with a red dot, carries `aria-invalid="true"`, and is never also drawn in the set state.
17. **Given** a `ToolbarDropdown` given an id, classes and other attributes, **When** the form is drawn, **Then** the panel takes the id and the element around the dropdown takes the classes and attributes.
18. **Given** a `ToolbarDropdown` given no id, **When** the form is drawn, **Then** the panel's id is built from the form's prefix, the first field's name and `dropdown`, so two dropdowns on one page, or two forms with prefixes, never share one, and the button names the panel it opens.
19. **Given** a host project's own template at `daisyui/layout/toolbar_dropdown.html`, or a template given with `template=`, **When** the form is drawn, **Then** that template draws it.
20. **Given** two dropdowns on one page, in one form or in two forms in one render, or in templates rendered inside the page, **When** the page is drawn, **Then** one link to `mvp_forms/toolbar-dropdown.css` is written, straight after the first dropdown; **Given** a page with no dropdown, **When** it is drawn, **Then** it links nothing.

### US-2 — A person filters a list through the toolbar's dropdown buttons — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a closed dropdown, **When** the person presses its button, **Then** its panel opens holding its fields.
2. **Given** an open panel, **When** the person presses Escape or presses outside the panel, **Then** it closes.
3. **Given** an open panel with a value changed, **When** the person presses Apply, **Then** the form is sent once with every filter in the row, the new value included, whether Apply was pressed with a pointer, which acts as the pointer goes down, or with Enter or Space.
4. **Given** an open panel with a value of its own fields changed, a value in a Tom Select control's chosen list included, **When** the person closes it with Escape or a press outside it, **Then** the form is sent once.
5. **Given** an open panel with nothing changed, or with a change put back, or with a change made only in another panel, **When** the person closes it, **Then** nothing is sent.
6. **Given** an open panel whose fields hold values, **When** the person presses Clear, **Then** that panel's fields are emptied, a Tom Select control's chosen values and every part of a range included, a hidden field in the panel keeps its value, the fields of every other panel keep theirs, and the form is sent once.
7. **Given** a panel whose Apply or Clear has just sent the form, **When** the person closes it before the page answers, **Then** nothing more is sent.
8. **Given** a list filtered by some of the row's filters, **When** the page is drawn, **Then** each set filter's button is marked as set, no button is wider than it is with nothing chosen, and a screen reader hears for each set button how many values are chosen.
9. **Given** a filter value the form refused, **When** the page is drawn, **Then** the button holding that field is marked as in error and announced as invalid; **Given** the same button, **When** the person opens its panel, **Then** the field's error is shown, tied to it, as anywhere else.
10. **Given** a screen narrower than daisyUI's `sm` width, **When** the person opens a filter, **Then** the panel opens as a sheet across the foot of the screen, in front of the page, and the foot of a tall panel stays in reach on a short screen.
11. **Given** a screen from `sm` up, **When** the person opens a filter, **Then** the panel hangs under its button, from the button's end edge for an end-aligned dropdown, stays on the screen at the narrowest such width, and opens above the button when there is no room below it.
12. **Given** a Tom Select control in a panel, whether its list floats or stays open, **When** the person opens the list, **Then** the list is not cut off by the panel's scrolling body.
13. **Given** a keyboard, **When** the person tabs to a button and presses Enter or Space, **Then** its panel opens, and Tab reaches its fields, then Clear, then Apply, in that order; **Given** the open panel, **When** they press Escape, **Then** it closes.
14. **Given** a filtered list reached by a link or the browser's back button, **When** the page is drawn, **Then** the row shows the same filters as set as when the form was sent.

### US-3 — A developer draws a toolbar dropdown in a template with `<c-toolbar-dropdown>` — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A filter row written in a template: `<c-toolbar-dropdown :field="form.status" />` and `<c-toolbar-dropdown :fields="depth_fields" label="Depth" size="sm" align="end" />`.

**Acceptance scenarios**

1. **Given** one bound field, **When** a template draws `<c-toolbar-dropdown>` for it, **Then** the markup is the same as a `ToolbarDropdown` holding that field draws.
2. **Given** two bound fields of one form and a label, **When** a template draws the component for them, **Then** one button named by the label opens one panel holding both.
3. **Given** a size, an alignment or an id passed to the component, **When** the template is drawn, **Then** each has the effect `size`, `align` and `css_id` have on the layout object.
4. **Given** a size daisyUI does not have for a button, or an alignment other than start or end, passed to the component, **When** the template is drawn, **Then** an error is raised naming it.
5. **Given** the component given no field, something other than a bound field, or fields of two forms, **When** the template is drawn, **Then** a `ValueError` is raised that says the component needs bound fields of one form.
6. **Given** two components on one page, **When** the page is drawn, **Then** one link to the stylesheet is written.
7. **Given** a template that draws the component with no form around it, **When** the page is drawn, **Then** the component adds no form of its own, and Clear empties the panel's fields and raises no error.
8. **Given** a project without django-cotton installed, **When** it installs and uses the package, **Then** nothing the package imports or loads needs django-cotton, the pack's own templates use no Cotton, and `ToolbarDropdown` works.

### US-4 — A developer puts filter fields in the toolbar row itself with `ToolbarInline` — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A status select and a toggle beside two dropdowns: `Layout(ToolbarDropdown("category"), ToolbarInline("status", Choice("deep_only", drawing="toggle")))`.

**Acceptance scenarios**

1. **Given** a `ToolbarInline` holding several fields, or a layout object holding them, **When** the form is drawn, **Then** the fields are drawn in one row in the order given, each as the pack draws it anywhere else.
2. **Given** a field in a `ToolbarInline`, **When** it is drawn, **Then** no label is drawn above it, its label stays the control's accessible name, a text input with no placeholder shows its label as one, a checkbox or a toggle keeps its label beside it, and its help text is not drawn, though the same field outside the row draws it.
3. **Given** a field in a `ToolbarInline` whose value the form refused, **When** it is drawn, **Then** the field is marked as in error and shows its message, and the error alone describes it; **Given** a valid field, **When** it is drawn, **Then** it is not marked invalid.
4. **Given** no size stated on the `ToolbarInline`, **When** it is drawn beside a `ToolbarDropdown` in the same `Choice` or form, **Then** the fields take the size the dropdown's button takes.
5. **Given** a size stated on the `ToolbarInline`, **When** it is drawn, **Then** the fields take it; **Given** a size daisyUI does not have, **When** the `ToolbarInline` is constructed, **Then** `InvalidChoice` is raised naming it.
6. **Given** a field in the row, **When** it is drawn, **Then** its frame loses its padding so the row is one height, unless the `Field` states a `wrapper_class` of its own, which it keeps.
7. **Given** a `ToolbarInline` holding no field, **When** it is constructed, **Then** a `ValueError` is raised; **Given** one holding none of the form's fields, **When** the form is drawn, **Then** it draws nothing, and **Given** one holding a field the form lacks beside one it has, **When** the form is drawn, **Then** only the field the form has is drawn.
8. **Given** a `ToolbarInline` given an id, classes and other attributes, **When** the form is drawn, **Then** the element around the fields takes them.
9. **Given** a host project's own template at `daisyui/layout/toolbar_inline.html`, or a template given with `template=`, **When** the form is drawn, **Then** that template draws it.
10. **Given** a layout holding a `ToolbarDropdown`, a `ToolbarInline` and other fields, **When** a page asks each `ToolbarItem` in it for `held_names(form)`, **Then** it gets the names of the form's fields that object holds, at any depth and in order, and every other field is left for elsewhere.
11. **Given** one or more bound fields of one form, **When** a template draws `<c-toolbar-inline>` for them, with a size and an id if wanted, **Then** the markup is the same as a `ToolbarInline` holding those fields draws, and the component adds no form of its own.
12. **Given** `<c-toolbar-inline>` given no bound field, fields of two forms, or a size daisyUI does not have, **When** the template is drawn, **Then** an error is raised that says what the component needs, or names the size.

### US-5 — A developer sends the form as soon as a dropdown's single choice is made — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A country picked from one list: `ToolbarDropdown("country", apply_on_change=True)`, or `<c-toolbar-dropdown :field="form.country" :apply_on_change="True" />`.

**Acceptance scenarios**

1. **Given** a `ToolbarDropdown` with `apply_on_change=True`, **When** the form is drawn, **Then** its panel listens for a choice.
2. **Given** a dropdown with no `apply_on_change`, or with it set to false, **When** the form is drawn, **Then** it is drawn and behaves as any other dropdown, with no listener for a choice.
3. **Given** `<c-toolbar-dropdown>` given `apply_on_change` with a colon, **When** the template is drawn, **Then** the markup is the same as a `ToolbarDropdown` with it draws for the same fields; **Given** the component not given it, **When** the template is drawn, **Then** the panel does not listen for a choice.

### US-6 — A person filters with one choice and no Apply — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a dropdown with `apply_on_change=True` holding a select, a single-value Tom Select or a radio group, **When** the person chooses a value, **Then** the form is sent once, the panel closes, and the list shows the result.
2. **Given** the same dropdown holding a single-value Tom Select with a value chosen, **When** the person clears it with the control's clear button, **Then** the form is sent once.
3. **Given** a dropdown with `apply_on_change=True` holding a multiple-choice Tom Select, a text box or a range, **When** the person changes a value in it, **Then** nothing is sent until they press Apply or close the panel, as for any dropdown.
4. **Given** a dropdown without `apply_on_change`, **When** the person chooses a value in a select, **Then** nothing is sent until they press Apply or close the panel.

## Behaviour

### The layout objects

- `ToolbarItem(LayoutObject)` in `mvp_forms/layout.py` is the base of `ToolbarDropdown` and `ToolbarInline`. `held_names(form)` reads django-crispy-forms' `get_field_names()` and returns, in order, the names of the fields it holds at any depth that the form has. All three are in `mvp_forms.layout.__all__`.
- `ToolbarDropdown(*fields, label=None, size=None, align="start", apply_on_change=False, css_id=None, css_class=None, template=None, **kwargs)`. Holding no field, or an alignment other than `"start"` or `"end"`, raises `ValueError` when it is constructed; a size not among daisyUI's button sizes raises `InvalidChoice` when it is constructed and when it is drawn. Other keyword arguments become attributes of the element around the dropdown.
- `render` draws the fields with `form_show_labels` pushed on, so every field in the panel has its label, help text and errors, then hands the template the panel id, the label (the dropdown's, else the first field's), the count of chosen values, whether any field is in error, whether it holds more than one field, the size, the alignment, `apply_on_change` and the attributes. A field the form lacks is passed by by django-crispy-forms, which warns or raises according to `CRISPY_FAIL_SILENTLY`; with none of the form's fields it draws nothing.
- `button_size` resolves the button's size with `Modifiers.resolve("size", Modifiers.button, …)`: the dropdown's own size, then a `Choice` around it in the context, then the form's choices (`FormChoices.lookup`), then none, which is daisyUI's ordinary size. How a size is stated is FS-006's.
- `values_chosen(bound_field)` counts the values a field is drawn with: each non-empty value of a multiple-choice field; once for a field of several parts, or a range given as a `slice`, when any part holds a value; once for a `NullBooleanField` with either answer; once for a `BooleanField` that is true; and once for any other value that is not empty, so an initial `0` counts. The dropdown's count is the sum over its fields.
- `ToolbarInline(*fields, size=None, css_id=None, css_class=None, template=None, **kwargs)` draws its fields inside `Choice.placed_in` with `daisyui_toolbar_inline` set and `wrapper_class` set to `p-0`, and, with a size stated, inside a `Choice(size=…)`. `daisyui_field` (`mvp_forms/templatetags/daisyui.py`) reads the flag and draws the field `unlabelled` with `show_help` off; `daisyui/field_messages.html` leaves the help text out on the same flag. The two read the flag differently, as exactly `True` and as any true value (https://github.com/django-mvp/django-mvp-forms/issues/347). A `Field` stating a `wrapper_class` keeps it in place of `p-0`.

### The template and what a person sees

- `daisyui/layout/toolbar_dropdown.html` draws an element with daisyUI's `indicator`, holding a `btn` with the size class, a chevron, the label and, for a screen reader, "has an error" or "N chosen" (translated, with plural forms), then the dot: `status status-error` for an error, `status status-primary` when set, in daisyUI's `indicator-top indicator-end` corner, outside the button's flow. A set button adds `btn-active toolbar-dropdown-chosen`; a button in error adds `btn-error btn-outline` and `aria-invalid="true"` and never the set state.
- The panel is a `<div popover>` with `role="group"`, named by the label, opened by the button's `popovertarget`, so it opens, closes on Escape and closes on a press outside it with no script. A panel of several fields shows the label as an `<h2>` title. The panel's body holds the fields, and its foot a Clear button (`type="button"`) and an Apply button (`type="submit"`), labelled "Clear" and "Apply", translated. A sheet's grab handle is drawn below `sm` only.
- The panel is anchored to the button that opens it through the popover's implicit anchor, which `toolbar-dropdown.css` places it against, so the template writes no `style` attribute and a policy that forbids inline styles leaves the dropdown whole. A browser without anchor positioning draws the panel unanchored.
- `toolbar-dropdown-chosen` is the one class in the markup a project may style, promised for as long as the template is kept (ADR 0077); every other class belongs to the package. The README names it. https://github.com/django-mvp/django-mvp-forms/issues/356 asks whether to rename it to fit the README's rule that classes a project may style begin `mvp-`.
- The template, `daisyui/layout/toolbar_inline.html`, and `<c-toolbar-dropdown>`'s and `<c-toolbar-inline>`'s templates are listed under Code; replacing a template is FS-027's, and the README's template list leaves out the Cotton components.

### What the panel does

- `mvp_forms/static/mvp_forms/toolbar-dropdown.js` does the three things HTML has no mechanism for (ADR 0078, ADR 0084). It listens on the document and finds the panel by `data-mvp-toolbar-dropdown` and its buttons by `data-mvp-toolbar-clear` and `data-mvp-toolbar-apply`, so a dropdown added to the page later works, and it acts once however often a page includes it. Its `beforetoggle` listener, heard on the way down because the event does not bubble, keeps the panel's own fields' data when it opens and, when it closes, sends the form with `requestSubmit()` if that data changed and nothing sent it already. Its Clear listener empties every field in the panel except hidden fields and buttons, clearing a Tom Select control through `tomselect.clear()`, unticking checkboxes and radios, deselecting a select and emptying anything else, then sends the form. Apply is a submit button. Both act on pointer-down and pass the press to the click, so a keyboard press and a pointer press each send once. A panel's own `data-sent` mark keeps the close from sending a second time.
- With `apply_on_change`, the panel carries `data-mvp-apply-on-change`, and the script's `change` listener acts only on a radio or a select that is not multiple, a single-value Tom Select's hidden select included: it marks the panel sent, closes it and sends the form. Every other field keeps Apply. In a panel of several fields, a choice in a single-choice one sends the others as they stand.
- Outside a form the panel opens and closes, Clear empties its fields, and nothing is sent.
- The template writes no inline handler, so under a Content Security Policy of `script-src 'self'` the panel does all of the above (ADR 0084).
- The fields stay part of the form around the dropdown, so the form sends every filter in the row and a page bound to its query string draws the same filters set after a link or the back button. The list, its view and how it is filtered are the host project's.

### The stylesheet

- `mvp_forms/static/mvp_forms/toolbar-dropdown.css` holds what no daisyUI class or documented Tailwind utility carries (ADR 0076): from 40rem (daisyUI's `sm`) up, the panel anchored under its button with `position-area`, flipping when there is no room, and from its end edge for `mvp-toolbar-dropdown-end`; below it, the sheet across the foot of the screen, its `::backdrop`, and `--mvp-toolbar-dropdown-list-room`, the room a floating Tom Select list needs. Every class it names begins `mvp-toolbar-dropdown`, it names no daisyUI class and no colour of its own, and it never styles `toolbar-dropdown-chosen`. The panel's spacing, borders, overflow, layout and the sheet's handle are Tailwind utilities on its elements.
- The first dropdown a page render draws writes the link to the stylesheet and the script straight after itself; a mark kept at the bottom scope of the render context (`first_drawn`) stops any later dropdown, a component's included, from writing another, and each render of a page writes its own. A page without a dropdown links nothing, and a page adds no stylesheet and no script of its own for the feature.
- Two rules in `mvp_forms/tomselect.css`, the stylesheet FS-019 owns, are this feature's: `.mvp-toolbar-dropdown-body:has(.ts-wrapper.dropdown-active)` joins the modal box and the table scroller in letting an open list out, and while a floating list (not one that stays open) is open the panel's body keeps `--mvp-toolbar-dropdown-list-room` below it, so a sheet grows to hold the list. `tests/tomselect_stylesheet.py` names both as exceptions to the rule that every selector stays inside a control.
- Where CSS anchor positioning is missing, the panel still opens, closes and sends the form, and the stylesheet does not say where it sits.

### The Cotton components

- `mvp_forms/templates/cotton/toolbar_dropdown.html` (`<c-toolbar-dropdown>`) takes `field` or `fields`, `label`, `size`, `align`, `apply_on_change` and `id`, and calls `daisyui_toolbar_dropdown`; `cotton/toolbar_inline.html` (`<c-toolbar-inline>`) takes `field` or `fields`, `size` and `id`, and calls `daisyui_toolbar_inline`. Both tags (`mvp_forms/templatetags/daisyui.py`) check the fields with `component_fields`, build the layout object for the fields' form, and draw it through a `FormHelper` layout's `render_layout`, so component and layout object draw the same markup; the fields take the pack's defaults, since the component's context holds none of the page's crispy variables. The tags are not among the two ADR 0058 makes public; the components' names and what they take are public (ADR 0079).
- `apply_on_change` reaches the tag as whatever the template passed and is read with `bool()`, so it is passed with a colon; written as `apply_on_change="false"` it turns the behaviour on (https://github.com/django-mvp/django-mvp-forms/issues/347).
- django-cotton is in the package's development environment only, through django-mvp; no module of the package imports it, and only templates under `cotton/` use it (Article XIII).

### Where it is documented and shown

- The README's "Toolbar dropdown" and "Fields in the toolbar row", and the two rows of its template list. `CONTEXT.md` defines "Toolbar dropdown", "Panel", "Set filter", "Toolbar row field" and "Toolbar item".
- The demo project's toolbar dropdown and toolbar inline pages, under Layout objects, show the row with nothing chosen, with filters chosen, in error, drawn by the component and with `apply_on_change`, above a list the filters act on (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **A layout object of the package's own, plus a component.** `ToolbarDropdown` reaches pages built from a `Layout`; `<c-toolbar-dropdown>` reaches templates with no `Layout` in projects that have django-cotton, drawing through the layout object so both draw the same markup, with no public template tag (ADR 0079).
- **The fields are not changed.** Inside the panel each field is drawn as anywhere else, with its label, and stays part of the form.
- **Set means drawn with a value**, from the request or the initial value; a set button is daisyUI's active state and indicator, never wider, and carries `toolbar-dropdown-chosen` for the project to style (ADR 0077). An error outranks the set mark.
- **The button's size follows the order every pack button follows**: its own, a `Choice` around it, the form, daisyUI's ordinary size.
- **Closing with a change sends the form; Clear empties one panel.** Both, and Apply, are `toolbar-dropdown.js`, the one place a pack control sends the form (ADR 0078, ADR 0084).
- **One stylesheet, linked after the first dropdown**, for what daisyUI and Tailwind cannot express, with theme colours only; the rule that lets a Tom Select list out sits in `tomselect.css` (ADR 0076).
- **A sheet below daisyUI's `sm` width.** daisyUI's popover `dropdown` is not used, since restyling it as a sheet would restyle a daisyUI component.
- **Fields in the row are a second toolbar item**, `ToolbarInline`, and a page tells the toolbar's fields from the rest by reading `held_names` once.
- **`apply_on_change` is off by default** and acts on single-choice fields only.

## Out of scope

- The Tom Select controls the panels hold, the list that stays open (`open_list`) and the rest of `tomselect.css`: FS-019. The low and high range inputs: FS-014. django-tomselect's controls: FS-021.
- The field frame, its label, help text and errors, and the Tailwind source file and daisyUI class lists the pack's classes are checked against: FS-001. Django's own fields: FS-002. How a size, colour and variant are stated (`Choice`, `FormChoices`): FS-006. A field drawn as a toggle: FS-008.
- The modal and the alert: FS-005. Whether the dot and the button stay legible under every theme, and the legibility check: FS-026. Replacing a template and the README's template list: FS-027. The demo project and its toolbar pages: FS-028.
- Placing django-mvp's list filters in the toolbar or the filter panel by reading `held_names` (https://github.com/django-mvp/django-mvp/issues/869), and drawing django-mvp's list filters through `<c-toolbar-dropdown>` (https://github.com/django-mvp/django-mvp/issues/858): django-mvp's.
- A public template tag for drawing the dropdown; the list page, its view and how the list is filtered; a count drawn on the button, a tinted or soft look for a set filter, or any look beyond daisyUI's active state; saving filters, filter presets, or a "clear all" control for the whole row.

## Code

- `mvp_forms/layout.py` (`values_chosen`, `ToolbarItem` with `held_names`, `ToolbarDropdown` with `button_size`, `first_drawn` and `render`, `ToolbarInline` with `render`)
- `mvp_forms/templatetags/daisyui.py` (`daisyui_toolbar_dropdown`, `daisyui_toolbar_inline`, `component_fields`, and `daisyui_field`, which reads `ToolbarInline.context_name`)
- Templates: `mvp_forms/templates/daisyui/layout/toolbar_dropdown.html`, `daisyui/layout/toolbar_inline.html`, `daisyui/field_messages.html` (help text left out in the row), `mvp_forms/templates/cotton/toolbar_dropdown.html`, `cotton/toolbar_inline.html`
- `mvp_forms/static/mvp_forms/toolbar-dropdown.css` and `toolbar-dropdown.js`; the two `.mvp-toolbar-dropdown-body` rules in `mvp_forms/static/mvp_forms/tomselect.css`
- `mvp_forms/locale/en/LC_MESSAGES/django.po` ("has an error", "%(chosen)s chosen", "Clear", "Apply")
- Tests: `tests/test_pack/test_toolbar_dropdown.py` (`TestWhatItDraws`, `TestApplyOnChange`, `TestItsSize`, `TestItsAlignment`, `TestItsMarkup`, `TestWhatIsSet`, `TestWhatIsInError`, `TestValuesChosen`, `TestTheStylesheet`), `tests/test_pack/test_toolbar_dropdown_component.py` (`TestMarkup`, `TestRefusals`, `TestStylesheet`), `tests/test_pack/test_toolbar_dropdown_stylesheet.py` (`TestTheStylesheet`), `tests/test_pack/test_toolbar_inline.py` (`TestWhatItDraws`, `TestWhatIsInError`, `TestItsSize`, `TestItsMarkup`, `TestTheFieldsItHolds`), `tests/test_pack/test_toolbar_inline_component.py` (`TestMarkup`, `TestRefusals`), `tests/test_toolbar_dropdown_e2e.py` (`TestApply`, `TestApplyOnChange`, `TestClosing`, `TestWhatTheDomHolds`, `TestAfterASend`, `TestClear`, `TestOutsideAForm`, `TestPlacement`, `TestSheetRoom`, `TestOpenList`, `TestKeyboard`, `TestMarks`), `tests/test_pack/test_toolbar_dropdown_demo.py` and `tests/test_pack/test_toolbar_inline_demo.py` (the demo's filters), `tests/test_pack/test_independence.py` (`TOOLBAR_DROPDOWN`, `TOOLBAR_INLINE`, `LAYOUT_UTILITIES`, `TestDistributedFiles`), `tests/tomselect_stylesheet.py`, `tests/template_surface.py` (the components left out of the template list); forms in `tests/forms.py` (`ToolbarForm`, `ToolbarInlineForm`, `ToolbarPageForm`); `tests/urls.py` (`ToolbarPage`, `ToolbarComponentPage`); `tests/templates/tests/toolbar_page.html`, `toolbar_component_page.html`
- Demo: `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md`, `toolbar-inline.md`; `demo/examples/layout_objects/toolbar_dropdown.py`, `toolbar_inline.py`; `ToolbarListExampleView` in `demo/examples/views.py`; `demo/templates/demo/examples/toolbar_list.html`, `toolbar_component.html`
- README: "Toolbar dropdown", "Fields in the toolbar row", and the template list rows for `daisyui/layout/toolbar_dropdown.html` and `daisyui/layout/toolbar_inline.html`
- `CONTEXT.md`: "Toolbar dropdown", "Panel", "Set filter", "Toolbar row field", "Toolbar item"
- ADRs: `docs/adr/0076-the-toolbar-dropdowns-rules-are-one-stylesheet-linked-after-the-first-dropdown.md`, `0077-a-set-toolbar-dropdowns-button-carries-a-class-a-project-may-style.md`, `0078-a-toolbar-dropdowns-panel-sends-the-form-through-inline-handlers.md` (amending `0014-interactive-layout-objects-need-only-daisyui.md`), `0079-the-toolbar-dropdown-is-also-a-cotton-component.md`; `0041-a-policy-that-forbids-inline-handlers-is-the-host-projects-to-open.md`, `0058-two-template-tags-are-public.md`, `0021-size-is-shared-colour-and-variant-are-held-twice.md` and `0039-a-containers-own-button-takes-the-forms-size-alone.md`, which it follows
- `CONSTITUTION.md` Article XIII (plain templates, optional Cotton components)
