# AGENTS.md — Agent configuration for django-mvp-forms

A daisyUI template pack for django-crispy-forms, with form fields and widgets
for django-mvp projects.

Rendering and inputs only: no models, no views, no URLs, no migrations. Form
views, inline formsets and form page templates belong to django-mvp. The pack's
templates are plain Django templates and never use django-cotton or
daisy-cotton. The package may also ship django-cotton components under
`mvp_forms/templates/cotton/` for projects that have django-cotton installed:
Cotton is never a runtime dependency, and every feature stays usable without it
through crispy-forms layout objects. The package may ship one stylesheet for its
own interactive layout objects, only for what daisyUI's classes and Tailwind's
documented utilities cannot express, with every colour from the daisyUI theme, its
classes named `mvp-…`, and any class a project may style listed as public.
django-mvp depends on this package, so this
package must not depend on django-mvp at runtime.

## Stack and commands

- **Stack:** Python 3.12+ / Django, uv-managed (hatchling build backend), built on
  django-crispy-forms. The versions supported are declared in `support-window.toml`. django-mvp is a
  development dependency, for the demo project only
- **Install:** `uv sync`
- **Test (whole suite):** `uv run pytest -n auto --dist loadscope`
- **Test (one class or file, while iterating):** `uv run pytest <path> -x` —
  serial, because starting the workers costs more than a focused run takes
- **Test (one named Django and django-crispy-forms pair):**
  `uv run python support_window.py test 5.2 2.7` — the pair must be one the window offers
- **Releases the window does not name:** `uv run python support_window.py releases` —
  uses the network, exit 0 nothing outstanding, 1 a release is missing, 2 a source failed
- **Legibility report:** `uv run python -m tests.legibility` — prints the table of
  known exceptions as the README should hold it, then the dimmed pairings of every
  disabled control with their ratio under each theme
- **Lint:** `uv run pre-commit run --all-files`
- **Type-check:** `uv run mypy`
- **Build:** `uv build`
- **Demo project:** `uv run python manage.py build_docs`, then
  `uv run python manage.py runserver 0.0.0.0:8026`
- **Bump the version:** `uv version` — never edit `pyproject.toml` alone, because `uv.lock`
  records this package's own version too

Lint is the pre-commit run rather than a bare `ruff check .`: the hook config
excludes `docs/` and migrations, so a raw invocation reports findings in paths
the gate does not cover, and they cannot be fixed without breaking the ones it
does.

`pre-commit run --all-files` only sees files git knows about. A new file that
has not been added is skipped, and the hooks then reformat it after the commit
that introduced it.

## The demo project

`demo/` is a Django project running on django-mvp's application shell. It is
how this package is looked at while it is being written, and it is never
deployed. Nothing in it is distributed — `pyproject.toml` packages
`mvp_forms` alone.

`tests/settings.py` inherits `demo/settings.py` rather than restating it, so
there is one description of the shell.

Its pages are Markdown under `demo/docs/`, served by django-mvp-sphinx at the
site root, and their contents are the sidebar. Build them before the server
starts, and again after editing a page: `uv run python manage.py build_docs`.

Everything in the demo fails quietly. A page missing from a contents list is
dropped from the sidebar, and a live example whose address does not resolve
draws an empty frame. Neither raises, which is why `tests/test_demo.py` builds
the pages and asserts against what is served rather than against the objects
behind it.

**Adding a page** takes three things:

- a Markdown page under `demo/docs/`, listed in its group's contents
- one Python file per example under `demo/examples/`, holding the form
- a route for each example in `demo/examples/urls.py`, on the generic
  `ExampleView`

The page shows each example with the `{live-example}` directive, naming the
route and the files to show beside it.

**Signing in.** `uv run python manage.py seed_demo` creates three accounts —
`regular.user@example.com`, `staff.user@example.com` and
`super.user@example.com`, all with the password `password`. The shell renders
differently for each, so all three exist rather than one. The command refuses
to run unless `DEBUG` is on.

## Releasing

Releases run through the shared release flow, never by hand and never by
pushing a tag.

1. Dispatch **Prepare Release** with a bump level. It opens a pull request
   carrying the version bump and the CHANGELOG section.
2. Merging that pull request is the release decision. **Tag Release** then cuts
   the tag and the GitHub Release from the merge commit.
3. **Publish** uploads to PyPI through trusted publishing. PyPI binds its
   trusted publisher to the `publish.yml` filename — renaming that file breaks
   publishing until the PyPI project settings are changed to match.

`pyproject.toml` holds the version and is the single source of truth for all
three steps.

**Tag Release skips a version with no matching CHANGELOG section**, which is
what stops the seed version being cut as a release. Leave it under
`## [Unreleased]` until Prepare Release promotes it: writing a `## [0.0.1]`
heading by hand makes the next push to `pyproject.toml` tag and release it.

Two things are needed before the first release: a PyPI trusted publisher for
this project pointed at `publish.yml`, and a `RELEASE_TOKEN` secret that can
write to this repository.

## Agent skills

### Issue tracker

Issues tracked in GitHub Issues via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`.
See `docs/agents/triage-labels.md`.

### Domain docs

One `CONTEXT.md` at the repository root and `docs/adr/` for decisions.
See `docs/agents/domain.md`.

### CI checks

CI runs from the shared reusable workflows in `django-mvp/shared`, pinned at
`v0.6.0`. Because they are called rather than inlined,
their status checks carry the calling job as a prefix. The required checks are:

- `call-build / Code Quality`
- `call-build / Security Scan`
- `call-build / Build Package`
- `call-tests / Test Python 3.12, Django 5.2`
- `call-tests / Test Python 3.12, Django 6.0`
- `call-tests / Test Python 3.13, Django 5.2`
- `call-tests / Test Python 3.13, Django 6.0`
- `call-tests / Test Python 3.12, Django 6.1`
- `call-tests / Test Python 3.13, Django 6.1`
- `call-tests / Test Python 3.14, Django 5.2`
- `call-tests / Test Python 3.14, Django 6.0`
- `call-tests / Test Python 3.14, Django 6.1`

`tests.yml` and `build.yml` deliberately carry no `paths:` filter on
`pull_request`. A required check that is filtered out never reports, and a
check that never reports blocks the merge.

## Working here

Standards and the quality bar live in `CONSTITUTION.md`. The vocabulary to use
in issues, commits and test names lives in `CONTEXT.md`. What the package is
trying to be good at lives in `GOALS.md`, and the order the work happens in
lives in `docs/ROADMAP.md`.
