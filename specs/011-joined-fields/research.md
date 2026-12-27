# FS-011 research

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/research.md (the opening, the answers to the planning notes but three, R2, R5 to R8 and the open questions; the answers to the maintainer's notes, R7 and R8 are also FS-010's; R1, R3, R4 and three answers are FS-010's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/004-field-decorating-layout-objects/research.md (R2, R3 and R9; the rest is FS-004's)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old file it came from, named in its topic's opening line: 011 (floating labels and joined inputs) or 004 (the layout objects that decorate a field). A D-number in research.md refers to the decisions section of the same old specification and topic in [decisions.md](decisions.md). 011's sections on floating labels alone (research R1, R3 and R4; decisions D2 to D5, D11, D12, D21 and D24; three of the planning notes) are in FS-010 (floating labels); D19, about the demo project alone, is in FS-028. 004's sections on inline choices, the uneditable field, the inline field, the multi-widget field and `wrapper_class` are in FS-004 (layout objects that decorate one field), and D10 and D17 in FS-028. Within these sections FS-006 names the specification of size, colour and variant (011 and 004 called it FS-007), FS-003 the buttons a layout draws, and FS-001 and FS-002 the field frame and Django's own fields, as they do now. Numbers such as #7, #94 and #224 are this repository's issues and pull requests.

## Where the research started, and the maintainer's planning notes

From 011. Done on 2026-10-04 against `origin/main` at `1b5802d`, after the specifications then numbered 001 to 009 merged and v0.1.0
was released. FS-009 (rating and range), FS-026 (themes) and the support-window specification, since retired, are being built at the same time and are not on main.

Resolved versions: Django 6.1.1 and django-crispy-forms 2.7 in the project's environment, and
daisyUI 5.7.47, which is what `https://cdn.jsdelivr.net/npm/daisyui@5` serves and what
`tests/data/daisyui-classes.txt` was listed from.

### Planning notes, answered

Each note in `planning-notes.md`, under its own words. Three answers to the notes written while specifying, on floating labels alone, are in FS-010's research.md.

#### From the maintainer

- **"Class policy, as ADR 0003 has it."** Adopted. The feature writes `floating-label`, `join` and
  `join-item`, all in the class list (`tests/data/daisyui-classes.txt:603,710,712`), and the
  modifiers FS-006 already writes. One layout utility is new, `w-auto` (R6), and is added to the
  class test by name.
- **"Pack templates are plain Django templates."** Adopted. Three templates are added and two
  change. All are plain, and each added one gets its row in the README's template list (ADR 0029).
- **"The package never depends on django-mvp at runtime and never imports from it."** Adopted. The
  new module imports Django and django-crispy-forms only.
- **"Size, colour and variant are stated through `FormChoices` and `Choice`. A new kind of input
  takes them by adding its rows to `Modifiers`."** Adopted in spirit. This feature adds no kind of
  input, so no row is added to the three tables. The floating label is a fifth kind of choice
  and gets a table of its own beside `Modifiers.drawings`, so its class is a literal (R3).
- **"There is no support for migrating layouts from other packs."** Adopted. Nothing here reads a
  class or an argument written for another pack. A class written for another pack on a joined
  group is dropped by the existing `daisyui_classes` filter.
- **"Each feature adds its own demo page or pages, and its own entry in the README's public
  surface."** Adopted. Two pages in the shell, each with a standalone twin, and two README
  sections.
- **"Nothing under `.github/` is changed by this work."** Adopted. Nothing there is needed.

#### From writing the specification

- **"`floating-label` and `join`, `join-item`, `join-vertical` and `join-horizontal` are already
  in the class list."** Confirmed at the lines above.
- **"A member's input has to be a direct child of the join."** Confirmed (R2). It also rules out
  a hidden input inside the join, which the note did not say: the join squares its first and
  last child, and a hidden input in either place would take the rounding from the visible one.
- **"A select for a country code beside a text input should not each take half the width."**
  Adopted (R6).
- **"FR-016 should need no new id."** Confirmed (R5). The help text and the errors move to a
  template of their own so that the frame and the joined group draw the same elements.
