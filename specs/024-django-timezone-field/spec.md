# FS-024: A timezone control

**Serves**: G12 (Fields and widgets from popular third-party Django packages draw well in the pack, where the maintainers judge the package worth supporting)

A developer whose form has [django-timezone-field](https://github.com/mfogel/django-timezone-field)'s `TimeZoneFormField`, a choice of several hundred timezone names that a plain select lists in one long column, names `TimeZoneSelect` from `mvp_forms.widgets` as its widget: `timezone = TimeZoneFormField(widget=TimeZoneSelect)`. The widget is a `TomSelect` (FS-019), so the field becomes a searchable Tom Select control, brought with the widget's media and needing no view or URL, and it lists each timezone under its region, the part of its name before the first slash, with the regions in alphabetical order and a name with no region, such as `UTC`, under "Other", last. Each option keeps the label the field gave it, an empty choice stays first and outside every group, and choices already written in groups are drawn as they are. The field keeps its own choices, validation and cleaning, so the form receives a `zoneinfo.ZoneInfo` as it does with django-timezone-field's own select. No module of the package imports django-timezone-field: the widget draws any single choice field of timezone names, and a project installs the package with its `timezone` extra to get the field.

## User stories

### US-1 — A developer gives django-timezone-field's form field a grouped, searchable control — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A meeting form: `timezone = TimeZoneFormField(widget=TimeZoneSelect)`, or `TimeZoneFormField(choices_display="WITH_GMT_OFFSET", widget=TimeZoneSelect(placeholder="Pick a timezone"))`.

**Acceptance scenarios**

1. **Given** a `TimeZoneFormField` with `TimeZoneSelect`, **When** its form is drawn, **Then** each timezone is listed in an option group for the region its name starts with, every choice once, the regions in alphabetical order, and a name with no region in an "Other" group, last, whose heading is translated.
2. **Given** such a field drawn with `choices_display="WITH_GMT_OFFSET"`, **When** its form is drawn, **Then** each option keeps the label the field gave it and is still under its region.
3. **Given** choices with an empty choice, **When** the form is drawn, **Then** the empty choice is first and outside every group; **Given** choices already written in groups, **When** the form is drawn, **Then** the groups are drawn as they are.
4. **Given** a form whose field holds a `zoneinfo.ZoneInfo`, **When** it is drawn, **Then** that timezone's option is chosen.
5. **Given** such a field, **When** the form is sent a timezone name, **Then** it cleans to that timezone; **Given** the same field, **When** it is sent a name that is no timezone, **Then** the form is in error.
6. **Given** `TimeZoneSelect` with a setting `TomSelect` takes, such as a placeholder, **When** its form is drawn, **Then** the select carries it in `data-tom-select`, and the widget's media names the copy of Tom Select, its stylesheet, `mvp_forms/tomselect.css` and `mvp_forms/tomselect.js`, as `TomSelect`'s does.
7. **Given** a project in which django-timezone-field cannot be imported, **When** the package's widgets are imported and `TimeZoneSelect` draws a `ChoiceField` of timezone names, **Then** it draws the grouped select with no error.
8. **Given** the package's metadata, **When** its `timezone` extra is read, **Then** it adds django-timezone-field, which is no dependency of the package without it.

### US-2 — A person finds a timezone by typing part of a city's name — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a timezone control on a page that loads the form's media, **When** a person types part of a city's name, such as "buenos", **Then** the timezone is offered under its region, America.
2. **Given** such a control, **When** a person picks a timezone and submits the form, **Then** the form sends its name and the field cleans it to that timezone.

## Behaviour

### The widget

- `TimeZoneSelect` (`mvp_forms/widgets/tomselect.py`) subclasses `TomSelect` and overrides `optgroups` alone: it draws a shallow copy of itself whose choices are `choices_by_region()`. That returns the choices unchanged when any is already a group; otherwise it keeps an empty value (`None` or `""`) first and ungrouped, groups each value holding a slash under the part before the first slash, sorts the regions, and puts the values with no slash under `_("Other")`, last. Labels are never rewritten.
- It takes every setting `TomSelect` takes (`placeholder`, `clear_button`, `open_list`) and brings the same media, so the control is started, styled and sends its event as FS-019 describes. Every option is written into the page; no view or URL answers for them.
- It adds no validation. django-timezone-field's `TimeZoneFormField` keeps its choices, cleans a name to a `zoneinfo.ZoneInfo` and refuses a name that is no timezone. The widget draws any single choice field whose values are IANA names, and for a model's `TimeZoneField` the developer names it in the model form's `Meta.widgets`.

### django-timezone-field and the package

- No module of the package imports django-timezone-field (ADR 0069, following ADR 0053 for every supported package). `tests/test_widgets.py::TestTimeZoneSelect::test_it_draws_without_django_timezone_field_installed` draws the widget in a fresh interpreter where `timezone_field` cannot be imported. No test guards the other modules: `FORBIDDEN_MODULES` in `tests/test_pack/test_independence.py` does not name it.
- `pyproject.toml`'s `timezone` extra is `django-timezone-field>=7.2`. The development dependencies name `django-timezone-field>=7.2.2`, the release the README's "django-timezone-field" says the support is tested against. deptry is told the extra is not imported (`DEP002`).
- The README's "django-timezone-field" section, and its "Tom Select widgets" public surface, which lists `TimeZoneSelect`, describe it.

### How it is tested

- `tests/test_widgets.py::TestTimeZoneSelect` draws the widget on `TimeZoneFormField` and on a plain `ChoiceField`, reads the option groups, the labels, the empty choice and the chosen value, cleans the field, and imports the widget without django-timezone-field. No browser test opens a timezone control: the script and the control are FS-019's, tested there.

### Where the demo shows it

- The demo project's django-timezone-field page, under Third-party support, shows a timezone and a timezone with its offset from GMT (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **A widget for django-timezone-field's own field, not a field of the package's**: grouping is how the options are drawn, not which value is valid, and the field that owns the rule is django-timezone-field's (ADR 0069, ADR 0048).
- **The field's own choices are grouped**, not a list built from `zoneinfo`, so a shorter list or labels with each offset from GMT are kept.
- **No module imports django-timezone-field**; the `timezone` extra names it (ADR 0069, ADR 0053).

## Out of scope

- The Tom Select control itself, its settings, its script, its stylesheet and its event: FS-019. A stock select of timezones as the pack draws it: FS-002.
- django-tomselect and the rules every supported package shares: FS-021. Country controls: FS-023. The pack's extras and tested versions in general: FS-001.
- The demo project and its django-timezone-field page: FS-028.

## Code

- `mvp_forms/widgets/tomselect.py` (`TimeZoneSelect` with `optgroups` and `choices_by_region`)
- `pyproject.toml` (the `timezone` extra; `django-timezone-field` in the development dependencies; `DEP002`)
- Tests: `tests/test_widgets.py` (`TestTimeZoneSelect`)
- Demo: `demo/docs/third-party-support/django-timezone-field.md`; `demo/examples/third_party/timezone.py`
- README: "django-timezone-field"; "Tom Select widgets" (its public surface)
- `CONTEXT.md`: "Option group" (the regions `TimeZoneSelect` writes)
- ADRs: `docs/adr/0069-a-timezone-control-is-a-widget-for-django-timezone-fields-own-field.md`; `0053-a-supported-packages-widget-keeps-its-own-layout.md` and `0048-a-field-owns-the-rule-and-every-option.md`, which it follows
