# FS-028 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/001-text-inputs/planning-notes.md (the note "From writing the specification" on the demo project's pack; the note that each feature adds its own demo page, also FS-001's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/008-boolean-toggle-switch/planning-notes.md (the last ruling, also FS-008's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/010-rating-and-range-inputs/planning-notes.md (the ruling on demo pages, also FS-009's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/012-legible-under-every-theme/planning-notes.md (the ruling on demo pages, also FS-026's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/021-country-controls/planning-notes.md ("Design rules the maintainer gave", "The look is ported, not redrawn" and "What it replaces on the default branch", also FS-023's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/022-toolbar-dropdown/planning-notes.md ("The look is ported, never redrawn", also FS-020's)

The maintainer's notes for research and planning, kept exactly as the old specifications recorded them and grouped by topic. Each was answered by name in its feature's research, and [research.md](research.md) keeps the answers that bear on the demo. A D-number refers to the decisions of the old folder the note came from.

## Each feature adds its own demo page

From 001, among the rulings given when the repository was set up. Also FS-001's.

Each feature adds its own demo page or pages and its own README public-surface entry.

From 008. Also FS-008's.

Each feature adds its own demo page or pages to the demo project, and its own entry in the
README's public surface.

From 010. Also FS-009's.

Each feature adds its own demo page or pages where it changes what a person sees, and its own
entry in the README's public surface.

From 012. Also FS-026's.

A feature adds its own demo page where it changes what a person sees, and its entry in the
README's public surface.

## The demo project's pack

From 001, a note from writing the specification.

The demo project currently selects the `tailwind` pack and installs `crispy_tailwind`. FR-031 has it use this pack instead. django-mvp's own pages in the shell, such as sign-in, draw forms too, so check what they look like once the setting changes and before #6 lands.

## The look is ported from a prototype

From 021. Also FS-023's.

**Design rules the maintainer gave.** Flags inside the options, never beside the select. Work
within the existing widgets and add no stylesheet. The flag stays before the name. Each demo field
is labelled with the field and widget it uses, never a made-up form's wording. No heading above
the countries first. The stock select stays as django-countries draws it. No continent or region
grouping.

**The look is ported, not redrawn.** The screens under "The look" in `PROTOTYPE.md` are
`/examples/countries/`, `/examples/countries/first/` and `/examples/countries/fetched/` at 390 and
1280, and the docs page `/third-party-support/django-countries/` at 1280. The files carrying them
are `mvp_forms/countries.py`, `mvp_forms/static/mvp_forms/tomselect.js`,
`demo/examples/third_party/countries.py`, `demo/examples/urls.py`, `demo/urls.py` and
`demo/docs/third-party-support/django-countries.md`. The plan names each of these and where it
lands on the default branch. The design review fails a plan that redraws a screen the prototype
has, and every story's merge is checked side by side against the prototype's screens.

**What it replaces on the default branch.** The demo's flag-beside-the-select field
(django-countries' `CountrySelectWidget`), the 250-row stock multiple select, the docs page
`demo/docs/third-party-support/django-countries.md` (rewritten), and
`tests/test_pack/test_countries.py` with `CountriesForm` in `tests/forms.py` (rewritten). The
existing tests of the stock select's drawing still hold and are kept in the rewrite.

From 022. Also FS-020's.

### The look is ported, never redrawn

These files are copied from the prototype into `main` at the same paths, then cleaned to the
repository's standards. The plan names each one, and a plan that redraws a screen the prototype has
fails the design review:

- `mvp_forms/templates/daisyui/layout/toolbar_dropdown.html`: the button, its `btn-active` and
  `toolbar-dropdown-chosen` state, the indicator dot, the chevron, the panel, its title, body and
  foot, the phone sheet
- `mvp_forms/layout.py` (`ToolbarDropdown`, `_chosen`)
- `demo/examples/layout_objects/toolbar_dropdown.py`: the demo form and its 20 sites
- `demo/examples/views.py` (`ToolbarListExampleView`) and `demo/examples/urls.py`: the three
  example routes
- `demo/templates/demo/examples/toolbar_list.html`: the list under the toolbar, extending the base
  example template once #295 has moved the open-list code
- `demo/docs/crispy-forms/layout-objects/toolbar-dropdown.md` and its entry in `index.md`

A shared piece that swaps in an existing helper keeps the prototype's measured look.

Before the change is merged, every screen this feature owns is compared with the prototype at 390 and 1280
wide, signed out: `/examples/toolbar-dropdown/` with nothing chosen and then each panel open,
`/examples/toolbar-dropdown-chosen/` with its four dots and the Category and Country panels open,
`/examples/toolbar-dropdown-error/` with the Measured button in error and its panel open, and
`/crispy-forms/layout-objects/toolbar-dropdown/`.
