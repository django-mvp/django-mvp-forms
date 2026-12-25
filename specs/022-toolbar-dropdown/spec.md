# Feature Specification: Toolbar dropdown for filter fields

**Feature Branch**: `022-toolbar-dropdown`

**Created**: 2026-12-10

**Status**: Draft

**Serves**: G9 (daisyUI's other form components are reachable from a layout), G4 (the size of any
form component can be set from Python, per form and per field) and G3 (labels and errors are tied
to their inputs, so forms work with assistive technology)

**Roadmap**: none. No roadmap item covers a layout object of the package's own.

**Issue**: #292, and #312 for US-4

**Depends on**: #299, the change to Article XIII that lets the package ship django-cotton
components under `mvp_forms/templates/cotton/` for projects that have django-cotton. US-2's
component is the first to rely on it. And #295, the Tom Select list that stays open as a widget
option: the demo's two Tom Select filters use it, and nothing in the toolbar dropdown itself needs
it.

**Input**: A filter toolbar mixes controls that look different from one another: a compact select,
a searchable multiple-choice field drawing its own search input in the row, a pair of number
boxes. A layout object that wraps one or more fields in a dropdown puts every filter in the row
behind a button of the same size and style, with a mark when a filter is set. Open, its panel
holds the fields drawn as they normally are, and the fields stay part of the filter form, so
submitting and clearing work as they do now. In a project that has django-cotton, the same
dropdown can be drawn from a template with the package's `<c-toolbar-dropdown>` component, for one
or more bound fields, with no `Layout`.

## Why

A list page's filter row is built from whatever each field draws. A select is one height, a Tom
Select control another, a date range is two inputs, and the row reads as a jumble of controls
rather than one bar of filters. Drawing each filter as the same button, named by its label, makes
the row read as one thing whatever field sits behind each button, and marking the buttons whose
filter is set shows at a glance what the list is filtered by. The fields themselves are not
changed: inside the panel they are drawn exactly as they are anywhere else.

## Clarifications

### Session 2026-12-10

The reading of the feature comes from the issue and from the prototype on the
`prototype-toolbar-dropdown` branch, whose screens and the maintainer's decisions on them are
agreed. The coverage scan then found six ambiguities. Each was resolved from the issue, the
prototype, the goals, the constitution and the decision records. Longer rationale is in
`decisions.md`.

- **Q: How does a filter show that it is set, and what does a screen reader hear?**
  A: A mark on the button's corner that never changes the button's width, the button drawn in its
  active state, and a class on it the pack never styles, so a project can give a set filter a look
  of its own. A screen reader hears the button's label and how many values are chosen. A count
  drawn on the button was tried in the prototype and dropped. Recorded as FR-008 to FR-010.

- **Q: What counts as set?**
  A: A field counts as set when the value it is drawn with is not empty, whether that value came
  from the request or from the field's initial value. A multiple-choice field counts each value
  chosen, a field of two parts counts once when either part holds a value, and a choice whose
  value is empty, such as "Any", counts as not set. Recorded as FR-008.

- **Q: What applies a change: only Apply, or closing the panel too?**
  A: Apply sends the form. Closing the panel with a value changed sends it as well, so a person who
  chooses and presses outside is not left with a filter that looks chosen and was never applied.
  Closing it with nothing changed sends nothing. Clear empties only that panel's fields and sends
  the form. Recorded as FR-012 and FR-013.

- **Q: Where does the button's size come from when the dropdown states none?**
  A: As for every other button the pack draws: its own size wins, then the size of a `Choice`
  around it, then the size stated for the form, and otherwise daisyUI's ordinary size. Recorded as
  FR-004.

- **Q: How is the dropdown drawn from a template, and what does it draw?**
  A: With a django-cotton component the package ships, `<c-toolbar-dropdown>`, for projects that
  have django-cotton. It takes one bound field, or several with a label, and the same size and
  alignment the layout object takes, and draws the same button and panel. No template tag is made
  public for it: whatever Python it needs is the package's own and promised to no one. A project
  without django-cotton gets the feature through `ToolbarDropdown`. The fields must sit inside a
  form on the page for Apply and Clear to send it, as with the layout object. Recorded as FR-017
  and FR-018.

