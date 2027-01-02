# FS-028: The demo project and its documentation pages

**Serves**: G1 (Any Django form or formset draws as correct daisyUI markup with no per-form work), G2 (Every layout object django-crispy-forms ships can be used, including tabs, accordion, modal, alert and prepended or appended text), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G5 (Forms follow whichever daisyUI theme the host project uses, with no per-theme work), G9 (daisyUI's other form components, such as rating, range, floating label and joined inputs, are reachable from a layout), G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G12 (Fields and widgets from popular third-party Django packages draw well in the pack, where the maintainers judge the package worth supporting)

`demo/` is a Django project on django-mvp's application shell where the package is looked at in a browser while it is written. It is never deployed and nothing in it is distributed: `pyproject.toml` packages `mvp_forms` alone, and django-mvp, django-cotton, django-mvp-sphinx and the supported third-party packages reach the demo through the development dependencies. Its pages are Markdown under `demo/docs/`, built by django-mvp-sphinx with `manage.py build_docs` and served at the site root, and their contents lists are the sidebar: Crispy forms (Standard fields, Special fields, Modifiers, Layout objects, Formsets), Custom fields, Custom widgets and Third-party support. Each page shows live examples, a running form in a frame beside the files that make it, and every example is one Python file under `demo/examples/` and one route in `demo/examples/urls.py` on a generic view: sending it shows its errors, or says it was accepted, and nothing is saved. The theme switch in the shell's top bar redraws the page and every example on it. `tests/settings.py` inherits `demo/settings.py`, so the suite runs against the demo's own description of the shell, and `tests/test_demo.py` builds the pages and reads what is served, because everything in the demo fails quietly. The demo has room to grow: a feature adds its page, its examples and their routes.

## User stories

### US-1 — A contributor runs the demo project and signs in — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`uv run python manage.py migrate`, `uv run python manage.py seed_demo`, `uv run python manage.py build_docs`, `uv run python manage.py runserver`.

**Acceptance scenarios**

1. **Given** a checkout with the development dependencies installed, **When** the four commands the README lists are run, **Then** the demo serves its pages inside django-mvp's shell, with "MVP Forms" as the site's name in each page title.
2. **Given** `seed_demo` has run with `DEBUG` on, **When** a person signs in as `regular.user@example.com`, `staff.user@example.com` or `super.user@example.com` with the password `password`, **Then** the shell draws its pages for that account.
3. **Given** `DEBUG` off, **When** `seed_demo` is run, **Then** it refuses with an error and creates no account.
4. **Given** `seed_demo` has already run, **When** it is run again, **Then** the three accounts and the example vocabularies exist once each.
5. **Given** the demo running, **When** its sign-in page is opened, **Then** it renders.

### US-2 — A contributor builds the documentation pages and finds each in the sidebar — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the Markdown pages under `demo/docs/`, **When** `manage.py build_docs` is run, **Then** django-mvp-sphinx builds them and the site serves each at the address of its path.
2. **Given** the pages, **When** they are built, **Then** the build finishes with no warning.
3. **Given** any page, **When** it is requested, **Then** it is served.
4. **Given** any page, **When** it is drawn, **Then** the sidebar named "MVP Forms" holds a link to it.
5. **Given** the overview page's four captioned contents lists, **When** the sidebar is drawn, **Then** it holds the groups Crispy forms, Custom fields, Custom widgets and Third-party support, with the supported third-party packages in a group of their own apart from the standard widgets.
6. **Given** a page that has pages of its own, such as Special fields, Modifiers, Layout objects or Formsets, **When** the sidebar is drawn, **Then** it opens as a group inside Crispy forms.

### US-3 — A developer sends a live example and sees what the pack draws back — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

````markdown
```{live-example} /examples/standard-fields/
:title: Every standard field

../../examples/standard_fields.py
```
````

**Acceptance scenarios**

1. **Given** a page, **When** it is drawn, **Then** each live example is a running form in a frame beside the files it names, read from the project.
2. **Given** every route in `demo/examples/urls.py`, **When** the pages are built, **Then** each route is shown as a live example on some page.
3. **Given** any example, **When** it is opened, **Then** it draws a form.
4. **Given** any example, **When** it is sent with nothing, **Then** it answers with the form again or with a redirect, and never with an error page.
5. **Given** an example sent with invalid data, **When** it answers, **Then** the form comes back with the errors the pack draws.
6. **Given** an example sent with valid data, **When** it answers, **Then** it returns to the same address with the form empty and the message "Accepted. Nothing was kept.", and nothing is saved.
7. **Given** an example set to open as though already sent, **When** it is opened, **Then** its errors show with no submit.
8. **Given** an example in its frame, **When** what the example holds grows or shrinks, **Then** the frame takes its new height.

### US-4 — A developer sees Django's own fields drawn on the Standard fields and State pages — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the Standard fields page under Crispy forms, **When** it is opened, **Then** one plain form with no helper, layout or widget of the package's shows every input kind the pack draws: text, email, URL, number, password, date, time, search, telephone and colour inputs, a textarea, a select, a select with named groups, a multiple select, a null boolean select, a date as three selects, a radio group, a checkbox group, a checkbox, a file input and a clearable file input.
2. **Given** that example, **When** it is sent empty, **Then** the server answers, since the form carries `novalidate`, and the pack draws an error on each required field.
3. **Given** the demo's settings, **When** any of its forms is drawn, **Then** it is drawn by this pack, named `daisyui` in `CRISPY_TEMPLATE_PACK`.
4. **Given** the State page under Modifiers, **When** it is opened, **Then** its first example shows a disabled input and a read-only text input beside a field with help text and a required field.
5. **Given** the same page, **When** its second example is opened, **Then** it shows two uneditable fields, one of them disabled by Django, beside an editable one.

### US-5 — A developer sees the Standard fields example come back with a form-wide error — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/366

**Acceptance scenarios**

1. **Given** the Standard fields example, **When** it is sent with data that fails a check across fields, **Then** it comes back with a form-wide error drawn by the pack ahead of the fields, beside the field errors.

### US-6 — A developer finds each special field, modifier and layout object on its own page — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the Special fields group, **When** it is opened, **Then** it holds a Checkbox, toggle and switch page with a boolean field in each drawing, an Inline choices page with `InlineRadios` and `InlineCheckboxes`, and a Rating and range page with two ratings and a range.
2. **Given** the Modifiers group, **When** it is opened, **Then** it holds a Size, colour and variant page, a State page, an Attached text and buttons page, an Inline field page and a Floating labels page, each with live examples.
3. **Given** the Size, colour and variant page, **When** it is opened, **Then** it shows a small form with one larger field, primary inputs with a secondary button and one field whose colour is taken off, and ghost inputs with outline buttons.
4. **Given** the Layout objects group, **When** it is opened, **Then** it holds Fieldsets, Form text, Rows and columns, Tabs, Accordion, Modal, Alert, Multi-widget field, Joined groups, Toolbar dropdown and Toolbar inline pages, each with live examples.
5. **Given** the Tabs, Accordion or Modal example, **When** it is sent empty, **Then** the first tab or group holding an error opens, or the modal opens with the errors inside it.
6. **Given** the Modal example, **When** it is opened, **Then** a button of the page's own, beside the form, opens the modal.
7. **Given** the marked-errors example on the Tabs page, **When** it is opened, **Then** it arrives with errors in two tabs and two accordion groups, each marked, with no submit.
8. **Given** the Inline choices, Inline field, Multi-widget field, Fieldsets, Form text and Rows and columns examples, **When** each is sent empty, **Then** it comes back with an error drawn inside the object that holds the field.
9. **Given** the Toolbar dropdown page, **When** it is opened, **Then** its examples draw a row of filters above a list of sites: with nothing chosen, applying as soon as a value is chosen, drawn by the `<c-toolbar-dropdown>` component, with filters chosen and with a filter in error.
10. **Given** the Toolbar inline page, **When** it is opened, **Then** its examples draw a row with fields in it, with nothing chosen, with values chosen and with a field in error.

### US-7 — A developer sees every size, colour and variant, and the states of each special field and modifier — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/366

**Acceptance scenarios**

1. **Given** the Size, colour and variant page, **When** it is opened, **Then** its examples draw every allowed size, colour and variant at least once on an input, and at least once on a button where buttons have it.
2. **Given** the same page, **When** it is opened, **Then** one example form has one field and one button drawn differently from the form's choice.
3. **Given** the Checkbox, toggle and switch page, **When** it is opened, **Then** each of the three drawings is shown in the states that matter for it and in the sizes and colours it takes.
4. **Given** the Rating and range page, **When** it is opened, **Then** a rating and a range each carry help text and are shown in the sizes and colours they take.
5. **Given** the Floating labels and Joined groups pages, **When** they are opened, **Then** between them they show the states that matter for a floating label and a joined group, and the sizes, colours and variants each takes.

### US-8 — A developer finds every layout object the pack draws on the Layout objects pages — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/366

**Acceptance scenarios**

1. **Given** the Layout objects pages, **When** they are read together, **Then** a live example draws `Hidden` and `MultiField` as well as every other layout object the pack draws.

### US-9 — A developer sees a formset drawn stacked and as a table — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the Formsets group under Crispy forms, **When** it is opened, **Then** it holds a Stacked page and a Table page, each with live examples of a formset with deletion turned on.
2. **Given** the Stacked page, **When** it is opened, **Then** it also shows forms with a legend each, forms that collapse, numbered collapsing forms and a collapsing form that opens because it holds an error.
3. **Given** the Table page, **When** it is opened, **Then** it also shows the table under a legend, a table that collapses and a collapsing table that opens because a row holds an error.
4. **Given** the sent-back examples on either page, **When** they are opened, **Then** each arrives with a field error on a row, with no submit.

### US-10 — A developer sees a formset with ordering on come back with all three kinds of error — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/366

**Acceptance scenarios**

1. **Given** the Stacked or the Table example, **When** it is opened, **Then** its formset has ordering turned on as well as deletion.
2. **Given** either example, **When** it is sent with invalid data, **Then** it comes back with a field error, a form-wide error and a formset-wide error.

### US-11 — A developer sees the package's own fields and widgets on the Custom fields and Custom widgets pages — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the Custom fields group, **When** it is opened, **Then** the Partial date field page shows the field with each resolution it can be limited to and with an earliest and a latest date, and the Coordinate fields page shows latitude and longitude fields at their defaults, a latitude with narrower bounds and fewer places, and a point field with a starting value.
2. **Given** the Partial date widgets page, **When** it is opened, **Then** it shows `PartialDateMaskInput`, `PartialDateInput` and `PartialDateSelect`, each on a date of any resolution, on one limited to a month and on one between an earliest and a latest date.
3. **Given** the Input masks page, **When** it is opened, **Then** it shows `PatternMaskInput`, `NumberMaskInput`, `RegexMaskInput` and `DynamicMaskInput`, each with its common options.
4. **Given** the Tom Select page, **When** it is opened, **Then** it shows each widget with its settings and grouped choices, reloads the example through htmx by a boosted link, shows counted controls on a short list, a long list to search, options with long labels and a disabled field, and shows the list that stays open, with `open_list=True` and with `open_list="fill"` in a box of a fixed height, with no page code.
5. **Given** the Image input page, **When** it is opened, **Then** it shows `ImageInput` with each of its options: the picker, the shapes, the horizontal layout, the sizes, the masks, a new record, the states and a form sent back.
6. **Given** the Range inputs page, **When** it is opened, **Then** it shows `RangeInput`, `DateRangeInput` and `DateTimeRangeInput` stacked, joined, compact and small.
7. **Given** the Characters left page, **When** it is opened, **Then** it shows the line on a text input, on a textarea, in a formset whose rows can be added, and on a field drawn with a value already over its limit.
8. **Given** the Choice widgets page, **When** it is opened, **Then** it shows each widget with its settings, a field in error, a disabled field, a fold, a fold set by the form for the person using it, a small size, and a fold in a formset whose rows can be added.

### US-12 — A developer sees the package's own widgets in a formset whose rows can be added and in a modal — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/366

**Acceptance scenarios**

1. **Given** the Input masks page, **When** it is opened, **Then** it shows a masked field in a formset whose rows can be added, and one in a modal.
2. **Given** the Partial date field and Partial date widgets pages, **When** they are read together, **Then** they show the field with initial values, in a formset whose rows can be added, and in a modal.
3. **Given** the Coordinate fields page, **When** it is opened, **Then** it shows the fields in a formset whose rows can be added, and in a modal.
4. **Given** the Tom Select page, **When** it is opened, **Then** it shows a control in a formset whose rows can be added, one in a modal, and one beside a django-tomselect control and a stock select.

### US-13 — A developer sees each supported third-party package drawn by the pack under Third-party support — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the django-tomselect page, **When** it is opened, **Then** its example shows django-tomselect controls holding one value, several values, tags and options under group headings.
2. **Given** the django-controlled-vocabularies page, **When** its example is opened, **Then** it arrives sent with one box empty, and the other boxes keep what was chosen.
3. **Given** the django-countries page, **When** it is opened, **Then** it shows the stock select, the country widgets, the countries first and the control fetched as a person types, each with a live example whose fields are labelled by the field and widget they use, and it says that `first_repeat` has no effect on the country controls.
4. **Given** the django-countries page, **When** it is opened, **Then** no example shows django-countries' flag beside the select.
5. **Given** the django-pint page, **When** it is opened, **Then** it shows a quantity's number and unit joined, a sent form, a disabled field, the five sizes and a named unit.
6. **Given** the django-timezone-field page, **When** it is opened, **Then** it shows a timezone control, and one with each zone's offset from GMT.

### US-14 — A developer sees django-tomselect's controls in every setting the pack supports — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/366

**Acceptance scenarios**

1. **Given** the django-tomselect page, **When** it is opened, **Then** a single and a multiple control are drawn beside a stock select and a text input.
2. **Given** the same page, **When** it is opened, **Then** it shows the states that matter for the control, the sizes, the colours and the variant.
3. **Given** the same page, **When** it is opened, **Then** it shows a control in a modal, a control in a table formset and a form fetched with htmx.
4. **Given** the same page, **When** its form is sent, **Then** it shows the values the form cleaned to.

### US-15 — A developer switches the theme and every example follows — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the shell's top bar, **When** its theme switch is opened, **Then** it offers `light`, `dark`, `corporate` and `dracula`.
2. **Given** a page with live examples, **When** a person chooses a theme in the switch, **Then** the page and every example frame on it are drawn under that theme, and no setting or file was edited.

### US-16 — A developer finds every widget the pack draws named in the README — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the README's "Template pack `daisyui`" section, **When** a developer reads it, **Then** every Django widget the pack draws is named there with the daisyUI component it becomes.

### US-17 — A contributor runs an automated accessibility check over the demo's examples — **delivered**

Delivered in https://github.com/django-mvp/django-mvp-forms/pull/384

Issue: https://github.com/django-mvp/django-mvp-forms/issues/366

**Acceptance scenarios**

1. **Given** the Standard fields example, **When** an automated accessibility check reads it, **Then** it reports no missing label, no missing description and no duplicate id.
2. **Given** an example that shows every input of a field kind, **When** the same check reads it, **Then** it reports no labelling or naming failure.
3. **Given** the Stacked and Table formset examples, **When** the same check reads them, **Then** it reports no input without a name and no error without an owner.

## Behaviour

### The project

- `demo/settings.py` describes the project: django-mvp's shell (`mvp`, with `daisy_cotton` and `mvp_layout` below it), `mvp_sphinx` for the pages, `crispy_forms` with `CRISPY_TEMPLATE_PACK = "daisyui"`, django-cotton, and the supported third-party packages django-tomselect (with its middleware, its context processor and `TOMSELECT = {"DEFAULT_CONFIG": {"use_htmx": True}}`), django-countries and django-controlled-vocabularies. Its own apps come first, so `demo/templates/base.html` replaces django-mvp's base. `django_browser_reload` reloads the page on a change while `DEBUG` is on. `ALLOWED_HOSTS` is open and the session and CSRF cookies are not marked secure, because the development server is reached by name over plain HTTP; `X_FRAME_OPTIONS = "SAMEORIGIN"` lets a page show an example of the same site in a frame.
- The demo has its own user model, `demo.User` (`PreferencesMixin` on `AbstractUser`), because django-mvp keeps each person's preferences on it, with `object_preferences` installed and `mvp.middleware.PreferencesMiddleware` applying each person's timezone and language. A `demo.sqlite3` made before that model cannot be migrated to it; the README says to delete the file and run the commands again. `DemoConfig` names the site "MVP Forms" after the sites app migrates, since the shell puts the site's name in every page title.
- `seed_demo` creates three accounts with the password `password`, because the shell draws differently for a regular, a staff and a superuser account, and loads the example vocabularies from `demo/vocabularies/`; it refuses to run unless `DEBUG` is on, and running it again changes nothing. `LOGIN_URL` is django-mvp's sign-in page.
- `demo/templates/base.html` adds Tailwind's browser build, utilities only, because django-mvp's stylesheet holds only the utilities django-mvp writes; daisyUI comes from django-mvp's stylesheet, and its theme and base styles are left as they are. The demo is not a host page on daisyUI's CDN install: what a host project needs with no build step is FS-001's.
- The demo and its examples may use django-mvp's shell and components and django-cotton; nothing the package distributes does (Article XIII). The demo's own text is plain and never marked for translation; only the package's strings are (Article VIII).

### The pages

- Each page is Markdown under `demo/docs/`, built with `manage.py build_docs` into `demo/docs/_build/json` and served by `DocumentationApp` (`demo/mounted.py`), mounted last in `demo/urls.py` as the site's main app, so its contents are the sidebar on every page and it answers every address nothing before it claims. `demo/docs/conf.py` names django-mvp-sphinx's navigation, MyST and daisyUI's theme for the pages. `demo/menus.py` declares nothing: each captioned contents list in `demo/docs/index.md` is a group, and a page with pages of its own opens as a group inside it. There are 41 pages.
- The overview, `demo/docs/index.md`, says what the pack is, the two settings that select it, that each form is running and each file beside it is read from the project, and where to look in each group.
- **Crispy forms**: Standard fields; Special fields (Checkbox, toggle and switch; Inline choices; Rating and range); Modifiers (Size, colour and variant; State; Attached text and buttons; Inline field; Floating labels); Layout objects (Fieldsets; Form text; Rows and columns; Tabs; Accordion; Modal; Alert; Multi-widget field; Joined groups; Toolbar dropdown; Toolbar inline); Formsets (Stacked; Table). **Custom fields**: Partial date field; Coordinate fields. **Custom widgets**: Partial date widgets; Input masks; Tom Select; Image input; Range inputs; Characters left; Choice widgets. **Third-party support**: django-tomselect; django-controlled-vocabularies; django-countries; django-pint; django-timezone-field.
- A page states the feature in a few sentences, shows its examples, and points to the README for the full surface. Each feature's specification names its page: FS-002, FS-003, FS-004, FS-005, FS-006, FS-007, FS-008, FS-009, FS-010, FS-011, FS-012, FS-013, FS-014, FS-015, FS-016, FS-017, FS-018, FS-019, FS-020, FS-021, FS-022, FS-023, FS-024 and FS-025. Where a feature's specification measures something on its examples, as the toolbar dropdown's row height or a choice widget answered with a keyboard alone, the page is where it is seen; the measure is the feature's.
- The pages show each feature and the states that matter for it, not every state of every input. Every form the demo draws that uses none of a feature is drawn as it was before that feature, as each feature's specification holds for any form.
- The pages are never published. The README and these pages describe the same features in two places, and have started to disagree (https://github.com/django-mvp/django-mvp-forms/issues/356): the fieldset `description` on the Form text page and `PointField`'s output on the Coordinate fields page.

### The live examples

- A page shows each example with django-mvp-sphinx's `{live-example}` directive, naming the route and the files to show beside the running form: the example's Python file and, where it matters, its template or a file it shares, such as `demo/examples/modifiers/base.py`.
- Every example is one Python file under `demo/examples/`, grouped as the sidebar is, holding the form and anything only it needs, and one route under `/examples/` in `demo/examples/urls.py` on a generic view of `demo/examples/views.py`: `ExampleView` draws one form and, on a valid post, says "Accepted. Nothing was kept." and returns to its own address; `FormsetExampleView` draws a formset with the helper named beside it; `StoredFilesExampleView` draws a form whose fields start out holding files, and a form with a `sent` class method as though just sent back; `CleanedExampleView` draws the form again on a valid post, with what it cleaned to under it; `ToolbarListExampleView` binds a form to the query string, or to a preset when there is none, and draws the list of sites the filters let through. An example that needs IMask, a dialog id or the words on the button that opens its modal states them in the route's `extra_context` (`needs_imask`, `dialog`, `opens`). `sent_empty` and `sent_data` open an example already sent, so its errors show on the first visit.
- Each example's template extends `demo/templates/demo/examples/base.html`, which extends django-mvp-sphinx's example page: it fits the frame to what the example holds as that changes, and follows a theme chosen on the page around it. The other templates beside it draw a plain form (`plain_form.html`, with `novalidate`), a formset, a masked form with IMask loaded at an exact version with its integrity value (`imask.html`, included by every template that needs it), Tom Select and django-tomselect forms, a django-tomselect table formset and a form htmx fetches into the page (`django_tomselect_formset.html`, `django_tomselect_fetched.html`), the open list, a modal with the page's button that opens it, the toolbar's list and component, the vocabularies form, and the formsets whose rows can be added (`rows_formset.html`, shared by the characters-left, mask, partial date, coordinate and Tom Select rows, and `choice_formset.html`), where a few lines of the page's own copy the formset's empty form from a `<template>` and replace `__prefix__`, since adding a row is the project's job and not the pack's.
- Autocomplete views for the django-tomselect and country examples are in `demo/autocompletes.py` and routed in `demo/urls.py`, beside `mvp_forms.countries.CountryAutocomplete` twice (all countries, and German-speaking countries first) and django-controlled-vocabularies' search.
- Nothing an example receives is kept, and the demo has no model but its user.

### The theme switch

- The shell's top-bar switch offers the themes in `MVP_CONFIG["theme"]["choices"]`, `["light", "dark", "corporate", "dracula"]`, so what the package draws can be looked at light and dark without editing a setting. Choosing one redraws the page, and the `storage` listener in `demo/templates/demo/examples/base.html` redraws every example frame on it.
- Whether the switch should offer every theme daisyUI ships, as the earlier specification of themes asked, is not settled; [decisions.md](decisions.md) records both sides. Legibility under every theme is checked by the suite, never on the demo (FS-026).

### What the suite holds

- `tests/settings.py` imports everything from `demo/settings.py` and changes only the secret key, the allowed hosts, an in-memory database, a urlconf of the suite's own (`tests/urls.py`, which puts the demo's routes after the suite's) and a template directory for test-only templates, so the suite cannot stay green against its own copy while the demo is broken.
- `tests/test_demo.py` builds the pages once into a temporary directory and serves them from it: the build gives no warning (`TestPages::test_they_build_with_no_warning`), each page is served (`test_each_is_served`) and linked from the sidebar (`test_the_sidebar_links_each`), every example route is shown on some page (`TestLiveExamples::test_every_example_is_shown_on_a_page`), and each example draws a form (`test_each_draws_a_form`) and answers a post of nothing (`test_each_answers_a_post_of_nothing`). `TestSignIn` holds the sign-in page and a seeded account's sign-in. `tests/test_pack/test_toolbar_dropdown_demo.py` and `tests/test_pack/test_toolbar_inline_demo.py` hold the toolbar examples' routes and their filtering.
- `tests/test_demo.py` also holds what the examples of US-5, US-7, US-8, US-10, US-12 and US-14 show: the form-wide error of the sent Standard fields example, every size, colour and variant on an input and a button, the `MultiField` and `Hidden` example, ordering and the three kinds of error in the formsets, the rows and modals of the package's widgets, and django-tomselect's settings.
- `tests/test_demo_accessibility_e2e.py` injects axe-core, from the `axe-playwright-python` development dependency, into each example Playwright opens and runs only the rules a story names (US-17): no missing label or description and no repeated id on the Standard fields examples, every input and button named on every example, and on the sent Stacked and Table formsets no nameless input and no error element that no `aria-describedby` names.
- No test reads the accepted message, the frame's height or the theme listener.

### Adding a page

- A page takes three things: a Markdown page under `demo/docs/`, listed in its group's contents; one Python file per example under `demo/examples/`; and a route for each example in `demo/examples/urls.py` on a generic view. AGENTS.md's "The demo project" says so, and the suite fails when a page is left out of the sidebar or a route is shown on no page.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **One demo project, never deployed and never distributed**, on django-mvp's shell; the package never depends on what the demo uses.
- **Markdown pages with live examples**, built by django-mvp-sphinx, replaced the earlier pages on the shell and their standalone twins on daisyUI's CDN install (https://github.com/django-mvp/django-mvp-forms/pull/202).
- **One page per feature, showing the states that matter for it**, not every state of every input.
- **The suite inherits the demo's settings and reads the built pages**, because the demo fails quietly.
- **The shell's theme switch replaced the Themes page**; the switch offers four themes.
- **Each example is a file and a route on a generic view**; nothing is saved, and adding a formset row is the page's own few lines.
- **The demo's text is never translated**, and its labels name the field and widget they show where a page compares widgets.

## Out of scope

- How each field, widget and layout object is drawn: FS-002 to FS-025, each of which names its page. The frame around every field, and what a host project loads to use the pack with no build step: FS-001. Legibility under every theme and its check: FS-026. Replacing one of the pack's templates: FS-027.
- Adding and removing formset rows in a real project, form views and form page templates: django-mvp's or the host project's. Formsets as the pack draws them: FS-007.

## Code

- `demo/settings.py`, `demo/urls.py`, `demo/mounted.py` (`docs`), `demo/menus.py`, `demo/apps.py` (`DemoConfig`, `name_the_site`), `demo/models.py` (`User`), `demo/migrations/0001_initial.py`, `demo/autocompletes.py`, `demo/wsgi.py`, `demo/management/commands/seed_demo.py`
- `demo/docs/conf.py`, `demo/docs/index.md` and the 40 pages under `demo/docs/crispy-forms/`, `demo/docs/custom-fields/`, `demo/docs/custom-widgets/` and `demo/docs/third-party-support/`
- `demo/examples/views.py` (`ExampleView`, `CleanedExampleView`, `FormsetExampleView`, `StoredFilesExampleView`, `ToolbarListExampleView`), `demo/examples/urls.py`, and the example files under `demo/examples/` (`standard_fields.py`, `special_fields/`, `modifiers/`, `layout_objects/`, `formsets/`, `custom_fields/`, `custom_widgets/`, `third_party/`)
- `demo/templates/base.html`, `demo/templates/demo/examples/` (`base.html`, `form.html`, `plain_form.html`, `formset.html`, `masked_form.html`, `modal_form.html`, `tom_select_form.html`, `tom_select_open_list.html`, `tom_select_open_list_fill.html`, `django_tomselect_form.html`, `django_tomselect_formset.html`, `django_tomselect_fetched.html`, `imask.html`, `toolbar_list.html`, `toolbar_component.html`, `vocabularies_form.html`, `rows_formset.html`, `choice_formset.html`), `demo/static/demo/sample-images/`, `demo/vocabularies/`
- Tests: `tests/test_demo.py` (`TestSignIn`, `TestPages`, `TestLiveExamples` and a class for each story's examples), `tests/test_demo_accessibility_e2e.py`, `tests/test_pack/test_toolbar_dropdown_demo.py`, `tests/test_pack/test_toolbar_inline_demo.py`, `tests/settings.py`, `tests/urls.py`
- `pyproject.toml` (the development dependencies the demo needs: `django-mvp`, `django-mvp-sphinx` and the supported packages)
- README: "The demo project" (under "Contributing"); "Template pack `daisyui`" (the widgets the pack draws). AGENTS.md: "The demo project". CONSTITUTION.md: Article VIII (the demo is never translated), Article XIII (django-mvp only in the development dependencies, as the demo's shell)
