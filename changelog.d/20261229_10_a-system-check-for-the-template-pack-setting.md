### Added

- `manage.py check` warns when `CRISPY_TEMPLATE_PACK` is not set (`mvp_forms.W001`) or is a case variant of `daisyui` (`mvp_forms.W002`). A project that selects another pack is not warned, since a form can ask for this pack by name.
- Importing `mvp_forms.countries` without django-countries raises an `ImportError` that names the `countries` extra to install.

### Changed

- The README's Quickstart gives the right reason for setting `CRISPY_ALLOWED_TEMPLATE_PACKS`, lists what to look at when nothing is drawn, and shows a command that prints the path to import in a plain Tailwind project. It says why django-pint and django-controlled-vocabularies have no extra.
