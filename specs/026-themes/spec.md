# FS-026: Legible under every daisyUI theme

**Serves**: G5 (Forms follow whichever daisyUI theme the host project uses, with no per-theme work)

A host project chooses its daisyUI theme and the pack has no say in it. The pack names only daisyUI's semantic colours, so a form follows whichever theme is in force, and the pack sets none, writes none and ships none. Under each of the 35 themes built into the daisyUI release the suite is pinned to, light and dark, a person filling in a form can read every piece of text the pack's templates colour by their own choice: labels, legends, help text, form text, attached text, table headers, tabs and the alert that holds a form's errors. Where something falls short, the pack writes another stock daisyUI class if one passes under every theme; where none does, because the shortfall is in daisyUI's own drawing of a control or in a colour the developer chose, the pack adds no style of its own and publishes the pairing, with the themes it falls short under, in a table in the README. The standard is WCAG 2.2 level AA, settled by calculation from the colours daisyUI publishes for each theme, and the check stays in the test suite: a change to a template, or a new daisyUI release, that leaves anything below the standard and unpublished fails it, and so does a published shortfall that has since been repaired. The host project does nothing per theme, before or after. A contributor of the package reads the check's failures and prints the table it expects.

## User stories

### US-1 — A person reads a form under whichever theme the host project chose — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A form on a page under daisyUI's `retro` theme: the help text under a field and the error under an invalid one are both drawn in the theme's text colour, and the invalid input's border takes the error colour.

**Acceptance scenarios**

1. **Given** any shipped theme and a form drawn with no choice stated, **When** the pairings of its labels, legends, required markers, help text, form text, input values and placeholders are measured on the theme's page background, **Then** each meets the standard or is a known exception.
2. **Given** any shipped theme and a bound form with field errors and form-wide errors, **When** the pairings of the error text and of the invalid inputs are measured, **Then** each meets the standard or is a known exception.
3. **Given** any shipped theme and a form with a disabled field and a read-only field, **When** the pairings are measured, **Then** the label and help text of each, and the read-only input, meet the standard or are known exceptions, and the dimmed content of the disabled control is measured and reported without being held to the figure.
4. **Given** any shipped theme and a layout using tabs, an accordion, a modal, an alert and a collapsible fieldset, **When** the pairings of everything the pack draws for them are measured, each on the surface that container draws, **Then** each meets the standard or is a known exception, the dot that marks a tab or an accordion group holding an error included.
5. **Given** any shipped theme and a formset drawn stacked and as a table, **When** the pairings of its headings, cells, per-form errors and formset-wide errors are measured, **Then** each meets the standard or is a known exception.
6. **Given** any shipped theme and each colour and variant the pack offers, **When** an input or a button drawn with it is measured, **Then** it meets the standard or is a known exception.
7. **Given** any shipped theme and a boolean field drawn as a checkbox, a toggle and a switch, **When** the part that shows its state is measured turned on and turned off, **Then** it meets the standard or is a known exception.
8. **Given** any shipped theme and a rating, a range slider, and the scale, pills, chips and cards of the choice widgets, **When** a star is measured lit and unlit, the slider's track and thumb are measured, and each choice is measured chosen and not, with a chosen card's text on its tint, **Then** each meets the standard or is a known exception.
9. **Given** the text the pack's templates colour by their own choice, **When** it is measured under each shipped theme, **Then** it meets 4.5 to 1 under every one, and none of it is a known exception.

### US-2 — A developer changes the theme and changes nothing for the pack — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a host project that moves from one shipped theme to another, **When** its forms are drawn, **Then** the pack's output is the same markup under both, and the host project has changed no setting, class or template for the pack.
2. **Given** a host project with a theme it wrote itself, or a shipped theme it altered, **When** its forms are drawn, **Then** the pack's output is the same markup as under any other theme.

### US-3 — A developer reads what the pack promises under a theme — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A developer choosing between `corporate` and `cupcake` reads the README's "Themes" and finds that a `primary` border falls short of 3 to 1 under `cupcake` and not under `corporate`.

**Acceptance scenarios**