- **Q: Does the developer load anything new on the page?**
  A: No. A page that draws the dropdown needs nothing the developer adds: no stylesheet and no
  script beyond what daisyUI and the pack already ask for. Recorded as FR-019.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A developer puts filter fields in a toolbar behind dropdown buttons (Priority: P1)

A developer building a list page has a filter form drawn as a row above the list. In its `Layout`
they wrap each filter field, or several fields that make one filter such as the two ends of a date
range, in a `ToolbarDropdown`. Each becomes a button named by the field's label, or by a label they
give, and the row reads as one bar of buttons of the same size whatever field sits behind each one.
They match the buttons to the rest of the row by size, open a dropdown at the end of the row from
its end edge, and give a set filter a look of their own from their project's stylesheet.

**Why this priority**: It is the feature. Without it there is no dropdown to open.

**Independent Test**: Define a filter form whose `Layout` wraps a choice field, a multiple-choice
field and two date fields in `ToolbarDropdown` objects, draw it bound to a query string, and read
the markup.

**Acceptance Scenarios**:

1. **Given** a field wrapped in a `ToolbarDropdown`, **When** the form is drawn, **Then** the field
   is drawn inside a panel the button opens, and the button is named by the field's label.
2. **Given** two fields wrapped in one `ToolbarDropdown` with a label, **When** the form is drawn,
   **Then** one button named by that label opens one panel holding both fields, and the panel is
   named by the same label.
3. **Given** a form helper that hides labels in the row, **When** the form is drawn, **Then** each
   field inside a panel is still drawn with its label.
4. **Given** a `ToolbarDropdown` that states a size, **When** the form is drawn, **Then** its button
   carries that size, and **Given** one that states none inside a `Choice` with a size, or in a form
   with a size stated for it, **Then** the button carries that size.
5. **Given** a `ToolbarDropdown` with `align="end"`, **When** the form is drawn, **Then** its panel
   is marked to open from the button's end edge, and **Given** one with no alignment, **Then** it
   opens from the start edge.
6. **Given** a `ToolbarDropdown` holding no field, one with a size daisyUI does not have, or one
   with an alignment other than start or end, **When** it is constructed or drawn, **Then** an
   error is raised naming what is wrong.
7. **Given** a `ToolbarDropdown` with a value chosen in one of its fields, **When** the form is
   drawn, **Then** its button carries the class `toolbar-dropdown-chosen`, which the package draws
   nothing from, and **Given** one with nothing chosen, **Then** it does not.
8. **Given** a `ToolbarDropdown` given an id, classes and other attributes, **When** the form is
   drawn, **Then** the panel takes the id and the element around the dropdown takes the classes and
   attributes, and **Given** no id, **Then** the panel's id is built from the form's prefix and the
   first field's name, so two dropdowns on one page never share one.
9. **Given** a `Choice` inside a `ToolbarDropdown`, **When** the form is drawn, **Then** the fields
   it holds inside the panel are drawn with that choice, as they are anywhere else.
10. **Given** a host project's own template at the dropdown's template path, **When** the form is
    drawn, **Then** that template draws it.

---

### User Story 2 - A developer draws a toolbar dropdown in a template with `<c-toolbar-dropdown>` (Priority: P2)

A developer in a project that has django-cotton, whose filter row is written in a template rather
than a crispy `Layout`, or who wants one filter in a dropdown beside controls of their own, writes
`<c-toolbar-dropdown>` and passes it one bound field, or several with a label, and a size and an
alignment if they want them. They get the same button and panel `ToolbarDropdown` draws.

**Why this priority**: It reaches pages that are not built from a `Layout`, including the list
toolbar of a project built on django-mvp, which draws its filters through this component. A layout
covers most pages without it, and a project without django-cotton has `ToolbarDropdown`.

**Independent Test**: In the test project, which has django-cotton installed, render a template
that draws `<c-toolbar-dropdown>` for one bound field and for two with a label, and compare the
markup with what `ToolbarDropdown` draws for the same fields.

