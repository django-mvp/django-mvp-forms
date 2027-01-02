# FS-005: Tabs, accordion, modal and alert

**Serves**: G2 (Every layout object django-crispy-forms ships can be used, including tabs, accordion, modal, alert and prepended or appended text), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G6 (The pack works in any daisyUI project, with or without django-mvp)

A developer with a long form puts parts of it behind tabs or in an accordion, holds part of it in a modal until it is asked for, and places a notice among the fields. They use the six layout objects django-crispy-forms ships for this, `TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal` and `Alert`, with the arguments it documents, and the pack draws each with daisyUI's own tabs, collapse, modal and alert. A person filling in the form moves between tabs and opens groups without leaving the page. When a submitted form comes back with a mistake in a field inside a tab, an accordion group or a modal, that tab, group or modal is already open, so nobody submits a form and sees nothing wrong, and every tab and group holding a mistake carries a mark, so a person sees all of them at once. An alert can be dismissed unless the developer says otherwise. All of it works on a page that loads daisyUI the way its CDN install documents and nothing else from the host project's side, with no script file, and none of it changes what the form submits. The fields inside these objects are drawn by the field frame (FS-001), and the objects that arrange them by FS-003; this feature says only where the fields end up.

## User stories

### US-1 — A developer groups parts of a form behind tabs — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

An account form puts the name fields in one tab and the contact fields in another, with `TabHolder(Tab("Name", "first_name", "last_name"), Tab("Contact", "email"))`.

**Acceptance scenarios**

1. **Given** a layout with a `TabHolder` of several `Tab`s, each naming fields, **When** the form is drawn, **Then** it is drawn with daisyUI's tabs: one `tabs` element holding, for each `Tab`, a `tab` radio named for assistive technology by the tab's name, followed directly by its `tab-content` element holding that tab's fields and layout objects.
2. **Given** a form with no field errors, **When** it is drawn, **Then** exactly one tab is open, the first, also when the developer gave the first `Tab` `active=True` or `active=False`.
3. **Given** a submitted form with errors in fields in the second and third tabs, **When** it is drawn again, **Then** the second tab is open and the field's error is drawn inside it.
4. **Given** a submitted form whose error is on a field nested in a row, a fieldset or an accordion inside a tab, or on a hidden field the tab holds, **When** it is drawn again, **Then** that tab is open.
5. **Given** a submitted form whose only error belongs to the form as a whole, **When** it is drawn again, **Then** the first tab is open, as with no error.
6. **Given** a `TabHolder` inside a `Tab`, **When** the form is drawn, **Then** each holder has exactly one open tab, and the inner holder's open tab does not stand in for the outer holder's.
7. **Given** two holders in one form, a holder in each of two forms drawn from one form class, or a holder inside a tab, **When** the page is drawn, **Then** the radios of each holder share a group name that no other holder's radios have.
8. **Given** a form laid out with tabs, **When** it is drawn, **Then** every tab's radio carries `form=""`, so it belongs to no form, and the controls that belong to the form are its own fields.
9. **Given** a `TabHolder` and a `Tab` given a `css_id`, a `css_class` and other attributes, **When** the form is drawn, **Then** the holder's are on the `tabs` element and the tab's on its `tab-content` element, and `tab-pane` and `active`, which django-crispy-forms writes for other template packs, are not drawn.
10. **Given** a holder of a single tab, a tab whose name holds markup, and a tab whose name is lazily translated, **When** the form is drawn, **Then** the single tab is open, the markup is escaped and the name is drawn in the active language.
11. **Given** a `Div` inside a `Tab`, **When** the form is drawn, **Then** it is drawn as a plain `<div>` and not as another tab.

