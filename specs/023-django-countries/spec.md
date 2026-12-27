# FS-023: Country controls with a flag in each option

**Serves**: G12 (Fields and widgets from popular third-party Django packages draw well in the pack, where the maintainers judge the package worth supporting), G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs)

[django-countries](https://github.com/SmileyChris/django-countries) gives a form an ordinary select of some 250 countries: a single one can be scrolled, slowly, and a multiple one is a box of 250 rows held with a modifier key. The pack draws those stock fields as daisyUI selects, django-countries' flag widget `CountrySelectWidget` included, and changes nothing else about them. A developer who wants a country field that can be searched names a widget from `mvp_forms.countries` instead: `CountrySelect` for one country or `CountrySelectMultiple` for several. They are the pack's Tom Select widgets (FS-019), so they take every setting `TomSelect` and `TomSelectMultiple` take and arrive with the form's media; what they add is the flag django-countries serves for each country, drawn before the country's name in every option and every chosen value, and an empty option so a single control never starts on the first country. Every country is written into the page with the form. Where django-tomselect is installed, the same module also has `CountryAutocomplete`, a django-tomselect view the host project routes, which answers with each country's code, name and flag as a person types, and `country_config`, which builds a django-tomselect field (FS-021) that fetches from it with the same flag in each option, so the page holds none of the list. Both kinds of control list the countries django-countries is configured to put first ahead of the rest, and the rest under a heading of the break's text. Only this module imports django-countries, and a project imports it only when it wants these controls.

## User stories

### US-1 — A developer gives a country field a searchable control with flags — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`country = CountryField().formfield(widget=CountrySelect(placeholder="Search for a country", clear_button=True))` and `visited = CountryField(multiple=True).formfield(widget=CountrySelectMultiple(remove_button=True), required=False)`.

**Acceptance scenarios**

1. **Given** a single country field with `CountrySelect`, or a multiple one with `CountrySelectMultiple`, **When** the form is drawn, **Then** the select holds every country of the field as an option, each option that holds a country carries the address of its flag in `data-flag`, and the select carries `data-tom-select` with a template for an option and for a chosen value.
2. **Given** a single country field whose choices hold no empty choice outside a group, **When** it is drawn with `CountrySelect`, **Then** an empty option is drawn first and carries no flag; **Given** a field whose choices already hold a blank choice, **When** it is drawn, **Then** the blank choice is drawn once.
3. **Given** a multiple country field with `CountrySelectMultiple`, **When** the form is drawn, **Then** no empty option is added.
4. **Given** a required single country field with `CountrySelect`, **When** the form is drawn, **Then** the select carries `required`, though its first option is the empty one the widget added.
5. **Given** a country widget with `placeholder`, `clear_button`, `remove_button`, `max_items` or a counted control, **When** the form is drawn, **Then** the select carries each setting exactly as a `TomSelect` or `TomSelectMultiple` select does, the templates added beside them.
6. **Given** a country widget given a setting that cannot be right, **When** the form class is defined, **Then** it is refused with the error `TomSelect` or `TomSelectMultiple` gives.
7. **Given** a form drawn with a country already chosen, or several, **When** it is drawn, **Then** those options are chosen in the select.
8. **Given** the size, colour or variant stated for the form or the field, or a field in error or disabled, **When** the form is drawn, **Then** the select carries the classes and attributes a `TomSelect` select on any other choice field carries, with its label, help text and errors tied to it.
9. **Given** a posted form, **When** it is cleaned, **Then** a single field cleans to the country's code and a multiple field to the list of codes, as django-countries' own field does, and a code django-countries does not list is refused.
10. **Given** a form with a country widget, **When** its media is read, **Then** it is the media of the pack's Tom Select widgets.
11. **Given** a project that installs django-countries and not django-tomselect, **When** it imports `mvp_forms.countries`, **Then** `CountrySelect` and `CountrySelectMultiple` are there, and only `CountryAutocomplete` and `country_config` are absent.

### US-2 — A person searches the countries and picks them by name and flag — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a country control on a page that loads the form's media, **When** a person opens it and types part of a country's name, **Then** the list narrows to the matching countries, and each option shows its country's flag ahead of its name.
2. **Given** a single control, **When** a person chooses a country, **Then** the chosen value shows the country's flag ahead of its name, and the form, once posted, sends that country's code.
3. **Given** a multiple control with the remove button, **When** a person chooses several countries, **Then** each chosen value shows its flag ahead of its name and has a button that removes it.
4. **Given** a counted control, **When** a person opens it and chooses countries, **Then** each option in its list shows its flag, and each chosen country is ticked, as in every counted control.
5. **Given** a single control whose field holds no value, **When** the page loads, **Then** the control holds no country, and its placeholder shows when one is stated.
6. **Given** a control drawn with a country already chosen, or posted back in error, **When** the page loads, **Then** the control holds that country, shown with its flag.
7. **Given** a page with a country control in the empty form of a formset, **When** a row is added from it, **Then** the row's control starts with a flag in each option.
8. **Given** a page holding several country controls, **When** a person opens each one, **Then** the page raises no script error.

### US-3 — A developer routes a country autocomplete and builds a fetched country field — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`path("countries/", CountryAutocomplete.as_view(), name="countries")` and `country = TomSelectChoiceField(config=country_config("countries", placeholder="Search for a country"))`.

**Acceptance scenarios**

1. **Given** `CountryAutocomplete` routed at a URL, **When** it is requested with no search, **Then** it answers with the countries django-countries lists, in its order, twenty to a page, and says whether more follow; **Given** the same view, **When** a later page is requested, **Then** it continues where the page before stopped.
2. **Given** that view, **When** it answers, **Then** each result holds `value`, the country's code, `label`, its name, and `flag`, the address of its flag image, read through the `Countries` the view answers from.
3. **Given** that view, **When** it is requested with a search, **Then** it answers with the countries whose name or code holds the search, whatever the case, and with no result when none does.
4. **Given** `country_config` called with the name of the URL, **When** its configuration is read, **Then** it is a django-tomselect `TomSelectConfig` for that URL, reading `value` and `label` from the results, with a minimum query length of 0 unless the developer states another.
5. **Given** `country_config` given any other setting of `TomSelectConfig`, such as a placeholder or a largest number of values, **When** its configuration is read, **Then** the setting is there as given.
6. **Given** `country_config` given `attrs` of the developer's own, **When** its configuration is read, **Then** they are kept beside the option and item templates, and the dictionary the developer passed is left as it was.
7. **Given** a `TomSelectChoiceField` and a `TomSelectMultipleChoiceField` built with `country_config`, **When** the form is posted, **Then** they clean to the country's code and to the list of codes.
8. **Given** such a field drawn under the django-tomselect release the package is tested against, **When** its script is read, **Then** the option and item templates reach it as quoted strings that the script reads without error.
9. **Given** a project without django-tomselect, **When** it imports `mvp_forms.countries`, **Then** the import succeeds, and only `CountryAutocomplete` and `country_config` are unavailable.

### US-4 — A person picks countries fetched as they type — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field built with `country_config` on a page that loads django-tomselect's files, **When** a person opens its control, **Then** countries are listed before anything is typed.
2. **Given** that control, **When** a person types part of a country's name, **Then** the countries matching it are fetched and listed, each with its flag ahead of its name.
3. **Given** a single fetched control, **When** a person chooses a country and posts the form, **Then** the chosen value has been shown with its flag ahead of its name, and the form sends its code.
4. **Given** a multiple fetched control with the remove button, **When** a person chooses several countries, **Then** each chosen value shows its flag and has a button to remove it.
5. **Given** a page of fetched controls, **When** a person opens each one, **Then** the page raises no script error.

### US-5 — A developer lists some countries first — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`class GermanSpeakingFirst(Countries): first = ["DE", "AT", "CH"]; first_break = "Other"`, given to `CountryField(countries=GermanSpeakingFirst)` and to `CountryAutocomplete.as_view(countries=GermanSpeakingFirst())`.

**Acceptance scenarios**

1. **Given** a field whose countries put three first with a break, **When** it is drawn with `CountrySelect` or `CountrySelectMultiple`, **Then** the three countries are options outside every group, ahead of all others, and every other country is in one option group whose heading is the break's text.
2. **Given** that field drawn with `CountrySelect`, **When** the form is drawn, **Then** the break is no option a person can choose, and the empty option the widget adds is drawn first; **Given** the same field drawn with `CountrySelectMultiple`, **When** the form is drawn, **Then** it has the same groups and no empty option.
3. **Given** a field whose countries name some first with no `first_break`, **When** it is drawn with a country widget, **Then** the countries first are listed at the top and no option group is written.
4. **Given** a field whose countries set `first_repeat`, with or without a break, **When** it is drawn with a country widget, **Then** each country appears once, where it first comes.
5. **Given** a field whose value is one of the countries first, **When** it is drawn, **Then** that option is chosen.
6. **Given** the countries first configured with django-countries' `COUNTRIES_FIRST` and `COUNTRIES_FIRST_BREAK` settings rather than a subclass, **When** a country field is drawn with a country widget, **Then** it is grouped as in scenario 1, with no setting of the package's own.
7. **Given** the same field drawn by django-countries' own select, **When** the form is drawn, **Then** it is drawn as before, the break an option of empty value.
8. **Given** `CountryAutocomplete` given a `Countries` with countries first and a break, **When** it is requested, **Then** the countries first come first in its results with no group, every other result carries the break's text in `optgroup`, and the break is not a result.
9. **Given** that view, **When** it is requested with a search, **Then** the matches among the countries first come before the others.
10. **Given** that view given a `Countries` that sets `first_repeat`, or the countries first configured with django-countries' settings, **When** it is requested, **Then** each country is answered once, and the settings take effect with no setting of the package's own.

### US-6 — A person finds a country among the countries first or under the break's heading — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a single country control on a field with countries first and a break, holding no value, **When** the page loads, **Then** the control holds no country.
2. **Given** such a control, **When** a person opens it, **Then** the countries first are listed at the top and every other country under a heading of the break's text, and the heading cannot be chosen.
3. **Given** such a control, **When** a person types a search that matches countries both first and among the rest, **Then** the matches among the countries first are listed above the heading and the others under it.
4. **Given** a fetched control whose view answers with countries first and a break, **When** a person opens it, **Then** the countries first come first and the rest are listed under the heading; **Given** the same control, **When** a person types a search, **Then** the matches among the countries first are listed above the rest.
5. **Given** such a fetched control, **When** a person chooses a country and posts the form, **Then** the form sends its code.

### US-7 — A developer draws django-countries' own fields in a daisyUI form — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`country = CountryField().formfield()`, `visited = CountryField(multiple=True).formfield(required=False)` and `residence = CountryField().formfield(widget=CountrySelectWidget())`.

**Acceptance scenarios**

1. **Given** the field a `CountryField` gives a form, the one a `CountryField(multiple=True)` gives, or either drawn by `CountrySelectWidget`, **When** the form is drawn with `{{ form|crispy }}` or `{% crispy form %}`, **Then** its select carries daisyUI's `select` and `w-full`, as a stock select does.
2. **Given** a size, colour or variant stated for the form, **When** it is drawn, **Then** each select carries it.
3. **Given** a field in error, **When** it is drawn, **Then** its select carries `select-error` in place of the colour; **Given** a field not in error, **When** it is drawn, **Then** it carries no error class.
4. **Given** a disabled field, **When** it is drawn, **Then** its select carries the `disabled` attribute and no other class or attribute for it.
5. **Given** any of these fields, **When** it is drawn, **Then** its label is tied to its select, and its help text and, in error, its errors are named in `aria-describedby`.
6. **Given** a posted form, **When** it is drawn again and cleaned, **Then** each select holds the values posted and the form cleans to django-countries' codes.
7. **Given** a field drawn by `CountrySelectWidget`, **When** the form is drawn, **Then** the flag image django-countries writes after the select is left where django-countries puts it.

### US-8 — A developer gives a Tom Select widget of their own the same flags and grouping — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`class Nationality(FlaggedOptions, TomSelect): ...`, or `grouped_at_break(field.choices)` in a widget that lists countries.

**Acceptance scenarios**

1. **Given** a widget that lists `FlaggedOptions` before a Tom Select widget of the developer's own, **When** a country field is drawn with it, **Then** each option carries its flag, the control states the option and item templates, the countries after the break are grouped, and a single control gains the empty option, as with `CountrySelect`.
2. **Given** country choices with no break, **When** `grouped_at_break` is called on them, **Then** they come back as they are; **Given** choices that open with an empty choice, **When** it is called, **Then** that choice is not taken for a break.
3. **Given** choices that list a country twice, **When** `grouped_at_break` is called on them, **Then** the country is kept where it first comes.

## Behaviour

### The widgets

- `CountrySelect` is `FlaggedOptions` and `TomSelect`; `CountrySelectMultiple` is `FlaggedOptions` and `TomSelectMultiple` (`mvp_forms/countries.py`). They take every setting of the Tom Select widgets, with the same checks and errors, bring the same media, and are drawn by the pack as any Tom Select select (FS-019): the size, colour and variant in force (FS-006), `select-error` and `disabled`, and the label, help text and errors tied to the select (FS-001, FS-002). Every country is written into the page, so the control makes no request.
- `FlaggedOptions.create_option` writes `data-flag` on each option that holds a country, the address `django_countries.fields.Country(code=…).flag` gives, which follows django-countries' `COUNTRIES_FLAG_URL`. The empty option carries none. The flag is django-countries' own static file, so the host project lists `django_countries` in `INSTALLED_APPS`.
- `FlaggedOptions.control_settings` adds to the Tom Select settings `lockOptgroupOrder: true`, so a search keeps the groups in the order they were written, and `render.option` and `render.item`, each the flag row `FLAGGED` filled with `${data.text}`: the flag image at its own size, 16 by 11, with an empty `alt`, then the name, in a flex row of Tailwind utilities, inside an extra `<div>` because the pack's stylesheet sets the display of the item in a single control. The utilities are generated by the project's Tailwind build through the package's Tailwind source file (`mvp_forms/tailwind/index.css`, FS-001). No stylesheet is added.
- `FlaggedOptions.optgroups` draws a copy of the widget whose choices are `grouped_at_break(self.choices)`, with Django's `BLANK_CHOICE_DASH` put first on a single control whose choices hold no empty choice outside a group, so the browser has nothing to start on but the empty option and the control starts holding no country. Tom Select offers no option of empty value, so it is never listed. `use_required_attribute` answers as `forms.Widget` does, so a required field keeps `required` though its first option is not one of the field's choices.
- The widgets add no validation: the field cleans to django-countries' codes as it does with its own widget. `FlaggedOptions` is public; listed before a Tom Select widget of the developer's own, it gives that widget the same flags, templates, grouping and empty option.

### The option template in the Tom Select script

- `mvp_forms/static/mvp_forms/tomselect.js` (FS-019) reads `render.option` and `render.item` from `data-tom-select` along with the other settings, and `template` turns each into a function that replaces every `${data.name}` with that value of the option, escaped by Tom Select's `escape`, the syntax django-tomselect uses for its own templates. Tom Select reads each `data-*` attribute of an option into the option's data, so `data-flag` is `data.flag`. A select that states no template is drawn as before. A country's name holding markup is shown as text.
- `TomSelect` and `TomSelectMultiple` write no template of their own; only the country widgets and a widget the developer gives `FlaggedOptions` write one.

### Countries first

- django-countries lists the countries its `first` names ahead of the rest, and with `first_break` writes the break's text between them as a choice with no value, which is then the field's only empty choice; without `first_break` its blank choice comes first. `grouped_at_break(choices)` keeps each country once, where it first comes, so `first_repeat` has no effect on the country controls, and puts every choice after the break in one `(heading, choices)` group headed by the break's text, the countries first staying at the top outside every group. A leading empty choice is not a break, and choices with no break come back as they are. It is public, for a widget of the developer's own that lists countries.
- The countries first may come from a `Countries` subclass given to the field or from django-countries' `COUNTRIES_FIRST` and `COUNTRIES_FIRST_BREAK` settings; the package has no setting of its own for them. A `Countries` with `only` lists only those countries, and the widgets and the view list what it lists.
- The stock select of a django-countries field is drawn as django-countries gives it, the break as an option of empty value.

### The fetched control

- Where django-tomselect is installed, `mvp_forms/countries.py` imports `TomSelectConfig` and `AutocompleteIterablesView` inside a `try` and defines `CountryAutocomplete` and `country_config`; where it is not, neither exists and the widgets still import. This is the one module of the package that imports django-countries or django-tomselect (the rule FS-021 states for every supported package).
- `CountryAutocomplete` subclasses django-tomselect's `AutocompleteIterablesView`, with `page_size = 20` and a `countries` attribute, django-countries' own list by default, which `as_view(countries=…)` replaces. `get_iterable` returns one result for each country, `value`, `label` and `flag`, the flag read through `Country(code=…, custom_countries=self.countries)`, so a per-country flag set on a `Countries` subclass shows in the fetched control though not in the widgets, which see only the field's choices. The countries after the break carry the break's text in `optgroup`, which the pack's django-tomselect template lists under that heading when `mvp_forms` comes before `django_tomselect` in `INSTALLED_APPS` (FS-021). The search and the paging are django-tomselect's own: `search()` keeps a result whose label or value holds the query, ignoring case. Names are those django-countries gives in the language active for the request.
- The package ships no URL: the host project routes the view (Article XII of `CONSTITUTION.md`, ADR 0073). It is the only view the package ships.
- `country_config(url, **kwargs)` returns a `TomSelectConfig` with `url`, `value_field="value"`, `label_field="label"`, `minimum_query_length` 0 unless given, any other setting passed through, and `attrs` holding the developer's own, copied, beside `data_template_option` and `data_template_item`, the flag row filled with `${data.label}` and given already quoted as a JSON string. django-tomselect 2026.6.2 writes a `render` setting into its script unquoted, which stops the control, and the comment in `country_config` names that release. `tests/test_countries.py::TestCountryConfig::test_the_templates_reach_the_script_as_django_tomselect_writes_it` fails on the first release that quotes the template itself, when the workaround is to be removed. The fetched control is drawn and styled as any django-tomselect control (FS-021), and needs no stylesheet or setting beyond django-tomselect's.

### django-countries' own fields

- A `CountryField`'s form field, a multiple one and either drawn by `CountrySelectWidget` are drawn as daisyUI selects by `FieldInput.components` (`mvp_forms/templatetags/daisyui.py`), with no code naming django-countries, exactly as a stock select (FS-002). The pack draws `CountrySelectWidget`'s select and leaves its flag image, which carries django-countries' class `country-select-flag`, where django-countries puts it (ADR 0053); the README points to the country widgets for a flag inside each option. The image changes through an `onchange` handler django-countries writes on the select, which a Content Security Policy that forbids inline handlers stops, leaving the flag as the page drew it (https://github.com/django-mvp/django-mvp-forms/issues/354 asks the README to list every such handler).
- django-countries' own behaviour, its settings, translations, the countries it lists and what a `CountryField` stores, is unchanged, and its REST framework, GraphQL and admin filter support draw no form field.

### The package and django-countries

- django-countries is never a dependency of the package. `pyproject.toml` has a `countries` extra, `django-countries>=9.1.0`, and the `tomselect` extra names `django-tomselect>=2026.6.2` for `CountryAutocomplete`. The README's "django-countries" section says the support is tested against django-countries 9.1.0 (ADR 0080). `SUPPORTED_PACKAGE_MODULES` in `tests/test_pack/test_independence.py` lets `countries.py` alone import django-countries and django-tomselect.
- Importing `mvp_forms.countries` without django-countries raises a bare `ModuleNotFoundError` (https://github.com/django-mvp/django-mvp-forms/issues/341), and the module declares no public names (https://github.com/django-mvp/django-mvp-forms/issues/342).

### How it is tested

- `tests/test_countries.py` reads what the widgets draw and refuse, the empty option, the countries first in the widgets and in the view, `grouped_at_break`, what the fields clean to, the view's pages, results and search, `country_config`, and an import without django-tomselect. `tests/test_pack/test_countries.py` draws `CountriesForm`, django-countries' three stock fields and the two country widgets, through both renderers.
- `tests/test_countries_e2e.py` runs the controls in Chrome (`e2e`, ADR 0046): the stated template on the test project's `TemplatedPage`, the widgets on `CountriesPage`, and the fetched and countries-first controls on the demo's pages `/examples/countries/fetched/` and `/examples/countries/first/`. No test switches language or restricts the countries with `only`.

### Where the demo shows it

- The demo project's django-countries page, under Third-party support, shows the stock select and the country widgets, the countries first, and the fetched control (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Widgets a developer names; the stock select and `CountrySelectWidget` are untouched**: a project that names nothing is drawn as before.
- **The flag is drawn inside each option and each chosen value, before the name**, never beside the select, with no stylesheet added.
- **One module imports django-countries**, and its view and configuration exist only where django-tomselect is installed, so a project with django-countries alone keeps the widgets.
- **An autocomplete view, routed by the host project**, the one view the package ships, under Article XII as amended (ADR 0073).
- **A single control with no value starts empty**: the break becomes a heading, so the widget draws an empty option first.
- **`first_repeat` has no effect**: a Tom Select control holds one option per value.
- **django-tomselect's quoting defect is worked round, not waited on**, and a test fails on the release that fixes it.

## Out of scope

- The Tom Select widgets the country widgets are built on, their settings, the script, the copy of Tom Select and the stylesheet: FS-019. django-tomselect's fields, the pack's drawing of their controls and option groups, and the rules every supported package shares: FS-021 ("The rules every supported package shares"). The timezone control: FS-024.
- A stock select and the field frame: FS-001, FS-002. How a size, colour and variant are stated: FS-006. Formsets: FS-007. The package's extras and tested versions in general: FS-001.
- Grouping by continent or region, a heading above the countries first, a Tom Select setting or plugin the pack's widgets do not already carry, and choosing a URL for the autocomplete, which the host project routes.
- Whether a control's text stays legible under every theme: FS-026. The demo project and its django-countries page: FS-028.

## Code

- `mvp_forms/countries.py` (`FLAGGED`, `grouped_at_break`, `FlaggedOptions` with `optgroups`, `use_required_attribute`, `create_option` and `control_settings`, `CountrySelect`, `CountrySelectMultiple`, `CountryAutocomplete` with `get_iterable` and `result`, `country_config`)
- `mvp_forms/static/mvp_forms/tomselect.js` (`template`, `settings`, `SETTINGS`)
- `mvp_forms/templatetags/daisyui.py` (`FieldInput.components`, for django-countries' own fields)
- `pyproject.toml` (the `countries` and `tomselect` extras; `django-countries>=9.1.0` in the development dependencies)
- `CONSTITUTION.md`: Article XII
- Tests: `tests/test_countries.py` (`TestCountrySelect`, `TestTheEmptyChoice`, `TestTheSettingsAreTomSelects`, `TestTheFieldItDraws`, `TestWithoutDjangoTomselect`, `TestCountryAutocomplete`, `TestCountryConfig`, `TestCountriesFirstInTheWidgets`, `TestGroupedAtBreak`, `TestCountriesFirstInTheView`), `tests/test_countries_e2e.py` (`TestAStatedTemplate`, `TestSearchingCountries`, `TestSeveralCountries`, `TestASelectAddedLater`, `TestThePageRaisesNoError`, `TestFetchedCountries`, `TestCountriesFirst`, `TestFetchedCountriesFirst`), `tests/test_pack/test_countries.py` (`TestTheSelect`), `tests/test_pack/test_independence.py` (`SUPPORTED_PACKAGE_MODULES`, `FLAG`); forms in `tests/forms.py` (`CountriesForm`, `CountriesPageForm`, `CountriesPageLineFormSet`); `tests/urls.py` (`TemplatedPage`, `CountriesPage`); `tests/templates/tests/templated_page.html`, `countries_page.html`
- Demo: `demo/docs/third-party-support/django-countries.md`; `demo/examples/third_party/countries.py` (`AddressForm`, `GermanSpeakingFirst`, `CountriesFirstForm`, `FetchedCountriesForm`); `demo/urls.py` (the `ac-flagged-countries` and `ac-flagged-countries-first` routes)
- README: "django-countries" ("The flag widget", "Country controls with a flag in each option", "Countries fetched as you type", "Countries first", "What is not covered", "The release tested")
- `CHANGELOG.md`: v0.11.3
- `CONTEXT.md`: "Country widget", "Country autocomplete", "Countries first", "Supported package"
- ADRs: `docs/adr/0073-an-autocomplete-view-for-a-supported-package.md`; `0053-a-supported-packages-widget-keeps-its-own-layout.md` (the flag widget), `0046-the-mask-script-is-tested-in-a-browser.md` and `0080-tested-versions-are-stated-and-no-support-is-promised.md`, which it follows
