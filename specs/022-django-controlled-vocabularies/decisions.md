# FS-022 decisions

Built from: no old specification. This specification is new, written from the code at the source commit `be3648a894b0c061cc93084e26eb5108e6dfbcb7`; it copies no old text.

The support was added without a specification ("Draw django-controlled-vocabularies' concept fields as the pack's own", 9ff6726, 2026-12-03, https://github.com/django-mvp/django-mvp-forms/issues/286), and the reasoning behind it is recorded in [ADR 0075](../../docs/adr/0075-the-pack-draws-each-box-of-a-concepts-by-vocabulary-field-as-a-field.md), for the template and the error colour, and [ADR 0074](../../docs/adr/0074-the-pack-links-the-tom-select-stylesheet-after-each-django-tomselect-control.md), for the link the pack writes after each django-tomselect control, which the same change made. Their decisions are summarised in [spec.md](spec.md). This file records where the code and the records around it differ.

## Where the code differs

Checked against the code at the source commit.

- **The README names no release tested** (FS-021's shared rule, which the README's sections for django-tomselect, django-countries, django-pint and django-timezone-field each follow with a "tested against" sentence). The README's "django-controlled-vocabularies" section has none. `pyproject.toml`'s development dependencies name `django-controlled-vocabularies>=0.4.0`, and `uv.lock` installs 0.4.2.
- **No test keeps django-controlled-vocabularies out of the package's imports** (the README: "no module of the package imports it"). No module imports it today: `git grep controlled_vocabularies -- 'mvp_forms/*.py'` finds nothing. But `FORBIDDEN_MODULES` in `tests/test_pack/test_independence.py` names `mvp`, `django_cotton`, `daisy_cotton`, `django_tomselect` and `django_countries`, and not `controlled_vocabularies`.
- **The help text a box's own field was given is not tested** (the README: "the vocabulary's definition, or the help text given to the box's field"). `tests/test_pack/test_controlled_vocabularies.py::TestEachBox::test_each_definition_is_drawn_as_the_help_text_of_the_pack` reads the two vocabularies' definitions only; `ConceptsForm` gives neither box's field help text. The demo's `DatasetForm` gives its regions box "Where the data was collected."