### US-2 — A person moves between tabs and finds the tab holding a mistake already open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form laid out with tabs, **When** a person picks a tab with the pointer, **Then** that tab's fields are shown and the other tabs' fields are hidden, without the page being left or reloaded.
2. **Given** a form laid out with tabs, **When** a person uses the keyboard, **Then** the Tab key reaches the tabs and the arrow keys move between them.
3. **Given** a person who submitted the form with a mistake in a field in a tab they were not looking at, **When** the form comes back, **Then** that tab is already open and the error is in view.
4. **Given** two tab holders on one page, in one form or in two, **When** a person changes tab in one, **Then** the open tab in the other does not change.
5. **Given** a form laid out with tabs, **When** a person submits it, **Then** the fields in every tab are sent, open or not, and the tabs themselves add nothing to what is sent.

### US-3 — A developer groups parts of a form in an accordion — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A profile form puts the name fields in one group and the contact fields in another, with `Accordion(AccordionGroup("Name", …), AccordionGroup("Contact", …, active=True))`.

**Acceptance scenarios**

1. **Given** a layout with an `Accordion` of several `AccordionGroup`s, **When** the form is drawn, **Then** one element stacks the groups in layout order, each a daisyUI `collapse` drawn as a `<details>` holding a `<summary class="collapse-title">` with the group's name and a `collapse-content` element with the group's fields and layout objects.
2. **Given** a form with no field errors, **When** it is drawn, **Then** the first group is open unless the developer gave it `active=False`, and a later group the developer gave `active=True` is open as well.
3. **Given** a submitted form with errors in fields in two groups, **When** it is drawn again, **Then** the first of those groups in layout order is open, with the field's error drawn inside it.
4. **Given** a submitted form whose only error belongs to the form as a whole, **When** it is drawn again, **Then** the first group is open, as with no error.
5. **Given** a submitted form with an error on a hidden field a group holds, **When** it is drawn again, **Then** that group is open.
6. **Given** an `Accordion` inside a `Tab`, with an error in a field inside one of its groups, **When** the form is drawn again, **Then** both the tab and the group are open.
7. **Given** two accordions on one page, **When** the page is drawn, **Then** each is drawn with its own id, an accordion given no id carries the one django-crispy-forms made for it, and no group carries a `name`.
8. **Given** an `Accordion` and an `AccordionGroup` given a `css_id`, a `css_class` and other attributes, **When** the form is drawn, **Then** the accordion's are on its element and the group's on its `<details>`.
9. **Given** an accordion of a single group, a group whose name holds markup, a group whose name is lazily translated, a group holding only an `HTML` object, and a `Div` inside a group, **When** the form is drawn, **Then** the single group is open, the markup is escaped, the name is drawn in the active language, the `HTML`-only group is drawn, and the `Div` is a plain `<div>`.
10. **Given** a form laid out with an accordion, **When** it is drawn, **Then** the accordion draws no input or button of its own, and the controls in the form are its own fields.

### US-4 — A person opens accordion groups and finds the group holding a mistake already open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form laid out with an accordion, **When** a person activates a group's heading with the pointer or the keyboard, **Then** the group opens, or closes if it was open, and no other group changes.
2. **Given** a person who submitted the form with a mistake in a field in a group that would otherwise be closed, **When** the form comes back, **Then** that group is already open and the error is in view.
3. **Given** two accordions on one page, **When** a person opens a group in one, **Then** the groups of the other do not change.
4. **Given** a form laid out with an accordion, **When** a person submits it, **Then** the fields in every group are sent, open or not, and the accordion adds nothing to what is sent.

### US-5 — A developer shows part of a form in a modal — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A profile form keeps the name fields out of the way in `Modal("first_name", "last_name", css_id="name-modal", title="Your name", title_id="name-modal-title")`, opened from a button of the page's own.

**Acceptance scenarios**

