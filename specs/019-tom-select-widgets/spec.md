# FS-019: Tom Select controls for choice fields

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches)

A developer puts a [Tom Select](https://tom-select.js.org/) control on an ordinary Django choice field by naming a widget: `TomSelect` for one value and `TomSelectMultiple` for several, from `mvp_forms.widgets`, in place of Django's `Select` and `SelectMultiple`. The widget draws Django's own select, holding every choice of the field as an option, so the options come with the form and no view, URL or django-tomselect answers for them. It writes the settings stated from Python as JSON in `data-tom-select`: a placeholder, a clear button, and for the multiple widget a remove button on each chosen value, the largest number of values, and a counted control that shows "3 selected" in place of a tag for each value. `open_list` keeps the list of options shown under the box. The pack draws the select as any select, with the form's or the field's size, colour, variant and error state. The widget's media brings everything else: a copy of Tom Select the package ships, Tom Select's stylesheet, `mvp_forms/tomselect.css`, which draws every Tom Select control as a daisyUI select, and `mvp_forms/tomselect.js`, which starts a control on each marked select, on the page as it loads and on each select added later (a formset row, a form htmx swaps in), destroys the control of a select that leaves the page, and sends `mvp-forms:tomselect` with the Tom Select instance so a developer can set what needs JavaScript. The field cleans and validates exactly as it does with a stock select, and a page without Tom Select keeps stock selects that work.

## User stories

### US-1 — A developer gives a multiple choice field a Tom Select control — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

The topics of an article: `topics = forms.MultipleChoiceField(choices=TOPICS, widget=TomSelectMultiple)`.

**Acceptance scenarios**

1. **Given** a `MultipleChoiceField` using `TomSelectMultiple`, **When** its form is drawn, **Then** the page holds a multiple select with every choice of the field as an option, drawn as the pack draws any select, and carrying `data-tom-select`.
2. **Given** a page that loads the form's media, **When** it has loaded, **Then** the select is a Tom Select control whose options are the ones written in the page, and no request is made for them.
3. **Given** a `MultipleChoiceField`, a `TypedMultipleChoiceField` or a `ModelMultipleChoiceField` using the widget, **When** its form is posted, **Then** the field cleans the values to what it would have cleaned from a stock `SelectMultiple`, and refuses a value that is not among its choices as it always did.
4. **Given** a form with initial values, or a submitted form drawn again, **When** it is drawn, **Then** those values are chosen in the select, and the control holds them once it starts.
5. **Given** a size, colour or variant stated for the form or for the field, **When** the form is drawn, **Then** the select takes it as a stock select does.
6. **Given** a submitted form whose field has an error, **When** it is drawn again, **Then** the select carries daisyUI's `select-error` and is described by its error, as a stock select is.
7. **Given** a disabled field, **When** its form is drawn, **Then** the select is disabled, and the control shows its values and cannot be changed.
8. **Given** a widget with `attrs` of the developer's own, **When** the form is drawn, **Then** they are on the select beside `data-tom-select`, as they would be on a stock select.
9. **Given** a subclass of the widget, **When** its form is drawn, **Then** it is drawn and started as its parent is.
10. **Given** a form drawn with `{{ form|crispy }}`, `{% crispy form %}`, `{{ field|as_crispy_field }}` or Django's own form rendering, **When** it is drawn, **Then** the select holds every choice and carries the same `data-tom-select`; under Django's own rendering the classes are the developer's, so the control is in Tom Select's own look.

### US-2 — A person picks several values from a list they can search — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a multiple control on a page, **When** a person types part of an option's label, **Then** the options that match are offered, and every option of the field can be found this way, however many there are.
2. **Given** such a control, **When** a person picks two options and submits the form, **Then** the form sends both values under the field's name.
3. **Given** an option whose label holds a quote, an angle bracket or an ampersand, **When** it is listed in the dropdown or shown as chosen, **Then** it is shown as text and is never read as markup.
4. **Given** a control on a page, **When** a person activates the field's label, **Then** focus moves to the input the control takes focus with, which the label names and which is described by the field's help text and errors.

### US-3 — A developer gives a single choice field the same control — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A section that may be left empty: `section = forms.ChoiceField(choices=[("", "No section"), ("earth", "Earth")], required=False, widget=TomSelect)`.

**Acceptance scenarios**

1. **Given** a `ChoiceField` using `TomSelect`, **When** its form is drawn, **Then** the page holds a select with every choice of the field as an option, the empty choice included, drawn as the pack draws any select, and carrying `data-tom-select`.
2. **Given** a `ChoiceField`, a `TypedChoiceField` or a `ModelChoiceField` using the widget, **When** its form is posted, **Then** the field cleans the value to what it would have cleaned from a stock `Select`: an optional `ModelChoiceField` cleans the empty entry to `None`, a required field refuses it, and a value not among the choices is refused.
3. **Given** a form with an initial value, **When** it is drawn, **Then** that value is chosen in the select.
4. **Given** a field using `TomSelect` with a size, colour or variant stated, in error, or disabled, **When** its form is drawn, **Then** the select is drawn as a stock select in that state is.
5. **Given** a form with a `TomSelect` field and a `TomSelectMultiple` field, **When** it is drawn, **Then** each field has its own select and both name the same media once.

### US-4 — A person picks one value — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a single control on a page that loads the form's media, **When** a person picks an option and submits the form, **Then** the form sends that one value.
2. **Given** a control holding a value, **When** a person picks another option, **Then** the new value takes the place of the old one.
3. **Given** an optional field with an empty choice, whose control holds a value, **When** a person focuses the control and presses Backspace, **Then** the control holds no value and the form sends an empty entry for the field.

### US-5 — A developer states the control's settings from Python — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`TomSelectMultiple(placeholder=_("Pick up to three topics"), clear_button=True, remove_button=True, max_items=3)` and `TomSelect(placeholder=_("Pick a section"), clear_button=True)`.

**Acceptance scenarios**

1. **Given** a widget given a placeholder, a clear button, and on the multiple widget a remove button and a largest number of values, **When** its form is drawn, **Then** `data-tom-select` holds them under Tom Select's own names: `placeholder`, `maxItems`, and a `plugins` list holding `clear_button` and `remove_button`.
2. **Given** a widget with none of these stated, or with `clear_button=False`, **When** its form is drawn, **Then** nothing is written for them, `data-tom-select` holds `{}` when no setting is stated, and Tom Select's own defaults apply.
3. **Given** a placeholder that is a lazy translation, **When** the form is drawn, **Then** it is written in the language active when the form is drawn.
4. **Given** a placeholder that is not text or is empty, a `clear_button` or `remove_button` that is not `True` or `False`, or a `max_items` that is a boolean, is not a whole number or is below one, **When** the form class is defined, **Then** a `ValueError` is raised whose message names the setting.
5. **Given** `TomSelect` given a setting only `TomSelectMultiple` has, **When** the form class is defined, **Then** Python raises its own `TypeError`, which names the setting.
6. **Given** `max_items=1`, **When** the form is posted, **Then** the field still receives a list.
7. **Given** a form drawn through `{{ form|crispy }}`, `{% crispy form %}` or `{{ field|as_crispy_field }}`, or the empty form of a formset, **When** it is drawn, **Then** each field carries its own settings.

### US-6 — A person uses the control's placeholder, buttons and limit — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a widget with a placeholder, **When** the control holds no value, **Then** the placeholder is shown in it.
2. **Given** a widget with the clear button, **When** the control holds a value, single or several, **Then** one button empties it.
3. **Given** a control with the clear button and the package's stylesheet, **When** a person presses Tab from the control's input, **Then** focus reaches the clear button, which can be seen and shows that it has focus.
4. **Given** a multiple widget with the remove button, **When** the control holds values, **Then** each has a button that removes that value alone.
5. **Given** a multiple widget with a largest number of values, **When** a person has chosen that many, **Then** no further value can be chosen until one is removed.

### US-7 — A developer groups options and marks some unavailable — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

Cities headed by country: `choices=[("Germany", [("berlin", "Berlin"), ("hamburg", "Hamburg")]), ("France", [("paris", "Paris"), ("lyon", "Lyon")]), ("remote", "Remote")]`, with Lyon made unavailable by a subclass.

**Acceptance scenarios**

1. **Given** a field whose choices are written in groups, as Django allows, **When** its form is drawn, **Then** the select holds an `<optgroup>` for each group, labelled with its heading and holding its options in the order the developer wrote, and an option written outside every group is outside them.
2. **Given** a subclass of either widget whose `create_option` gives one option the `disabled` attribute, **When** the form is drawn, **Then** that option carries `disabled`, and the field still checks a posted value against its choices without looking at the attribute.

### US-8 — A person finds an option under its group's heading — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field whose choices are grouped, **When** a person opens the dropdown, **Then** each option is listed under its group's heading, in the order the developer wrote.
2. **Given** such a control, **When** a person types part of an option's label, **Then** the option is offered under its heading.
3. **Given** a field whose choices mix grouped and ungrouped options, **When** a person opens the dropdown, **Then** every option is offered.
4. **Given** an option drawn with the `disabled` attribute, **When** a person opens the dropdown, **Then** the option is shown and cannot be chosen.

### US-9 — A developer uses the control in a formset, a modal and content added later — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads the form's media, **When** a select of one of these widgets, or an element holding one, is added to the page after it has loaded, by any script, **Then** one control is started on it, with the select's settings, tied to the select's help text.
2. **Given** a formset using one of these widgets whose empty form is kept in a `<template>`, **When** a row is added by copying the empty form and replacing `__prefix__`, **Then** the new row holds one working control with the field's options and the widget's settings, the values chosen in it are sent under the new row's name, and the select inside the `<template>` is never started.
3. **Given** a page that holds the script more than once, **When** it has loaded and rows are added, **Then** each select has one control.
4. **Given** a control in a `Modal`, **When** the page loads, **Then** the control is started while the dialog is closed; **Given** the same control, **When** the dialog is opened, **Then** the control works and its dropdown is not cut off by the dialog's box.
5. **Given** a control in a `Tab` or an `AccordionGroup`, **When** the tab or the group is opened, **Then** the control is in place and works.
6. **Given** a select whose control has been started, **When** it leaves the page, alone or inside an element that is removed, as a form htmx swaps out is, **Then** its control is destroyed, and **Given** a select moved within the page, **When** the move is done, **Then** it keeps its one control.
7. **Given** a select whose control was destroyed when it left the page, **When** it is put back, **Then** a new control is started on it.
8. **Given** a page reached through a boosted htmx link, whose select shares its `id` with a select on the page being left, **When** the swap has settled, **Then** the select has one control and is hidden behind it, as on a page loaded in full, and the old page's control is gone.

### US-10 — A developer changes something that needs JavaScript — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

Setting a value from a script of the developer's own: `document.addEventListener("mvp-forms:tomselect", (event) => { if (event.target.id !== "id_topics") return; event.detail.tomselect.setValue(["geology"]); });`

**Acceptance scenarios**

1. **Given** a page that loads the form's media, **When** a control is started on a select, **Then** `mvp-forms:tomselect` is sent from that select, bubbles to a listener on the document, and carries the Tom Select instance in `event.detail.tomselect`.
2. **Given** a select added to the page after it has loaded, a formset row included, **When** its control is started, **Then** the same event is sent from it.
3. **Given** a page that holds the script three times, a select moved within the page, or a select Tom Select refuses, **When** the page has loaded and the select has moved, **Then** the event has been sent once for each started select, not again for the moved one, and never for the refused one.
4. **Given** a listener that calls a method of the instance, **When** the event reaches it, **Then** the control changes.

### US-11 — A developer shows a count in place of the chosen values — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

The countries a survey covered: `TomSelectMultiple(counted=True, placeholder=_("Search"), clear_button=True, none_text=_("No country"), count_text=_("countries"))`.

**Acceptance scenarios**

1. **Given** a multiple widget with `counted=True`, **When** its form is drawn, **Then** the `plugins` in `data-tom-select` name `checkbox_options` and `dropdown_input`, after any button the widget was given.
2. **Given** a counted widget, **When** its form is drawn, **Then** the select carries the two words of the control in `data-none-text` and `data-count-text`: "Nothing selected" and "selected", translated, or the words the developer stated, a lazy translation written in the language active when the form is drawn.
3. **Given** a multiple widget that is not counted, **When** its form is drawn, **Then** it writes neither word.
4. **Given** a page that loads the form's media, **When** a counted control has started, **Then** it has both plugins, and the box that holds its chosen values carries the two words.
5. **Given** `counted` that is not `True` or `False`, a word that is not text or is empty, a word given to a multiple widget that is not counted, or the remove button given to a counted widget, **When** the form class is defined, **Then** a `ValueError` is raised whose message names the setting; **Given** `TomSelect` given `counted` or a word, **When** the form class is defined, **Then** Python raises its own `TypeError`, which names it.

### US-12 — A person ticks options in a counted control — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a counted control and the package's stylesheet, **When** it holds no value, **Then** it shows the first word; **Given** the same control, **When** it holds values, **Then** it shows their number followed by the second word, with no tag for each.
2. **Given** a counted control, **When** a person opens it, **Then** the search box is at the top of the dropdown and each chosen option has a tick.
3. **Given** a counted control, **When** a person ticks two options and submits the form, **Then** the form sends both values under the field's name.
4. **Given** a counted control holding values, **When** a person presses Backspace in its empty search box, **Then** the value chosen last is removed, as in any Tom Select control.
5. **Given** a counted control holding values, **When** a screen reader reads it, **Then** each chosen value is still in the control, out of sight, and is told by name.

### US-13 — A developer keeps a control's list of options open under its box — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

An organisation picked from a long list that people browse: `TomSelect(placeholder="Search organisations", open_list=True)`.

**Acceptance scenarios**

1. **Given** a widget with `open_list=True`, **When** its form is drawn, **Then** the select carries a bare `data-open-list`; with `open_list="fill"` it carries `data-open-list="fill"`; and neither is among the settings in `data-tom-select`.
2. **Given** a widget with no `open_list`, or with `open_list=False`, **When** its form is drawn, **Then** no attribute is written for it and its list opens and closes as before.
3. **Given** a select the developer marked `data-open-list` through `attrs`, **When** the form is drawn and the page loads, **Then** the attribute is kept, and the select is drawn and works as one given `open_list`.
4. **Given** `open_list` given a value other than `True`, `False` or `"fill"`, **When** the form class is defined, **Then** a `ValueError` is raised whose message names the setting.
5. **Given** a project that sets `--open-list-height` on the form or on an element around the field, **When** the page is drawn, **Then** the list has that height, and without it the list is `14rem` high, so it keeps its size when a search finds nothing.
6. **Given** a widget with `open_list="fill"` in a form that fills a container with a height, **When** the page is drawn, **Then** the list takes the height the other fields leave, never less than `--open-list-height`, which then defaults to `8rem`.
7. **Given** a control whose list stays open, **When** the control is destroyed, **Then** its list leaves the page with it.

### US-14 — A person browses a list that stays open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a control whose list stays open, **When** the page loads, **Then** the list of options is shown directly under the box, drawn as an input is drawn, and focus has not moved into the box.
2. **Given** such a control, **When** a person picks an option or leaves the box, **Then** the search is emptied, the whole list is shown again, and the list stays where it is.
3. **Given** such a control on a field in error, **When** its list is drawn, **Then** it is framed in the error colour, as its box is.
4. **Given** such a control, **When** its box does not have focus, **Then** the box shows no arrow and no option is marked for the keyboard.

### US-15 — A developer puts Tom Select controls on a page — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form with one or more of these widgets, **When** its media is read, **Then** it names, once and in this order, `mvp_forms/vendor/tom-select/tom-select.min.css` and `mvp_forms/tomselect.css`, then `mvp_forms/vendor/tom-select/tom-select.complete.min.js` and `mvp_forms/tomselect.js`.
2. **Given** a page that loads the form's media and nothing else, **When** it has loaded, **Then** every field that uses these widgets is a Tom Select control that works, and every file it needed came from the site itself.
3. **Given** a form that uses none of these widgets, **When** it is drawn, **Then** its media names none of these files and no select carries `data-tom-select`.
4. **Given** a page that loads a Tom Select of its own before the form's media, or after it but before the document has finished loading, **When** the document has loaded, **Then** the controls are started with the page's copy, and the package's copy does not replace a copy loaded before it.
5. **Given** a page that also loads django-tomselect's script, before or after the form's media, **When** it has loaded, **Then** both kinds of control start, and django-tomselect's copy of Tom Select, with the plugins it defines, is kept when its script comes first.
6. **Given** a select that does not carry `data-tom-select`, a stock select or one django-tomselect's widgets drew, **When** the script meets it, **Then** it is left alone.
7. **Given** a page that loads the script and not Tom Select, **When** it has loaded, **Then** nothing is started, no error is raised in the browser, each field is a stock select, and the form submits its values.
8. **Given** a page whose Content Security Policy allows scripts from its own origin and forbids inline script, **When** it loads, **Then** every control is started, since the widgets and the script use no inline script and no inline handler.
9. **Given** a select Tom Select refuses, **When** the script meets it, **Then** it is left as it is, the error is reported in the browser's console, and the next select is still started.

### US-16 — A person opens a control by pressing its frame or the edge of its box — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a control in a form that draws no labels, whose label is drawn inside its frame, **When** a person presses the label, **Then** the control opens, and picking options leaves it open and chooses them.
2. **Given** such a control, **When** a person reaches the input the control takes focus with, **Then** that input is named by the field's label.
3. **Given** a control whose box is padded, **When** a person presses the padding at its left, right or top edge, **Then** the control opens; **Given** the same open control, **When** they press it again, **Then** it closes.

## Behaviour

### The widgets

- `TomSelect(attrs=None, choices=(), *, placeholder=None, clear_button=None, open_list=None)` is a `forms.Select`, and `TomSelectMultiple(attrs=None, choices=(), *, placeholder=None, clear_button=None, remove_button=None, max_items=None, counted=None, none_text=None, count_text=None, open_list=None)` subclasses it and `forms.SelectMultiple` (`mvp_forms/widgets/tomselect.py`). Each draws Django's own select through Django's own template, holding every choice, and `build_attrs` adds `data-tom-select`, the JSON of `control_settings()`: `placeholder` as text, `plugins` (`clear_button`, then `remove_button`, then `checkbox_options` and `dropdown_input` for a counted control) and `maxItems`. A setting the developer did not state is not written. Every way a form is drawn calls `build_attrs`, so the attribute is the same through the pack, another template pack and Django's own form rendering, and in a formset's empty form.
- Each setting is keyword-only. A placeholder, `none_text` and `count_text` are checked with `Check.text` unless they are a lazy translation, which is turned into text when the select is drawn; `clear_button`, `remove_button` and `counted` with `Check.one_of` against `True` and `False`; `open_list` against `True`, `False` and `"fill"`; `max_items` with `Check.whole_number` and refused below one. Every refusal is a `ValueError` naming the setting, raised when the form class is defined. A setting a widget does not have is Python's own `TypeError`.
- A counted widget writes `data-none-text` and `data-count-text` on the select, defaulting to the translated "Nothing selected" and "selected" (ADR 0057). Either word on a widget that is not counted, and `remove_button` on a counted one, is refused.
- `open_list` is written as `data-open-list`, bare for `True` and `fill` for `"fill"`, and is never among the settings. A `data-open-list` the developer writes through `attrs` is kept when `open_list` is not stated.
- The widget classes, `data-tom-select`, `data-none-text`, `data-count-text`, the script, the copy of Tom Select and the event are in the README's public surface. `TimeZoneSelect` (FS-024) and the country widgets (FS-023) subclass `TomSelect`.

### How the pack draws the select

- `FieldInput.components` (`mvp_forms/drawing.py`) maps `forms.Select` to daisyUI's `select`, so each widget is drawn in the field frame as any select: `select`, `w-full`, the size, colour and variant in force for the form or the field (FS-006), `select-error` on a field in error, `disabled` on a disabled field, and the label, help text and errors tied to the select (FS-001, FS-002). Tom Select copies the select's classes to the wrapper it builds, so the wrapper is a daisyUI select.
- Where the frame holds text, the field's label in a form that draws no labels (FS-002) or text a layout attached (FS-011), `FieldInput.attached_tag` makes it a `<div>` rather than a `<label>` for a `TomSelect`, a `TomSelectMultiple` or a django-tomselect control, since a press anywhere in a label is passed to the select Tom Select has hidden.
- The pack writes no link to `mvp_forms/tomselect.css` for these widgets: their media names it. `FieldInput.stylesheet` writes one after a django-tomselect control only (FS-021).

### Tom Select and what a page loads

- The package ships Tom Select 2.7.0's complete build and its stylesheet under `mvp_forms/static/mvp_forms/vendor/tom-select/`, with its licence (Apache License 2.0) and a README naming the npm files and their SHA-256. The complete build registers every plugin the widgets name. The script is wrapped so that it runs only on a page with no `window.TomSelect` yet, so a copy loaded before it, django-tomselect's included, is kept with the plugins it defines (ADR 0054, https://github.com/django-mvp/django-mvp-forms/issues/240). Tom Select is a static file, not a Python dependency.
- `TomSelect.Media` names Tom Select's stylesheet, then `mvp_forms/tomselect.css` (`TOM_SELECT_STYLESHEET`), then the copy, then `mvp_forms/tomselect.js`. `{% crispy form %}` writes the form's media inside the form; `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own rendering write none, and the page renders `{{ form.media }}` (FS-001). A project that uses none of the widgets loads none of these files, and the pack's own templates still need no script.
- The script waits for the window's `load` event, then uses whatever the page holds as `window.TomSelect`, the package's copy, the page's own or django-tomselect's. A Tom Select loaded later than that, with `async` for example, is not used. https://github.com/django-mvp/django-mvp-forms/issues/340 proposes starting on `DOMContentLoaded`.

### The script

- `mvp_forms/static/mvp_forms/tomselect.js` sets `window.mvpFormsTomselect` the first time it runs and returns at once on every later run. It asks the shared start-up, `mvp_forms/controls.js`, for each `select[data-tom-select]`, on the page as it loads, as selects are added (an htmx swap waits for `htmx:afterSettle`) and as they leave it, when the control is destroyed. A select found before the page is parsed waits for it, so every deferred script has run and the control is built with the `TomSelect` the page then holds. On a page with no `window.TomSelect` the selects stay stock selects and the script writes one warning to the console when the page has loaded, which names an AMD loader as the likely cause.
- `settings` reads `placeholder`, `maxItems`, `plugins` and `lockOptgroupOrder` from the attribute, and `render.option` and `render.item`, which `template` turns into functions that escape each value they fill in, and passes nothing else. It always passes `maxOptions: null`, so every option can be found however many there are. `TomSelect` and `TomSelectMultiple` write the first three; `lockOptgroupOrder` and the templates are written by the country widgets (FS-023).
- `apply` starts nothing on a select that already has a control (`select.tomselect`). A select Tom Select refuses is left as it is and reported with `console.error`. Once started, it copies the select's `aria-describedby` to the input that takes focus, copies `data-none-text` and `data-count-text` to the box that holds the chosen values, opens the control on a press in a select frame around it outside the control, opens or closes it on a press on the wrapper's own padding, keeps an open list open (`keepOpen`), and sends `mvp-forms:tomselect`, bubbling, with the instance in `detail.tomselect`. An event sent before a listener exists is not sent again, so a listener registered later reaches a started control through its select's `tomselect`.
- It copies neither `aria-invalid` nor `required`, so a screen reader is not told that a field is invalid or required (https://github.com/django-mvp/django-mvp-forms/issues/338).
- `added` starts a select inside an element htmx is still settling (`htmx.config.addedClass`) only once the swap has settled (`settled`), because until then htmx can give it the classes of a select with the same `id` on the page being left. `release` destroys the control of a select that is out of the page once a batch of changes has been read, so a select moved within the page keeps its control, and Tom Select's listeners on the document and the window go with the control. A select in a `<template>` is inert and is started only when a copy is inserted.
- `keepOpen` moves the control's dropdown to sit directly after the wrapper, shows it without `open()`, which would move focus into the box, and wraps `close()` so that after Tom Select empties the search the whole list is drawn again and shown. The list leaves the page with the control.

### The stylesheet

- `mvp_forms/tomselect.css` draws every Tom Select control as a daisyUI select, whether one of these widgets or django-tomselect built it (ADR 0055); these widgets get no stylesheet of their own. It fits Tom Select's parts inside the wrapper: the control, the one value of a single control, the tags of a multiple one, the clear and remove buttons, the dropdown drawn as daisyUI draws its own select's options, the option under the pointer or the keyboard, a chosen option, group headings, an unavailable option, a control in error over a select marked `aria-invalid`, and an open control lifted above the ones after it and let out of a modal's box or a scroller that would cut its dropdown off. Every selector inside a control starts with `html:root`, so the rules win over Tom Select's own stylesheet whichever comes first, and every colour, radius, border width and size comes from the daisyUI theme.
- For a counted control it hides the tags and draws the count from `data-none-text` and `data-count-text`, only on a box that carries `data-count-text`, so a django-tomselect control that uses `checkbox_options` keeps its tags. It draws the ticks of `checkbox_options` and fits the search box `dropdown_input` moves into the dropdown on any control that uses them. Each chosen value stays in the control, out of sight, for a screen reader (ADR 0057).
- For a select marked `data-open-list` it draws the list in the flow of the page, directly under the box, with an input's border, corners and inset shadow and no shadow beneath, in the error colour on a field in error, at the height `--open-list-height` gives or `14rem`; for `fill` it takes the height the container leaves, never less than `--open-list-height` or `8rem`. The box has no arrow, and an option is marked for the keyboard only while the box has focus.
- It fits a control inside a daisyUI select frame that holds text before or after it, and lets a frame around a control showing tags grow with them.
- The same file holds rules for parts only django-tomselect or another feature draws: the element django-tomselect announces a choice in, its offer to add what was typed and its loading spinner (FS-021), and the toolbar dropdown's panel (FS-020).
- In an element marked `data-mvp-sheet-body`, the body of a sheet django-mvp draws, a control's list is laid out as the sheet's other rows are: it spans the body, its options are flush with its edges, and they are padded as a menu row is. A list anywhere else is drawn as before (https://github.com/django-mvp/django-mvp-forms/pull/270). The check that every selector stays inside a control or a named exception and names no colour of its own is FS-021's rule for a supported package's stylesheet (ADR 0042, ADR 0043); whether its text stays legible under every theme is FS-026's (https://github.com/django-mvp/django-mvp-forms/issues/337 finds the group headings fall short under six themes).

### What the form receives

- Each widget hands the field what `Select` or `SelectMultiple` would have handed it, and adds no validation: a value not among the choices is refused by the field, a required field submitted empty is reported by its own validation, and `disabled` on an option does not change what the field accepts. The order in which a person picked several values is not promised. A field with no choices draws an empty control in which nothing can be chosen.
- On a single control, Tom Select leaves the empty choice out of its dropdown, and a person returns an optional field to no value by focusing the control and pressing Backspace. A required field with no empty choice starts out holding its first choice, as a stock select does. Tom Select does not search a single control by typing while it holds a value, so a person clears it or picks another option.

### What the widgets leave out

- Options loaded from a view as a person types, which is django-tomselect's (FS-021); adding a value that is not among the field's choices; a way to mark an option unavailable from Python; a limit on the number of options, or a warning when there are many; any field, model, view or URL.
- Every Tom Select setting other than those listed, including those written as JavaScript functions, dragging chosen values into an order, ticks in the dropdown of a control that still shows its tags, and a search box in the dropdown of a single control. The event is the route to them. The README says the widgets suit a list short enough to send with the page, and names django-tomselect for a long one.

### How it is tested

- `tests/test_widgets.py` reads what each widget draws, writes and refuses, and what each field cleans. `tests/test_pack/test_tom_select_widgets.py` draws the widgets through the pack and each renderer, and runs the README's examples.
- `tests/test_tomselect_e2e.py` runs the script in Chrome against pages of the test project (`ChoicesPage`, `UnlabelledPage` and `BoostedPage` in `tests/urls.py`). The pages load the copy the package ships through the form's media. A page that loads a Tom Select of its own asks for it at `TOM_SELECT_URL`, which the tests answer with `tests/data/tom-select-2.5.2.complete.min.js`; django-tomselect's script and htmx are answered from files too, so no test uses the network. The tests are marked `e2e` (ADR 0046). They test what this package's script does, and Tom Select's own behaviour only as far as it shows the settings arrived.
- `tests/test_pack/test_tomselect_stylesheet.py`, with `tests/tomselect_stylesheet.py`, reads `mvp_forms/tomselect.css` into rules and checks its scope, its colours and its legibility under the light and the dark theme.

### Where the demo shows it

- The demo project's Tom Select page, under Custom widgets, shows each widget with its settings and groups, counted controls and a list that stays open (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Two widgets and no field**, standing in for Django's `Select` and `SelectMultiple`: the feature changes how a choice is made in the browser, never what a valid choice is.
- **The options come with the form.** No view, no URL, no django-tomselect; every option is reachable by typing, with no limit enforced.
- **The package ships Tom Select**, a pinned complete build that runs only on a page with no Tom Select yet, so the widgets work from the form's media alone and a copy already on the page is kept (ADR 0054).
- **The settings are plain data, stated by name**; everything else, including any setting that is a JavaScript function, is reached through the event.
- **One stylesheet draws Tom Select controls from either source**, so a control from these widgets and one from django-tomselect look the same (ADR 0055).
- **The script starts controls added later and destroys those that leave**, with no script from the developer, as the mask script does (ADR 0054).
- **A counted control is one setting**, its two words translated settings of the widget, drawn by the same stylesheet, with Tom Select's own keys kept (ADR 0057).
- **No argument marks an option unavailable**; the `disabled` attribute from a subclass is respected, as for a stock select.

## Out of scope

- `TimeZoneSelect`, the timezone control for django-timezone-field: FS-024. The country controls, with the settings the script reads for them: FS-023. django-tomselect's fields, their restyling through the same stylesheet, the link the pack writes after each of their controls, and the rules every supported package shares: FS-021.
- The field frame, its label, help text and errors, and the pack's account of the scripts and stylesheets it ships: FS-001. A stock select, and a select that shows its label inside its frame in a form that draws no labels: FS-002.
- How a size, colour and variant are stated: FS-006. `Modal`, `Tab` and `AccordionGroup`: FS-005. Formsets: FS-007. Attached text and joins around a control: FS-011. The characters-left line, which is not offered on these controls: FS-013. The toolbar's filter panels: FS-020.
- Whether a control's text stays legible under every theme, and the check that measures it: FS-026. Replacing a template: FS-027. The demo project and its Tom Select page: FS-028.

## Code

- `mvp_forms/widgets/tomselect.py`, `mvp_forms/options.py` (`TOM_SELECT_STYLESHEET`, `TomSelect` with `Media`, `control_settings` and `build_attrs`, `TomSelectMultiple`, `Check`)
- `mvp_forms/static/mvp_forms/tomselect.js` (`template`, `settings`, `keepOpen`, `apply`, `release`, `each`, `added`, `settled`, `start`)
- `mvp_forms/static/mvp_forms/tomselect.css`
- `mvp_forms/static/mvp_forms/vendor/tom-select/` (`tom-select.complete.min.js`, `tom-select.min.css`, `LICENSE`, `README.md`)
- `mvp_forms/drawing.py` (`FieldInput.components`, `FieldInput.attached_tag`, `FieldInput.is_django_tomselect`, `FieldInput.stylesheet`)
- Tests: `tests/test_widgets.py` (`TestTomSelectMultiple`, `TestWhatTheTomSelectMultipleFieldReceives`, `TestTomSelect`, `TestWhatTheTomSelectFieldReceives`, `TestTheSettingsOfBothWidgets`, `TestTheOpenListOfBothWidgets`, `TestTheSettingsOfTomSelectMultiple`, `TestACountedTomSelectMultiple`, `TestTheSettingsOfTomSelect`), `tests/test_pack/test_tom_select_widgets.py` (`TestTomSelectMultiple`, `TestTomSelect`, `TestTheSettings`, `TestTheReadmesExample`, `TestTheReadmesGroupsExample`), `tests/test_tomselect_e2e.py` (`TestAControlForEachSelect`, `TestWhatTheControlHolds`, `TestTheFormsFields`, `TestTheSingleWidget`, `TestTomSelectComesWithTheMedia`, `TestAPageWithTheScriptAndNoTomSelect`, `TestOneControlForEachSelect`, `TestASelectTomSelectRefuses`, `TestTheSettings`, `TestTheClearButtonWithTheStylesheet`, `TestAListThatStaysOpen`, `TestACountedControl`, `TestGroupsAndUnavailableOptions`, `TestSelectsAddedAfterThePageLoads`, `TestAFormsetRow`, `TestAMovedSelect`, `TestARemovedSelect`, `TestAPageReachedThroughABoostedLink`, `TestAControlInAModal`, `TestTheEvent`, `TestAPressOnThePaddingOfTheBox`, `TestAControlWithNoLabelAboveIt`), `tests/test_pack/test_tomselect_stylesheet.py` and `tests/tomselect_stylesheet.py`, `tests/test_pack/test_independence.py` (`TestDistributedFiles`); forms in `tests/forms.py` (`TomSelectMultipleForm`, `TomSelectSingleForm`, `StockMultipleForm`, `StockSingleForm`, `TomSelectSettingsForm`, `DisablingTomSelectMultiple`, `TomSelectPageForm`, `TomSelectLineForm`, `TomSelectDialogForm`, `UnlabelledSelectsForm`); `tests/urls.py` (`ChoicesPage`, `UnlabelledPage`, `BoostedPage`, `TOM_SELECT_URL`); `tests/templates/tests/tomselect_page.html`, `tomselect_styled_page.html`, `tomselect_unlabelled_page.html`, `tomselect_boosted_page.html`; `tests/data/tom-select-2.5.2.complete.min.js`
- Demo: `demo/docs/custom-widgets/tom-select.md`; `demo/examples/custom_widgets/tom_select.py`, `counted_select.py`, `tom_select_open_list.py`
- README: "Tom Select widgets" ("Settings", "A counted control", "A list that stays open", "Groups and unavailable options", "What to load", "What the script does", "In a formset", "The event", "Which lists the widgets suit", "What is not supported")
- `CONTEXT.md`: "Tom Select control", "Options that come with the form", "Chosen value", "Counted control", "Option group", "Form's media"
- ADRs: `docs/adr/0054-the-tom-select-widgets-bring-one-script-that-starts-controls.md`, `0055-one-stylesheet-draws-tom-select-controls-from-either-source.md` (superseding `0042-one-optional-stylesheet-for-each-supported-package.md`), `0057-a-counted-control-is-one-setting-drawn-by-the-tom-select-stylesheet.md`; `0045-mask-widgets-bring-one-script-that-acts-once.md` and `0046-the-mask-script-is-tested-in-a-browser.md`, which the script follows
