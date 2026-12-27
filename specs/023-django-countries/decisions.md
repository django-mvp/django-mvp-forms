# FS-023 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/021-country-controls/decisions.md (the opening, D1 to D8 and D11 to D13; D9 and D10, about the demo project alone, go to FS-028)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/021-country-controls/spec.md (Clarifications of 2026-11-27: the lead paragraph and all seven questions)

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old 021 files linked above (country controls with a flag in each option). A D-number in research.md or planning-notes.md refers to the section of the same number here. D9 and D10, about the demo project alone, are carried by the demo project's specification, FS-028. The old specification wrote no story for the person filling in the form (D2) and three for a developer (D1); this specification writes that person's side as stories of their own (US-2, US-4, US-6) with the same outcomes, and adds stories for django-countries' own fields and for `FlaggedOptions` on a widget of the developer's own. The old folder's `plan.md` and `tasks.md`, which D11 and D12 name, stay there at the source commit and are not carried over.

## The reading of the request

From 021.

Rationale too long to inline in `spec.md`, and every place the issue was silent and a reading was
chosen. The screens of the prototype and the maintainer's recorded decisions on it are taken as
agreed. Everything below was self-resolved from them and is the maintainer's to overturn when he
reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (021, session 2026-11-27)

Questions taken from the old specification's clarifications. D-numbers in them refer to the sections of this file, and FR numbers to the old 021 files linked above.

Each question below came from reading the specification for gaps and was answered from the
prototype, its hand-over notes and the maintainer's recorded decisions. The decisions below hold the
longer reasoning.

- Q: Are the three things in the request three features or one? → A: One feature, three stories.
  All three give a django-countries field a control with flags, and the third extends the first
  two (D1).

- Q: Does a person filling in the form have a story of their own? → A: No. Searching a Tom Select
  control and reading its options is what the person already does with the pack's controls. What
  they see is stated as outcomes under each developer story (D2).

### D1. One feature, three stories

**Chosen:** the searchable widgets, the fetched control and the countries first are one feature
with three developer stories.

**Why:** all three give a django-countries field a control with flags, they share the flag row
and the option template, and the third extends the first two. A developer sets out to do each of
the three on its own, so each is a story. Every setting of the widgets, the empty choice, htmx and
formsets are scenarios under the first story, not stories of their own.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

### D2. No story for the person filling in the form

**Chosen:** what a person sees and does (typing to search, the flag in each option) is stated as
outcomes under each developer story.

**Why:** the person gains no new way to do anything. Searching a Tom Select control and choosing
from it is what the pack's controls already offer. What is new is a widget a developer names, and
the flag it draws. A story of the person's own would repeat the developer stories' scenarios.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

## The stock select and django-countries' flag widget

From 021. D3 also bears on the demo project (FS-028).

### Clarifications (021, session 2026-11-27)

Questions taken from the old specification's clarifications. D-numbers in them refer to the sections of this file, and FR numbers to the old 021 files linked above.

- Q: What happens to the field the stock select draws today? → A: Nothing. The stock select stays
  exactly as django-countries and the pack draw it now, including django-countries' flag widget.
  The new controls are widgets a developer names (D3).

### D3. The stock select and django-countries' flag widget are untouched

**Chosen:** a django-countries field given no widget, or `CountrySelectWidget`, is drawn exactly
as today. The demo stops showing the flag beside the select, and the README's recipe for placing
it there is replaced by the country widgets. The pack still draws `CountrySelectWidget`'s select.

**Why:** the maintainer decided "the stock select stays as django-countries draws it". Removing
the demo field is the prototype's decision. Dropping the pack's drawing of a widget a host project
may use would break that project for no gain, so only the demo and the recipe go.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

## The widgets, their module and the empty choice

From 021.

### Clarifications (021, session 2026-11-27)

Questions taken from the old specification's clarifications. D-numbers in them refer to the sections of this file, and FR numbers to the old 021 files linked above.

- Q: What does a single control with a break start on, when the field holds no value? → A: No
  country. django-countries uses the break as the field's empty choice, and the control must not
  choose the first country for the person because the empty choice became a heading (D6).

### D4. The country widgets live in a module of their own

**Chosen:** the widgets, the view and `country_config` sit in a module that imports
django-countries, and no other module of the package does. The view and `country_config` exist
only where django-tomselect is installed.

**Why:** the README promises that django-countries is not a dependency and that a project without
it is drawn as before. A module the host project imports only when it wants the country controls
keeps that promise. django-tomselect is optional too, so a project with django-countries alone
must still have the widgets.

**Self-resolved.**

**ADR:** none — the module's name is a local choice nothing else inherits.

### D6. A single control with no value starts empty

**Chosen:** a single country control whose field holds no value holds no country when it starts,
with or without a break.

**Why:** django-countries uses the break as the empty choice of a field with `first_break`, with
no separate blank choice (checked, `research.md`). The prototype turns the break into a heading,
which leaves the select with no option of empty value, so the browser selects the first country
and the control starts holding it. A person who never touched the field would then submit
Germany. The stock select starts on the empty choice, and the control must do the same.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