- **"Decision records are expected."** Adopted: one for the floating label as a kind of choice
  with the disabled fallback, one for the joined group as a second layout object.

## daisyUI's join, and how a member is drawn

From 011.

### R2. daisyUI's join

- `.join` is `display:inline-flex` and sets the corner variables on `:scope>:first-child`,
  `:scope>:last-child`, `:scope>:only-child` and `:scope>:not(:first-child)`. They are direct
  children, and the first and last are counted among all children, hidden ones included.
- `.join-item` reads those variables for its radius and draws the one-pixel overlap. A disabled
  `join-item` keeps its border.
- `.join-vertical` and `.join-horizontal` switch the direction on the join element itself, so a
  developer's class has to land on the element that carries `join`.

The pack already draws one join, for `FieldWithButtons`, in `daisyui/field_body.html` as
`<div class="join w-full …">` with the developer's id, class and attributes on it (ADR 0026).

### R5. How django-crispy-forms draws a field in a layout

Read from `crispy_forms/utils.py` and `crispy_forms/layout.py` in the installed 2.7.

- `render_field(field, form, context, template=None, attrs=None, template_pack=…,
  extra_context=None)` (`utils.py`): for a layout object it calls
  `field.render(form, context, template_pack=template_pack)` and passes nothing else on. For a
  name it looks the bound field up, writes `attrs` onto the widget, records the name in
  `form.rendered_fields`, reports a name the form lacks (raising unless `CRISPY_FAIL_SILENTLY`),
  and renders `template` with the flattened context plus `field`.
- `Field` (`layout.py:877`) holds names in `fields`, the widget attributes in `attrs`, and a
  `template` that defaults to `%s/field.html`. A `template` given to its constructor replaces
  the default. `PrependedText`, `InlineField`, `UneditableField` and `MultiWidgetField` are
  subclasses of `Field`.
- `LayoutObject.get_rendered_fields` renders each entry through `render_field`.
- `MultiField.render` shows the route for a template that needs the helper's switches: it
  renders its own template with the flattened context.
- Django writes `aria-describedby` on an input from the ids of its help text and its error
  element, and `aria-invalid` on a field in error. A member drawn through `FieldInput.render`
  gets both exactly as any field does (ADR 0005).

So a member can be drawn by django-crispy-forms' own `Field`, given a template that draws the
input alone, and the existing `Choice.render` can place a choice around it. Nothing of
`render_field` has to be copied.

### R6. Sharing the width of a joined group

ADR 0007 gives every text-like input `w-full`. In a flex container two `w-full` items shrink to
equal shares, which is the half-and-half the planning note warns against. daisyUI's `input` and
`select` are otherwise `width: clamp(3rem, 20rem, 100%)`, so a select with no width class is
twenty rems wide whatever it holds.

Chosen: the join is `join w-full`, as the existing one is. A member drawn as an input takes
`flex-1`, which is already in the class test, and fills what is left. A member drawn as a select
takes `w-auto`, the one new utility, and is as wide as its longest option. A width the developer
wrote on the member (a class starting `w-`) is kept and the pack adds neither, which is ADR
0007's rule.

Rejected: leaving `w-full` on every member (equal shares); no width class at all (two fixed
twenty-rem boxes that never fill the row); `grow` (not in the class test, and `flex-1` already
is).

## Formsets, and what the checks need

From 011. Both sections bear on floating labels as well (FS-010).

### R7. Formsets

- Stacked: each form is drawn as a form, with the helper's layout and its `daisyui` attribute, so
  both parts apply to every form.
- As a table: `daisyui/table_inline_formset.html` applies no layout and includes the field
  template `with form_show_labels=False`. `daisyui_field` reads that switch, so a floating label
  is never drawn there, and a `Join` in the layout is never rendered.

### R8. What the checks need

- `tests/test_pack/test_template_list.py` fails on a distributed template with no row in the
  README's list, and on a name a template reads that its row leaves out. `drawn` is listed one
  level down. A layout object handed to its template, as `div` and `multifield` are, is listed
  by its name alone.
- `tests/template_surface.py` knows `if`, `for`, `with`, `include`, `load` and the pack's simple
  tags. The new templates use nothing else.