1. **Given** a layout with a `Modal` holding fields, **When** the form is drawn, **Then** it is a closed `<dialog class="modal">` carrying the `css_id` given, holding a `modal-box` with the title, the fields and one close button, and it is where the layout puts it, inside the form element.
2. **Given** a `Modal` with a `title`, a `title_id` and a `title_class`, **When** the form is drawn, **Then** the title is an `<h3>` with the id `<title_id>-label` and the `title_class`, the dialog's `aria-labelledby` names that id, and markup in the title is escaped.
3. **Given** a drawn modal, **When** the page is read, **Then** the pack has drawn nothing that opens it and nothing outside the dialog refers to its id.
4. **Given** a drawn modal, **When** its close button is examined, **Then** it is a `<button type="button">`, the one button in the dialog, and not a submit button.
5. **Given** a submitted form with an error in a field inside the modal, including one inside a `Tab` or an `AccordionGroup` in the modal, **When** it is drawn again, **Then** the dialog is drawn with `open` and `autofocus`, the field's error is inside it, and the tab and the group that hold the error are open too.
6. **Given** a submitted form whose only error is in a field outside the modal, a modal holding only an `HTML` object, or a valid field whose value is the text `aria-invalid="true"`, **When** it is drawn again, **Then** the modal is closed and does not carry `autofocus`.
7. **Given** a helper whose `form_show_errors` is off, **When** a form with an error in a field inside the modal is drawn again, **Then** the modal is still drawn open.
8. **Given** two modals with ids of their own, one holding a field with an error, **When** the form is drawn again, **Then** both are drawn and only the one holding the error is open.
9. **Given** a `Modal` given a `css_class` and other attributes, and a `Modal` given no id, **When** the form is drawn, **Then** the class and attributes are on the `<dialog>`, and the one with no id carries `modal_id`, the id django-crispy-forms gives it.
10. **Given** a `Div` inside a `Modal`, **When** the form is drawn, **Then** it is drawn as a plain `<div>`.

### US-6 — A person fills in fields in a modal and closes it — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a modal on a page, **When** a control of the host project targets its id in one of the ways daisyUI documents, such as calling `showModal()` on it, **Then** the modal opens above the page, the Escape key closes it and focus returns to the control.
2. **Given** an open modal, **When** a person closes it with its close button, **Then** the form is not submitted and what they typed in its fields is kept.
3. **Given** a form with fields inside a modal, **When** a person submits it, **Then** those fields are sent with the rest of the form, whether the modal is open or closed.
4. **Given** a person who submitted the form with a mistake in a field inside the modal, **When** the form comes back, **Then** the modal is already open with the error in view and the keyboard starts inside it.
5. **Given** a modal drawn open because of an error, **When** a person uses its close button, **Then** it closes as it would if they had opened it themselves.
6. **Given** a modal with a title, **When** a person using assistive technology reaches it, **Then** the title is announced as the modal's name.

### US-7 — A developer places a notice in a layout — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A form warns before a risky section with `Alert("<strong>Check the spelling.</strong> Names are printed as written.", css_class="alert-warning")`.

**Acceptance scenarios**

1. **Given** a layout with an `Alert` between two other layout objects, **When** the form is drawn, **Then** a `<div role="alert" class="alert">` holding the content in a `<span>` is drawn in that place, and it is drawn again when the form is bound.
2. **Given** an alert whose content the developer wrote with markup in it, **When** the form is drawn, **Then** the markup is drawn as markup.
3. **Given** an alert the developer left dismissible, which is django-crispy-forms' default, **When** the form is drawn, **Then** it holds one `<button type="button">`, named by an `aria-label` holding the translated "Dismiss", and no submit button.
4. **Given** an alert drawn with `dismiss=False`, **When** the form is drawn, **Then** it holds no button.
5. **Given** two dismissible alerts in one form, **When** the form is drawn, **Then** each holds its own dismiss button.
6. **Given** an alert given a `css_class`, such as one of daisyUI's alert modifiers, a `css_id` and other attributes, **When** the form is drawn, **Then** all of them are on the alert, the developer's classes after `alert`; an alert given no id is drawn without one.
7. **Given** an alert drawn with `block=True`, or given a class name django-crispy-forms writes for another template pack, **When** the form is drawn, **Then** it is drawn without raising and neither `alert-block` nor that class is drawn.
8. **Given** a form with an alert in its layout, **When** it is drawn, **Then** the alert adds nothing the form would submit.