**Acceptance Scenarios**:

1. **Given** one bound field, **When** a template draws `<c-toolbar-dropdown>` for it, **Then** the
   markup is the same as a `ToolbarDropdown` holding that field draws.
2. **Given** two bound fields and a label, **When** a template draws the component for them,
   **Then** one button named by the label opens one panel holding both.
3. **Given** a size, an alignment or a label passed to the component, **When** the template is
   drawn, **Then** each has the effect it has on the layout object, and a size daisyUI does not have
   raises an error naming it.
4. **Given** the component given no field, or something other than a bound field, **When** the
   template is drawn, **Then** an error is raised that says what the component needs.
5. **Given** a project without django-cotton installed, **When** it installs and uses the package,
   **Then** nothing the package imports or loads needs django-cotton, and `ToolbarDropdown` works.

---

### User Story 4 - A developer puts filter fields in the toolbar row itself with `ToolbarInline` (Priority: P2)

A developer whose filter row has a filter a person sets without opening anything, such as an on/off
toggle or a short select, wraps those fields in a `ToolbarInline` beside the row's
`ToolbarDropdown` buttons. The fields are drawn in the row, in order, each as the pack draws it
anywhere else and the same height as the buttons beside them, with no label above it and no help
text. In a project that has django-cotton, `<c-toolbar-inline>` draws the same from a template. A
page that draws a form's toolbar and its other fields in different places reads the layout once to
tell which fields the toolbar holds: both objects are a `ToolbarItem`, and each names the fields it
holds with `held_names(form)`.

**Why this priority**: A toggle behind a dropdown button takes two presses where one would do, and
without a way to mark a field as drawn in the row, a page placing a form's fields cannot tell it
from a field meant for elsewhere. A row of dropdowns alone still works without it.

**Independent Test**: Define a filter form whose `Layout` holds a `ToolbarDropdown` and a
`ToolbarInline` wrapping a select and a toggle, draw it bound with valid and refused values, and
read the markup. Read the fields each object holds back with `held_names`, and compare the
markup `<c-toolbar-inline>` draws for the same fields.

**Acceptance Scenarios**:

1. **Given** a `ToolbarInline` holding several fields, or a layout object holding them, **When** the
   form is drawn, **Then** the fields are drawn in one row in the order given, each as the pack draws
   it anywhere else.
2. **Given** a field in a `ToolbarInline`, **When** it is drawn, **Then** no label is drawn above it,
   its label stays the control's accessible name, a text input with no placeholder shows its label as
   one, a checkbox or a toggle keeps its label beside it, and its help text is not drawn.
3. **Given** a field in a `ToolbarInline` whose value the form refused, **When** it is drawn,
   **Then** the field is marked as in error and shows its message, tied to it.
4. **Given** no size stated on the `ToolbarInline`, **When** it is drawn beside a `ToolbarDropdown`
   in the same `Choice` or form, **Then** the fields take the size the dropdown's button takes, and
   **Given** a size stated, **Then** the fields take it, and a size daisyUI does not have raises an
   error naming it.
5. **Given** a layout holding a `ToolbarDropdown`, a `ToolbarInline` and other fields, **When** a page
   asks each `ToolbarItem` in it for `held_names(form)`, **Then** it gets the names of the form's
   fields that object holds, at any depth and in order, and every other field is left for elsewhere.
6. **Given** one or more bound fields of one form, **When** a template draws `<c-toolbar-inline>` for
   them, **Then** the markup is the same as a `ToolbarInline` holding those fields draws, and given no
   bound field, or fields of two forms, an error is raised that says what the component needs.

---

### User Story 3 - A person filters a list through the toolbar's dropdown buttons (Priority: P1)

A person looking at a list opens a filter by pressing its button. A panel opens holding the filter's
fields drawn as they are anywhere else: a searchable list, radio buttons, a range, a pair of dates.
They choose values and apply them, or clear that one filter. They can tell from the row which
filters are set without opening any of them, and a filter whose value the form refused is marked so
they find it without opening every panel. On a phone the panel rises across the foot of the screen.
With a keyboard or a screen reader they can open, use and close each panel.

