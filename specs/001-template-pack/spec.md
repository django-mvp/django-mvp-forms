# FS-001: The daisyUI template pack

**Serves**: G1 (Any Django form or formset draws as correct daisyUI markup with no per-form work), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology), G6 (The pack works in any daisyUI project, with or without django-mvp), G7 (The package keeps pace with current Django, django-crispy-forms and daisyUI releases)

The package is a template pack for django-crispy-forms, selected by the name `daisyui`. A developer installs it, adds it to `INSTALLED_APPS` beside django-crispy-forms, selects the pack with two settings, and every form they hand to django-crispy-forms is drawn as daisyUI markup with no layout and no change to the form. Every field is drawn inside one frame: its label, a required marker, its help text and its errors, tied to the input so a person using assistive technology hears them with the field. The pack draws the form element, its CSRF token and the errors that belong to the whole form, and it follows the `FormHelper` settings that govern them. Its templates are plain Django templates that need no stylesheet and import nothing from django-mvp, so the pack works on any page that loads daisyUI, from daisyUI's CDN install with no build step or from a project's own Tailwind build, which the package's Tailwind source file feeds. Every class it writes is checked against daisyUI's own class lists. The README says which versions of Python, Django, django-crispy-forms and daisyUI the test suite runs on, and promises nothing about any other. Every word the package itself draws is translatable. This frame, the form and these rules are what every later feature draws through; the fields Django ships are FS-002's.

## User stories

### US-1 — A developer installs the package and selects the pack — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a project with django-crispy-forms and this package in `INSTALLED_APPS`, `CRISPY_ALLOWED_TEMPLATE_PACKS = ["daisyui"]` and `CRISPY_TEMPLATE_PACK = "daisyui"`, **When** an ordinary Django form is drawn with `{{ form|crispy }}`, **Then** the pack draws it, and no layout, helper, mixin, base form class or change to a field was needed.
2. **Given** the README's Installation and Quickstart sections, **When** a developer follows them in a project whose pages load daisyUI, **Then** the steps as written produce a form drawn by the pack.
3. **Given** the README's "Template pack `daisyui`" section, **When** it is read, **Then** it names the pack, the settings that select it and the inputs it draws.
4. **Given** a project that has not allowed `daisyui` in `CRISPY_ALLOWED_TEMPLATE_PACKS`, **When** a template asks django-crispy-forms for the pack by name, **Then** django-crispy-forms' own error is raised, unchanged.
5. **Given** the package installed with its `timezone`, `countries` or `tomselect` extra, **When** its metadata is read, **Then** the extra adds django-timezone-field, django-countries or django-tomselect at the release the package is tested against, and none of them is a dependency without its extra.

### US-2 — A person hears what each field is called, whether it is required, its help text and its errors — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

Someone filling in a form with a screen reader moves to a field and hears its name, that it is required, what its help text says and, after a failed submission, what was wrong. Someone looking at the form sees the same four things placed with the field.

**Acceptance scenarios**

1. **Given** a field with a label, **When** it is drawn, **Then** the label is tied to the input, so activating the label focuses the input and assistive technology reads the label as the input's name.
2. **Given** a required field of one input, **When** it is drawn, **Then** its label carries a marker that an optional field's does not and that assistive technology skips, and the input carries `required`, or `aria-required="true"` when the form turns the browser's required check off. (A required group of options: FS-002 US-5.)
3. **Given** a field with help text, **When** it is drawn, **Then** the help text appears with the field and the input names it as its description.
4. **Given** a bound form in which a field failed validation, **When** it is drawn, **Then** every error message for that field appears with the field, the input is marked invalid, names the errors as part of its description, and is drawn in daisyUI's error state.
5. **Given** a field with both help text and errors, **When** it is drawn, **Then** the input's description names both.
6. **Given** a field with no help text and no errors, or a form whose helper turns errors off, **When** it is drawn, **Then** the input's description names nothing that is not on the page.
7. **Given** help text the form's author marked safe, **When** it is drawn, **Then** its markup is kept. **Given** a label, help text or error message holding markup that is not marked safe, **When** it is drawn, **Then** it is escaped.
8. **Given** two forms on one page with different prefixes, **When** they are drawn, **Then** every label, help text and error points at its own input and no two elements share an id. **Given** a form with `auto_id=False`, **When** it is drawn, **Then** the pack writes no id at all.
9. **Given** a field whose label is empty, **When** it is drawn, **Then** no empty label element is left and the input is still drawn.

