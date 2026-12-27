# FS-025: django-pint quantity fields

**Serves**: G12 (Fields and widgets from popular third-party Django packages draw well in the pack, where the maintainers judge the package worth supporting), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches)

A developer whose project stores physical quantities with [django-pint](https://github.com/CarliJoy/django-pint) uses its form fields, `QuantityFormField`, `IntegerQuantityFormField` and `DecimalQuantityFormField`, as they are. Each draws its number and its unit with one widget, django-pint's `QuantityWidget`, a `MultiWidget` of a number input and a select, through Django's own multi-widget template, so the pack draws the two parts as one daisyUI join, as it draws any such multi-widget (FS-002): the number fills the row and the unit select is as wide as its longest unit. The size, colour and variant stated for the form or for the field reach both parts, a field in error has `input-error` on the number and `select-error` on the unit, and the form cleans to the same quantity as it does under any other pack, converted by django-pint to the field's base unit. Each part is named by the field's label, and `MultiWidgetField` gives each part attributes of its own, which is how a form names the unit. There is no widget to swap and no setting to change. django-pint is no dependency of the package, no module imports it, and no class of it is recognised: the rule that joins the parts applies to every multi-widget that meets it.

## User stories

### US-1 — A developer draws a quantity field with its number and its unit joined — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A sample's weight: `weight = QuantityFormField(base_units="kilogram", unit_choices=["kilogram", "gram", "pound"])`.

**Acceptance scenarios**

1. **Given** a form with a `QuantityFormField`, an `IntegerQuantityFormField` or a `DecimalQuantityFormField`, **When** it is drawn through `{{ form|crispy }}` or `{% crispy form %}`, **Then** its number input and its unit select are drawn inside one `<div class="join w-full">`, the number with `join-item` and `flex-1` and the select with `join-item` and `w-auto`.
2. **Given** a size stated for the form or for the field, **When** the field is drawn, **Then** the number takes the input's size and the unit the select's, as `input-lg` and `select-lg`.
3. **Given** a colour or a variant stated for the form or for the field, **When** the field is drawn, **Then** both parts take it.
4. **Given** a required field sent empty, **When** the form is drawn again, **Then** the number carries `input-error` and the unit `select-error`.
5. **Given** a form sent `2.5` and `pound`, **When** it is drawn again, **Then** the number holds `2.5` and `pound` is the chosen unit.
6. **Given** the same data sent to a form the pack draws and to one it does not, **When** both are cleaned, **Then** both are valid and clean to the same quantity, 2.5 pounds.
7. **Given** a project in which django-pint is not installed, **When** the pack is installed and a form is drawn, **Then** it is drawn as before, and no module of the package imports django-pint.

### US-2 — A developer names the unit for a screen reader — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`MultiWidgetField("weight", attrs=({"aria-label": "Weight"}, {"aria-label": "Weight unit"}))` in the form helper's layout.

**Acceptance scenarios**

1. **Given** a quantity field drawn with no layout object, **When** it is drawn, **Then** each part carries the field's label as its `aria-label`.
2. **Given** a quantity field drawn through `MultiWidgetField` with an `aria-label` for each part, **When** it is drawn, **Then** each part carries the name given to it.

### US-3 — A person enters a quantity in the unit they have — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a quantity field on a page, **When** a person reads it, **Then** the number and the unit sit side by side as one control, the unit select no wider than its longest unit.
2. **Given** such a field, **When** a person enters a number, picks a unit other than the base unit and submits the form, **Then** the form accepts it and django-pint converts it to the field's base unit when it cleans.
3. **Given** a field drawn with no layout object, **When** a screen reader reads its parts, **Then** both are read by the field's label; **Given** the same field drawn with a name for each part, **When** a screen reader reads them, **Then** each is read by its own name.

## Behaviour

### How the pack draws a quantity field

- django-pint's `QuantityWidget` is a `MultiWidget` drawn through Django's own `django/forms/widgets/multiwidget.html`, whose two visible parts are an input and a select. `FieldInput.joins_parts` (`mvp_forms/templatetags/daisyui.py`) therefore joins them: the pack draws a copy of the widget through `daisyui/widgets/joined_parts.html`, the parts inside `<div class="join w-full">`, each taking `join-item` and the width of a member of a `Join`, `flex-1` for the input and `w-auto` for the select in place of `w-full`, with the size, colour, variant and error modifier of each part's own component (ADR 0063; FS-002, FS-011). The pack recognises no class of django-pint's: the rule reaches every multi-widget whose visible parts are all inputs or selects, and django-pint's was the first case.
- Each part keeps the field's label as its `aria-label`, since the pack cannot know a part is a unit without recognising the class (ADR 0027). django-crispy-forms' `MultiWidgetField` gives each part its own attributes, the route the README shows for naming the unit.
- The field keeps django-pint's own cleaning: it reads the number and the unit, refuses a unit not among its choices, and converts the value to its base unit.

### django-pint and the package

- No module of the package imports django-pint or its `quantityfield` module (FS-021's shared rules). The development dependencies name `django-pint>=1.0.4`; no extra names it (https://github.com/django-mvp/django-mvp-forms/issues/341). The README's "django-pint" section says the support is tested against 1.0.4, the least release the development dependencies name.

### How it is tested

- `tests/test_pack/test_pint.py` draws `QuantityForm`, a required `QuantityFormField` with help text, through both renderers: the join and the parts' classes, the form's size on both parts, a field in error on both parts, a posted form keeping its values, and the cleaned quantity beside a form the pack does not draw. The joining rule itself, its hidden parts and the widgets it leaves alone are tested in `tests/test_pack/test_joined_parts.py`, and the parts' names in `tests/test_pack/test_multi_widget.py` (`TestMultiWidgetFieldNames`), on fields of the test project's own (FS-002).

### Where the demo shows it

- The demo project's django-pint page, under Third-party support, shows a required weight, a depth with a value and an optional dose, a disabled weight, the five sizes and a weight whose unit is named (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **The parts of a multi-widget are joined by a general rule**, not by recognising django-pint's widget, so the support needs no code of its own and reaches any multi-widget of inputs and selects (ADR 0063, following ADR 0053).
- **The unit keeps the field's label**, and `MultiWidgetField` is the developer's route to a better name (ADR 0063).
- **No module imports django-pint**, and the README states the release tested (FS-021's shared rules).

## Out of scope

- The joining of multi-widget parts in general, its hidden parts and the widgets it leaves unjoined: FS-002. How a size, colour and variant are stated: FS-006. `Join` and the member widths it shares: FS-011.
- The rules every supported package shares: FS-021. django-controlled-vocabularies: FS-022. django-countries: FS-023. django-timezone-field: FS-024.
- The field frame, its label, help text and errors: FS-001. The demo project and its django-pint page: FS-028.
- Converting and storing quantities, and the units a field offers: django-pint's.

## Code

- `mvp_forms/templatetags/daisyui.py` (`FieldInput.joins_parts`, `FieldInput.decorate_part`, `joined_parts_template`)
- `mvp_forms/templates/daisyui/widgets/joined_parts.html`
- `pyproject.toml` (`django-pint>=1.0.4` in the development dependencies)
- Tests: `tests/test_pack/test_pint.py` (`TestTheQuantityField`, `TestTheCleanedQuantity`), `tests/test_pack/test_joined_parts.py` (`TestAnInputAndASelect`, `TestParts`), `tests/test_pack/test_multi_widget.py` (`TestMultiWidgetFieldNames`); forms in `tests/forms.py` (`QuantityForm`)
- Demo: `demo/docs/third-party-support/django-pint.md`; `demo/examples/third_party/pint.py` (`QuantitiesForm`, `DisabledForm`, `SizedForm`, `NamedUnitForm`)
- README: "django-pint"
- `CONTEXT.md`: "Supported package"
- ADRs: `docs/adr/0063-the-parts-of-a-multi-widget-are-joined.md`; `0053-a-supported-packages-widget-keeps-its-own-layout.md` and `0027-the-parts-of-a-multi-widget-field.md`, which it follows