1. **Given** the README, **When** a developer reads its "Themes", **Then** it states what is measured, the standard, which themes, how a disabled control is treated, and what a host project with a theme of its own should know.
2. **Given** the known exceptions the check holds, **When** they are compared with the table in the README, **Then** the two are the same.
3. **Given** a colour or variant the developer means to state with `FormChoices` or `Choice`, **When** they read the table, **Then** they find under which shipped themes that colour falls short, and on what.

### US-4 — A contributor learns from the test suite that a change makes a form hard to read — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A contributor moves a pack template's help text off `text-base-content` and runs `uv run pytest`; the check fails under the themes where the bare `label` falls short, naming the form state, the theme and the pairing.

**Acceptance scenarios**

1. **Given** the package as it is, **When** the test command is run, **Then** the check measures every form state the catalogue draws under every shipped theme, and passes.
2. **Given** a change that puts a pairing below the standard under a shipped theme, **When** the test command is run, **Then** it fails, and the failure names the form state, the theme, the pairing, its ratio and the figure.
3. **Given** a known exception whose pairing now meets the standard, **When** the test command is run, **Then** it fails until the row is removed from the README.
4. **Given** a pairing that falls short and is not in the README's table, **When** the test command is run, **Then** it fails, and nothing becomes a known exception without a person adding it to the table.
5. **Given** the themes file replaced with one that adds a theme or changes a theme's colours, **When** the test command is run, **Then** the new or changed theme is measured with the rest.
6. **Given** a pack template that writes a daisyUI class the reader has no row for, or one no drawn state writes, **When** the test command is run, **Then** it fails and names the class.
7. **Given** the same pinned daisyUI release and the same package, **When** the test command is run twice, on any supported Python and Django, **Then** the check gives the same result both times.

### US-5 — A contributor prints the table the check expects and the dimmed ratios — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the package, **When** a contributor runs `uv run python -m tools.legibility`, **Then** it prints the known-exceptions table between its two markers as the check would write it, then each disabled control's dimmed pairings with their ratio under every shipped theme.
2. **Given** a shortfall that no stock daisyUI class repairs, **When** the contributor pastes the printed table between the README's two markers, **Then** the README and the check agree again.

### US-6 — A contributor has the check measure what the package's scripts colour

Issue: https://github.com/django-mvp/django-mvp-forms/issues/337

The characters-left line's script swaps `text-base-content` for another class over the limit, and the image input's script dims the preview with `opacity-50` while the file is to be removed; today the check reads neither.

**Acceptance scenarios**

1. **Given** a class one of the package's scripts writes on something a person has to make out, **When** the test command is run, **Then** the check reads it in each state the script draws, under every shipped theme, as it reads a class a template writes.
2. **Given** a script that starts writing a daisyUI class the reader has no row for, **When** the test command is run, **Then** it fails and names the class.

## Behaviour

### What is measured

- A **form state** is one thing the pack draws, in one condition a person can meet it in; a **pairing** is one thing a person has to make out together with the surface directly behind it; a **shipped theme** is a theme built into the pinned daisyUI release, light or dark, used as daisyUI publishes it (`CONTEXT.md`). Each pairing is measured once per shipped theme.
- `Catalogue.states` in `tools/legibility/catalogue.py` draws every entry of `STATES` (`tests/test_pack/test_independence.py`) through `{% crispy form %}` or `{{ form|crispy }}`, the forms of disabled and read-only fields (`Catalogue.disabled`), the inputs once per colour, variant and size from `Modifiers.tables` (`Catalogue.inputs`), the choice widgets, a rating and a range once per colour and size (`Catalogue.sweeps`), the buttons once per size, colour and variant (`Catalogue.buttons`), and an alert in each colour with its dismiss button (`Catalogue.alerts`). `TestCatalogue` and `TestCatalogueChoiceWidgets` hold that every class of the modifier tables, every component and error modifier, a disabled control of each kind, a read-only input, a rating and a range plain, in error and disabled, and every chosen choice widget in every colour are drawn.
- `Reader` in `tools/legibility/reader.py` walks each drawn form the way a browser's cascade would, with the text colour and the surface inherited down the tree, and `Reader.paints` says what each daisyUI class the pack writes does to them, read from daisyUI's stylesheet for the pinned release. Text an element holds yields a text pairing; a control yields a pairing for its boundary and for each state a person can put it in, whatever the markup happened to have: a checkbox ticked and not, a radio chosen and not, a toggle on and off, a tab chosen and not, a star lit and unlit, a choice chosen and not.
- The surface is the theme's page background, `base-100`, or the surface the pack itself draws there: an accordion group or fieldset panel (`base-200`), a modal's box, the error alert's tinted fill, a button, a chosen card's tint, the wrapper around attached text. A pairing inside nested surfaces is measured against the one directly behind it. A form the host project places on another surface, such as a coloured card, is the host project's to check.
- A field in error is measured as a field in error: the error modifier takes the place of a colour the developer chose (FS-006), and its border is measured in the error colour.
- A class the developer supplied on a form, a layout object or a widget is passed over, and an `Alert` the developer gave a colour of their own is not measured, though the dismiss button the pack puts in it is, on the alert's fill. Text a developer writes into a layout, such as raw HTML, carries whatever the developer gave it.