### US-3 — A person reads long labels and help text on a narrow page — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field with long help text, **When** it is drawn on a narrow page, **Then** the help text wraps onto as many lines as it needs and the form is no wider than the page.
2. **Given** a single checkbox, an option of a radio or checkbox group, or the removal checkbox of a file input, each with a long label, **When** it is drawn, **Then** the label wraps and its input stays centred beside the lines, as daisyUI draws it.
3. **Given** text attached to an input (FS-011), **When** it is drawn, **Then** it stays on one line.

### US-4 — A person learns why a form was refused when no single field is to blame — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a bound form with one or more errors that belong to the whole form, **When** it is drawn, **Then** each appears once, in one element with `role="alert"` ahead of the fields and outside every field's frame, and is escaped.
2. **Given** a form with no form-wide errors, **When** it is drawn, **Then** no alert element is drawn.
3. **Given** a field error, **When** the form is drawn, **Then** it is shown with its field and not in the alert.

### US-5 — A developer draws a form any way django-crispy-forms offers, and the pack follows the helper — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a template that asks for a form's errors on their own with `{{ form|as_crispy_errors }}`, **When** it renders, **Then** the form-wide errors are drawn in the same alert.
2. **Given** a form drawn with `{% crispy form %}` and no helper settings, **When** it renders, **Then** it is wrapped in a `<form>` element that carries a CSRF token. **Given** a helper whose method is GET, **When** the form is drawn with the tag, **Then** no token is drawn.
3. **Given** a helper that sets `form_method`, `form_action`, `form_id`, `form_class` or `attrs`, **When** the form is drawn with the tag, **Then** the `<form>` element carries them. **Given** a form holding a file field, **When** it is drawn with the tag, **Then** the element is `multipart`.
4. **Given** a helper with `form_tag = False`, **When** the form is drawn, **Then** its fields are drawn with no `<form>` element. **Given** `disable_csrf = True`, **When** the form is drawn, **Then** the element is drawn with no token.
5. **Given** a helper with `form_show_labels = False`, **When** the form is drawn, **Then** no visible label is drawn and each input is named by an `aria-label` holding the label's text, unless the widget sets its own. (What a select shows instead: FS-002 US-9.)
6. **Given** a helper with `form_show_errors = False`, **When** an invalid form is drawn, **Then** no field error, no form-wide error and no error modifier is drawn.
7. **Given** a helper that sets `label_class` or `field_class`, **When** the form is drawn, **Then** each label carries the label class and each input sits in an element carrying the field class. Without `field_class` no such element is drawn.
8. **Given** a helper that sets `form_error_title`, **When** a form with form-wide errors is drawn, **Then** the title is drawn inside the alert, escaped. **Given** `include_media = False`, **When** the form is drawn, **Then** the form's media is left out, and otherwise it is drawn once.
9. **Given** a helper that sets `help_text_inline` or `error_text_inline`, **When** the form is drawn, **Then** nothing changes.

### US-6 — A developer uses the pack in any daisyUI project, with or without django-mvp — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A developer whose project is not built on django-mvp, and whose pages load daisyUI through its documented CDN install with no build step, installs the package and selects the pack. The forms draw correctly.

**Acceptance scenarios**

1. **Given** a project with only django-crispy-forms and this package installed, and neither django-mvp, django-cotton nor daisy-cotton, **When** a form is drawn with the pack, **Then** it draws with its fields and its alert, without error.
2. **Given** a form drawn with the pack in any of its states, **When** the classes the pack wrote are collected, **Then** each is a class in daisyUI's class list for every tested daisyUI version, or a Tailwind utility the class test names.
3. **Given** a page that loads daisyUI's documented CDN install (its stylesheet and Tailwind's browser build) and nothing else for styling, **When** a form is drawn on it with the pack, **Then** every part of each field is styled with no build step in the host project.
4. **Given** the package as distributed, **When** its templates and modules are read, **Then** no template outside `mvp_forms/templates/cotton/` uses a django-cotton or daisy-cotton tag, include or parent template, no template loads django-mvp's tags, and no module imports django-mvp, django-cotton or daisy-cotton.
5. **Given** the package's static directory, **When** it is read, **Then** it holds the package's own scripts and stylesheets and the vendored copy of Tom Select, and nothing else.