**Why this priority**: This is what the row is for. A developer's layout that a person cannot
filter with serves nobody.

**Independent Test**: Open the demo's toolbar dropdown example in a browser, at phone and desktop
width, and filter the list through each panel.

**Acceptance Scenarios**:

1. **Given** a closed dropdown, **When** the person presses its button, **Then** its panel opens
   holding its fields, and **When** they press Escape or press outside the panel, **Then** it
   closes.
2. **Given** an open panel with a value changed, **When** the person presses Apply, **Then** the
   form is sent with every filter in the row, the new value included.
3. **Given** an open panel with a value changed, **When** the person closes it without pressing
   Apply, **Then** the form is sent, and **Given** an open panel with nothing changed, **When** they
   close it, **Then** nothing is sent.
4. **Given** an open panel whose fields hold values, **When** the person presses Clear, **Then** that
   panel's fields are emptied, the fields of every other panel keep their values, and the form is
   sent.
5. **Given** a list filtered by some of the row's filters, **When** the page is drawn, **Then** each
   set filter's button is marked as set, no button is wider than it is with nothing chosen, and a
   screen reader hears for each set button how many values are chosen.
6. **Given** a filter value the form refused, **When** the page is drawn, **Then** the button holding
   that field is marked as in error and announced as invalid, and opening its panel shows the
   field's error tied to it, as anywhere else.
7. **Given** a screen narrower than daisyUI's `sm` width, **When** the person opens a filter,
   **Then** the panel opens as a sheet across the foot of the screen, in front of the page, and
   **Given** a wider screen, **Then** it hangs under its button.
8. **Given** a keyboard, **When** the person tabs to a button and presses Enter or Space, **Then** its
   panel opens, its fields, Clear and Apply can be reached in order, and Escape closes it.
9. **Given** a filtered list reached by a link or the browser's back button, **When** the page is
   drawn, **Then** the row shows the same filters as set as when the form was sent.

---

### User Story 5 - A developer sends the form as soon as a dropdown's single choice is made (Priority: P2) — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/329

Issue: https://github.com/django-mvp/django-mvp-forms/issues/322

A developer whose dropdown holds one choice, such as a country picked from a select, a status
picked from radio buttons or one item from a Tom Select, gives it `apply_on_change=True`, or passes
the same to `<c-toolbar-dropdown>`. A person who chooses the value sees the list update and the
panel close, with no press of Apply.

**Why this priority**: For one choice, choosing is the whole decision, and Apply is a step too many.
The dropdown works without it.

**Independent Test**: Draw a filter form whose `Layout` holds dropdowns with `apply_on_change=True`
around a select, a radio group, a single-value Tom Select and a multiple-choice Tom Select, and
read the markup. In a browser, choose in each and count what the form sends.

**Acceptance Scenarios**:

1. **Given** a dropdown with `apply_on_change=True` holding a select, a single-value Tom Select or
   a radio group, **When** the person chooses a value, **Then** the form is sent once, the panel
   closes, and the list shows the result.
2. **Given** the same dropdown holding a single-value Tom Select with a value chosen, **When** the
   person clears it with the control's clear button, **Then** the form is sent once.
3. **Given** a dropdown with `apply_on_change=True` holding a multiple-choice Tom Select, a text
   box or a range, **When** the person changes a value in it, **Then** nothing is sent until they
   press Apply or close the panel, as for any dropdown.
4. **Given** a dropdown with no `apply_on_change`, or with it set to false, **When** the form is
   drawn, **Then** it is drawn and behaves as it did before.
5. **Given** `<c-toolbar-dropdown>` given `apply_on_change`, **When** the template is drawn,
   **Then** the markup is the same as a `ToolbarDropdown` with it draws for the same fields.

---

### Edge Cases

- A field the form does not have is named in a `ToolbarDropdown`. It is treated as django-crispy-forms
  treats a missing field in any other layout object: passed by with a warning, or an error when
  `CRISPY_FAIL_SILENTLY` is off. The button is named by the first field the form does have, and a
  dropdown holding none of the form's fields draws nothing (FR-002).