## Countries first

From 021.

### Clarifications (021, session 2026-11-27)

Questions taken from the old specification's clarifications. D-numbers in them refer to the sections of this file, and FR numbers to the old 021 files linked above.

- Q: Is `first_repeat` honoured? → A: No. A Tom Select control holds one option per value, so a
  country listed first is not listed again among the rest. The documentation says so (D7).

### D7. `first_repeat` has no effect on the country controls

**Chosen:** each country is listed once, among the countries first where it is one of them.

**Why:** a Tom Select control holds one option per value, so a country cannot be listed twice
(prototype, "Faked or skipped"). The documentation says so, so a developer who sets it knows why
it does nothing.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

## The fetched control and its view

From 021.

### Clarifications (021, session 2026-11-27)

Questions taken from the old specification's clarifications. D-numbers in them refer to the sections of this file, and FR numbers to the old 021 files linked above.

- Q: Does the fetched control need a stylesheet or settings beyond django-tomselect's? → A: No.
  Everything django-tomselect's `TomSelectConfig` takes still applies, and the flag template comes
  with the configuration (FR-011).

- Q: The package ships no views (Article XII). Does the autocomplete view break that? → A: It is
  the one exception the maintainer asked for, a view for a supported package that the host
  project routes itself. The package still ships no URL. The constitution is amended in the same
  pull request (D5).

### D5. The autocomplete view needs Article XII amended

**Chosen:** `CountryAutocomplete` ships, and the build amends CONSTITUTION.md Article XII to allow
an autocomplete view for a supported package that the host project routes itself. The package
still ships no URL.