### US-7 — A developer's own Tailwind build produces every class the pack writes — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a project built with django-mvp, **When** it names the package to django-mvp's `mvp_tailwind`, **Then** the Tailwind source file is found through `MvpFormsConfig.tailwind_css`.
2. **Given** any other project with its own Tailwind build, **When** its entry stylesheet imports `mvp_forms/tailwind/index.css` from the installed package, **Then** the build scans the package for the classes it writes.
3. **Given** the Tailwind source file, **When** it is read, **Then** it lists classes and defines no rule of its own, carries no theme and no daisyUI, and leaves out the vendored Tom Select build.
4. **Given** a build that imports the file, **When** it runs, **Then** every class written in the pack's templates, every class built in its Python, and every class in a drawn form gets a rule.

### US-8 — A developer reads which versions the package is tested with — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the README's "Tested versions" section, **When** it is read, **Then** it names in one sentence the Python versions, Django release series, django-crispy-forms release and daisyUI major version the test suite runs on, and promises nothing about a release it does not name.
2. **Given** the trove classifiers and `requires-python` in `pyproject.toml` and the test matrix in `.github/workflows/tests.yml`, **When** they are read beside the README, **Then** they name the same Python versions and Django release series.
3. **Given** the package's metadata, **When** it is read, **Then** it requires a minimum Django and django-crispy-forms and sets no upper limit, so a newer release than any the README names installs.
4. **Given** the class lists kept for the oldest and the newest daisyUI minor version the suite is tested with, **When** the suite runs, **Then** every daisyUI class the pack writes is checked against each list, and a class missing from one fails naming the class.

### US-9 — A contributor adds or refreshes a daisyUI class list — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a daisyUI minor version, **When** a contributor runs `uv run python -m tools.daisyui_classes <minor version>`, **Then** it finds the newest patch release of that minor version, reads the stylesheet daisyUI publishes for it, and writes `tests/data/daisyui-classes-<minor version>.txt`, one class per line, under a header naming the release, the address it was read from and the command.
2. **Given** a stylesheet, **When** its class names are read, **Then** escaped characters are undone, every class of a compound selector is found, and nothing inside a declaration, an `@layer` or `@container` name or a number is read as a class.
3. **Given** a version that is not two numbers, or a minor version the registry does not know, **When** the command runs, **Then** it is refused, the first before anything is read from the network. **Given** no version, **When** the command runs, **Then** it prints a usage line and exits with 2.
4. **Given** a stylesheet that cannot be written as a list, **When** the command runs, **Then** the existing list is left as it was.
5. **Given** a new list in `tests/data/`, **When** the suite runs, **Then** every comparison against daisyUI's classes runs once for it as well, with nothing else changed, and the versions are taken oldest first by number.

### US-10 — A developer translates the words the package draws — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** any word the package itself draws, such as the names of a date's three selects, the image input's buttons and messages, the characters-left phrases or a container's close button, **When** the package's catalogue is read, **Then** the word is in `mvp_forms/locale/en/LC_MESSAGES/django.po`, and a project translates it through its own catalogue.
2. **Given** a widget setting that takes words, such as a Tom Select placeholder, a scale's end labels or a range's separator, **When** it is given a lazy translation, **Then** the words are turned into text when the form is drawn, in the language of the request.
3. **Given** words that come from Django, such as the hidden-field message or the words of a clearable file input, **When** they are drawn, **Then** they are Django's and translated by Django's catalogues.

### US-11 — A developer is told when the pack is not selected — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/372

Issue: https://github.com/django-mvp/django-mvp-forms/issues/341

**Acceptance scenarios**