- `tests/test_pack/test_replacements.py` replaces every distributed template with a copy and
  compares every entry of `STATES`. A new template is covered once a state draws it.
- `tests/test_pack/test_independence.py` checks every class the states write against the class
  list and `LAYOUT_UTILITIES`, and every class in `Modifiers.tables`.

### Open questions left for the maintainer

None that block the build. #94 (buttons in a joined group), #15 (one size for a joined input)
and #70 (telephone and search widgets) stay open and are not settled here.

## Attached text and a field with buttons, now deprecated

From 004. These describe `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons` as they were built and as they are still drawn, with a deprecation warning; a `Join` of one field replaces them.

### R2. Attached text: daisyUI's label inside an input

daisyUI 5 attaches text to an input by putting the `input` class on a wrapping `<label>` and the
text in a `<span class="label">` beside a bare `<input>`. The same works for `select`. The rules
are `.input input{appearance:none;background-color:#0000;border:none;width:100%;…}`,
`.select select{…border-style:none…}` and `.label:is(.input>*,.select>*){…&:first-child{border-inline-end:…}&:last-child{border-inline-start:…}}`.

That fixes three things:

- The component class, the width and the error modifier go on the wrapper, and the inner input
  carries none of them. `daisyui/field_body.html` draws the input through `FieldInput.render`,
  which today always adds the class, so `FieldInput` needs a way to draw the input bare.
  A class of `False` in the attributes passed to `as_widget` drops the attribute altogether
  (`django/forms/templates/django/forms/widgets/attrs.html`).
- A wrapping `<label>` names the input, together with the field's own `<label for>`. The
  prepended or appended text becomes part of the input's accessible name, which is what FR-004
  asks for, with no extra id and without competing with the `aria-describedby` Django writes.
- Only `input` and `select` have this markup. A textarea, a checkbox, a radio group, a file input
  and a multi-widget field do not, so on those the field is drawn as it would be undecorated
  (FR-025).

**Rejected:** tying the text to the input with `aria-describedby` and an id per attachment. Django
writes `aria-describedby` itself for help text and errors and steps aside as soon as the widget
or the caller supplies one (`django/forms/boundfield.py`, `build_widget_attrs`), so the pack would
have to rebuild the whole list for every state.

**Rejected:** daisyUI's `join` with a separate element for the text. It is the markup for joining
controls, the text would need a border and padding of its own from utilities, and the README
says stock daisyUI markup wins.

### R3. Field with buttons: daisyUI's join

`join` is daisyUI's way to attach controls. In 5.7.47 the container sets the corner variables on
its direct children (`.join{…@scope(&){…& :where(:scope>:first-child){--join-ss:var(--radius-field);…}`)
and `input`, `select` and `btn` read them
(`border-start-start-radius:var(--join-ss,var(--radius-field))`). So a button inside a `join`
is squared off on its joined side with no class added to it. What `join-item` adds for a button
is the one-pixel overlap that hides the doubled border: the corners it sets are the ones the
button already reads.

django-crispy-forms draws the buttons before the template runs and hands them over as one string
(`bootstrap.py:462-476`), so the template cannot add a class to them. It does not need to: the
pack puts `join-item` on the input, which it does draw, and leaves the buttons exactly as FS-003
draws them (FR-012). A developer who wants the doubled border gone writes
`css_class="join-item"` on the button.

**Rejected:** drawing each button a second time from a copy carrying `join-item`. A button's
`render` runs its content through the template engine and stores the result back on the object
(`bootstrap.py:559`, `layout.py:253`), so a second render would evaluate already-rendered text as
a template. That is a way for text a person typed to be run as template code.

`FieldWithButtons` is a `Div`, so `css_id`, `css_class` and its extra attributes belong to the
group: `div.css_id`, `div.css_class` and `div.flat_attrs` go on the `join` element (FR-024).
When its first item is a `Field`, that object's attributes are already on the widget (R1), which
is FR-013.

### R9. Text the developer writes is drawn as markup

Decision D4 in `decisions.md`. The two texts are drawn with `|safe`. Everything else in these
templates is escaped by the template layer. The README says the text is markup and must be
escaped first when it is built from anything a person typed (FR-008).