### The standard

- The standard is the minimum contrast WCAG 2.2 sets at level AA (ADR 0033): 4.5 to 1 for text, and 3 to 1 for a part of a control that shows what it is or what state it is in. Those parts are the border of an input, a select, a textarea and a file input, the border of a checkbox or radio that is off, a toggle that is off, the mark and fill of each when on, a rating's stars, lit and unlit, a range's track and thumb, the arrow of a select and of an accordion group, the bar under the chosen tab, and the dot that marks a tab or an accordion group holding an error. A button is held by its text alone. A field drawn with the ghost variant has no border by daisyUI's design, so none is measured for it.
- Nothing the pack draws is large text in WCAG's sense (24px, or 18.66px bold; the largest is `btn-xl` at 22px), so every piece of text is held to 4.5 to 1.
- A disabled control is dimmed by daisyUI from the `disabled` attribute. Its own content, its text, border and mark, is measured and reported for every shipped theme and never held to the standard; its label and help text are held. daisyUI does not dim a disabled rating, and its stars are measured and not held in the same way.
- Focus rings, hover and the pressed moment are daisyUI's, the same for every component, and are not form states here. Whether a pairing passes is a calculation from the theme's published colours; nobody decides it by looking at a page.

### What the pack writes so that its own text passes

- Text the pack colours by its own choice is drawn in the theme's `base-content` (ADR 0035): help text, the label of a single checkbox, the labels of a radio or checkbox group, attached text, table headers, tabs and the text of the error alert carry `text-base-content`, which beats the 60% at which daisyUI draws `label` text and the 50% of a tab that is not chosen. A radio draws its ring and dot in the text colour around it, so the class on a group's labels reaches them too. `base-content` passes on `base-100` and `base-200` under every shipped theme, and on the error alert's tinted fill.
- A field's errors (`daisyui/field_messages.html`), the required marker (`daisyui/required_marker.html`) and a table row's errors carry no colour class, because the theme's error colour as text falls short against the page under many themes. An error is marked by the input's error modifier, which colours its border, by `aria-invalid`, by where the message sits, by the dot on a tab or group holding one, and, for the errors of the form as a whole, by the alert at the top of the form.
- A class is written as a repair only when it brings a pairing up to the standard under every shipped theme. The pack never repaints a control with a utility such as `border-base-content`, and never writes a colour or a variant as a repair: those are the developer's to state (FS-006). Every class the pack writes is still checked against daisyUI's class lists (FS-001).

### Known exceptions

- A **known exception** is a pairing that falls short under a named shipped theme and that no stock daisyUI class would bring up to the standard (ADR 0034). The README's "Themes" holds the only list, a table between `<!-- known-exceptions:start -->` and `<!-- known-exceptions:end -->` with the columns *Pairing*, *Seen on* and *Themes*. A pairing is named by what is drawn, in which of the theme's colours and on which surface, such as "border, `primary` on `base-100`", so form states that draw the same thing share one row; *Seen on* names the kinds of element, such as `input` or `btn`.
- The check compares the table with what it measured in both directions: a shortfall not in the table fails (`KnownExceptions.unlisted`), and a row that no longer falls short fails (`KnownExceptions.stale`). Every theme the table names must be a shipped theme. What is left in the table is daisyUI's drawing of a control (borders at 20% of the text colour, a toggle that is off, an unlit star, a range's empty track, a placeholder at 50%) or a colour the developer chose for a control or a button; whether the pack should strengthen the borders is the open question https://github.com/django-mvp/django-mvp-forms/issues/119.