1. **Given** a project whose settings have no `CRISPY_TEMPLATE_PACK`, **When** Django's checks run, **Then** a warning with the id `mvp_forms.W001` names the setting and the value to give it.
2. **Given** a project whose `CRISPY_TEMPLATE_PACK` is `DaisyUI` or any other case variant of `daisyui`, **When** Django's checks run, **Then** a warning with the id `mvp_forms.W002` says the pack is named in lower case.
3. **Given** a project whose `CRISPY_TEMPLATE_PACK` names another pack, **When** Django's checks run, **Then** nothing is reported, because a form may ask for this pack by name.
4. **Given** a project without django-countries, **When** `mvp_forms.countries` is imported, **Then** an `ImportError` names django-countries and the `countries` extra to install.
5. **Given** the README's Quickstart, **When** nothing is drawn, **Then** it lists what to check, and it states that `CRISPY_TEMPLATE_PACK` selects the pack and `CRISPY_ALLOWED_TEMPLATE_PACKS` is checked when a template names a pack.

## Behaviour

### Selecting the pack

- The pack is the set of templates under `mvp_forms/templates/daisyui/`, which django-crispy-forms selects by the name `daisyui` (ADR 0001). The app is `MvpFormsConfig` (`mvp_forms/apps.py`), label `mvp_forms`. The package ships no models, URLs or migrations.
- django-crispy-forms looks up `daisyui/uni_form.html` for `|crispy`, `daisyui/whole_uni_form.html` for `{% crispy form %}`, `daisyui/field.html` for `|as_crispy_field` and for each field of a laid-out form, and `daisyui/errors.html` for `|as_crispy_errors`. A form drawn through the filter and the tag with no layout comes out the same (FS-002 US-1).
- `mvp_forms/checks.py` registers `check_template_pack` from `MvpFormsConfig.ready`. It returns a warning, `mvp_forms.W001` for a missing `CRISPY_TEMPLATE_PACK` and `mvp_forms.W002` for a case variant of `daisyui`, and nothing for any other value. `mvp_forms.countries` re-raises a missing django-countries as an `ImportError` naming the extra.
- The extras `timezone`, `countries` and `tomselect` add django-timezone-field, django-countries and django-tomselect (FS-024, FS-023, FS-021). django-pint and django-controlled-vocabularies have no extra (FS-025, FS-022).

### The field frame