- A form drawn unbound with a field that has an initial value. The filter counts as set, because the
  value drawn is what the form will send (FR-008).
- A single-choice filter whose empty choice is labelled, such as "Any". Choosing it counts as not
  set.
- A field of two parts, such as a range drawn as a pair of number boxes, with one part filled. It
  counts as one value set.
- A filter both set and in error. The error mark is drawn and the set mark is not, so the row never
  shows two marks on one button (FR-011).
- A dropdown at the end of a row near the screen's edge. Its panel opens from the button's end edge
  when the developer asks for it, and otherwise the browser moves it back on to the screen.
- A searchable list's options open inside the panel. The open list is not cut off by the panel's
  scrolling body, as it is not cut off by a modal box (FR-015).
- Two forms on one page, or one form with a prefix. Each dropdown's panel id is built from the
  form's prefix, so no two collide.
- A dropdown drawn by `<c-toolbar-dropdown>` outside any form. It opens and closes, and Apply and
  Clear have no form to send. The component never adds a form of its own.
- The page sets a Content Security Policy that forbids inline handlers. Covered by FR-020: the
  panel still opens and closes, and the behaviour it loses is named in the README.
- A Tom Select control inside a panel that is not set to keep its list open. It works as it does
  anywhere else, with its list floating over the panel.
- A `ToolbarInline` holding none of the form's fields draws nothing, as a `ToolbarDropdown` does
  (FR-025).
- A field in a `ToolbarInline` that states a wrapper class of its own keeps it, so a developer can let
  one field grow to fill the row (FR-027).

### Out of scope

- Placing django-mvp's list filters in the toolbar or the filter panel by reading `held_names`. That
  change is django-mvp's (https://github.com/django-mvp/django-mvp/issues/869).
