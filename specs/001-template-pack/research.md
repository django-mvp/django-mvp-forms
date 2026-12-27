# FS-001 research

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/001-text-inputs/research.md (the opening, "Planning notes, answered" but for its answer on the demo project's pack, R1, R2, R5, R6, R8 and R9; the opening is also FS-002's; the answer on the demo project's pack and R7 are FS-028's, and R3 and R4 FS-002's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/002-choice-boolean-file-inputs/research.md (the opening and R9; the opening is also FS-002's; the rest is FS-002's, and R10 FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/013-support-window/research.md (all of it, as history: the support window it researched was retired by ADR 0080)

Each section below keeps its own R-numbers and D-numbers. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specifications are named by their numbers: 001 (text inputs, now FS-001 and FS-002), 002 (choice, boolean and file inputs, now FS-002 and FS-012) and 013 (a stated support window, retired by ADR 0080; what is left of it, the tested versions and the daisyUI class lists, is FS-001's). A bare number such as 003 or 011 in these sections names the old specification of that number, as it was when the text was written. A section of 001 or 002 that is not in this file is in FS-001, FS-002 or FS-012, or in FS-028 (the demo project).

## The pack, the frame and the form

From 001. Written 2026-10-03 on the feature branch, whose base is `origin/main` at `4851c2e`. Paths under `site-packages/` are the
packages this repository's lockfile resolves: Django 6.1.1, django-crispy-forms 2.7,
django-mvp 0.25.2, crispy-tailwind 1.0.3. Django 5.2.17 and 6.0.8 were read from clean
installs of each.

### Planning notes, answered

#### "The pack limits itself to daisyUI's standard classes and modifiers, so that a host page loading daisyUI's full CDN build needs no build step."

**Adopted, with the maintainer's ruling of 2026-10-03 on top.** Every input, label, help text,
error and alert is built from daisyUI component classes and modifiers. A plain Tailwind layout
utility is allowed only where daisyUI has no component for the job, because daisyUI's documented
CDN install loads Tailwind's browser build beside the stylesheet. This feature needs none: the
field frame is daisyUI's `fieldset`, and nothing here is laid out side by side. See R5 and D9.

#### "Pack templates are plain Django templates and never use django-cotton or daisy-cotton."

**Adopted.** `{% include %}` between the pack's own templates is used and expected. A test reads
every distributed template and fails on a Cotton tag, load or parent (R8).

#### "The package never depends on django-mvp at runtime and never imports from it."

**Adopted.** Nothing in `mvp_forms/` imports `mvp`. A test reads the package's imports, and
another draws a form with only `crispy_forms` and `mvp_forms` installed (R8).

#### "No support for carrying layouts over from other packs."

**Adopted.** Nothing here reads another pack's names or classes.

#### "Each feature adds its own demo page or pages and its own README public-surface entry."

**Adopted.** One page on the shell, one standalone, and the README's first public-surface entry.


#### "Django 5.0 and later put `aria-describedby` and `aria-invalid` on the widget themselves, and the ids they point at follow a fixed pattern. Check each supported Django version."

**Adopted.** See R2. The three supported versions behave identically.

#### "FR-026 needs something to compare against. A list of the classes in daisyUI's CDN stylesheet has to come from somewhere a test can read without the network."

**Adopted.** See R5: a text file of class names taken from the published stylesheet, kept beside
the tests.

#### "Keep the frame's template paths and context stable once they are chosen, and say what they are in the plan."

**Adopted.** The plan's section *The field frame contract* is that statement.

### R1. How django-crispy-forms asks a pack to draw

All in `site-packages/crispy_forms/`.

| Asked through | Template looked up | Context given | Source |
|---|---|---|---|
| `{{ form\|crispy }}` | `<pack>/uni_form.html` | `form`, `field_template` (`<pack>/field.html`), `form_show_errors=True`, `form_show_labels=True`, `label_class`, `field_class` | `templatetags/crispy_forms_filters.py:27-61` |
| `{{ form\|as_crispy_errors }}` | `<pack>/errors.html` | `form` only | `crispy_forms_filters.py:64-83` |
| `{{ form.field\|as_crispy_field }}` | the helper's `field_template`, else `<pack>/field.html` | `field`, `form_show_errors`, `form_show_labels`, `label_class`, `field_class`, plus the helper's attributes when the form has one | `crispy_forms_filters.py:86-118` |
| `{% crispy form %}` | `<pack>/whole_uni_form.html` | everything in `get_response_dict`: `form_tag`, `form_method`, `flat_attrs`, `disable_csrf`, `form_show_errors`, `form_show_labels`, `label_class`, `field_class`, `field_template`, `form_error_title`, `help_text_inline`, `error_text_inline`, `include_media`, `inputs`, `csrf_token` | `templatetags/crispy_forms_tags.py:137-185, 198-212` |

Two paths reach the field template from the tag. A form with no `helper` attribute gets a bare
`FormHelper()` with no layout, so `whole_uni_form.html` has to loop over the fields itself
(`crispy_forms_tags.py:96`, `:116`). A form whose helper was built as `FormHelper(form)` has a
default layout, and each field arrives through `render_field`, which renders
`<pack>/field.html` with the node's context plus `field`, `labelclass` and `flat_attrs`
(`utils.py:29-139`). Both paths have to produce the same markup (FR-003).

The pack name is checked only by the tag, against `CRISPY_ALLOWED_TEMPLATE_PACKS`
(`crispy_forms_tags.py:261-269`). The pack adds nothing to that check.

The formset templates (`uni_formset.html`, `whole_uni_formset.html`, `errors_formset.html`) and
`inputs.html` for a helper's buttons belong to later features and are not written here.

### R2. What Django puts on the input, in every supported version

`BoundField.build_widget_attrs` and `BoundField.aria_describedby` are the same in Django 5.2.17,
6.0.8 and 6.1.1 (`django/forms/boundfield.py`, `build_widget_attrs` and the property below it):

- `required` when the field is required, the widget allows it and the form's
  `use_required_attribute` is on.
- `disabled` when the field is disabled.
- `aria-invalid="true"` when the field has errors and is not hidden.
- `aria-describedby`, unless the caller or the widget already set one: `<auto_id>_helptext` when
  the field has help text, then `<auto_id>_error` when it has errors. Nothing when the form has
  no `auto_id`, and nothing for a widget that is drawn as a group (`use_fieldset`), because a
  group's attributes are copied onto each of its options.

So the ids are fixed: one element with id `<auto_id>_helptext`, and **one** element with id
`<auto_id>_error` that holds every error message. Django's own error list uses the same id
(`django/forms/templates/django/forms/errors/list/ul.html`). The pack emits exactly those two
ids and invents none (FR-018). crispy-tailwind's per-message ids (`error_1_id_x`) do not match
what Django points at and are not copied.

Three cases where Django's attributes and the page would disagree, each handled by the pack:

1. **Errors turned off by the helper while the field is invalid.** Django still names
   `<auto_id>_error`, which the pack does not draw. The pack passes its own `aria-describedby`
   naming the help text only. When there is no help text either, an empty value does not stop
   Django adding its own (`if not attrs.get("aria-describedby")`), so in that one case the pack
   builds the attributes with `build_widget_attrs`, drops the description, and renders the widget
   itself.
2. **A form with `use_required_attribute = False`.** Django omits `required`. The pack adds
   `aria-required="true"` so the requirement still reaches assistive technology (spec edge case).
3. **Labels turned off.** The pack adds `aria-label` carrying the field's label (FR-024).

### R6. Escaping

crispy-tailwind prints the label and help text with `|safe`. The pack prints the label, the
help text and each error with no filter, so the template layer escapes them and keeps markup
only where the author marked it safe (FR-016, Article V).

## Classes, and any daisyUI project

From 001.

### R5. daisyUI: the classes and the list to check against

Read from `https://cdn.jsdelivr.net/npm/daisyui@5/daisyui.css`, which resolved to daisyUI
**5.7.47** on 2026-10-03. Every class this feature needs is defined there: `fieldset`,
`fieldset-legend`, `label`, `input`, `input-error`, `textarea`, `textarea-error`, `alert`,
`alert-error`, `alert-soft`, `text-error`. Tailwind utilities such as `w-full` and `sr-only` are
not.

django-mvp's packaged stylesheet (`mvp/static/css/django-mvp.css`) defines the same classes, so
the shell page needs nothing extra.

The frame follows daisyUI's documented fieldset: a block carrying `fieldset`, a caption carrying
`fieldset-legend`, the input, and a line of small text carrying `label`. The caption is a real
`<label for>` and the block is a `div`, because `<legend>` cannot be tied to one input.

**The list.** `tests/data/daisyui-classes.txt` holds every class selector in that stylesheet,
one per line, with a header naming the version and the address. A test collects the classes the
pack put in its output and fails on any that is not in the file. Refreshing it for a new daisyUI
release is one download.

### R8. Proving independence

- **Drawing without django-mvp:** a test overrides `INSTALLED_APPS` to `crispy_forms` and
  `mvp_forms` with a bare template engine and draws a form. Django rebuilds its template engines
  when either setting changes. django-crispy-forms does not: its four template loaders are
  cached per process on the pack name, so the test clears them going in and coming out.
- **Templates:** a test walks `mvp_forms/templates/` and fails on `{% load cotton`, a `<c-` tag,
  or an `extends`/`include` of a path outside `daisyui/`.
- **Imports:** a test parses every module under `mvp_forms/` and fails on an import of `mvp`,
  `django_cotton` or `daisy_cotton`. `deptry` covers the declared dependencies.

## Text the package draws

From 001.

### R9. Text the pack adds

None. The required marker is an asterisk hidden from assistive technology, with the requirement
carried by `required` or `aria-required`. With no user-facing string, FR-030 is met with no
catalogue, and Article VIII says not to ship an empty `locale/`.

From 002. Written 2026-10-03 on the feature branch, rebased onto `origin/main` at `c0a2943` (001
merged). Paths under `site-packages/` are the packages this repository's lockfile resolves:
Django 6.1.1 and django-crispy-forms 2.7. Django 5.2.17 and 6.0.8 were read from clean installs
(`uv run --with "django~=5.2.0"`). daisyUI's rules were read from the 5.x stylesheet's component
files; the class list the suite checks against is `tests/data/daisyui-classes.txt` (5.7.47).

The specification has no planning notes and no sketch, so everything below is what the plan needs
settled.

### R9. Text the pack adds

- The names of a date's three selects: "Year", "Month", "Day". Django's catalogues hold none of
  them, so Article VIII's base English catalogue is added under `mvp_forms/locale/`, which the
  wheel already packages.

The hidden-field message is Django's, not the pack's (R7).

Everything else on the page is Django's or the developer's.

## Tested versions (once a support window)

From 013. Done on 2026-10-04 against `origin/main` at `2f761f4`, after 001 to 010 merged and v0.1.0 was
released. 011 and 012 are being built at the same time and are not on main. Citations to
Django and django-crispy-forms are to the packages in the project's virtual environment, Django
6.1.1 and django-crispy-forms 2.7 (`uv.lock`). Release histories were read from the package index,
the npm registry and daisyUI's CDN on the same day.

The specification directory has no `planning-notes.md` and the feature has no sketch, so there is
nothing of either to answer.

### R1. What the repository states today, and where

| Where | What it says |
|---|---|
| `pyproject.toml` `dependencies` | `django>=5.2`, `django-crispy-forms>=2.7`, no upper limit |
| `pyproject.toml` `classifiers` | Django 5.2, 6.0, 6.1; Python 3.12, 3.13 |
| `pyproject.toml` `requires-python` | `>=3.12,<4.0` |
| `uv.lock` | Django 6.1.1, django-crispy-forms 2.7 |
| `.github/workflows/tests.yml` | calls `django-mvp/shared` `tests.yml@v0.6.0` with no version inputs |
| the shared workflow's defaults | Python `["3.12", "3.13"]`, Django `["5.2", "6.0", "6.1"]`; each leg runs `uv sync --locked`, then `uv pip install "django~=<series>.0"`, and fails when the installed series is not the one asked for |
| `tests/data/daisyui-classes.txt` | every class selector of daisyUI 5.7.47's CDN stylesheet, 3,493 names |
| `README.md` | "Pages that draw these forms must load daisyUI 5", and nothing about Django or django-crispy-forms versions |
| `AGENTS.md` | "Django 5.2, 6.0 and 6.1" |

The metadata already agrees with the window the specification names, so this feature changes no
line of `pyproject.toml` and none of `uv.lock`.

### R2. The versions that exist

**Django** (package index). Supported by the Django project today: 5.2 (long-term support, first
final release 2025-04-02), 6.0 (2025-12-03) and 6.1 (2026-08-05). 5.1 had its last release on
2025-12-02 and 5.0 on 2025-04-02. A release series is numbered `A.0`, `A.1`, `A.2`, then `(A+1).0`,
and has been since 2.0, so the series after any given one can be computed.

**django-crispy-forms** (package index). The current major series is 2. Its feature releases are
numbered `2.N` with no patch component; the newest is 2.7 (2026-07-29), after 2.6 (2026-03-01) and
2.5 (2025-11-06). The metadata of 2.7 requires `django>=5.2` and advertises Django 5.2, 6.0 and
6.1, so every pair of a named Django and the one named django-crispy-forms release is supported.

**daisyUI** (npm registry). Version 5 has eight minor releases: 5.0 (2025-02-28, newest patch
5.0.55), 5.1 (5.1.32), 5.2 (5.2.5), 5.3 (5.3.11), 5.4 (5.4.8), 5.5 (5.5.23), 5.6 (5.6.22) and 5.7
(2026-07-20, newest patch 5.7.47). The newest release is 5.7.47. Pre-releases carry a hyphen
(`5.6.0-beta.0`).

### R3. The daisyUI minimum is 5.0

The specification leaves the minimum to the build: the oldest daisyUI 5 minor release whose CDN
stylesheet defines every daisyUI class the pack writes.

The classes the pack writes were collected the way `TestEmittedClasses` collects them: every state
in `STATES` of `tests/test_pack/test_independence.py` drawn, the classes a form supplied taken out,
the three tables of `Modifiers` added and the eleven Tailwind layout utilities taken out. That is
177 daisyUI class names. The class selectors of a stylesheet were read with CSS escapes undone
(`.md\:flex-row` is the class `md:flex-row`).

| Stylesheet | Class names | Of the 177 the pack writes, missing |
|---|---|---|
| 5.0.0 | 3,077 | none |
| 5.0.55 | 3,662 | none |
| 5.1.32 | 3,662 | none |
| 5.7.47 | 4,036 | none |

So the minimum is **5.0**, checked at its newest patch release, 5.0.55, and the newest minor
release checked is **5.7**, at 5.7.47. FR-002 says the newest patch release of a named version is
the one meant, which is why the minimum is checked at 5.0.55 and not at 5.0.0.

The list in the repository today was made by a method that is not recorded. It leaves out the
names that carry the `2xl:` prefix and holds one stray name, `32`, cut from the
escaped selector `.\32 xl\:…`. Reading the selectors with escapes undone gives 4,036 names for
5.7.47: every name the present list holds except `32`, and 544 more. A larger list of names the
stylesheet really defines cannot hide a class it does not define, so both lists are made the same
way by one command kept in the repository, and the method is no longer a comment at the top of a
file.

### R4. Running the suite on another Django and django-crispy-forms

`uv run --isolated --with 'django==5.2.*' --with 'django-crispy-forms==2.7.*' pytest -n auto --dist
loadscope` was run in this worktree: 3,811 tests passed in 40 seconds on Django 5.2.17, and
`uv run python -c "import django; print(django.__version__)"` afterwards still printed 6.1.1.
`--with` installs the named versions in a layer over the project's environment for that one
command, and `--isolated` keeps the layer out of the development environment. Nothing is written
to `.venv` and nothing to `uv.lock`. The workers of pytest-xdist are started from the same
interpreter and ran on the same Django.

This is what the test workflow does by another route (`uv pip install` into the synced
environment), with the difference that the workflow's environment is thrown away and a
contributor's is not.

**Considered and not adopted:** tox and nox. Either would do the job and either is a new
development dependency, where Article VII says development tooling comes from the shared bundle.
`uv` is already the tool every command in `AGENTS.md` runs through.

What `uv run --with` cannot do alone is what FR-012 asks for: report the versions the run used,
fail when they are not the ones asked for, and refuse a pair the statement does not offer. Those
three need a few lines around it (R6).

### R5. Finding out about a new release

| Package | Source | What it gives |
|---|---|---|
| Django | `https://pypi.org/pypi/Django/json` | `releases`: every version with its files, each file with `upload_time_iso_8601` and `yanked` |
| django-crispy-forms | `https://pypi.org/pypi/django-crispy-forms/json` | the same |
| daisyUI | `https://registry.npmjs.org/daisyui` | `versions` and `time`, a date for each version |

All three answer with JSON over HTTPS and need no credentials, so the standard library's
`urllib.request` and `json` are enough. A final release is one whose version is digits and dots
only: the package index writes a pre-release as `6.2a1` or `6.2rc1`, and npm as `5.6.0-beta.0`.

**Considered and not adopted:** the repository's dependency updates. They raise a new Django or
django-crispy-forms release as a pull request against the lockfile, but they cannot see daisyUI,
which is a dependency of nothing here, and they say nothing about the period. Running anything on
a schedule needs a workflow, which this feature may not add (#92).

### R6. Where the declaration and the checks live

Nothing this feature adds may be distributed (FR-023). The wheel is `packages = ["mvp_forms"]` and
the source distribution is `/mvp_forms`, `/README.md` and `/LICENSE`, so anything outside
`mvp_forms/` is already left out and no build setting changes.

- **The declaration** is a file of its own at the repository root, `support-window.toml`. A table
  in `pyproject.toml` was the alternative. It was not taken because `pyproject.toml` is the file
  the release workflow watches, and because a contributor changing the window should have one
  short file to read, not a table two hundred lines into a build file.
- **The code that reads it** is one module at the repository root, `support_window.py`, using the
  standard library only. It is imported by the tests (`pythonpath` already holds the root) and run
  by a contributor as `uv run python support_window.py …`. A module under `tests/` was the
  alternative, as `tests/template_surface.py` is; it was not taken because two of its three jobs
  are commands a maintainer runs, and `python -m tests.…` is not where anyone would look for them.
- **Its tests** are `tests/test_support_window.py`, which mirrors the module under the rule the
  structure check applies to a module at the repository root.

`deptry` scans the repository root. The module imports the standard library only, so it adds
nothing for `deptry` to report. `mypy` checks `mvp_forms` only.

### R7. Reading the README without testing its wording

`tests/template_surface.py` finds the README's template list by its heading and reads the table
under it. A heading is wording, and the testing standard says a test finds an element by a hook
and never by the words around it. The statement is therefore held between two pairs of HTML
comments, `<!-- support-window -->` … `<!-- /support-window -->` and `<!-- dropped-versions -->`
… `<!-- /dropped-versions -->`. A comment is drawn neither on GitHub nor on the package index.

Inside the first pair are the facts a check can decide: one table row for each of Django,
django-crispy-forms, daisyUI and Python, found by the package's name in its first cell, and the
table of pairs. The period is prose: it is not a version, and no requirement asks for it to be
compared. Everything else in the section is prose that only a reader
judges, and no test reads it.

### R8. What cannot be read from this repository

The Python and Django versions the test workflow runs are defaults of a workflow in another
repository. No check here can read them, which is the gap #92 records. The declaration states the
Python versions and the suite checks them against the package metadata, which is the only other
place this repository states them.

### R9. Every form is drawn as before

No file under `mvp_forms/` changes. SC-007 is shown by `git diff origin/main -- mvp_forms/` being
empty, and FR-023 by the file lists of the built wheel and source distribution being the same
before and after.