- `daisyui/field.html` asks the `daisyui_field` tag for the drawn field and includes `daisyui/frame.html`, which every later feature draws through (ADR 0006, ADR 0023). A field of one input is a `div.fieldset` holding a `label.fieldset-legend` tied by `for` to the input. A group of inputs (a radio or checkbox group, a date's three selects, a multi-widget) is a `<fieldset class="fieldset">` with a `<legend class="fieldset-legend">`, described by the help text and errors (ADR 0011, FS-002). A single checkbox sits inside its own label (FS-002 US-3). The outer element's id is `div_<auto_id>`, and it takes the wrapper class a layout gives the field (ADR 0024).
- `daisyui/field_body.html` draws the input, and `daisyui/field_messages.html` draws the help text in a `p` with the id `<auto_id>_helptext` and every error message inside one element with the id `<auto_id>_error`. These are the ids Django's `aria-describedby` names, so the pack invents none (ADR 0005). Help text, the single checkbox's label, each option's label and the removal checkbox's label carry `text-wrap` (ADR 0040). The error messages are drawn as plain paragraphs, without the error colour (https://github.com/django-mvp/django-mvp-forms/issues/316).
- `daisyui/required_marker.html` draws an asterisk with `aria-hidden="true"`. The requirement reaches assistive technology through the input's `required`, which Django writes, or through `aria-required="true"`, which `FieldInput` writes when the form sets `use_required_attribute = False`.
- `FieldInput` corrects what Django writes on the input in three cases and no others (ADR 0005): with errors off, the description names the help text only or is removed; with the browser's required check off, the input carries `aria-required`; with labels off, the input carries an `aria-label` holding the label's text, with tags stripped from a label marked safe and its entities read as characters. A developer's own `aria-describedby` or `aria-label` on the widget is never replaced. With errors off, Django's `aria-invalid="true"` is left on an invalid input (https://github.com/django-mvp/django-mvp-forms/issues/346).
- A helper switch is off only when it is `False`: a name missing from the context means on, in the templates and in the tag alike.
- The label, help text and errors are printed with no filter, so the template layer escapes them and keeps markup only where it was marked safe.

### The form

- `daisyui/whole_uni_form.html` draws the `<form>` element from `form_tag`, `form_method`, `form_action`, `form_id`, `form_class`, `attrs` and `disable_csrf`, `multipart` when the form needs it, the token for a POST form, `daisyui/display_form.html` and the helper's inputs (`daisyui/inputs.html`, FS-003). `daisyui/uni_form.html` draws the form's media, the alert and each field, and is what `|crispy` draws; `daisyui/display_form.html` draws a laid-out form's media, alert and layout, or `uni_form.html` for a form with none.
- `daisyui/errors.html` draws `form.get_context.errors`, the list Django's own form rendering shows, in one `div` with `role="alert"` and the classes `alert alert-error alert-soft`, with `form_error_title` above it. That list holds each hidden field's errors too (FS-002 US-7).
- `help_text_inline` and `error_text_inline` are ignored. The pack offers no horizontal form, with the label beside the input (https://github.com/django-mvp/django-mvp-forms/issues/14, closed).

### Classes, stylesheets and independence

- Every component is built from daisyUI's component classes and modifiers. A Tailwind utility is used where daisyUI has no class for the job, as documented by Tailwind, and each one is named in the class test's list, `LAYOUT_UTILITIES` in `tests/test_pack/test_independence.py` (Article XIV, ADR 0003, ADR 0066, ADR 0067, ADR 0070). Error modifiers and every other class built in Python are written out in full, so a Tailwind build that scans the package finds them.
- The pack's own templates need no stylesheet and define no class. The package ships one stylesheet for a supported package's controls, `mvp_forms/tomselect.css` (FS-019, FS-021), and one for its own interactive layout object, `mvp_forms/toolbar-dropdown.css` (FS-020), each linked after the first control it styles. Scripts come with the media of the widgets that need them.
- The pack's templates are plain Django templates; components under `mvp_forms/templates/cotton/` are for projects with django-cotton installed (Article XIII, FS-020). Nothing in `mvp_forms/` imports django-mvp, django-cotton or daisy-cotton. `TestWithoutDjangoMvp` draws a form with only `crispy_forms` and `mvp_forms` installed and a bare template engine, clearing django-crispy-forms' cached templates going in and coming out.
- `mvp_forms/tailwind/index.css` holds `@source ".."` and `@source not "../static/mvp_forms/vendor"` and nothing else. `MvpFormsConfig.tailwind_css` names it for django-mvp's `mvp_tailwind`. The test that builds it installs Tailwind from npm into a temporary directory and is skipped where `npm` is not installed.

### Tested versions and the class lists

- The README's "Tested versions" sentence, the trove classifiers, `requires-python` (`>=3.12,<4.0`), the dependency minimums (`django>=5.2`, `django-crispy-forms>=2.7`) and the matrix in `.github/workflows/tests.yml` (Python 3.12, 3.13 and 3.14; Django 5.2, 6.0 and 6.1) state the versions. No file declares them for the others to be checked against, and nothing fails when they disagree: a reviewer reads them together when one changes (ADR 0080). The Django and Python range follows django-mvp's. Leaving a version is an ordinary change, named in the changelog, in a minor or major release.
- The class lists are `tests/data/daisyui-classes-<minor version>.txt`, one for the oldest and one for the newest daisyUI minor version tested (today 5.0, read at 5.0.55, and 5.8, read at 5.8.3). `tools/daisyui_classes/` reads and writes them; the session fixture `daisyui_classes` in `tests/conftest.py` runs each comparison once for every list. The legibility check reads the newest list's version to hold `tests/data/daisyui-themes.css` to it (FS-026).

### Translatable text

- The package's words are wrapped with `gettext_lazy` in Python and `{% translate %}` or `{% blocktranslate %}` in templates, and `mvp_forms/locale/en/LC_MESSAGES/django.po` is the base English catalogue (Article VIII). The app's `verbose_name` is "Forms". Settings that take words accept a lazy translation and turn it into text when the form is drawn. The demo project is never translated (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md). Notes for planning, in the maintainer's words: [planning-notes.md](planning-notes.md).

- **The pack is named `daisyui`**, after the framework it emits, as django-crispy-forms' packs are. A project cannot install crispy-daisyui beside it, and has no reason to.
- **Selecting the pack is the only step.** No layout, helper, mixin or base form class is required for a form to be drawn.
- **One frame for every field**, shared by every later feature, so every kind of field gets the same label, marker, help text and errors, and a field whose widget the pack does not cover is still drawn in it.
- **The ids around a field are Django's own**, and the pack corrects what Django writes on the input in exactly three cases.
- **The required marker is hidden from assistive technology**; the requirement is carried by the input.
- **The form element and form-wide errors belong to the pack**, with the helper settings that govern them; the inline placement switches choose an appearance and change nothing.
- **Stock daisyUI**: daisyUI's classes, Tailwind's documented utilities where daisyUI has none, each named in the class test; no stylesheet for the pack's own templates.
- **Plain templates, no dependency on django-mvp**, so the pack works in any daisyUI project.
- **Tested versions are stated, and no support is promised** (ADR 0080, which retired the support window of ADR 0038). The class lists for the oldest and newest tested daisyUI minor version stay.
- **The package ships a base English catalogue** once it draws words of its own.

## Out of scope

- How each of Django's widgets is drawn, disabled and read-only fields, hidden fields, and selects with labels off: FS-002. The image input: FS-012.
- Layout objects: FS-003, FS-004 and FS-005. Size, colour and variant, and `FormChoices`: FS-006. Formsets: FS-007. Floating labels: FS-010. Joined groups and attached text: FS-011.
- The Tom Select stylesheet: FS-019 and FS-021. The toolbar dropdown's stylesheet and Cotton components: FS-020. Supported packages: FS-021 to FS-025.
- Legibility under every daisyUI theme, the content colour the pack writes on text and the legibility check: FS-026. Replacing one template, the template list and the public template tags: FS-027. The demo project and its pages: FS-028.
- A horizontal form; colouring field error messages (https://github.com/django-mvp/django-mvp-forms/issues/316); a system check for the pack's settings (https://github.com/django-mvp/django-mvp-forms/issues/341). Any promise about a release the README does not name: no support window, no period for picking up a new release, no record of the last release that supported a dropped version.

## Code

- `mvp_forms/apps.py` (`MvpFormsConfig`, `tailwind_css`), `mvp_forms/tailwind/index.css`, `mvp_forms/locale/en/LC_MESSAGES/django.po`, `pyproject.toml` (dependencies, extras, classifiers, `requires-python`)
- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`FieldInput`, `daisyui_field`, `error_modifiers`)
- `mvp_forms/templates/daisyui/`: `uni_form.html`, `whole_uni_form.html`, `display_form.html`, `errors.html`, `field.html`, `frame.html`, `field_body.html`, `field_messages.html`, `required_marker.html`
- Tests: `tests/test_pack/test_field_frame.py`, `tests/test_pack/test_form.py`, `tests/test_pack/test_wrapping.py`, `tests/test_pack/test_independence.py` (`TestEmittedClasses`, `TestModifierTables`, `TestWithoutDjangoMvp`, `TestDistributedFiles`, `LAYOUT_UTILITIES`), `tests/test_pack/test_tailwind_source.py`, `tests/test_smoke.py`, `tests/test_templatetags/test_daisyui.py` (`TestFieldInputLabelsOff`, `TestFieldInputErrorsOff`, `TestDaisyuiInputSwitches`, `TestDaisyuiInputFalsySwitches`, `TestFieldInputEntityLabel`, `TestFieldInputLiteralLabel`), `tools/daisyui_classes/`, `tools/test_daisyui_classes/`, `tests/data/daisyui-classes-5.0.txt`, `tests/data/daisyui-classes-5.8.txt`, `tests/conftest.py` (`daisyui_classes`)
- `.github/workflows/tests.yml` (the test matrix)
- README: Installation, Tested versions, Quickstart, "Template pack `daisyui`", Contributing ("The daisyUI class lists")
- ADRs: `docs/adr/0001-template-pack-name.md`, `0003-daisyui-classes-and-tailwind-for-layout-only.md`, `0005-the-ids-around-a-field-are-djangos.md`, `0006-the-field-frame.md`, `0023-a-layout-object-decorates-a-field-through-the-tag.md`, `0024-the-frame-takes-a-wrapper-class.md`, `0040-text-drawn-as-a-label-wraps.md`, `0038-the-support-window-is-declared-once.md` (superseded), `0080-tested-versions-are-stated-and-no-support-is-promised.md`