### The themes

- The colours come from `tests/data/daisyui-themes.css`, daisyUI's own `themes.css` kept verbatim, whose banner names its release (today 5.8.3, 35 themes). `Themes.shipped` in `tools/legibility/themes.py` reads every theme in it with its `color-scheme` and its twenty colours, and `TestThemes::test_the_themes_and_the_class_list_are_the_same_version` holds it to the newest of the daisyUI class lists. A contributor replaces the file with the `themes.css` of the same patch release whenever the newest class list changes (README "The daisyUI class lists"), and a theme daisyUI adds, changes or removes comes under the check, or leaves it, with that refresh; a known exception naming a removed theme has to leave the README with it.
- A theme the host project writes or alters is not measured. The pack's own text is drawn in `base-content` on `base-100` and `base-200`, so such a theme reads the same where its `base-content` reaches 4.5 to 1 on both; the borders, marks and buttons that take a colour of the theme, and a colour or variant the developer states, depend on that theme's own colours. The README says so. No template or module of the package writes `data-theme` or a `theme-controller` (`TestDistributedFiles::test_no_template_or_module_writes_a_theme`).

### Running the check

- The check is ordinary pytest, run by `uv run pytest` in the jobs the repository already has, on every Python and Django of its matrix. It needs no browser, no network and no dependency: the conversion from daisyUI's `oklch()` values to a WCAG ratio, mixing in OKLab, compositing a see-through colour on its surface before clipping to the sRGB gamut, and the luminance weights are written in `tools/legibility/colours.py` and held by fixed reference vectors. It has no clock and no randomness.
- `tests/test_pack/test_legibility.py` holds the check. `TestEveryTheme` asserts, theme by theme, that `KnownExceptions.failures` is empty, and a failure lists each held pairing that falls short with its form state, theme, pairing, ratio and figure. `TestPublishedExceptions` compares the README's table with what was found, `TestRepairs` holds the pack's own text to the standard under every theme with no exception, `TestTheCheckCatches` shows that a help text that lost `text-base-content`, a stale row, an unlisted shortfall, a theme added to the pinned text and a class with no row in `Reader.paints` are each caught, and `TestCoverage` holds that every daisyUI class a template writes is drawn by a state and that every disabled control has dimmed pairings under every theme. A class with no row raises `Uncovered`, naming the class and the state.
- `uv run python -m tools.legibility` (`tools/legibility/__main__.py`) prints the table as the check would write it, between its markers, then the ratio of each disabled control's dimmed parts under every theme. When the check fails, the contributor repairs the markup with a stock daisyUI class that passes under every theme or, where none exists, pastes the printed table between the README's markers. The suite never adds an exception itself.

### What the check does not see

