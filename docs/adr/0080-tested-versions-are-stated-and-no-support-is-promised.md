# ADR 0080 — Tested versions are stated, and no support is promised

**Status:** accepted, supersedes [ADR 0038](0038-the-support-window-is-declared-once.md)

## Decision

The README's "Tested versions" section says which versions the test suite runs on: the Python
versions, the Django release series, the django-crispy-forms release and the daisyUI major
version. It promises nothing about any release it does not name, sets no period in which a new
release is picked up, and lists no release as unsupported.

- **Where the versions are stated.** The Python versions and the Django series are the trove
  classifiers and `requires-python` in `pyproject.toml` and the test matrix in
  `.github/workflows/tests.yml`. django-crispy-forms and daisyUI are the dependency minimum and
  the class lists in `tests/data/`. The README repeats them in one sentence. No file declares them
  for the others to be checked against.
- **The Django and Python range follows django-mvp**, which this package has as its development
  dependency and which projects using this package usually use as well. When django-mvp changes
  its range, this package changes the matrix and the classifiers to match, in an ordinary change.
- **Leaving a version is an ordinary change.** Removing a version from the matrix and its
  classifier, and raising the dependency minimum where the pack needs it, ships in a minor or
  major release and is named in the changelog. Nothing records a "last release" for a dropped
  version.
- **The metadata keeps a minimum and no maximum**, as before.
- **The daisyUI class lists stay.** The suite still checks every class the pack writes against
  the lists kept for the oldest and the newest daisyUI minor version it is tested with
  ([ADR 0003](0003-daisyui-classes-and-tailwind-for-layout-only.md)). A list is written with
  `uv run python -m tests.daisyui_classes <minor version>`.

## Why

[ADR 0038](0038-the-support-window-is-declared-once.md) promised that a new release would be
supported, or named as unsupported, within thirty days. Keeping that promise needed a check of the
package index and npm every week, and no schedule ran it: the workflow that would have is still an
open request. daisyUI 5.8 was published, passed the thirty days without a mention, and the
README's promise was broken without anything failing. A promise that depends on a person
remembering to look is one the package cannot keep.

The mechanism behind the promise was also large for what it said: a command of about 1,350 lines,
a declaration file and over 150 tests that held the README, the metadata, the lockfile, the
workflow and the changelog to each other, all to keep one table true.

What a host project needs to know is what the package was tested with. That is a statement of
fact that a failing test run keeps honest, and it makes no promise about versions nobody has
tried. django-mvp already states its versions this way, and following its Django and Python range
means one decision about those versions, made once, for packages that are used together.

An upper limit in the metadata is still wrong for the reason ADR 0038 gave: it would turn every
upstream release into an install failure until this package published.

## Consequences

- A release of Django, django-crispy-forms or daisyUI that the README does not name installs and
  may work. The package says nothing about it until its tests run on it.
- Nothing fails when the README, the metadata and the test matrix disagree. A reviewer reads
  them together when one changes.
- Adding or dropping a version is a change to the matrix, the classifiers, the README sentence
  and, for daisyUI, a class list.
- The comment in `.github/workflows/tests.yml` that points at the declaration file is stale and
  needs a maintainer's edit, which the bot cannot push.

## Revisit if

The package gains a scheduled check of new releases and a reason to promise something about
them, or host projects report being unable to tell which versions a release was tested with.