### US-8 — A person reads and dismisses a notice — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** an alert in a form, **When** a person using assistive technology reaches it, **Then** it is treated as a notice.
2. **Given** a dismissible alert, **When** a person using assistive technology reaches its dismiss button, **Then** the button is announced by its name.
3. **Given** a dismissible alert, **When** a person uses its dismiss button, **Then** the alert leaves the page, the form is not submitted, the page is not reloaded and what they typed is kept.
4. **Given** an alert a person dismissed, **When** the page is reloaded or the form is drawn again after a submit, **Then** the alert is back.

### US-9 — A person sees every tab and group that holds an error — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A person submits a long form laid out with tabs or an accordion, with mistakes in fields in more than one tab or group. When it comes back, the first of them is open, and every tab and group heading holding a mistake carries a mark, by sight and for a screen reader.

**Acceptance scenarios**

1. **Given** a submitted form with errors in fields in the second and third tabs, **When** it is drawn again, **Then** both tabs carry daisyUI's error status, the second tab is open, and the first tab carries no mark.
2. **Given** a submitted form with errors in fields in two accordion groups, **When** it is drawn again, **Then** both group headings carry daisyUI's error status, open or closed, and no other group does.
3. **Given** a marked tab or group, **When** assistive technology reaches its tab or heading, **Then** it announces the name the developer gave and that it contains a field with an error.
4. **Given** a field with an error inside an accordion group inside a tab, or inside a tab holder inside a tab, **When** the form is drawn again, **Then** the outer tab and the inner tab or group are both marked.
5. **Given** a form with no field errors, whether unbound, valid, or with only an error that belongs to the form as a whole, **When** it is drawn, **Then** no tab or group is marked.
6. **Given** a submitted form whose only field error is on a hidden field, **When** it is drawn again, **Then** no tab or group is marked, because that error is shown above the form and not inside the tab or group.
7. **Given** a form whose helper does not show errors, **When** it comes back with a field error in a tab or group, **Then** that tab or group is still marked, as the field itself still reports that it is invalid.

### US-10 — A developer states a size that reaches the buttons a container draws for itself — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A form states `FormChoices(size="sm")`, and the close button of the modal in it is as small as its Save button.

**Acceptance scenarios**

1. **Given** a form that states a size, **When** it is drawn, **Then** the close button of each `Modal` and the dismiss button of each `Alert` in it take that size.
2. **Given** a form that states no size, **When** it is drawn, **Then** the close button carries no size and the dismiss button carries `btn-sm`.
3. **Given** a `Choice` around a `Modal` or an `Alert` that states a size, **When** the form is drawn, **Then** that size wins over the form's.
4. **Given** a `Choice` around a `Modal` or an `Alert` that states no size, **When** the form is drawn, **Then** the button takes the form's size. **Given** a `Choice` that states `size=None`, **When** the form is drawn, **Then** the button is drawn as with nothing stated: no size on the close button, `btn-sm` on the dismiss button.
5. **Given** a `Choice` around one modal, **When** a form with two modals is drawn, **Then** the other modal's close button does not take its size.
6. **Given** a form that states `button_color` and `button_variant`, or a `Choice` around the container that states a colour, a variant or a drawing for fields, **When** it is drawn, **Then** neither button takes them, and the `Choice` is not checked against them.
7. **Given** a field whose value a person typed holds the text the modal's close button carries while it waits for its size, **When** the form is drawn, **Then** that value is drawn as typed and never taken for a waiting button.
8. **Given** a formset whose forms each hold a modal, **When** it is drawn, **Then** each form's modal takes its own form's size.

## Behaviour

### Tabs

