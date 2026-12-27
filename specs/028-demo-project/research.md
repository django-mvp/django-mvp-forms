# FS-028 research

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/001-text-inputs/research.md (the answer to the planning note on the demo project's pack, and R7; the answer to the note that each feature adds its own demo page is also FS-001's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/002-choice-boolean-file-inputs/research.md (R10)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/003-structure-and-button-layout-objects/research.md (R8)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/005-container-layout-objects/research.md (R11, also FS-005's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/006-formsets/research.md (R11)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/008-boolean-toggle-switch/research.md (the last bullet of "Planning notes, answered", also FS-008's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/010-rating-and-range-inputs/research.md (the sixth bullet of "Planning notes, answered", also FS-009's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/012-legible-under-every-theme/research.md (R9; the sixth bullet of "Planning notes, answered" and the last paragraph of R2, also FS-026's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/015-input-mask-widgets/research.md (R9a, also FS-016's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/018-coordinate-fields/research.md ("What already exists", also FS-018's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/019-choice-widgets/research.md (the row "Demo page, README, catalogue" of "What already exists", also FS-015's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/021-country-controls/research.md ("Packages brought up to date"; the bullet "The look is ported" of "Planning notes, answered", also FS-023's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/022-toolbar-dropdown/research.md (the last two bullets of "Assumptions checked" and the first bullet of "The planning notes, answered", also FS-020's)

Each section below keeps its own R-numbers and FR, US and SC numbers, which refer to the old file named in its opening line ("From 001." is the old folder `001-text-inputs`, and so on, as linked above). The research was done for the demo project as it was before its pages were rebuilt as Markdown with live examples (https://github.com/django-mvp/django-mvp-forms/pull/202): a page on django-mvp's shell for each feature, and for most a standalone twin on daisyUI's CDN install. [decisions.md](decisions.md) closes with where the demo now differs. Sections marked "also" another specification are kept there too, because they bear on the feature as well as on its demo page. Where a section names an old folder's `plan.md`, `tasks.md` or `sketch.md`, that file stays in the old folder at the source commit and is not carried over.

## The demo project before its pages were rebuilt

How each feature added its page on django-mvp's shell and its standalone twin.

From 001.

### R7. The demo project

- `MVPTemplateView` supplies the shell's title and breadcrumbs. A page needs a view, a route, a
  template extending `page_view.html`, a `MenuItem`, and an icon name registered in
  `EASY_ICONS`, since an unregistered name raises.
- The gallery puts several forms of one class on a page, so each gets a prefix. That is also the
  live case for FR-017.
- The standalone page extends nothing from django-mvp and uses no Cotton tag. It loads daisyUI's
  stylesheet and Tailwind's browser build from the CDN, which is daisyUI's documented install.
- `beautifulsoup4` 4.15 arrives with the shared test bundle, so tests can read the rendered page
  as a tree.

### "The demo project currently selects the `tailwind` pack and installs `crispy_tailwind`. Check what django-mvp's own pages look like once the setting changes."

**Adopted.** The demo selects `daisyui` and drops `crispy_tailwind` from `INSTALLED_APPS`
(it stays in the environment as a dependency of django-mvp). django-mvp's sign-in page does not
draw through crispy at all: `mvp/templates/mvp/account/login.html:17-28` builds its fields with
its own `c-form.field` component. The only shell templates that call crispy are
`cotton/form/render.html` and `list_view.html`, and the demo has no page using either. No shell
template loads a `crispy_tailwind` tag library. The existing sign-in tests stay as the check.

From 002.

### R10. The demo

`demo/views.py` has `TextInputsMixin` building one form per state for two pages (shell and
standalone). The new page needs the same shape with a sixth state (disabled), a file field that
already holds a file, and a hidden field that fails. The demo has no models, so "holds a file" is
an object with a `url` and a name, which is all `ClearableFileInput` reads
(`widgets.py`, `ClearableFileInput.is_initial`). The submittable form has to be `multipart`.
Icons are registered by name in `demo/settings.py` `EASY_ICONS`, and an unregistered name raises.

From 003.

### R8. The demo project

One page pair, as FS-001 has: `/layout-objects/` on the django-mvp shell and
`/layout-objects/standalone/` styled by daisyUI's CDN install alone. Both draw the same forms:

- a form to submit whose layout uses every structural object, `HTML`, `Hidden`, and a
  `FormActions` holding the four buttons,
- the same layout bound to data that fails, so errors can be seen without submitting,
- a form with no layout whose buttons were added to the helper, and a `ButtonHolder`.

Text fields only (D8). The shell page uses Cotton for the page around the forms. The forms
themselves are drawn by `{% crispy %}`.

FS-002 is being built at the same time and also adds demo pages, routes, menu entries and README
and CHANGELOG sections. Its changes and these are additions to the same lists, so a conflict is
resolved by keeping both.

From 005. Also FS-005's.

### R11. What the demo and the README need

- Four pages on django-mvp's shell: tabs, accordion, modal, alert. The first three hold a form
  that can be posted empty so the right tab, group or modal comes back open (FR-024, SC-006).
- One standalone page drawing all four with daisyUI's CDN install and nothing else, following
  the standalone pages FS-001 and FS-003 added. It is what SC-003 is walked on.
- The modal page's opening control is a button in the page that calls `showModal()` on the
  modal's id, which is the way daisyUI documents for a `dialog`.
- README, *Layout objects*: the six objects, how a host project opens a modal, and the note that
  alert content is trusted (FR-016, FR-025).

From 006.

### R11. The demo project

Earlier features each added a page inside the django-mvp shell and a standalone twin styled by
daisyUI's CDN build alone. This feature adds two such pairs, one per layout. Each page draws one
formset to submit and the same formset already bound to data that fails all three ways, so the
errors can be seen without typing. Deletion and ordering are on. The demo views bind the posted
formset and draw it again. They save nothing.

## Each feature's own demo page

The maintainer's note that each feature adds its own demo page, as each feature's research answered it.

From 001. Also FS-001's.

### "Each feature adds its own demo page or pages and its own README public-surface entry."

**Adopted.** One page on the shell, one standalone, and the README's first public-surface entry.

From 008, the last of its answers to the planning notes. Also FS-008's.

- **"Each feature adds its own demo page or pages, and its own entry in the README's public
  surface."** Adopted. One page in two forms, in the shell and standalone, and one README section.

From 010, the sixth of its answers to the planning notes. Also FS-009's.

- **"Each feature adds its own demo page or pages, and its own entry in the README's public
  surface."** Adopted. One page in two forms, in the shell and standalone, and one README section.

From 012, the sixth of its answers to the planning notes. Also FS-026's.

- **"A feature adds its own demo page where it changes what a person sees, and its entry in the
  README's public surface."** Adopted. One page in two forms, in the shell and standalone, and a
  README section on themes.

## The theme chooser

From 012, the last paragraph of R2 ("The themes and where their colours are published"). Also FS-026's.

The same rule gives the demo its theme chooser with no script: a radio input with the class
`theme-controller` and a theme's name as its value puts the whole page under that theme while it
is checked. Its selector is more specific than `[data-theme=...]`, so it wins over a theme the
shell set on the root element.

From 012.

### R9. The demo's theme chooser

`demo/` runs on django-mvp's shell, whose stylesheet is prebuilt. The page loads
`daisyui@5.7.47/themes.css` from the CDN in its own head so all 35 themes exist on it, and draws
one `theme-controller` radio per theme. The standalone page does the same on daisyUI's CDN
install. Both need no script and edit no setting (FR-020, FR-021).

## The pages of the package's own fields and widgets

From 015. Also FS-016's.

### R9a. The demo loads an exact version

Answers "the demo page loads IMask from jsDelivr at `imask@7`, unpinned". The demo pages and the
README's example load `imask@7.6.1`, the version the tests use, with `integrity` and
`crossorigin`. A floating tag would run whatever the CDN serves for it.

From 018. Also FS-018's; its row "Demo page, formset and modal" is the demo's.

### What already exists

| Piece | Where the search stopped |
|---|---|
| Parsing, `Decimal` cleaning, empty → `None`, no localisation, decimal-places check, min/max validators with replaceable messages | **Django:** `forms.DecimalField`. Its `min_value` and `max_value` validators carry codes `min_value` and `max_value` with `%(limit_value)s`, and `decimal_places` adds `DecimalValidator` with code `max_decimal_places`. A field's `error_messages` replace a validator's message by code (`Field.run_validators`). The latitude and longitude fields subclass it |
| Refusing exponent form (`5e1`) | **New code.** `DecimalField` accepts it, so a few lines in `to_python` |
| `-0` → `0` | **New code**, one line |
| The masked input | **This repo:** `NumberMaskInput`, subclassed as `CoordinateMaskInput` with kind `coordinate` (note 3) |
| The reach check while typing | **This repo:** the pattern of `reach()` in `mvp_forms/static/mvp_forms/imask.js`. **New code** for the number form of it |
| The field telling its widget its options | **This repo:** `PartialDateField.get_bound_field` sets them on the widget it is given. Same pattern |
| Two values as one field, `required` versus a half missing | **Django:** `forms.MultiValueField(require_all_fields=False)` with each subfield required. An empty pair cleans through `compress([])`, and a required empty pair gets `required`. A missing half gets a bare message with no error code, so `PointField.clean` raises `incomplete` itself |
| Two inputs as one widget | **Django:** `forms.MultiWidget`, with `decompress` written for points, WKT text and pairs (**new code**) |
| Drawing a multi-widget as a fieldset with a legend, one help text and one set of errors, size, colour and variant on each part | **This repo:** the pack already does this for every `MultiWidget` (`frame.html` `is_group`, `daisyui.py` `decorate_part`). Nothing to add |
| A visible name on each part | **This repo:** the partial date widget's typed year has a placeholder and an `aria-label` and sits in a daisyUI `join` (`mvp_forms/widgets/partial_date.html`). The point widget does the same with "Latitude" and "Longitude" |
| Reading WKT text for an initial value | **New code.** A regular expression for `[SRID=n;]POINT(x y)`. `POINT Z` and a third number are refused. GEOS is not available (note 2) |
| Writing the WKT text | **New code**, one format string |
| Errors that name the half | **Django**, by message: each subfield's own default messages name "latitude" or "longitude", so a `MultiValueField` that collects them names the half for free |
| Demo page, formset and modal | **This repo:** `demo/partial_date_forms.py` and `demo/partial_date_views.py` and their template, as a model |
| End-to-end tests | **This repo:** `tests/test_imask_e2e.py` and its `masked_page` fixture, IMask 7.6.1 from `tests/data` |

From 019, the one row of "What already exists" about the demo page, under the table's heading. The rest of the table is FS-015's.

| Piece | Where the search stopped |
|---|---|
| Demo page, README, catalogue | This repo's existing shape for a widget group, e.g. `demo/docs/custom-widgets/range-inputs.md` |

## The supported packages' pages, and the screens ported from a prototype

From 021.

### Packages brought up to date

A check of the demo's own development dependencies on 2026-11-27 lists `django-mvp` 0.34.2 → 0.40.0, `daisy-cotton` 0.2.0 → 0.3.0
(through django-mvp) and `django-mvp-sphinx` 0.6.1 → 0.11.1, all dev-group packages of the demo.
django-mvp 0.40 requires `object_preferences`, `PreferencesMiddleware` and a user model with
`PreferencesMixin` in the demo, and that work, with the sphinx upgrade, is open work on
the tracker ([#274](https://github.com/django-mvp/django-mvp-forms/issues/274)), which edits
`demo/settings.py`, `demo/migrations/`, `pyproject.toml` and `uv.lock`. The three upgrades are one
chain and ride in that pull request. This branch makes no change to them and picks them up when it
brings itself up to date with `main`.

From 021, one of its answers to the planning notes. Also FS-023's.

- **The look is ported**: the plan names the six files and the story that lands each.

From 022, the last two of its checked assumptions. Also FS-020's.

- **The prototype's screens are served.** `/examples/toolbar-dropdown/`,
  `/examples/toolbar-dropdown-chosen/`, `/examples/toolbar-dropdown-error/` and
  `/crispy-forms/layout-objects/toolbar-dropdown/` answer on the prototype branch. None of them
  exists on `main`, so FR-021 adds them.
- **The layout objects' docs index describes django-crispy-forms' own classes only.**
  `demo/docs/crispy-forms/layout-objects/index.md` says each object there is crispy's own class.
  Adding the toolbar dropdown's page changes that sentence too (FR-021).

From 022, the first of its answers to the planning notes. Also FS-020's.

- **The prototype: ported, never redrawn. Adopted.** The template, `ToolbarDropdown`, the demo form,
  the three example routes, the list template and the documentation page are copied from the
  prototype at the same paths and cleaned. Its sheet, button, dot and panel markup keep their
  measured look.