**Why:** Article XII says the package ships no views. The maintainer asked for "a version that
uses django-tomselect, with a view that answers with countries" (prototype issue,
[#272](https://github.com/django-mvp/django-mvp-forms/issues/272)), and his decision of
2026-11-27 accepted it. The article exists to keep page views, form views and formset handling
out of the package, which belong to django-mvp. An autocomplete view for a supported package is
the data source of a widget, not a page. Leaving the article as it is would make the agreed
feature unconstitutional.

**Self-resolved, and the item most worth his veto.**

**ADR:** docs/adr/0073-an-autocomplete-view-for-a-supported-package.md

### D8. The django-tomselect quoting defect is worked round, not waited on

**Chosen:** `country_config` gives django-tomselect its option and item templates already quoted,
as the attributes its template reads, with a comment naming django-tomselect 2026.6.2.

**Why:** 2026.6.2 copies a `render` setting into the attributes as given, and its template writes
that value into the page script unquoted, which is a syntax error (checked, `research.md`). It is
the latest release on 2026-11-27, so no fixed release exists to use. The workaround must keep
working if a later release quotes the template itself, which the build checks.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

## Review of the plan, and how the stories were built

From 021.

### D11. Review of the plan

**Chosen:** the plan takes each finding of the review of the plan that adds no work beyond a stated
requirement, and records the two readings below for the maintainer.

- **deptry and the extras.** Article VII requires deptry to pass, and it reports a module that
  imports a package declared only in the development group. The package gains the extras
  `countries` and `tomselect`, as it has `timezone`. Nothing becomes a required dependency.
- **The canary.** The obvious upstream fix of the quoting defect would quote the template a second
  time, which a workaround that already quotes would show as quote marks in every option. The spec's
  edge case asks for a control that keeps working when the defect is fixed. Reading chosen: a
  canary test fails on the first django-tomselect release that quotes the template, and the
  workaround goes in the pull request that moves to that release. A project that moves to that
  release before the package's next release sees the quote marks until then. Fully tolerating both
  behaviours would need the workaround to read django-tomselect's version, a mechanism the spec does
  not ask for.
- **The amendment's own pull request.** The constitution asks that an amendment be made in its own
  pull request. FR-014 puts it in this one, on the maintainer's approved specification. The
  amendment goes in with its ADR and a new footer (version 2.5.0). The pull request says so.
- **A flag the `Countries` object overrides.** The autocomplete reads each flag through the
  `Countries` it answers from. A widget sees only the choices its field gives it, so it draws
  django-countries' own address for each country, which honours `COUNTRIES_FLAG_URL`. A per-country
  flag address set on a `Countries` subclass shows in the fetched control and not in the widgets.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

### D12. The three stories are built one after another

**Chosen:** the three stories share one module, one script and one demo page, so they are built
one after another, each test first. Each story ends on a green run of every check before the
next begins, since each build leans on the one before.

**Self-resolved.**

**ADR:** none — local to this feature, nothing downstream inherits it.

### D13. Two tests that existed before this feature are changed

**Chosen:** the tests of the pack's draw of a django-countries field gain the two new widgets'
fields, and the rule that no module imports django-countries is relaxed for the one module that
is meant to.

**Why:** `tests/test_pack/test_countries.py` now draws, posts, disables and cleans two more
fields, and asserts everything it asserted before. Nothing was removed or loosened. The
independence test forbade every module of the package from importing django-countries, and
FR-008 makes `mvp_forms/countries.py` the one module that does, so the rule now allows that file
alone, for django-countries and django-tomselect, and still forbids both everywhere else.

**Self-resolved.**

**ADR:** none — a test follows a requirement of this feature and nothing downstream inherits it.

## Where the code differs

Checked against the code at the source commit. Each item names the material above, or in [research.md](research.md), that no longer matches, what the code does instead, and why where a later record shows it. The feature was built in "Country controls with a flag in each option" (8e5e807, 2026-11-27, https://github.com/django-mvp/django-mvp-forms/pull/275), and `mvp_forms/countries.py` has not changed since.

- **The Tom Select script reads five settings, not three** (research, "Assumptions checked": "`tomselect.js` copies `placeholder`, `maxItems` and `plugins` from `data-tom-select` and nothing else"). That was the script before this feature, and FR-005 asked for the change. `SETTINGS` in `mvp_forms/static/mvp_forms/tomselect.js` now names `placeholder`, `maxItems`, `plugins` and `lockOptgroupOrder`, and `settings` reads `render.option` and `render.item`, which `template` turns into functions that escape each `${data.name}` they fill in. `FlaggedOptions.control_settings` (`mvp_forms/countries.py`) writes `lockOptgroupOrder` and both templates; `TomSelect` and `TomSelectMultiple` still write none of them. The README's "Tom Select widgets" and ADR 0054 still say the script reads three names (a stale-doc draft under FS-019).
- **One module imports django-countries** (research, "Assumptions checked": "A search of `mvp_forms/` finds no reference to it, as the README states"). That was true before the feature; FR-008 and D4 made `mvp_forms/countries.py` the one module that imports it, and D13 relaxed the independence test for it. `SUPPORTED_PACKAGE_MODULES` in `tests/test_pack/test_independence.py` lets `countries.py` alone import `django_countries` and `django_tomselect`.
- **The widgets draw an empty option first** (research, "Assumptions checked": the prototype's select "starting with `<option value="DE">`"). As D6 chose, `FlaggedOptions.optgroups` puts Django's `BLANK_CHOICE_DASH` first on a single control whose choices hold no empty choice outside a group, and `FlaggedOptions.use_required_attribute` answers as `forms.Widget` does, so a required field keeps `required` though its first option is not one of the field's choices. A multiple control is given no empty option.
- **The quoting workaround is guarded by a unit test, not a browser test of two releases** (research, "Planning notes, answered": "a browser test covers both the current release and a release that quotes the template itself"). D11's reading was built instead: `tests/test_countries.py::TestCountryConfig::test_the_templates_reach_the_script_as_django_tomselect_writes_it`, a canary, fails on the first django-tomselect release that quotes the template itself. The comment in `country_config` names 2026.6.2, the release `uv.lock` holds.
- **`FlaggedOptions` and `grouped_at_break` are public** (research, "Planning notes, answered": option and item templates "adopted, internal to the country widgets"). The templates are still no setting of `TomSelect`. The README's "Country controls with a flag in each option" invites a developer to list `FlaggedOptions` before a Tom Select widget of their own, and its "Countries first" says `grouped_at_break(choices)` "is public for a widget of your own that lists countries". `CHANGELOG.md` v0.11.3 says "A Tom Select select can state a template for its options and its chosen values in `data-tom-select`". No test draws `FlaggedOptions` on a widget of the developer's own.
- **Things the material above does not state.** `CountryAutocomplete` answers twenty results to a page (`page_size = 20`), and `country_config` sets `minimum_query_length` to 0 unless the developer gives another, so the list opens before anything is typed; the README states both, and `tests/test_countries.py::TestCountryAutocomplete::test_it_answers_a_page_of_twenty_and_says_more_follow` and `TestCountryConfig::test_a_search_starts_with_no_typing_unless_the_project_says_otherwise` hold them.
- **ADR 0053 still describes the README's recipe for the flag widget** (D3: "the README's recipe for placing it there is replaced by the country widgets"). The README no longer gives a `layout` that sits `CountrySelectWidget`'s flag beside the select and points to the country widgets instead (`CHANGELOG.md` v0.11.3), and the demo no longer shows that field. `docs/adr/0053-a-supported-packages-widget-keeps-its-own-layout.md` still says "The README gives the one `layout` that sits the flag beside the select, and the demo page uses it". https://github.com/django-mvp/django-mvp-forms/issues/355 lists ADR 0053 among the records to narrow.
- **The constitution has been amended since** (D11: "The amendment goes in with its ADR and a new footer (version 2.5.0)"). Article XII reads as D5 asked, and `CONSTITUTION.md` is now at version 2.8.0, last amended 2026-12-10, by later changes to other articles.
