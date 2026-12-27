# FS-021: django-tomselect fields

**Serves**: G12 (Fields and widgets from popular third-party Django packages draw well in the pack, where the maintainers judge the package worth supporting), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G5 (Forms follow whichever daisyUI theme the host project uses, with no per-theme work)

A developer whose project uses [django-tomselect](https://github.com/OmenApps/django-tomselect) for selects that fetch their options from a view as a person types keeps its fields and widgets as they are, and the pack draws each of its four select widgets, single and multiple, over a model and over a list of choices, as it draws a stock select: daisyUI's `select` class on the `<select>` with `w-full`, the size, colour and variant stated for the form or for the field, `select-error` in place of the colour on a field in error, `disabled` on a disabled field, and the label, help text and errors tied to it. Tom Select copies those classes to the wrapper it builds, so the control is a daisyUI select. The package ships one stylesheet, `mvp_forms/tomselect.css`, that fits Tom Select's own parts inside it, the single value, the tags of a multiple control with their remove buttons, the clear button, the dropdown and its lines, the offer to add a typed value, group headings and a loading ring, with every colour, radius and size taken from the daisyUI theme, and the pack writes a link to it straight after each django-tomselect control it draws, so the page loads only django-tomselect's own files. The pack's template `django_tomselect/tomselect.html` lists an option that carries an `optgroup` key under a heading of that name, so a view names each option's group and no template is written. A control works in a `Modal`, in a formset drawn as a table and, with django-tomselect's `use_htmx` on, in a form htmx swaps in. django-tomselect is no dependency of the package, and a project without it is drawn as before. This is the first supported package, and it states once the rules every supported package shares: never a dependency, at most one stylesheet of its own, checked under the light and the dark theme, its widget keeping the layout its own package gives it, and its tested release stated in the README.

## User stories

### US-1 — A developer draws django-tomselect's select fields in a daisyUI form — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A trip form with `country = TomSelectChoiceField(config=TomSelectConfig(url="country-autocomplete", value_field="value", label_field="label", plugin_clear_button=PluginClearButton()))` and `self.helper.daisyui = FormChoices(size="sm", color="primary")`.

**Acceptance scenarios**

1. **Given** a form holding a field drawn by `TomSelectModelWidget`, `TomSelectModelMultipleWidget`, `TomSelectIterablesWidget` or `TomSelectIterablesMultipleWidget`, **When** it is drawn through `{{ form|crispy }}` or `{% crispy form %}`, **Then** its `<select>` carries `select` and `w-full`, and is followed, after what django-tomselect draws, by one link to `mvp_forms/tomselect.css`, with no class, attribute, link or template written by the developer.
2. **Given** a size stated for the form or for the field, from `xs` to `xl`, **When** the control is drawn, **Then** the select takes it as a stock select does, and the field's own statement wins over the form's.
3. **Given** a colour or a variant stated for the form or for the field, **When** the control is drawn, **Then** the select takes the colour or variant a stock select would.
4. **Given** a field in error with a colour stated, **When** the control is drawn, **Then** the select carries `select-error` and not the colour, and its `aria-describedby` names its errors, as a stock select's does.
5. **Given** a field with help text, **When** it is drawn, **Then** its label is tied to the select and its `aria-describedby` names the help text.
6. **Given** a disabled field, **When** it is drawn, **Then** the select carries the `disabled` attribute and no other mark of its own.
7. **Given** a stock select, or any field whose widget is not django-tomselect's, **When** it is drawn, **Then** no link to the stylesheet follows it.
8. **Given** a model-backed widget drawn while django-tomselect's middleware holds the request, **When** it is drawn, **Then** it is drawn whole, with the address it fetches its options from.
9. **Given** the same form drawn twice, **When** both are compared, **Then** they are the same markup, and the form's widgets keep the attributes they had.
10. **Given** a form with a django-tomselect field, **When** it is submitted, **Then** it validates and cleans to the same data as it does with no pack.
11. **Given** a page that also links the stylesheet in its head, **When** the form is drawn, **Then** the control is drawn the same.
12. **Given** a page that links the stylesheet and holds no Tom Select control, **When** it is drawn, **Then** nothing on it is drawn differently.
13. **Given** a project in which django-tomselect is not installed, **When** the pack is installed and a form is drawn, **Then** it is drawn as before, and no module of the package other than `mvp_forms.countries` (FS-023) imports django-tomselect.

### US-2 — A person uses a django-tomselect control drawn like the form's other fields — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a control on a page that loads django-tomselect's files, **When** a person opens it, **Then** its dropdown is drawn below it, above the fields after it, and every option can be seen and clicked.
2. **Given** a control that takes one value, **When** it is drawn, **Then** it shows one caret, daisyUI's.
3. **Given** a control, **When** a person picks a value, **Then** the line django-tomselect announces the choice in is read to a screen reader and not shown on the page.
4. **Given** a control under daisyUI's `light` or `dark` theme, **When** its dropdown is open, **Then** each option, the option under the pointer or the keyboard, a chosen option, a disabled option, the lines shown while more options are fetched, when nothing matches and when there is nothing more to fetch, a group heading, the clear button and the loading ring are each legible against what they sit on.
5. **Given** the host project changes its daisyUI theme, **When** the page is drawn again, **Then** the control, its tags and its dropdown take the new theme's colours, with no change to the stylesheet.
6. **Given** a control whose options are being fetched, **When** the fetch is in progress, **Then** the control shows a small ring beside its caret, and daisyUI's `loading` spinner is not drawn in its place.
7. **Given** a control with the clear button that holds a value, **When** a person presses Tab from its input, **Then** focus reaches the clear button, which can be seen and shows that it has focus.
8. **Given** a disabled field, **When** a person presses its control, **Then** it is drawn as disabled and does not open.

### US-3 — A developer offers tagging — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

An article's keywords: `keywords = TagsField(config=TomSelectConfig(url="keyword-autocomplete", value_field="value", label_field="label", create=True, plugin_remove_button=PluginRemoveButton()), required=False)`, where `TagsField` is the developer's subclass of `TomSelectMultipleChoiceField` whose `clean` accepts any value.

**Acceptance scenarios**

1. **Given** a multiple control with `create=True` and `PluginRemoveButton` in its `TomSelectConfig`, **When** it is drawn, **Then** the pack draws it as any django-tomselect control, and the stylesheet draws its tags, the tag the keyboard is on and the offer to add a typed value.
2. **Given** a tagging control on a field that accepts any value, **When** the form is posted with a value that is not among the options, **Then** `cleaned_data` holds it beside the others as a list of strings, and what is saved is decided by the developer's view.
3. **Given** a tagging control on django-tomselect's stock `TomSelectMultipleChoiceField` or `TomSelectModelMultipleChoiceField`, **When** the form is posted with a new value, **Then** the field refuses it, as it refuses any value outside its choices.

### US-4 — A person adds and removes tags — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a multiple control holding several values, **When** it is drawn, **Then** each value is a tag, the tags wrap onto further lines as they need to, and the control grows with them.
2. **Given** a tag, **When** a person uses its remove button, **Then** the tag goes and its value is no longer submitted; **Given** the same tag, **When** the person removes it with the keyboard, **Then** the tag goes in the same way.
3. **Given** a tagging control, **When** a person types a value that matches no option, **Then** the dropdown begins with a line that offers to add it, set apart by a rule from the options below.
4. **Given** that offer, **When** the person takes it, **Then** the new value becomes a tag drawn as every other tag is, and the box is emptied.
5. **Given** a tagging control at a stated size, in error or disabled, **When** it is drawn, **Then** its tags follow the size and the control shows the state as a stock select does.
6. **Given** a single control that creates values, **When** a person types a new one, **Then** the same offer is drawn.
7. **Given** a tag's text, or an option's, longer than the control is wide, **When** it is drawn, **Then** it does not make the control or the page wider.

### US-5 — A developer groups the options of a dropdown — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

Rocks under their kind: `{"value": rock, "label": rock, "optgroup": group}` returned for each rock by `get_iterable` on an `AutocompleteIterablesView`, or `result["optgroup"] = result.pop("category__name")` in `hook_prepare_results` on an `AutocompleteModelView` whose `value_fields` ask for it.

**Acceptance scenarios**

1. **Given** `mvp_forms` listed before `django_tomselect` in `INSTALLED_APPS`, **When** any django-tomselect widget is drawn, **Then** the configuration in its script names `optgroupField` as `optgroup` and an `optionGroupRegister` that makes a heading of each value, with no template written by the developer.
2. **Given** `mvp_forms` listed after `django_tomselect`, **When** a widget is drawn, **Then** neither setting is named, the control is still drawn, and its options are one flat list.
3. **Given** a project that has a `django_tomselect/tomselect.html` of its own which extends the template of the same name, **When** a widget is drawn, **Then** the grouping is still named.
4. **Given** a view whose results carry no `optgroup`, or an empty one, **When** the control is drawn and its options are fetched, **Then** its dropdown is the plain list it would be without the pack.

### US-6 — A person finds options under their group's heading — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** options that name a group, **When** the dropdown opens, **Then** each group's options are listed together under the group's heading.
2. **Given** a group heading, **When** a person moves through the dropdown with the keyboard or the pointer, **Then** the heading cannot be chosen.
3. **Given** some options that name a group and some that name none, **When** the dropdown opens, **Then** the options with no group are listed without a heading.
4. **Given** a search that matches options in some groups only, **When** the results are drawn, **Then** only those groups and their headings are shown.
5. **Given** options fetched from the server a page at a time, **When** a later page arrives, **Then** its options join the groups they name.

### US-7 — A developer uses the control in a modal, a table formset and content htmx swaps in — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`TOMSELECT = {"DEFAULT_CONFIG": {"use_htmx": True}}` in settings, and a prefix on each form that is fetched or shown in a modal.

**Acceptance scenarios**

1. **Given** a form with a django-tomselect field in a daisyUI modal, the pack's `Modal` layout object included, or a formset with one drawn as a table, **When** it is drawn, **Then** nothing is added to the modal, the table or the field for the control to work there.
2. **Given** `use_htmx` on in django-tomselect's default configuration, **When** htmx swaps content holding a control into a loaded page, **Then** the control starts and is styled as one drawn with the page, the link the pack writes after it bringing the stylesheet.
3. **Given** a site that moves between pages with htmx and has `use_htmx` on, **When** a person arrives at a page holding a control, **Then** the control starts as it does on a full page load.
4. **Given** content holding a control swapped in more than once, each copy with a prefix of its own, **When** the last swap settles, **Then** there is one control for each field and none is doubled.

### US-8 — A person picks a value in a modal and in a table — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a control in a daisyUI modal, **When** its dropdown opens, **Then** it is drawn above the modal, is not cut off by the modal's box, and every option can be reached and chosen.
2. **Given** a control in any row of a formset drawn as a table, **When** its dropdown opens, **Then** it is not cut off by the table or by the scroller around it.
3. **Given** a modal or a table scrolled before a dropdown in it opens, **When** the dropdown is open, **Then** the box shows what overflows it and loses its scroll position until the dropdown closes.

## Behaviour

### How the pack draws a django-tomselect select

- django-tomselect's widgets draw a `<select>` through a template of their own, so the pack gives them its class and modifiers and nothing else (ADR 0012): `FieldInput.components` (`mvp_forms/templatetags/daisyui.py`) maps a select to daisyUI's `select`, with `w-full`, the size, colour and variant in force for the form or the field (FS-006), `select-error` on a field in error and `disabled` on a disabled field, and the label, help text and errors are tied to it as to any select (FS-001, FS-002). Tom Select copies the select's classes to the wrapper it builds, so the wrapper is a daisyUI select and the dropdown inside it takes its size from it. The covered widgets are `TomSelectModelWidget`, `TomSelectModelMultipleWidget`, `TomSelectIterablesWidget` and `TomSelectIterablesMultipleWidget`, which `TomSelectModelChoiceField`, `TomSelectModelMultipleChoiceField`, `TomSelectChoiceField` and `TomSelectMultipleChoiceField` build. The package adds no view, URL, field class or widget class for them.
- `FieldInput.is_django_tomselect` recognises one by the modules of its classes, a subclass included, since the package does not import django-tomselect. `FieldInput.stylesheet` returns a link to `mvp_forms/tomselect.css` for such a widget, or for a multi-widget with one among its parts, and an empty string for any other field; `FieldInput.render` writes it straight after what django-tomselect draws, inside the field, so a join's first and last members are still its own and the link reaches a page however the form is drawn, content htmx swaps in included (ADR 0074). A browser fetches the file once however many links a page holds. The package's own Tom Select widgets bring the same file through their media instead (FS-019).
- Where a control's frame holds text, its label in a form that draws no labels (FS-002) or text a layout attached (FS-011), `FieldInput.attached_tag` makes the element a `<div>`, since a press in a label would be passed to the select Tom Select has hidden. In a form that draws no labels, or with the field hidden, the control is named, or hidden, as a stock select is.

### The stylesheet

- `mvp_forms/static/mvp_forms/tomselect.css` draws every Tom Select control, from django-tomselect or from the package's own widgets (ADR 0055); FS-019 owns the file and the rules both kinds share. The rules for parts only django-tomselect draws are this feature's: the element django-tomselect announces a choice in, which it hides with Bootstrap's `visually-hidden` and the stylesheet hides the same way (`[id$="_sr_status"].visually-hidden`); the offer to add a typed value (`.create`), set apart by a rule from the options after it; the loading ring drawn on a wrapper Tom Select marks `loading`, with daisyUI's `loading` mask undone, and the spinner in the dropdown while more options are fetched; and the lines shown while options are fetched, while more are fetched and when there is nothing more to fetch. The line Tom Select shows when nothing matches is drawn for a control of either kind, with the rules both share (FS-019).
- It undoes what daisyUI's `select` and Tom Select's stylesheet do to a control: daisyUI hides what overflows a select, which would cut the dropdown off; Tom Select gives its wrapper a least height of its own, which made the two smallest sizes taller than a stock select; a single control would draw two carets. An open wrapper is lifted above the controls after it. A multiple control grows with its tags and has no caret, and each tag, its remove button, the tag the keyboard is on and a disabled tag are drawn from the theme. The clear button sits at the end of the control and shows while the control is hovered or focused and while it has focus itself.
- A control over a select marked `aria-invalid="true"` is drawn in the theme's error colour, as `select-error` draws a stock select, which reaches a select the pack does not draw in error, such as one box of django-controlled-vocabularies' per-vocabulary field (FS-022, ADR 0075).
- While a dropdown inside is open, daisyUI's `.modal-box` and the `.overflow-x-auto` scroller around a table formset show what overflows them (`:has(.ts-wrapper.dropdown-active)`), so the dropdown is not cut off; a box that shows its overflow does not scroll, so a scrolled modal or table loses its position for as long. The dropdown stays inside the wrapper, which in a `<dialog>` is in the top layer with the modal. The same rule reaches the body of a toolbar dropdown's panel (FS-020).
- Every selector inside a control starts with `html:root`, so the rules win over Tom Select's and django-tomselect's stylesheets whichever comes first, and a declaration is marked `!important` where theirs is, as on the clear button's colour and opacity. A page that also links the file in its head is drawn the same. Matching a stock select means taking the same theme variables for the same parts, not being identical to the pixel in every browser. Under a Content Security Policy the stylesheet needs only that stylesheets from the site itself are allowed, and what django-tomselect needs from the policy is unchanged. A project that carried a stylesheet and a grouping template of its own for django-tomselect can delete both and keep every control.
- django-tomselect's look that is supported is its `default`, what its `css_framework` setting holds unless changed; its Bootstrap 4 and Bootstrap 5 looks are not supported. The developer loads django-tomselect's two stylesheets and its script, by path or through form media, which `{% crispy form %}` writes beside the form.

### Tagging and grouping

- Tagging is django-tomselect's `create=True` on a multiple control with `PluginRemoveButton`. The pack draws it and nothing more: django-tomselect posts a new value as it posts any other, and the field must accept it, which django-tomselect's stock fields do not, so the developer writes a field that accepts any value, as the demo's `TagsField` does. Text typed to find a value stays in the box after it is picked with Enter, as Tom Select does by default; adding a new value empties the box.
- `mvp_forms/templates/django_tomselect/tomselect.html` extends django-tomselect's template of the same path and adds, in its `tomselect_render` block ahead of `{{ block.super }}`, `optgroupField: 'optgroup'` and an `optionGroupRegister` that returns nothing for an empty value and a heading of the value's own name otherwise (ADR 0044). Django finds it ahead of django-tomselect's only when `mvp_forms` is listed before `django_tomselect` in `INSTALLED_APPS`; a project template of the same name that extends it is found first and keeps the grouping. A value the control already holds when the page is drawn is added by django-tomselect with its value and label only, so with `hide_selected=False` it is listed with no heading until it is fetched again. It is the one place the package adds to django-tomselect's behaviour and not only to its look, and it is removed if django-tomselect gains a setting that names an option's group.
- Group headings are drawn as a small label set apart from the options; whether their text is legible under every theme is FS-026's (https://github.com/django-mvp/django-mvp-forms/issues/337).

### Where the control is used

- A control in a `Modal` (FS-005) and in a formset drawn as a table (FS-007) needs no change to either. A form in a modal is given a prefix, so its ids and button names do not repeat the page's; a formset's prefix keeps each row's controls apart.
- django-tomselect starts a control on `DOMContentLoaded` unless `use_htmx` is on, when it starts it at once. `TOMSELECT = {"DEFAULT_CONFIG": {"use_htmx": True}}` turns it on for every control, so a form htmx swaps in, and a page reached by htmx navigation, starts its controls; the package changes nothing to make this automatic. Each fetched form is given a prefix of its own, so a second copy does not repeat the first's ids.
- Where a dropdown opens, near the bottom of the window or of a modal, is django-tomselect's to decide; the stylesheet does not stop it being reached.

### What is not supported, and what stays django-tomselect's

- django-tomselect's token widget, `TomSelectTokenWidget`, which the stylesheet does not style. Its Bootstrap looks. A floating label, text attached to a control, buttons joined to it and a joined group that holds it: the README lists them as not supported (FS-010, FS-011).
- Of django-tomselect's plugins, the clear button (`PluginClearButton`) and the remove button (`PluginRemoveButton`) are drawn. Another plugin, such as the dropdown header or footer, the search input inside the dropdown or checkboxes beside the options, works and keeps django-tomselect's own look, and is styled when a project asks for it.
- On Django 6.1, django-tomselect's `{% tomselect_media %}` tag writes no links and logs an error, because form media holds objects where it expects strings; its files still arrive by path or through form media, and its controls work (https://github.com/django-mvp/django-mvp-forms/issues/148). A required control submitted empty reports an invalid choice, which is django-tomselect's message (https://github.com/django-mvp/django-mvp-forms/issues/146). django-tomselect writes `aria-describedby` naming a help-text element on a field that has none; the pack's own value wins on a field in error (issue 148). An option's text that a person supplied is escaped in the dropdown and in a tag exactly as django-tomselect escapes it. The package does not patch django-tomselect's scripts: where django-tomselect falls short, the gap is recorded as an issue in this repository.

### The rules every supported package shares

A supported package is a third-party Django package whose widgets the pack undertakes to draw well. django-tomselect is the first; django-controlled-vocabularies (FS-022), django-countries (FS-023), django-timezone-field (FS-024) and django-pint (FS-025) follow these rules and point here.

- **Never a dependency.** A supported package is never a required dependency of this package, and a project without it is drawn exactly as before. No module imports one, except the one module that draws a supported package's own fields and views, which imports it only where it is installed (`mvp_forms/countries.py`, FS-023, ADR 0073); `FORBIDDEN_MODULES` and `SUPPORTED_PACKAGE_MODULES` in `tests/test_pack/test_independence.py` hold this. An extra in `pyproject.toml` may name the release the pack is tested against.
- **At most one stylesheet of its own.** Where a supported package builds its controls in the browser under class names of its own, so that no template of the pack can reach them, the package may ship one stylesheet for that package's controls, and for no other reason (Article XIV; ADR 0042, carried on by ADR 0055 and ADR 0074). It styles those controls and the boxes that would cut them off, and nothing else, so a page with no control is drawn as before; it names no colour of its own, every colour, radius, border width and size coming from the daisyUI theme; the pack links it after each such control it draws, and on no page without one. Each supported package has a file of its own, and there is never one stylesheet for several. The pack's own templates still define no class and need no stylesheet. For `mvp_forms/tomselect.css`, `TestTheScopeOfTheStylesheet` holds every selector inside a control or a named exception, and `TestTheColoursOfTheStylesheet` holds that no declaration names a colour of its own.
- **Checked under the light and the dark theme.** The text such a stylesheet colours is held to the contrast standard of FS-026 (ADR 0033) under daisyUI's `light` and `dark` themes and under no other (ADR 0043): text to 4.5 to 1, a part that shows what a control is or what state it is in to 3 to 1, each ink and its surface read from the stylesheet itself through a named table and resolved with the arithmetic under `tests/legibility/`. A pairing that is daisyUI's own, such as a placeholder, is the exception ADR 0034 describes, and the dimmed content of a disabled control is measured and not held. There is no test that a state has a rule; a rule the table reads a colour from cannot go without the test failing (`TestTheLegibilityOfTheStylesheet`).
- **Its widget keeps its own layout.** Where a supported package's widget arranges its own parts and gives the developer a documented way to change that, the pack draws the parts it has a daisyUI class for and does not rearrange them, and the README names the developer's route where the package documents one (ADR 0053). django-countries' flag widget is drawn this way: its select is a daisyUI select and its flag image stays where django-countries puts it (FS-023).
- **Its templates are listed apart.** A template the pack ships under a supported package's directory extends or replaces one of that package's templates, names only that package's template of the same path, and is listed in the README's table "A supported package's templates", not with the pack's own (ADR 0044, ADR 0029); `tests/template_surface.py` compares the two tables with every template the package distributes.
- **Its tested release is stated in the README.** Each supported package's section of the README names the release the support is tested against, the least release the development dependencies name, with no period promised for a new one (ADR 0080). For django-tomselect that is 2026.6.2, which declares Django up to 6.0.

### How it is tested

- `tests/test_pack/test_tomselect.py` draws `TomSelectForm`, a field for each of the four widgets, through both renderers under django-tomselect's middleware: the class, the size, colour and variant stated for the form, the error state with no colour, the disabled attribute, the label and `aria-describedby`, a second draw, and the one link after what django-tomselect draws. `tests/test_pack/test_tomselect_grouping.py` reads the grouping template's settings in each widget's script, with the apps in either order and under a project template that extends it.
- `tests/test_pack/test_tomselect_stylesheet.py`, with `tests/tomselect_stylesheet.py`, reads the stylesheet into rules and checks its scope, its colours, the error colour over an invalid select and its legibility under `light` and `dark`.
- In a browser (`e2e`, ADR 0046), `tests/test_controlled_vocabularies_e2e.py` opens django-tomselect controls drawn for django-controlled-vocabularies' fields, and `tests/test_tomselect_e2e.py::TestTheClearButtonWithTheStylesheet` tabs to a django-tomselect control's clear button. No browser test opens a control in a modal, a table or swapped-in content, or tags and groups in one.

### Where the demo shows it

- The demo project's django-tomselect page, under Third-party support, shows one value, several values, tags and groups (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **The pack draws django-tomselect's own widgets**: no view, URL, field or widget of the package's, and django-tomselect is never a dependency.
- **One stylesheet, linked by the pack after each control**, because a page that drew a control without it could not show its results (ADR 0074); it draws Tom Select controls from either source (ADR 0055) and is never shared with another package (ADR 0042).
- **Legibility is checked under `light` and `dark` only**: the stylesheet names no colour of its own, so under another theme it draws what that theme gives a stock control (ADR 0043).
- **Grouping by a template that extends django-tomselect's**, the one place the package adds behaviour, retired if django-tomselect gains a setting for it (ADR 0044).
- **Two plugins are drawn**, the clear and the remove button; the rest keep django-tomselect's look until a project asks.
- **htmx start-up is django-tomselect's `use_htmx`**, set once; the package adds nothing to make it automatic.
- **Floating labels, attached text and joins are left out**, as are the token widget and the Bootstrap looks.
- **django-tomselect's own behaviours are recorded as issues and not patched**.
- **A supported package's widget keeps its own layout** (ADR 0053), and **its tested release is stated in the README**, with no period promised (ADR 0080).

## Out of scope

- The package's own Tom Select widgets, the start-up script, the copy of Tom Select it ships and the rules of `mvp_forms/tomselect.css` both kinds of control share: FS-019. django-controlled-vocabularies' concept fields: FS-022. Country controls, `CountryAutocomplete` and `country_config`: FS-023. The timezone control: FS-024. django-pint's quantity fields: FS-025.
- The field frame, its label, help text and errors: FS-001. A stock select, and a select that shows its label inside its frame: FS-002. How a size, colour and variant are stated: FS-006. `Modal`: FS-005. Formsets drawn as a table: FS-007. Floating labels: FS-010. Attached text and joins: FS-011. The toolbar dropdown and its rules in the same stylesheet: FS-020.
- Legibility under every theme, and the arithmetic under `tests/legibility/`: FS-026. Replacing one of the pack's templates: FS-027. The demo project and its django-tomselect page: FS-028.

## Code

- `mvp_forms/templatetags/daisyui.py` (`FieldInput.components`, `FieldInput.is_django_tomselect`, `FieldInput.stylesheet`, `FieldInput.attached_tag`, `FieldInput.render`)
- `mvp_forms/static/mvp_forms/tomselect.css` (the wrapper, the loading ring, tags, the remove and clear buttons, the dropdown's lines, `.create`, group headings, `[id$="_sr_status"].visually-hidden`, the error colour over `[aria-invalid="true"]`, `.modal-box` and `.overflow-x-auto` while a dropdown is open)
- `mvp_forms/templates/django_tomselect/tomselect.html`
- `mvp_forms/widgets.py` (`TOM_SELECT_STYLESHEET`)
- `pyproject.toml` (`django-tomselect>=2026.6.2` in the development dependencies and the `tomselect` extra)
- Tests: `tests/test_pack/test_tomselect.py` (`TestTheSelect`, `TestTheRequest`), `tests/test_pack/test_tomselect_grouping.py` (`TestTheGroupingTemplate`), `tests/test_pack/test_tomselect_stylesheet.py` (`TestTheStylesheetReader`, `TestWhatTheStylesheetDeclares`, `TestTheScopeOfTheStylesheet`, `TestTheColoursOfTheStylesheet`, `TestAControlInError`, `TestTheLegibilityOfTheStylesheet`) and `tests/tomselect_stylesheet.py` (`NAMED_EXCEPTIONS`), `tests/test_pack/test_independence.py` (`FORBIDDEN_MODULES`, `SUPPORTED_PACKAGE_MODULES`, `TestDistributedFiles`), `tests/template_surface.py` (`SUPPORTED_DIRECTORIES`), `tests/test_pack/test_template_list.py`, `tests/test_tomselect_e2e.py` (`TestTheClearButtonWithTheStylesheet`), `tests/test_controlled_vocabularies_e2e.py`; forms in `tests/forms.py` (`TomSelectForm`)
- Demo: `demo/docs/third-party-support/django-tomselect.md`; `demo/examples/third_party/tomselect.py` (`ResearchForm`, `TagsField`)
- README: "django-tomselect" ("What to install and load", "One look", "Size, colour, variant and state", "Plugins", "Tagging", "Grouping", "In a modal and in a table", "Loaded by htmx", "What is not supported", "The release tested"); "A supported package's templates"
- `CONTEXT.md`: "Supported package", "Tagging", "Option group", "Tom Select control"
- `CONSTITUTION.md`: Article XIV
- ADRs: `docs/adr/0042-one-optional-stylesheet-for-each-supported-package.md` (superseded by `0055-one-stylesheet-draws-tom-select-controls-from-either-source.md`, in part by `0074-the-pack-links-the-tom-select-stylesheet-after-each-django-tomselect-control.md`), `0043-a-supported-packages-stylesheet-is-checked-under-light-and-dark.md`, `0044-grouping-is-added-by-extending-django-tomselects-template.md`, `0053-a-supported-packages-widget-keeps-its-own-layout.md`, `0074-the-pack-links-the-tom-select-stylesheet-after-each-django-tomselect-control.md`; `0073-an-autocomplete-view-for-a-supported-package.md` and `0080-tested-versions-are-stated-and-no-support-is-promised.md`, which the shared rules follow
