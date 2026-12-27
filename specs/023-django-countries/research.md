# FS-023 research

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/021-country-controls/research.md (the opening, "Planning notes, answered", "What already exists" and "Assumptions checked"; "Packages brought up to date", about the demo project alone, goes to FS-028)

Each section below keeps its own FR numbers, which refer to the old 021 files linked above (country controls with a flag in each option); a D-number refers to the section of the same number in [decisions.md](decisions.md). Within these sections FS-021 names the django-tomselect specification, which the old text called FS-014. The section on the demo project's development dependencies, "Packages brought up to date", is carried by FS-028. The research was written before the feature was built; [decisions.md](decisions.md) closes with where the code now differs.

## Where the research started

From 021.

Written at specification time with the assumptions the specification makes about code that
already exists. The full investigation, and the planning notes answered by name, are added when
the feature is planned.

## The planning notes, answered

From 021.

### Planning notes, answered

- **Option and item templates for the pack's Tom Select widgets**: adopted, internal to the country
  widgets. Nothing in the spec asks for a public `TomSelect` setting, and one would be a surface
  to support and document for no requester.
- **The flag row `FLAGGED`**: adopted as the prototype has it, in `mvp_forms/countries.py`, the
  one string serving the widgets and the fetched control.
- **The quoting defect**: the latest django-tomselect is 2026.6.2, so the workaround is kept, with
  a comment naming the version (D8), and a browser test covers both the current release and a
  release that quotes the template itself.
- **Design rules**: adopted without change.
- **The look is ported**: the plan names the six files and the story that lands each.
- **What it replaces**: `CountriesForm` keeps its stock fields and gains the widgets; the stock
  select's tests stay.
- **The empty choice and Article XII**: D6 and D5.

## What the controls are built from

From 021.

### What already exists

- Option groups for a Tom Select: `TimeZoneSelect.optgroups()` in `mvp_forms/widgets.py` (this
  repo). `FlaggedOptions.optgroups()` takes the same route.
- Search and paging of an iterable autocomplete: `AutocompleteIterablesView` (installed package).
- The flag address: `django_countries.fields.Country.flag` (installed package).
- Escaping an option's values: Tom Select's `escape` argument to a render function (the browser
  library the pack ships). Only the `${data.name}` filling is new code, the syntax django-tomselect
  already uses.
- Everything else of the widgets' settings: `TomSelect` and `TomSelectMultiple` (this repo).

## What was checked before the build

From 021.

### Assumptions checked

Each was run or read on the default branch at `f7b5060`, or in the installed release, on
2026-11-27.

- **The pack's Tom Select script reads only three settings.** `tomselect.js` copies
  `placeholder`, `maxItems` and `plugins` from `data-tom-select` and nothing else, so an option
  template written by a widget today is ignored. FR-005 is new work, and a select with no template
  stays as it is.
- **`TomSelect` and `TomSelectMultiple` take what FR-002 lists.** `placeholder`, `clear_button`,
  `remove_button`, `max_items`, `counted`, `none_text` and `count_text`, with their checks and
  errors, in `mvp_forms/widgets.py`. `TimeZoneSelect` already regroups its choices in
  `optgroups()`, the same route the countries first can take.
- **No module of the package imports django-countries.** A search of `mvp_forms/` finds no
  reference to it, as the README states.
- **django-countries' choices with countries first.** With `first = ["DE", "AT", "CH"]` and
  `first_break = "Other"`, a field's choices are the three countries, then `("", "Other")`, then
  the other 246 countries. No `("", "---------")` choice is added, whether the field is required
  or not: the break is the empty choice. Without `first_break` the blank choice comes first and
  then the three countries. Default `first_repeat` already leaves the three out of the rest.
- **The prototype's control on a field with a break has no empty option.** Its page
  `/examples/countries/first/` draws the single control's select starting with
  `<option value="DE">`, so the select starts on Germany (`decisions.md`, D6).
- **The flag address.** `Country(code="NZ").flag` is `/static/flags/nz.gif` under the demo's
  settings, from django-countries' static files.
- **django-tomselect 2026.6.2 is the latest release.** PyPI lists 2026.6.2 as the newest on
  2026-11-27, and it is the release in `uv.lock`.
- **The quoting defect is real in 2026.6.2.** `TomSelectWidgetMixin._process_render_attrs`
  copies `attrs["render"]["option"]` into `data_template_option` as given, with no quoting. The
  template `django_tomselect/render/option.html` writes
  `var template = {{ widget.attrs.data_template_option|safe }};`, so an unquoted string is a
  script syntax error. A value given already as a JSON string is read correctly.
- **`AutocompleteIterablesView` searches label and value.** Its `search()` keeps items whose
  `label` or `value` holds the query, lower-cased, so the autocomplete's search of name and code
  is django-tomselect's own.
- **The pack's django-tomselect template lists option groups.** CONTEXT.md and FS-021: an option
  carrying an `optgroup` key is listed under that heading when `mvp_forms` comes before
  `django_tomselect` in `INSTALLED_APPS`, as the demo has it.