- The catalogue draws the server's markup and the reader skips `script` and `style`, so what the package's scripts write in the browser is not measured: the characters-left line's colour over the limit (FS-013) and the image input's dimmed preview (FS-012). US-6 asks for it (https://github.com/django-mvp/django-mvp-forms/issues/337).
- Tom Select controls, the package's own (FS-019) and django-tomselect's (FS-021), are drawn by `mvp_forms/tomselect.css`, a stylesheet of the package's that names no colour of its own. Its text is held to this standard under daisyUI's `light` and `dark` themes only, by FS-021's `TestTheLegibilityOfTheStylesheet`, with the arithmetic under `tools/legibility/` (ADR 0043); under the other shipped themes it draws what each theme's variables give a stock control, and nothing measures it there. Its group headings, drawn at 70% of `base-content`, fall short of 4.5 to 1 under six other themes (https://github.com/django-mvp/django-mvp-forms/issues/337). FS-019 and FS-021 leave to this specification whether a control's text stays legible under every theme, and this is where it stands.

### The demo project

- The demo project's theme switch, in the top bar, changes every page and every live example on it; it offers `light`, `dark`, `corporate` and `dracula`, not every shipped theme. It is the demo project's, not the package's (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **WCAG 2.2 level AA, by calculation** from the theme's published colours, in the test suite (ADR 0033); level AAA, a perceptual measure and judging by eye are rejected.
- **Every theme in the pinned daisyUI release**, refreshed with the class lists; no custom theme is measured.
- **A shortfall in daisyUI's own drawing is published, never patched** (ADR 0034), and the README's table is the only list, compared with what is measured in both directions.
- **The pack's own text is drawn in `base-content`** and errors carry no colour class (ADR 0035); a control is never repainted with a utility, and no colour is written as a repair.
- **A disabled control's own content is measured and not held**; its label and help text are.
- **The check reads the drawn markup through a table of what each class paints**, so a class with no row stops the suite; a hand-written list of pairings, a headless browser and a CSS engine are rejected.
- **The colour maths is written in the test suite**, with no colour library.
- **A supported package's stylesheet is checked under `light` and `dark` only** (ADR 0043).

## Out of scope

- The field frame, its label, help text and errors, and the daisyUI class lists every class is checked against: FS-001. Django's own fields, including the inputs drawn without a daisyUI class: FS-002. Fieldsets, `FormText` and buttons: FS-003. Tabs, accordion, modal, alert and the error dot: FS-005. How a size, colour and variant are stated: FS-006. Formsets: FS-007. Checkbox, toggle and switch: FS-008. Rating and range slider: FS-009. Choice widgets: FS-015.
- The characters-left line and its colour over the limit: FS-013. The image input: FS-012. The package's Tom Select widgets and the rules of `tomselect.css` both kinds of control share: FS-019. django-tomselect, and the rules every supported package shares, its stylesheet's light-and-dark check among them: FS-021.
- Replacing one template: FS-027. The demo project, its theme switch and its pages: FS-028.
- A theme the host project writes or alters; anything outside the form; shipping a stylesheet, a class or a theme for the pack's templates; accessibility beyond contrast, such as label ties, announced errors and keyboard use, which each feature specifies.

## Code

- `mvp_forms/templates/daisyui/field_body.html`, `daisyui/field_messages.html`, `daisyui/required_marker.html`, `daisyui/errors.html`, `daisyui/errors_formset.html`, `daisyui/table_inline_formset_table.html`, `daisyui/layout/tab-pane.html`, `daisyui/layout/fieldset.html`, `daisyui/widgets/group_options.html`, `daisyui/widgets/clearable_file_input.html` (where `text-base-content` is written, and where no colour class is)
- `tools/legibility/`: `catalogue.py` (`Catalogue`, `DrawnState`), `reader.py` (`Reader`, `Reader.paints`, `Uncovered`, `UNREAD`), `pairings.py` (`Ink`, `Pairing`, `Element`, `Measurement`), `colours.py` (`Colour`), `themes.py` (`Themes`, `Theme`, `THEMES_CSS`), `exceptions.py` (`KnownExceptions`), `__main__.py`
- `tests/data/daisyui-themes.css`; `tests/data/daisyui-classes-5.0.txt`, `tests/data/daisyui-classes-5.8.txt`
- Tests: `tests/test_pack/test_legibility.py` (`TestEveryTheme`, `TestPublishedExceptions`, `TestRepairs`, `TestTheCheckCatches`, `TestCoverage`); `tools/test_legibility/` (`test_catalogue.py` `TestCatalogue`, `TestCatalogueChoiceWidgets`; `test_reader.py` `TestReader`, `TestReaderAlerts`, `TestReaderInputs`, `TestReaderChoiceInputs`, `TestReaderRatings`, `TestReaderRanges`, `TestReaderButtons`, `TestReaderTabsAndGroups`, `TestReaderDisabled`, `TestReaderOwn`, `TestReaderChoiceWidgets`; `test_pairings.py`; `test_colours.py` `TestColour`; `test_themes.py` `TestThemes`; `test_exceptions.py` `TestKnownExceptions`); `tests/test_pack/test_independence.py` (`STATES`, `TestDistributedFiles::test_no_template_or_module_writes_a_theme`)
- README: "Themes" (and its known-exceptions table); "Contributing" › "The daisyUI class lists"
- `CONTEXT.md`: "Theme", "Colour", "Form state", "Shipped theme", "Pairing", "Standard", "Known exception"
- ADRs: 0033, 0034, 0035, 0043