- Drawing django-mvp's list filters through the dropdown. django-mvp's list toolbar uses this
  package's `<c-toolbar-dropdown>` and adds no component of its own; that change is django-mvp's
  (https://github.com/django-mvp/django-mvp/issues/858).
- The change to Article XIII that allows Cotton components (#299), which lands first as its own
  fix.
- A public template tag for drawing the dropdown. Whatever Python the component needs is the
  package's own.
- The Tom Select list that stays open, as a widget option (#295). The demo's two Tom Select filters
  use it once it lands.
- Removing the filter row example drawn with every widget inline from the Tom Select page (#296).
- The list page, its view, and how the list is filtered. Those are the host project's, or
  django-mvp's.
- A count drawn on the button, a tinted or soft variant of a set button, and any look for a set
  filter beyond daisyUI's active state. The class `toolbar-dropdown-chosen` is the project's to
  style.
- A page or screen that neither the prototype nor `main` has. The demo gains only the examples and
  the documentation page listed in FR-021.
- Saving filters, filter presets, or a "clear all" control for the whole row.

## Requirements *(mandatory)*

### Functional Requirements

#### The layout object

- **FR-001**: The package MUST provide `ToolbarDropdown` in `mvp_forms.layout`, a layout object
  taking one or more fields, or layout objects holding fields, and drawing a button that opens a
  panel holding them.
- **FR-002**: The button MUST be named by the label given to the `ToolbarDropdown`, and otherwise by
  the label of the first field it holds that the form has. A panel holding more than one field
  MUST be named by the same label. A dropdown holding none of the form's fields MUST draw nothing.
- **FR-003**: Each field in the panel MUST be drawn as the pack draws it anywhere else, with its
  label, help text and errors, including where the form hides labels in the row.
- **FR-004**: The button's size MUST be the size the `ToolbarDropdown` states, and otherwise the
  size of a `Choice` around it, and otherwise the size stated for the form, and otherwise daisyUI's
  ordinary size. A size daisyUI does not have for a button MUST raise an error naming it.
- **FR-005**: A `ToolbarDropdown` MUST take an alignment of start, the default, or end, which opens
  the panel from the button's end edge. Any other alignment MUST raise an error naming it.
- **FR-006**: A `ToolbarDropdown` holding no field MUST raise an error when it is constructed.
- **FR-007**: A `ToolbarDropdown` MUST take an id for its panel, classes and other attributes for
  the element around it, and a template of the developer's own. With no id given, the panel's id
  MUST be built from the form's prefix and the first field's name.

#### What a person sees and hears

- **FR-008**: A dropdown MUST count as set when any field it holds is drawn with a value that is not
  empty, whether from the request or from the field's initial value. A multiple-choice field MUST
  count each value chosen, a field of two or more parts MUST count once when any part holds a
  value, and a choice whose value is empty MUST count as not set.
- **FR-009**: A set dropdown's button MUST be drawn in daisyUI's active state with daisyUI's
  indicator on its corner, MUST carry the class `toolbar-dropdown-chosen`, and MUST keep the width
  it has with nothing chosen. The package MUST draw nothing from that class.
- **FR-010**: A set dropdown's button MUST tell assistive technology how many values are chosen, in
  words translated by the package with the plural forms of the language.
- **FR-011**: A dropdown holding a field with an error MUST draw its button in daisyUI's error state
  with an error indicator on its corner, MUST mark it invalid for assistive technology, and MUST NOT
  draw the set state at the same time.
- **FR-012**: The panel MUST open from its button, close on Escape and on a press outside it, and
  hold a Clear and an Apply control after its fields. Apply MUST send the form. Closing the panel
  with a value changed MUST send the form, and closing it with nothing changed MUST NOT.
- **FR-013**: Clear MUST empty only the fields of its own panel, including a Tom Select control's
  chosen values, and then send the form.
- **FR-014**: Below daisyUI's `sm` width the panel MUST open as a sheet across the foot of the
  screen, in front of the page. From `sm` up it MUST hang under its button.
- **FR-015**: A Tom Select control's open list inside the panel MUST NOT be cut off by the panel's
  scrolling body.
- **FR-016**: The fields MUST stay part of the form around the dropdown, so the form sends every
  filter in the row, and the query string, the back button and a shared link restore the same
  filters.

#### The Cotton component

- **FR-017**: The package MUST ship a django-cotton component, `<c-toolbar-dropdown>`, under
  `mvp_forms/templates/cotton/`, that draws the same button and panel as `ToolbarDropdown` for one
  bound field, or several with a label, taking the size and alignment the layout object takes. It
  MUST raise an error that says what it needs when given no bound field.
- **FR-018**: django-cotton MUST NOT become a runtime dependency, and nothing the package imports
  MUST need it. The component's name and what it takes MUST be documented in the README and on the
  toolbar dropdown's documentation page. Whatever Python the component draws through MUST stay
  internal and MUST NOT be listed as a public template tag.

#### Setup, compatibility and documentation

- **FR-019**: A page that draws a dropdown MUST need nothing the developer adds to it: no
  stylesheet and no script beyond daisyUI and what the pack already brings. Whatever the dropdown
  needs MUST reach the page once, however many dropdowns it draws.
- **FR-020**: Under a Content Security Policy that forbids inline handlers the panel MUST still open
  and close. The README MUST say what it loses there and how a host project restores it, as it
  does for the modal and the alert.
- **FR-021**: The demo MUST gain a documentation page for the toolbar dropdown in its Layout objects
  group, with live examples of a filter row with nothing chosen, the same row with filters chosen,
  and the row with a filter in error, above a list the filters act on.
- **FR-022**: The template MUST be listed in the README's template list, and the class
  `toolbar-dropdown-chosen` MUST be named in the README as the one the project styles.
- **FR-023**: Every form that does not use a `ToolbarDropdown` MUST be drawn with the same markup as
  before.
- **FR-024**: `CONTEXT.md` MUST gain the terms under Key Entities.

#### Fields in the row itself

- **FR-025**: The package MUST provide `ToolbarInline` in `mvp_forms.layout`, a layout object holding
  one or more fields, or layout objects holding them, drawn in one row in order. Holding no field
  MUST raise an error when it is constructed, and holding none of the form's fields MUST draw
  nothing.
- **FR-026**: A field in a `ToolbarInline` MUST be drawn with no label above it, its label kept as the
  control's accessible name and shown as the placeholder of a text input that has none, a checkbox
  or toggle keeping its label beside it, and no help text. A field in error MUST be drawn in error
  with its message, and its description MUST name the error alone.
- **FR-027**: The fields' size MUST be the size the `ToolbarInline` states, and otherwise the size of
  a `Choice` around it or of the form, as a `ToolbarDropdown` button takes it. A field's frame MUST
  lose its padding, so the row is one height, unless the field states a wrapper class of its own.
- **FR-028**: A `ToolbarInline` MUST take an id, classes and other attributes for the element around
  the fields, and a template of the developer's own.
- **FR-029**: `ToolbarDropdown` and `ToolbarInline` MUST share a base class, `ToolbarItem`, whose
  `held_names(form)` names the form's fields the object holds, at any depth, in order.
- **FR-030**: The package MUST ship `<c-toolbar-inline>`, drawing what `ToolbarInline` draws for one
  bound field or a list of bound fields of one form, with a size and an id, under the same rules as
  `<c-toolbar-dropdown>` (FR-017, FR-018).
- **FR-031**: The demo MUST gain a documentation page for `ToolbarInline` in its Layout objects
  section, with examples of the row with nothing chosen, with values chosen and with a field in
  error.
- **FR-032**: A `ToolbarDropdown` MUST take `apply_on_change`, off by default. When it is on,
  choosing a value in a single-choice field in the panel, which is a select, a Tom Select holding
  one value or a radio group, MUST send the form once and close the panel, and clearing a Tom
  Select holding one value with its clear button MUST send the form. A multiple-choice field, a
  text box and a range MUST keep Apply. `<c-toolbar-dropdown>` MUST take the same option, and the
  toolbar dropdown's documentation page MUST show it in a live example.

### Requirement coverage

| Story | Requirements |
|---|---|
| US-1 | FR-001 to FR-007, FR-009, FR-019, FR-021 to FR-024 |
| US-2 | FR-017, FR-018 |
| US-3 | FR-008, FR-010 to FR-016, FR-020 |
| US-4 | FR-025 to FR-031 |
| US-5 | FR-032 |

### Key Entities

- **Toolbar dropdown**: One filter in a row of filters, drawn as a button that opens a panel holding
  one or more of the form's fields. Distinct from a Tom Select control's dropdown, which is the
  list of options of one control.
- **Panel**: What a toolbar dropdown's button opens: the fields, then Clear and Apply. A sheet
  across the foot of the screen on a phone.
- **Set filter**: A toolbar dropdown holding at least one field drawn with a value that is not
  empty.
- **Toolbar row field**: A field drawn in the toolbar row itself by a `ToolbarInline`, beside the
  dropdown buttons, with no label above it and no help text.
- **Toolbar item**: A layout object that places the fields it holds in the toolbar:
  `ToolbarDropdown` or `ToolbarInline`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A developer puts any filter field in a toolbar behind a dropdown button by wrapping
  its name in one layout object, or with one `<c-toolbar-dropdown>` element in a project that has
  django-cotton, and writes no stylesheet and no script.
- **SC-002**: On the demo's toolbar dropdown examples, every button in the row is the same height
  whatever field it holds, and no button changes width when its filter is set.
- **SC-003**: On the same examples, a person finds every set filter and every filter in error from
  the closed row, without opening a panel.
- **SC-004**: On the same examples, a person filters the list, clears one filter and applies a
  change by closing the panel, at phone and desktop width, by pointer and by keyboard alone.
- **SC-005**: The component and the layout object draw the same markup for the same fields.
- **SC-006**: Every form in the suite and the demo that does not use a toolbar dropdown is drawn
  with the same markup as before, and the package installs with no new dependency.
- **SC-007**: On the demo's `ToolbarInline` examples, the fields in the row are the same height as
  the dropdown buttons beside them, and a page tells the toolbar's fields from the rest by reading
  the layout once.
