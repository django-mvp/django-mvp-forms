# FS-024 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/017-tom-select-widgets/spec.md (User Story 8, FR-039 to FR-042 and FR-043's README half, which the section below checks against the code; none of their text is copied here, and FR-043's demo page is FS-028's)

FR numbers below are those of the old specification linked above.

The old folder's research and decisions hold no section on the timezone control. The story was added to the old specification when the widget was built ("Add TimeZoneSelect for django-timezone-field", 1f1cda3, 2026-11-10, https://github.com/django-mvp/django-mvp-forms/issues/245), and the reasoning behind it is recorded in [ADR 0069](../../docs/adr/0069-a-timezone-control-is-a-widget-for-django-timezone-fields-own-field.md), whose decisions are summarised in [spec.md](spec.md). This file records where the code and the old text differ.

## Where the code differs

Checked against the code at the source commit.

- **The extra names 7.2, and the tests run on 7.2.2** (FR-042: "A `timezone` extra MUST name the release the widget is tested against"; ADR 0069 says the same). `pyproject.toml` writes `timezone = ["django-timezone-field>=7.2"]`, under a comment calling it "The release of django-timezone-field that TimeZoneSelect is tested against". The development dependencies name `django-timezone-field>=7.2.2`, and the README's "django-timezone-field" says the support "is tested against django-timezone-field 7.2.2, which the development dependencies name as the least release". The commit that added the widget described the extra as naming 7.2.
- **No test keeps django-timezone-field out of the package's imports** (FR-042: "no module of the package may import it"). No module imports it today: `git grep timezone_field -- mvp_forms` finds nothing. But `FORBIDDEN_MODULES` in `tests/test_pack/test_independence.py` names `mvp`, `django_cotton`, `daisy_cotton`, `django_tomselect` and `django_countries`, and not `timezone_field`. `tests/test_widgets.py::TestTimeZoneSelect::test_it_draws_without_django_timezone_field_installed` imports `mvp_forms.widgets` in a fresh interpreter where `timezone_field` cannot be imported, so it guards that one module only.