- `TabHolder` is drawn by `daisyui/layout/tab.html`: a `<div class="tabs tabs-border">` carrying the holder's `css_id`, `css_class` and attributes, around the drawn tabs passed through the filter `daisyui_tab_group`.
- django-crispy-forms draws each `Tab` as a `Div`, through `daisyui/layout/div.html`, which hands it to `daisyui/layout/tab-pane.html` when it has a `link_template`, as only a `Tab` does. The pane is a radio, `<input type="radio" class="tab text-base-content" form="" aria-label="<name>">`, checked when the tab is active, followed directly by `<div class="tab-content mt-4">` holding the tab's fields, with the tab's `css_id`, `css_class` (through `daisyui_classes`) and attributes. daisyUI shows a tab's content with `.tab:checked + .tab-content`, so the radio sits directly before its content (ADR 0015). `daisyui/layout/tab-link.html`, which django-crispy-forms draws for each tab, draws nothing.
- The pane writes a placeholder group name, `TAB_GROUP_PLACEHOLDER`. `daisyui_tab_group` replaces it with the group name the `TabHolder` drew for itself, built from the form's prefix and a number counted over the drawing (`scoped_id`), so each holder's radios are one group and no other holder's, and a row added by cloning a formset's empty form gets a group of its own once its prefix is replaced; an inner holder has been through the filter before the outer one. When none of the holder's radios is checked, which django-crispy-forms leaves so when the first `Tab` was given `active=` and no tab holds an error, the filter checks the first (ADR 0015). The same form drawn twice gives the same markup.
- Which tab is open is decided by django-crispy-forms: `TabHolder.render` resets every tab, then marks active the first tab holding a field named in `form.errors`, at any depth, hidden fields included, or else the first. A form-wide error moves nothing. A `Tab` takes its id from its name unless given one, and its name is escaped. A `Tab` is drawn only inside a `TabHolder`; on its own it has no group and no tab is open (README).
- The radio's `form=""` gives it no form owner, so the browser leaves it out of what the form submits; radios with no owner still group by name within the page (ADR 0014). The radios are the browser's own controls, so the Tab key reaches them and the arrow keys move between them with no script.

### Accordion

- `Accordion` is drawn by `daisyui/accordion.html`: a `<div class="flex flex-col gap-2">` with the accordion's id, which django-crispy-forms makes when none is given, its `css_class` and attributes, around its groups.
- Each `AccordionGroup` is drawn by `daisyui/accordion-group.html`: `<details class="collapse collapse-arrow bg-base-200">`, with the group's `css_id`, `css_class` and attributes, drawn with `open` when django-crispy-forms marks the group active, holding `<summary class="collapse-title">` with the escaped name and `<div class="collapse-content">` with its fields. `<details>` and `<summary>` are the browser's own disclosure, so the keyboard and assistive technology work with no script.
- The groups share no `name`, so each opens and closes on its own: with a shared name the browser keeps only the first open group of the set, and django-crispy-forms can mark two groups active, one the developer chose and the one holding an error (ADR 0014).
- Which groups are open is decided by django-crispy-forms: `Accordion.render` does not reset its groups, so a group given `active=True` stays open and a first group given `active=False` stays closed; with a field error, the first group holding a field named in `form.errors`, hidden fields included, is marked active as well.

### Modal

- `Modal` is drawn by `daisyui/layout/modal.html`: `<dialog class="modal">` with the `css_id` (`modal_id` when none is given), the `css_class` and the attributes django-crispy-forms writes into `flat_attrs`, which include `role="dialog"`, `tabindex="-1"` and `aria-labelledby="<title_id>-label"`. Inside, a `modal-box` holds `<h3 id="<title_id>-label">` with the escaped title and the `title_class`, the fields, and a `modal-action` holding the close button, `<button type="button">` with the translated text "Close" and the class `btn daisyui-size`, carrying `command="close"` and `commandfor` naming its dialog, which closes the dialog with no script. After the dialog the template links `mvp_forms/dismiss.js`, which closes it in a browser without the `command` attribute.
- The template draws the dialog with `open` and `autofocus` when the form has an error in a visible field the modal holds, whether or not error messages are drawn. `{% daisyui_in_error %}` asks the form: the pack's `Modal` knows it from the form it is drawn in, and django-crispy-forms' own `Modal`, whose template gets no form, asks the form whose fields `{% daisyui_field %}` drew last, which are its own (ADR 0085). A value a person typed cannot open it. An error on a hidden field alone does not open the modal. `open` is used rather than daisyUI's `modal-open`, which holds a modal open until the class is removed (ADR 0016).
- A dialog shown by `open` is not modal to the browser: the Escape key does not close it and the page behind it stays reachable. `autofocus` puts the keyboard inside it without a script, and its close button closes it. A dialog the host project opened with `showModal()` is modal: Escape closes it and focus returns to the control that opened it (ADR 0016, README).
- The pack draws nothing that opens a modal. The host project opens it by its id in any way daisyUI documents; the README's example is a button outside the dialog that calls `showModal()`, or, under a strict Content Security Policy, `commandfor` with `command="show-modal"`. The modal holds no submit button. Two modals need two `css_id` values and two `title_id` values, which the developer supplies; the README says so.

