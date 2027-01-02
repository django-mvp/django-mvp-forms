# FS-011: Joined fields, and text or buttons attached to one field

**Serves**: G9 (daisyUI's other form components, such as rating, range, floating label and joined inputs, are reachable from a layout), G2 (Every layout object django-crispy-forms ships can be used, including tabs, accordion, modal, alert and prepended or appended text), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A developer whose fields belong together, a country code and a phone number, a value, its uncertainty and its unit, a scope, a query and a search button, names them in the form's layout with `Join`, the package's own layout object, and the pack draws them side by side as one daisyUI join. A group of several fields is one fieldset under the group's label. A group can also hold django-crispy-forms' buttons and its `HTML` for text, each drawn in its place in the join. A group of one field is how text or a button is attached to an input, such as a currency before an amount or a button after a search box: it is drawn in that field's own frame, under a label for its input. Each field in a group stays a field of its own, named for assistive technology by its own label, with its own help text, errors and place in the cleaned data, and the group takes the form's size, colour and variant. django-crispy-forms' `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons`, which once did the attaching, are deprecated: the pack still draws them as they were built, with a `DeprecationWarning` naming the `Join` that replaces each. Floating labels are FS-010's; a joined group never floats.

## User stories

### US-1 — A developer joins several fields into one group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A contact form joins a country code and a phone number: `Join("country_code", Field("number", autocomplete="tel"), label="Phone")`.

**Acceptance scenarios**

1. **Given** a layout that joins two fields, **When** the pack draws the form, **Then** their inputs are the direct children of one element carrying `join`, in the order the layout names them, whatever the form's order, each carrying `join-item`.
2. **Given** a joined group with a label, **When** the pack draws it, **Then** the group is one `<fieldset>` whose `<legend>` is the label, as escaped text, and no member's own label is drawn; **Given** a group with no label, **When** the pack draws it, **Then** no legend is drawn.
3. **Given** a joined group, **When** the pack draws it, **Then** each member's input is named by an `aria-label` that is its own field's label, and an `aria-label` the developer wrote on the widget or on the `Field` is kept.
4. **Given** a joined group with a required member, first or not, **When** the pack draws it, **Then** the legend carries the required marker and the input is required; a group of optional members has no marker.
5. **Given** a member that has help text, or that failed validation, **When** the pack draws the group, **Then** its help text and errors are drawn once, inside the fieldset after the join, with the ids Django gives them, each message starting with the member's label (as in "Number: This field is required."), since the members share one legend, and only that member is `aria-invalid`.
6. **Given** a disabled, read-only or hidden member, **When** the pack draws the group, **Then** the disabled member is disabled in its place, the read-only one keeps its attribute, and the hidden one is drawn as its hidden input after the join, inside the fieldset.
7. **Given** a `Field` holding a member with attributes or a class, or a `Choice` around one member or around the group, **When** the pack draws it, **Then** the attributes and class reach that member's input, and the choice reaches the members it holds.
8. **Given** a field that cannot be joined, such as a checkbox, a toggle, a radio or checkbox group, a textarea, a file input, a multi-widget field, a date drawn as three selects, a rating or a range, **When** the form is drawn, **Then** it raises `InvalidMember` with the field's name as `member`.
9. **Given** a group holding any other layout object, such as a `Div`, an `InlineField`, a `Hidden`, another `Join`, a subclass of `Field` or of `HTML`, or a `Field` given a `wrapper_class` or a `template`, **When** the form is drawn, **Then** it raises `InvalidMember` with the class name as `member`.
10. **Given** a joined group given `css_id`, `css_class` and another attribute, **When** the pack draws it, **Then** they are on the element that carries `join`, so `css_class="join-vertical"` stacks the inputs, and a class written for another template pack is dropped.
11. **Given** a group that holds nothing, only hidden members, or a name the form lacks, **When** the pack draws it, **Then** it draws nothing, the hidden inputs alone, or what django-crispy-forms does with a missing name and the other members.
12. **Given** a form with a joined group, **When** it is posted from its drawn inputs, **Then** each member is validated and cleaned under its own name, exactly as when the fields are not joined.
13. **Given** a formset whose helper's layout joins two fields, **When** the pack draws it stacked, **Then** every form draws the group; **Given** one drawn as a table, **When** the pack draws it, **Then** no join is drawn and nothing raises.
14. **Given** a layout with a joined group, **When** `Join.members()` or `Join.contents()` is called, **Then** it returns each field as a `Member` (its `name`, the `attrs` of its `Field` and the `choice` around it) in order, `contents()` with a `GroupButton` or `GroupText` in the place of each button or `HTML`, and both raise `InvalidMember` for what the group cannot hold, without a form being drawn.

### US-2 — A person fills in a joined group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a joined group, **When** a person reads the page, **Then** the inputs sit edge to edge as one piece filling the row, an input taking the room the others leave and a select as wide as its options.
2. **Given** a joined group, **When** a person using assistive technology reaches each input, **Then** it is named by its own field's label, described by its own help text and errors only, and announced as required when its field is.
3. **Given** a joined group in which one field is in error, **When** a person reads the page, **Then** only that input is marked invalid.

### US-3 — A developer puts buttons in a joined group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A search bar is one piece: `Join("scope", "query", StrictButton("Search", type="submit"), label="Search")`.

**Acceptance scenarios**

1. **Given** a layout that joins a select, a text field and a button, **When** the pack draws the form, **Then** the select, the input and the button are the children of one join, in the order the layout names them, a button between members included, and the button carries `join-item`.
2. **Given** a joined group holding a `StrictButton`, a `Submit`, a `Button` or a `Reset`, **When** the pack draws it, **Then** the button is drawn as it is anywhere else, so a `Submit` keeps its name and value.
3. **Given** a form with a size, a button colour or a button variant stated, **When** the pack draws a button in a joined group, **Then** the button takes it, as any other button does.
4. **Given** a `Choice` around a group that holds a button, **When** the pack draws it, **Then** the members and the button take it, over the form's, and a choice naming something a button has not, such as a variant only inputs have, raises for the button; a `Choice` around the button alone reaches it and no member.
5. **Given** a button in a joined group with a class, an id or an attribute of the developer's own, **When** the pack draws it, **Then** they are kept, and a `join-item` the developer wrote is not written twice.
6. **Given** a button after the `Join` in the layout, **When** the pack draws it, **Then** it is not part of the group and takes no `join-item`.
7. **Given** a group of hidden members and a button, **When** the pack draws it, **Then** the join is drawn with the button in it.
8. **Given** a joined group holding fields and a button, **When** the pack draws and posts it, **Then** each field is labelled, described, marked and cleaned exactly as in a group that holds no button.

### US-4 — A developer puts text between the fields of a joined group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A heat flow is written as a value, a `±`, its uncertainty and its unit: `Join("value", HTML("±"), "uncertainty", "unit", label="Heat flow")`.

**Acceptance scenarios**

1. **Given** a layout that joins two fields with `HTML` between them, **When** the pack draws the form, **Then** the first input, the text and the second input are the children of one join, in that order, and the text is inside `<span class="input join-item w-auto">`.
2. **Given** `HTML` holding markup or reading the form's context, **When** the pack draws it in a joined group, **Then** it is rendered as `HTML` is anywhere else, markup kept.
3. **Given** a form with a size, a colour or a variant stated, or a `Choice` around the group or around the text, **When** the pack draws the text, **Then** it takes them as an input of the group does; a `Choice` around the text that states a `label` or a `drawing` raises `InvalidChoice`.
4. **Given** a group whose only visible entries are text, **When** the pack draws it, **Then** no join is drawn, and its hidden members are drawn alone.
5. **Given** a joined group holding fields and text, **When** the pack draws and posts it, **Then** each field is drawn and cleaned exactly as in a group that holds no text, and the text posts nothing.

### US-5 — A developer attaches text or a button to one field — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

An amount takes a currency, a weight its unit and a search box its button: `Join(HTML("$"), "amount")`, `Join("weight", HTML("kg"))`, `Join(HTML("$"), "budget", HTML(".00"))`, `Join("query", StrictButton("Search", type="submit"))`.

**Acceptance scenarios**

1. **Given** a joined group whose one visible member is a field, with no group label, **When** the pack draws it, **Then** it is drawn in that field's frame, a `<div class="fieldset">` with the id `div_<id>`: the field's own label, with the required marker when the field is required, as a `<label>` for its input, then the join, then the field's help text and errors, and no fieldset or legend.
2. **Given** such a group with a `label`, **When** the pack draws it, **Then** the group's label is the label for the input and becomes its `aria-label`, unless the developer wrote one.
3. **Given** such a group beside a hidden member, **When** the pack draws it, **Then** it is still one field, with the hidden input after the join.
4. **Given** a form whose helper draws no labels, **When** the pack draws a group of one field, **Then** no label is drawn and the input is named by its `aria-label`.
5. **Given** a group of one field with text or a button, **When** the pack draws it, **Then** the text and the button are items of the join beside the input, drawn as in any group, and the text is not part of the input's name.

### US-6 — A developer's joined group takes the form's size, colour and variant — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form with a size, a colour or a variant stated, every name the tables hold included, **When** the pack draws a joined group, **Then** every member takes it, as it does outside the group.
2. **Given** a `Choice` around a joined group, **When** the pack draws it, **Then** every member takes it, over the form's; a member's own choice, by a `Choice` around it in the group or an entry in `FormChoices(fields=...)`, wins for that member.
3. **Given** a member's own size that differs from the group's, **When** the pack draws it, **Then** the member's own size is drawn; the group enforces no one size.
4. **Given** a joined group in which one member is in error and a colour is in force, **When** the pack draws it, **Then** the member in error, an input or a select, carries its error modifier and no colour, and the others keep the colour.
5. **Given** a form that states a floating label, **When** the pack draws a joined group, **Then** its members are passed over and its size still applies; a floating label stated on a member raises `InvalidChoice` with `kind="label"` (FS-010).
6. **Given** any size, colour and variant FS-006 offers, **When** the pack draws a joined group with them, **Then** every class it writes is one daisyUI's CDN build defines or a layout utility named in the class test.

### US-7 — A developer whose layout still uses `PrependedText`, `AppendedText` or `PrependedAppendedText` gets it drawn, with a warning — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field wrapped in `PrependedText`, `AppendedText` or `PrependedAppendedText`, **When** the form is drawn, **Then** a `DeprecationWarning` is raised naming the `Join` that replaces it, and the field is drawn as it was built: the text before the input, after it, or one on each side, each in a `<span class="label">` inside one wrapping `<label>` that carries the component class, and the input inside it carries no component class of the pack's.
2. **Given** attached text, **When** the form is drawn, **Then** the input is inside the wrapping `<label>`, so the text is part of the input's accessible name; the frame holds one label, one help text and, when valid, no error.
3. **Given** a `PrependedAppendedText` with only one text, or an empty or missing text, **When** the form is drawn, **Then** only the text that is set is drawn, and with neither the field is drawn undecorated.
4. **Given** attached text on a select, **When** the form is drawn, **Then** the wrapper carries `select` and the select carries no class of its own; a failing field carries the error modifier on the wrapper, `input-error` or `select-error`, and its input is invalid.
5. **Given** attached text holding markup, **When** the form is drawn, **Then** it is drawn as an element; the label, help text, error and value are escaped.
6. **Given** attached text on a widget it does not suit, such as a checkbox or a textarea, or on a hidden field, **When** the form is drawn, **Then** the field is drawn as it is undecorated, with its label and errors, or as its hidden input alone.
7. **Given** a form's size, or a `Choice` around the layout object, **When** the form is drawn, **Then** the size is on the wrapper and not on the input inside it.
8. **Given** `css_class` or another attribute, `wrapper_class`, `template=`, `input_size` or `active`, **When** the form is drawn, **Then** the class and attribute reach the input, the wrapper class the frame's outer element, the template draws the field, and `input_size` and `active` raise nothing and add no class.
9. **Given** a form drawn with attached text, **When** it is posted, **Then** the input has the undecorated field's name and value and the form cleans to the same data.

### US-8 — A developer whose layout still uses `FieldWithButtons` gets it drawn, with a warning — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** `FieldWithButtons` holding a field and one or more buttons, **When** the form is drawn, **Then** a `DeprecationWarning` is raised naming the `Join` that replaces it, and one element carrying `join` holds the input, carrying `join-item`, then every button in the order given; the frame holds one label, one help text and, when valid, no error.
2. **Given** a `Field` as its first item, carrying a class and attributes, **When** the form is drawn, **Then** they reach the input; `css_id`, `css_class` and attributes given to `FieldWithButtons` are on the join, with a class written for another pack dropped.
3. **Given** a bound form whose field failed validation, **When** the form is drawn, **Then** the input carries the error modifier, is invalid and is described by its error, and the join carries no error modifier.
4. **Given** a button in the group, **When** the form is drawn, **Then** it is drawn once, as django-crispy-forms drew it, even when the field fails, content holding a template tag included, a `Submit` keeps its name and value, and a class the developer gave it, such as `join-item` for the doubled border, is kept.
5. **Given** `FieldWithButtons` with no buttons, on a select, on a checkbox, on a radio group or on a hidden field, **When** the form is drawn, **Then** the input is alone in the join; the select is joined to its buttons; the checkbox or group and its buttons are both drawn, no option joined; and the hidden field is its hidden input alone.
6. **Given** a form's size, or a `Choice` around the `FieldWithButtons`, **When** the form is drawn, **Then** the input and every button take it, the `Choice` winning over the form's; `input_size` raises nothing and draws no class; `template=` draws the developer's template.

## Behaviour

### What a group holds

- `Join(*fields, label=None, css_id=None, css_class=None, **attrs)` in `mvp_forms/layout.py` is the package's own layout object; it subclasses only django-crispy-forms' `LayoutObject` (ADR 0037). It holds field names, a `Field` of exactly that class, a `Choice`, a button and django-crispy-forms' own `HTML`. `Join.contents_of` reads them in order, merging each `Choice` over any further out, and raises `InvalidMember` (a `ValueError` carrying `member`) for anything else, a subclass of `Field` or `HTML` and a `Hidden` included, and for a `Field` with a `wrapper_class` or a `template`, which a member has no frame for.
- A member is a field the pack draws as one `input` or `select` (`FieldInput.can_join`): text, email, URL, number, password, search, telephone and colour inputs, and selects. Any other visible widget, a rating, a range, a group of choices or a multi-widget raises `InvalidMember` with the field's name when the member is drawn (`FieldInput`, `member=True`). A hidden field is accepted and is not a member.
- A button is a `StrictButton`, or a django-crispy-forms `BaseInput` whose type is not `hidden` (`GroupButton.accepts`): a `Submit`, `Button` or `Reset` (ADR 0059). `HTML` is text (`GroupText`, ADR 0064). Neither is a member.
- `Join.members()` and `Join.contents()` give what the group holds as `Member`, `GroupButton` and `GroupText`, each carrying the merged `Choice` around it, so a layout can be checked without drawing a form.

### How a group is drawn

- `Join.render` draws each entry one by one (`Join.draw`): a member through a django-crispy-forms `Field` given `daisyui/layout/join_member.html`, by `render_field`, inside its `Choice`, so django-crispy-forms records it as rendered, applies its attributes and deals with a name the form lacks; a button by `render_field` with the group placed in the context as `daisyui_join`, so `daisyui_button` adds `join-item` after its choices' classes; text by its `HTML` with the form's context, inside `daisyui/layout/join_text.html`.
- `daisyui/layout/join.html` draws a group of several visible fields as a `<fieldset class="fieldset">`: a `<legend>` holding the label, escaped, with the required marker when any visible member is required; one `<div class="join w-full …">` with the developer's id, class (through `daisyui_classes`) and attributes, whose direct children are the inputs, buttons and text in order; the hidden members' inputs after it; and each visible member's help text and errors through `daisyui/field_messages.html`. With the helper's labels off the legend is not drawn and the fieldset takes the group's label, as plain text (`Join.label_text`), as its `aria-label`.
- A group whose one visible member is a field is drawn in that field's frame instead: `<div class="fieldset" id="div_<id>">`, a `<label for>` holding the group's label or the field's own with the field's required marker, the join, the hidden inputs and the field's messages (ADR 0065). The group's label becomes the input's `aria-label` unless the widget has one.
- A hidden member is drawn after the join, never in it, because daisyUI squares the first and last child of a join whatever they are; whether a member is hidden is read after it is drawn, since `Field("name", type="hidden")` makes it so. A group with no visible member and no button draws its hidden inputs alone, even when it holds text; a group that holds nothing draws nothing.
- A member draws no label of its own and is named by an `aria-label` holding its field's label; it takes `join-item` and, in place of `w-full`, `flex-1` as an input or `w-auto` as a select, unless a class of the developer's on it starts with `w-` (`FieldInput.member_widths`). Its help text and errors keep Django's ids `<id>_helptext` and `<id>_error`, so its input is described by its own alone (ADR 0005). On the page they are drawn one after another under the join, and do not say which member each belongs to (https://github.com/django-mvp/django-mvp-forms/issues/346).
- Text is drawn in `<span class="input join-item w-auto">`, so daisyUI frames it with the border, height and padding of the inputs beside it, with the size, colour and variant an input would take (`GroupText.classes`).
- Size, colour and variant reach each member as they reach any field, in FS-006's order; a `Choice` around the group is stated for its members, its buttons and its text alike, so it states only what each has. One size is not enforced. A member never takes a floating label (FS-010).
- `join`, `join-item` and `join-vertical` are daisyUI's, and `flex-1`, `w-auto` and `w-full` are named in `LAYOUT_UTILITIES` in `tests/test_pack/test_independence.py`, so a joined group draws on daisyUI's CDN install with no build step and no script.
- A formset drawn as a table applies no layout, so it draws no join (FS-007).

### The deprecated layout objects

- django-crispy-forms' `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons`, from `crispy_forms.bootstrap`, are deprecated (ADR 0065). `mvp_forms.layout` does not pass them through. Each time the pack draws one, `daisyui_field` finds it from the options its template passes (`retiring_decoration`) and calls `mvp_forms.deprecation.retiring_layout_object`, which raises a `DeprecationWarning` naming the replacement held in `mvp_forms.deprecation.RETIRING`: `Join("field", HTML("text"))`, `Join(HTML("before"), "field", HTML("after"))` or `Join("field", StrictButton("label"))`. The warning says the pack stops drawing them in the next minor version; they were deprecated in 0.8.0 and are still drawn in 0.12.0 (https://github.com/django-mvp/django-mvp-forms/issues/336).
- Attached text is drawn by `daisyui/layout/prepended_appended_text.html` as daisyUI's label inside an input: a wrapping `<label>` (a `<div>` for a Tom Select control) carrying the component class, size, colour, variant, width and error modifier (`FieldInput.attached_class`, `FieldInput.attached_tag`), each text a `<span class="label text-base-content">`, drawn as markup, and the input inside it with no class of the pack's (ADR 0026, ADR 0025). Only an input and a select have this markup; on any other widget and on a group the field is drawn undecorated.
- `FieldWithButtons` is drawn by `daisyui/layout/field_with_buttons.html`: `daisyui/field_body.html` wraps the input, carrying `join-item`, and the buttons django-crispy-forms already drew in one `<div class="join w-full …">` with the group's id, class and attributes. The buttons are used as drawn and never rendered again, so the pack adds no class to them; a size stated for the field by name reaches the input and not its buttons (ADR 0026).
- `input_size` and `active`, which django-crispy-forms passes, are read by no template.

### Where the demo shows it

- The demo project shows joined groups on its Joined groups page (Layout objects) and text or buttons attached to one field on its Attached text and buttons page (Modifiers), which also lists the deprecated layout objects and what replaces each (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Fields are joined by a layout object of the package's**, `Join`, because joining names several fields at once, in order, with a label of its own, which no django-crispy-forms layout object can mean without changing what it draws (ADR 0037).
- **A group has one label, and each member keeps its own name, help text and errors**, tied to its input by Django's ids, as a group of choices and the parts of a multi-widget field already are.
- **A member is drawn by django-crispy-forms' own `Field` through `render_field`**, and a button the same way, so recording, attributes, escaping and missing names stay django-crispy-forms'.
- **Only an input or a select can be a member, and anything else raises**, because a group whose member cannot be joined has no sensible drawing left.
- **A group holds buttons and text**, each drawn as an item of the join, so daisyUI's lead example of a join and a value written with a `±` can be drawn (ADR 0059, ADR 0064).
- **A group of one field is drawn as that field**, under a label for its input, and it replaces attached text and `FieldWithButtons`, which are deprecated and drawn with a warning until they are removed (ADR 0065).
- **An input member fills the group and a select member is as wide as its options**, rather than every member taking an equal share.
- **Sizes follow FS-006's order inside a group, and one size is not enforced.**
- **The group's label is escaped**, because only text django-crispy-forms documents as markup is drawn as markup (ADR 0025).

## Out of scope

- The field frame, its help text and errors, and the required marker: FS-001. Which widgets are drawn as an input or a select, and the parts of one multi-widget field drawn as one join: FS-002.
- Buttons drawn anywhere else, and `HTML` outside a group: FS-003. Layout objects that decorate one field otherwise (inline choices, uneditable, inline and multi-widget fields): FS-004.
- `FormChoices`, `Choice`, size, colour and variant, and what is refused and passed over: FS-006. Formsets: FS-007. Floating labels: FS-010.
- Tom Select controls, which can be members: FS-019. The legibility check: FS-026. Replacing one template: FS-027. The demo project and its pages: FS-028.
- Keeping layouts written for another template pack working (G10, rejected).

## Code

- `mvp_forms/layout.py` (`Join`, `Member`, `GroupButton`, `GroupText`, `InvalidMember`)
- `mvp_forms/deprecation.py` (`RETIRING`, `retiring_layout_object`)
- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`daisyui_field`, `retiring_decoration`; `FieldInput` with `member`, `is_member`, `can_join`, `member_widths`, `prepended`, `appended`, `join`, `is_joined`, `has_attached_text`, `attached_tag`, `attached_class`; `DrawnButton`, `daisyui_button`)
- Templates in `mvp_forms/templates/daisyui/`: `layout/join.html`, `layout/join_member.html`, `layout/join_text.html`, `field_messages.html`, `layout/prepended_appended_text.html`, `layout/field_with_buttons.html`, `field_body.html`
- Tests: `tests/test_pack/test_joined_groups.py`, `tests/test_layout.py` (`TestJoinMembers`, `TestJoinContents`, `TestJoinRender`, `TestJoinLabelText`), `tests/test_templatetags/test_daisyui.py` (`TestFieldInputMember`, `TestFieldInputJoin`), `tests/test_pack/test_attached_text.py`, `tests/test_pack/test_field_with_buttons.py`, `tests/test_pack/test_documented_examples.py` (`TestReadmeAttachedToOneField`), `tests/test_pack/test_independence.py` (the joined states)
- Demo: `demo/docs/crispy-forms/layout-objects/joined-groups.md`, `demo/docs/crispy-forms/modifiers/attached-text-and-buttons.md`; `demo/examples/layout_objects/joined_groups.py`, `joined_search.py`, `joined_text.py`; `demo/examples/modifiers/attached_text.py`, `field_with_buttons.py`
- README: "Joined groups", "Text or buttons attached to one field", "Attached text and a field with buttons, deprecated", and `InvalidMember` in "What is refused and what is passed over"
- `CONTEXT.md`: "Joined group", "Member"
- ADRs: `docs/adr/0025-text-a-developer-writes-in-a-layout-is-drawn-as-markup.md`, `0026-attached-text-and-joined-buttons.md`, `0037-fields-are-joined-by-a-layout-object-of-the-packs.md`, `0059-a-joined-group-holds-buttons-drawn-as-items-of-the-join.md`, `0064-a-joined-group-holds-text-drawn-as-an-item-of-the-join.md`, `0065-a-join-of-one-field-replaces-attached-text-and-field-with-buttons.md`