### Alert

- `Alert` is drawn by `daisyui/layout/alert.html`: `<div role="alert">` with the `css_id`, the attributes and the class string django-crispy-forms wrote (`alert`, `alert-block` when `block=True`, then the developer's `css_class`) passed through `daisyui_classes`, which drops `alert-block`. Its content is drawn in a `<span>` as written, markup included, and it is not rendered as a template, so a context value in it is not filled in. The README says the content is trusted and that anything a person typed must be escaped before it is put there.
- Colour is a daisyUI modifier in `css_class`, such as `alert-warning`; the pack offers no colour for an alert from Python.
- With `dismiss` true, django-crispy-forms' default, the alert holds a `<button type="button">` with `aria-label` the translated "Dismiss", showing ✕ and marked `data-mvp-dismiss`, which `mvp_forms/dismiss.js`, linked after the alert, removes from the page. Removing it, not hiding it, means no class has to win against the alert's own `display`. A dismissal is not remembered: the alert is drawn again with the page.
- The dismiss button carries Tailwind's `ms-auto`, so it sits at the end of the alert, right under left-to-right text and left under right-to-left, because daisyUI's alert has no class that places a child there (ADR 0052).

### Marking a tab or group that holds an error

- A tab or group holds an error when the form has an error in a field it holds, the test the modal uses (ADR 0085). It sees fields at any depth, it still sees an error the helper does not show, and it does not see an error on a hidden field or a form-wide error, which are drawn above the form (FS-001, FS-002). The mark is part of the default drawing, with no setting, and it does not change which tab or group opens (ADR 0059).
- The visible mark is daisyUI's `status status-error` dot as the `indicator-item` of an `indicator`, `aria-hidden`. In a tab, the `indicator` is an empty element after the tab's `tab-content`, which daisyUI places in the row of tabs right after the tab it belongs to. In a group, the `indicator` wraps the name inside the `<summary>`.
- What assistive technology hears is a `hidden` element holding the translated text "Contains a field with an error", with the id `<css_id>-error`, which the tab's radio or the group's `<summary>` names with `aria-describedby`. In a group it is drawn just before the `<details>`, because a closed `<details>` hides everything but its `<summary>` and a browser then reads no description from inside it (ADR 0059).
- Under some of daisyUI's themes the dot falls short of 3 to 1 against the page or a group's `base-200`. It is measured by the legibility check and listed in the README's known exceptions (FS-026).

### A container's own button

- The close button of a `Modal` and the dismiss button of an `Alert` take the size stated for the form, and the size of a `Choice` around the container wins over it. They take no colour and no variant: `button_color`, `button_variant` and a `Choice`'s colour and variant pass them by, and a `Choice` around the container is never checked against them (ADR 0039). How a size is stated, and the names it may take, are FS-006's.
- The alert reads the size from its context with `{% daisyui_button_size "btn-sm" %}`, so it carries `btn-sm` when no size is stated, and `None` in a `Choice` gives it `btn-sm` again.
- django-crispy-forms draws a `Modal` with no context, so its close button is drawn with `class="btn daisyui-size"`, `SIZE_PLACEHOLDER` in `mvp_forms/modifiers.py`. A `Choice` that states a size replaces it in what it holds, and `{% daisyui_sized form.form_html %}` in `daisyui/display_form.html` replaces what is left with the form's size, or removes the placeholder when none is stated, both through `write_size`. The whole class attribute is replaced, quotes included, so an escaped value a person typed never matches. A replacement for `daisyui/display_form.html` that skips the tag leaves `daisyui-size` on the button, where it does nothing (README).

### Shared by all four

- Each of the six objects comes from django-crispy-forms' `crispy_forms.bootstrap` and is passed through unchanged by `mvp_forms.layout`, which the README tells a developer to import them from (ADR 0008). An argument with no daisyUI counterpart, such as the alert's `block`, is accepted and changes nothing, and the class names django-crispy-forms writes for other template packs (`tab-pane`, `active`, `alert-block`) are dropped by `daisyui_classes` (ADR 0010).
- The six hold any field or layout object the pack draws and nest in one another: a field with an error inside a group inside a tab inside a modal opens all three. A formset inside a tab or group is drawn as any formset is (FS-007).
- Tabs and the accordion use no script at all. The alert's dismiss button, and the modal's close button in a browser without the `command` attribute, are driven by `mvp_forms/dismiss.js`, which the template links itself, because neither HTML nor daisyUI has another way to do either job in every browser daisyUI supports (ADR 0014, ADR 0084). No template writes an inline handler, so both work under a Content Security Policy of `script-src 'self'`. The script listens on the document and acts once however often a page includes it.
- Every control these objects draw is a radio with no form owner, a `<summary>`, or a `type="button"` button, so none joins the form's data and none submits it (ADR 0014).
- Every class these templates write is daisyUI's own, or a Tailwind layout utility named in `LAYOUT_UTILITIES` in `tests/test_pack/test_independence.py`: `flex`, `flex-col` and `gap-2` on the accordion, `mt-4` on a tab's content and `ms-auto` on the dismiss button. So the four draw on a page loading daisyUI's CDN build and Tailwind's browser build, with no build step (FS-001).
- The pack supplies three strings here, "Close", "Dismiss" and "Contains a field with an error", in the package's message catalogue (FS-001).
- A browser will not submit a form whose empty required input sits in a tab, group or modal that is not open. The README tells a developer to set `self.helper.attrs = {"novalidate": True}` so that the server answers and opens the one holding the error.
- The demo project shows this feature on its Tabs, Accordion, Modal and Alert pages in its Layout objects group, and the Tabs page holds a form that arrives with errors in two tabs and two groups (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Layouts use django-crispy-forms' own six classes**, passed through `mvp_forms.layout`, so a layout written from its documentation draws unchanged; the pack adds no class of its own for these (ADR 0008).
- **Which tab or group opens is django-crispy-forms' rule**, the first one holding an error, and the pack draws the state it is handed; its one rule of its own for tabs opens the first when the library opens none (ADR 0015).
- **A modal holding an invalid field is drawn open**, because a closed modal hides an error as completely as a closed tab; django-crispy-forms has no rule for it, so the pack asks the form (ADR 0016, ADR 0085).
- **daisyUI alone is enough, and nothing submitted changes**: tabs are radios with no form owner, a group is a `<details>`, a modal is a `<dialog>`, and a script of the package's, linked by the template, is used only where no script-free mechanism exists (ADR 0014, ADR 0084).
- **A tab's radio is drawn with its pane, and the holder names the group** from the form's prefix and a count over the drawing, so two forms drawn from one class never share a group (ADR 0015).
- **Accordion groups share no name**, so the group holding an error is never closed by the browser to keep another open (ADR 0014).
- **The pack draws no control that opens a modal**; the control usually sits where the layout does not reach.
- **A dismissed alert is not remembered, and alert content is trusted**, as django-crispy-forms documents.
- **Every tab and group holding an error is marked**, by default, with a status dot and a hidden description, so a person sees every place to fix at once (ADR 0081).
- **A button a container draws for itself takes the form's size alone**, never a colour or variant, because nobody placed it (ADR 0039).
- **An alert's dismiss button sits at the end, by one Tailwind utility**, because daisyUI's alert has no class for it (ADR 0052).

## Out of scope

- The field frame drawn inside these objects (label, help text, errors, ARIA), the form element, form-wide errors and hidden fields' errors drawn above the form, the package's message catalogue and its Tailwind source file: FS-001. Django's own fields, hidden fields among them: FS-002.
- Fieldsets, rows, columns, a plain `Div`, buttons, `HTML` and form text, and the collapsible fieldset's own error mark: FS-003. Layout objects that decorate one field: FS-004.
- Stating a size, colour or variant from Python, `Choice` and `FormChoices`: FS-006. This feature says only which of them a container's own button takes.
- Formsets, inside a tab or group or not: FS-007. The toolbar dropdown's panel and its script: FS-020.
- The legibility check that measures the error dot, and the README's known exceptions: FS-026. Replacing one template, and the template list: FS-027. The demo project and its pages: FS-028.
- Remembering a dismissed alert, which needs storage this package does not have.
- A modal that wraps a whole form, fetched and submitted in place, and forms split into steps with a tab per step: form views and page templates, which belong to django-mvp.

## Code

- `mvp_forms/layout.py` (`TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal` and `Alert`, passed through from `crispy_forms.bootstrap`)
- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`daisyui_tab_group`, `TAB_GROUP_PLACEHOLDER`, `daisyui_classes`, `UPSTREAM_ONLY_CLASSES`, `daisyui_button_size`, `daisyui_sized`); `mvp_forms/modifiers.py` (`SIZE_PLACEHOLDER`, `write_size`)
- Templates in `mvp_forms/templates/daisyui/`: `layout/tab.html`, `layout/tab-link.html`, `layout/tab-pane.html`, `layout/div.html` (which hands a `Tab` to its pane), `accordion.html`, `accordion-group.html`, `layout/modal.html`, `layout/alert.html`, and `display_form.html` (which writes the form's size on a modal's close button)
- `mvp_forms/static/mvp_forms/dismiss.js`
- `mvp_forms/locale/en/LC_MESSAGES/django.po` ("Close", "Dismiss", "Contains a field with an error")
- Tests: `tests/test_pack/test_tabs.py`, `tests/test_pack/test_accordion.py`, `tests/test_pack/test_modal.py`, `tests/test_pack/test_alert.py`, `tests/test_pack/test_documented_examples.py` (`TestDocumentedExamples`), `tests/test_pack/test_independence.py` (`LAYOUT_UTILITIES`), and the legibility check in `tools/legibility/`, which reads the alert's dismiss button, the accordion's arrow and the error dot
- Demo: `demo/docs/crispy-forms/layout-objects/tabs.md`, `accordion.md`, `modal.md` and `alert.md`; `demo/examples/layout_objects/` (`tabs.py`, `marked_errors.py`, `accordion.py`, `modal.py`, `alert.py`); `demo/templates/demo/examples/modal_form.html`
- README: "Layout objects" (the passages on tabs, the accordion, the modal and the alert, and on the scripts under a Content Security Policy), "Size, colour and variant" and "Buttons" (the two buttons a container draws for itself), and "Replacing one template" (`daisyui_button_size`, `daisyui_sized`, and the rows for these templates)
- ADRs: `docs/adr/0014-interactive-layout-objects-need-only-daisyui.md`, `0015-a-tabs-radio-is-drawn-with-its-pane.md`, `0016-a-modal-holding-an-invalid-field-is-drawn-open.md`, `0039-a-containers-own-button-takes-the-forms-size-alone.md`, `0041-a-policy-that-forbids-inline-handlers-is-the-host-projects-to-open.md`, `0052-an-alerts-dismiss-button-sits-at-the-end.md`, `0081-every-tab-and-group-holding-an-error-is-marked.md`, `0084-the-pack-writes-no-inline-handler.md`
