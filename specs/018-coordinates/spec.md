# FS-018: Latitude, longitude and point fields

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs)

Forms that record where something is, such as a sample site, a station or a find spot, need a latitude and a longitude typed as numbers. A developer adds `LatitudeField` or `LongitudeField` to a form, and whatever a person submits, the form's cleaned data holds a `Decimal` in decimal degrees inside the WGS84 bounds of ±90 or ±180, with no more than six decimal places, or the field reports an error with a code; nothing is rounded, clamped or wrapped round. `PointField` takes both from one field and cleans them to WKT text with the spatial reference in front, `SRID=4326;POINT(<longitude> <latitude>)`, which a GeoDjango `PointField` model field takes as it is, so the package needs no GeoDjango, GEOS or GDAL. Each field states narrower bounds and its decimal places as options of its own and tells its widget. The inputs are `CoordinateMaskInput`, a number mask built on the input masks of FS-016 with a kind of its own, `coordinate`, whose bounds the mask script checks itself and never hands to IMask, so a person cannot type a value outside them and what they typed is what is posted; `PointInput` draws a latitude and a longitude as two such inputs under one label. On a page without IMask every input is a plain text input, and the fields check the same rules on the server.

## User stories

### US-1 — A developer adds a latitude or a longitude field to a form — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`latitude = LatitudeField()`; `longitude = LongitudeField(required=False)`.

**Acceptance scenarios**

1. **Given** a form with a latitude field, **When** it is submitted with a number from -90 to 90, **Then** the cleaned data holds that number as a `Decimal`; **Given** a longitude field, **When** it is submitted with a number from -180 to 180, **Then** the same.
2. **Given** such a form, **When** it is submitted with a latitude of exactly -90 or 90, or a longitude of exactly -180 or 180, **Then** it is accepted.
3. **Given** such a form, **When** it is submitted with a latitude past ±90 or a longitude past ±180, **Then** the field reports `min_value` or `max_value` with the bound it crossed in `params["limit_value"]`, and the value is not wrapped round to the other side.
4. **Given** such a form, **When** it is submitted with more than six decimal places, **Then** the field reports `max_decimal_places` and the value is not rounded.
5. **Given** such a form, **When** it is submitted with a leading plus sign, a leading or trailing full stop, or space around the number, such as `+1.5`, `.5` or `5.`, **Then** it is accepted as the number it is; **Given** the same form, **When** it is submitted with `-0`, **Then** it cleans to zero with no sign.
6. **Given** such a form, **When** it is submitted with text that is not a plain number, such as a comma as the decimal mark, an exponent such as `5e1`, `inf`, `nan`, a lone `-` or digits of another script, **Then** the field reports `invalid`, whatever the active language.
7. **Given** a field that is not required, **When** it is submitted empty or holding only space, **Then** the cleaned data holds `None` and the form is valid; **Given** a required field, **When** it is submitted empty, **Then** the field reports that it is required.
8. **Given** a number given in Python, such as the `float` initial value of a disabled field, **When** it is cleaned, **Then** it is read as the number it is, so a float near zero that Python writes in exponent form is accepted and one that is not finite is `invalid`.
9. **Given** a field whose initial value is a number, **When** the form is drawn in any language, **Then** the input shows it in decimal degrees with a full stop as the decimal mark; **Given** the same field, **When** a value is posted, **Then** it is not read as localised.
10. **Given** a developer's own message for a code in `error_messages`, `max_decimal_places` included, **When** the field refuses a value with that code, **Then** the developer's message is shown, and every default message can be translated.
11. **Given** a field with `validators`, or one that is `disabled`, **When** the form is submitted, **Then** the validators run once the field has accepted the value, and the disabled field keeps its initial value.

### US-2 — A developer's coordinate field is drawn as a masked input — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a latitude field with no options and no widget named, **When** its form is drawn, **Then** the input is `CoordinateMaskInput`, a text input whose `data-imask` holds `{"kind": "coordinate", "scale": 6, "radix": ".", "thousandsSeparator": "", "min": -90, "max": 90}`; **Given** a longitude field, **When** it is drawn, **Then** the bounds are `-180` and `180`.
2. **Given** such a field, **When** it is drawn, **Then** the input has no `step`, `min` or `max` attribute and no `inputmode`; **Given** an `inputmode` in the developer's `attrs`, **When** it is drawn, **Then** that one is kept.
3. **Given** such a field, **When** its form is drawn through the pack, **Then** the input is drawn as daisyUI's `input` with the size, colour and variant in force for the form or the field; **Given** the same field, **When** it is drawn through `{{ form|crispy }}`, `{% crispy form %}`, `{{ field|as_crispy_field }}` or Django's own form rendering, **Then** it carries the same options.
4. **Given** two forms of one class with different values, **When** both are drawn, **Then** each draws its own field's value and options.
5. **Given** `CoordinateMaskInput` named on a field that is not a coordinate field, **When** it is drawn, **Then** it writes no `min` and no `max`; **Given** a widget of the developer's own named on a coordinate field, **When** it is drawn, **Then** it is left as the developer made it.
6. **Given** a form with a coordinate field, **When** its media is read, **Then** it names `mvp_forms/imask.js`; **Given** a form with none, **When** its media is read, **Then** it names no script it did not name before.

### US-3 — A person types a coordinate into a masked input — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a person types into a latitude input a digit that would leave no number inside ±90, **Then** the digit is not accepted, so `91` stops at `9`; a longitude input does the same at ±180.
2. **Given** such a page, **When** a person types a minus sign at the start, **Then** it is accepted, and anywhere else it is not.
3. **Given** such a page, **When** a person types a full stop, **Then** it is taken as the decimal mark, and a second one is not accepted.
4. **Given** such a page, **When** a person types a digit past the field's decimal places, **Then** the digit is not accepted.
5. **Given** such a page, **When** a person types letters, a plus sign or any other character that is not a digit, a minus sign or a full stop, **Then** it is not accepted.
6. **Given** such a page, **When** a person types a number and submits, **Then** the form receives the number as typed and the field cleans it to that `Decimal`; **Given** the same page, **When** a lone `-` is left in the input, **Then** it is posted as it is and the field refuses it as `invalid`.
7. **Given** a form drawn holding a value the mask would cut, such as `51.50740123` at six decimal places, **When** the page opens and the form is posted untouched, **Then** the input shows the value whole and unmasked and posts it unchanged, and the field refuses it with `max_decimal_places`; **Given** the same input, **When** the person edits it, **Then** it is masked.
8. **Given** a form drawn holding a value the mask takes, trailing zeros such as `51.507400` included, **When** the page opens, **Then** the input is masked and keeps the value as it is written.
9. **Given** a masked input added to the page after it has loaded, such as a field of a formset's extra row, or a coordinate or point field inside a `Modal`, **When** the person types into it, **Then** it is masked once, as anywhere.
10. **Given** a page that loads the form's media and not IMask, **When** a person types and submits, **Then** the input is a plain text input, no error is raised in the browser, and the field refuses a value outside its bounds.

### US-4 — A developer saves a point from a form to a GeoDjango `PointField` — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`place = PointField()`; on a model form, `location = PointField(required=False)` declared for the model's GeoDjango `PointField`.

**Acceptance scenarios**

1. **Given** a form with a point field, **When** it is submitted with a latitude and a longitude inside the bounds, **Then** the cleaned data holds `SRID=4326;POINT(<longitude> <latitude>)`, longitude first, each number written as typed in plain decimal notation.
2. **Given** such a form, **When** either half is outside its bounds, has too many decimal places or is not a number, **Then** the field reports that half's code with a message that names the half and, for a bound, the half's bound in `params["limit_value"]`; **Given** the same form, **When** both halves are refused, **Then** both are reported, each with its own message.
3. **Given** such a form, **When** it is submitted with one half filled and the other empty, **Then** the field reports `incomplete` with a message that names the missing half, whether or not the field is required.
4. **Given** a developer's own message under `incomplete_latitude` or `incomplete_longitude` in `error_messages`, **When** that half is missing, **Then** the developer's message is shown.
5. **Given** a point field that is not required, **When** both halves are submitted empty or holding only space, **Then** the cleaned data holds `None`; **Given** a required one, **When** both are empty, **Then** the field reports that it is required.
6. **Given** a point field whose initial value is an object with `x` and `y`, such as a GEOS point, whose `srid` is `None` or `4326` and whose `z` is `None`, **When** the form is drawn, **Then** the latitude input shows the point's `y` and the longitude input its `x`, every digit as written.
7. **Given** a point field whose initial value is WKT text, with or without `SRID=4326;`, in any case and spacing, or a pair of a latitude and a longitude, **When** the form is drawn, **Then** each input shows its half; **Given** `None` or empty text, **When** the form is drawn, **Then** both inputs are empty.
8. **Given** a point field whose initial value is a point in a spatial reference other than 4326, a point with a height, or text that is not a two-dimensional point, such as `POINT Z (1 2 3)`, `POINT EMPTY` or `LINESTRING(1 2, 3 4)`, **When** the form is drawn, **Then** a `ValueError` is raised to the developer that names the cause.
9. **Given** a form editing a point, **When** it is submitted with the coordinates it was drawn with, whichever kind of initial value it was given, **Then** the form reports that the field has not changed; **Given** the same form, **When** either half moves or both are emptied, **Then** it reports a change.
10. **Given** a disabled point field with an initial point, **When** the form is submitted, **Then** it cleans its initial point to WKT text.

### US-5 — A developer's point field is drawn as two masked inputs — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a point field with no widget named, **When** its form is drawn through the pack, **Then** it is `PointInput`, drawn as one fieldset whose legend is the field's label, with one help text and one set of errors.
2. **Given** such a field, **When** it is drawn, **Then** it holds two text inputs, the latitude first, each with an `aria-label` of "Latitude" or "Longitude" and a `data-imask` of the `coordinate` kind carrying its own half's bounds and the field's decimal places.
3. **Given** such a field, **When** it is drawn, **Then** each input sits inside its own daisyUI `input` frame, a `<label>` that shows the half's name before the input, the two side by side on a wide screen and one above the other on a narrow one.
4. **Given** a size, colour or variant in force for the form or the field, **When** the point field is drawn, **Then** both frames take it; **Given** the field in error, **When** it is drawn, **Then** both inputs are marked `aria-invalid`.
5. **Given** `PointInput` with `attrs` of the developer's own, **When** it is drawn, **Then** they reach both inputs.
6. **Given** a form with a point field, **When** its media is read, **Then** it names `mvp_forms/imask.js`.
7. **Given** a form drawn through Django's own form rendering or another template pack, **When** it is drawn, **Then** both inputs are drawn and masked, without the pack's fieldset.

### US-6 — A person types a point as a latitude and a longitude — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a person types into either half of a point field, **Then** each half is masked to its own bounds and the field's decimal places, as a latitude or a longitude input is.
2. **Given** such a page, **When** a person types both halves and submits, **Then** the form's field cleans them to WKT text, longitude first.
3. **Given** such a page, **When** a person types one half only and submits, **Then** the field reports the missing half.
4. **Given** a form drawn holding a point, **When** the page opens, **Then** each input shows its half.
5. **Given** a page that does not load IMask, **When** a person types and submits, **Then** both halves are plain text inputs and the field refuses a half outside its bounds.

### US-7 — A developer narrows the bounds or sets the precision — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`north = LatitudeField(min_value=40, max_value=60)`; `whole_degrees = LongitudeField(decimal_places=0)`; `site = PointField(min_latitude=40, max_latitude=60, decimal_places=4)`.

**Acceptance scenarios**

1. **Given** a latitude or longitude field with a narrower `min_value` or `max_value`, **When** it is submitted with a value outside it, **Then** the field reports `min_value` or `max_value` with the bound stated in `params["limit_value"]`, and a value inside, or at either bound, is taken.
2. **Given** a point field with `min_latitude`, `max_latitude`, `min_longitude` or `max_longitude`, **When** it is submitted with a half outside them, **Then** the field reports that half's code with its bound.
3. **Given** a field with `decimal_places` stated, **When** it is submitted with more, **Then** the field reports `max_decimal_places`, and `decimal_places=0` takes whole numbers only.
4. **Given** equal bounds, the range's own bounds stated as options, or a lower bound above zero, **When** the form class is defined, **Then** each is taken.
5. **Given** a bound that is not a finite `int`, `float` or `Decimal` (text, a boolean, `nan` and `inf` included), a bound outside the WGS84 bounds, a lower bound above its upper bound, `min_longitude` above `max_longitude` among them, or `decimal_places` that is not a whole number of at least zero (a boolean is not one), **When** the form class is defined, **Then** a `ValueError` is raised whose message names the option, under the point field's own name for a point field's option.
6. **Given** a field with nothing stated, **When** it is submitted with up to six decimal places anywhere inside the WGS84 bounds, **Then** it is accepted.
7. **Given** a field with narrower bounds or other decimal places, **When** it is drawn, **Then** its input's `data-imask` carries those bounds and that `scale`, and each half of a point field carries its own.
8. **Given** a field, or a point field, whose initial value has more decimal places than the field takes, such as a point of ten decimal places that went through a transform, **When** its form is drawn and posted untouched, **Then** each half is drawn rounded to the field's decimal places, the form is valid, and `changed_data` is empty.
9. **Given** a field with six decimal places, **When** it is submitted with `45.1000000`, **Then** it is accepted as `45.1`; **When** it is submitted with `45.1234567`, **Then** it reports `max_decimal_places`.

### US-8 — A person types into a coordinate field with narrower bounds — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a latitude field with bounds of 40 and 60 on a page that loads IMask and the form's media, **When** a person types a digit from which no number between the bounds could follow, **Then** it is not accepted: `3` is refused, while `4`, `45` and `45.5` are taken.
2. **Given** such a field, **When** a person leaves `4` in the input and submits, **Then** `4` is posted as typed and the field refuses it with `min_value`.
3. **Given** such a field drawn holding a value outside the bounds, such as `35`, **When** the page opens and the form is posted untouched, **Then** the input shows it unmasked, posts it unchanged, and the field refuses it.
4. **Given** such a field drawn holding a value inside the bounds, **When** the page opens, **Then** the input is masked.
5. **Given** such a field, **When** a person types a value inside the bounds and submits, **Then** the field accepts it.
6. **Given** a point field with narrower bounds and other decimal places, **When** a person types into either half, **Then** each half follows its own.

## Behaviour

### The latitude and longitude fields

- `CoordinateField` (`mvp_forms/fields.py`) is a `forms.DecimalField` that holds what the two share and is not meant to be used on its own; `LatitudeField` sets `limit` to 90 and `LongitudeField` to 180, each with messages that name it. Its `__init__` takes `min_value`, `max_value` (by default minus and plus the limit) and `decimal_places` (by default 6), checks them through the `Check` helpers of the mask widgets (`Check.number`, `Check.whole_number`) and refuses a bound outside the limit or a lower bound above the upper, and passes them on to `DecimalField`, whose validators carry the codes `min_value`, `max_value` and `max_decimal_places` with `params["limit_value"]`. `max_digits` stays unset. Six decimal places, about eleven centimetres at the equator, is precise enough for the data these fields are for unless the developer states otherwise.
- `to_python` refuses text that is not a plain number by `plain_number` (an optional sign, digits and an optional full stop with digits after it), reads a number given in Python as the number it is, and returns a zero without its sign. The decimal mark is a full stop in every language: the field is not localised.
- Zeros that pad a number past the decimal places the field takes are not decimal places: `45.1000000` is read as `45.1` at six places, and `45.1234567` is still refused with `max_decimal_places`. A number given in Python as an initial value is drawn rounded half to even to the field's decimal places when it has more, by `prepare_value`, and `has_changed` compares the rounded value, so a form sent back untouched is valid and reports no change (FR-025). A disabled `PointField` reads its initial value the same way.

### How the fields tell their widgets

- `CoordinateField.get_bound_field` sets `scale`, `min_value` and `max_value` on a `CoordinateMaskInput` each time a form first reads the field, as `PartialDateField` does for its widget (FS-017; ADR 0049), and leaves any other widget as it is. `PointField.get_bound_field` does the same for each part of a `PointInput`, from its own half.

### The masked input

- `CoordinateMaskInput(attrs=None)` (`mvp_forms/widgets/masks.py`) is a `NumberMaskInput` with the kind `coordinate`, a full stop as its radix and no thousands separator, so it is drawn, loaded and started as every mask widget of FS-016 is, and its value is written and read by `NumberMaskInput`'s rule. It carries class defaults, six decimal places and no bounds. `mask_options` writes the kind, `scale`, the options and `min` and `max` for each bound it was told. It removes the `inputmode` its parent sets, because the decimal keypad of a phone has no minus key, unless `attrs` state one.
- The script's `coordinate` builds IMask's `Number` mask with the scale and radix and `normalizeZeros: false`, and checks the bounds in its own `validate`, which refuses a value when nothing that can still be typed after it lies between them, counting in units of 10^-scale. The bounds are never handed to IMask as `min` and `max`, which would change a value outside them on every commit (ADR 0056). An empty value is always taken, and a lone `-` while the lower bound is below zero.
- An input drawn holding a value the mask would cut or refuse waits unmasked (`takes`, `wait`) until the person types into it, as a partial date's does.
- The masks refuse only what cannot be inside the field's rules. The fields check the value whatever drew it: a check in the browser is never the only check.

### The point field

- `PointField` is a `forms.MultiValueField` of a `LatitudeField` and a `LongitudeField`, each required, with `require_all_fields=False`. `half` builds each and renames a refused option to the point field's own (`min_latitude` and so on). `clean` raises `incomplete` itself, with the message `incomplete_latitude` or `incomplete_longitude`, because `MultiValueField` gives a missing half a message with no code, and treats two blank halves as an empty point; for a disabled field it reads the initial value through the widget's `decompress`. `compress` writes `SRID=4326;POINT({longitude:f} {latitude:f})`, or `None` for an empty point, which a nullable model field takes.
- Nothing from `django.contrib.gis` is imported. A GeoDjango model's geometry attribute takes the text and builds a point from it when the model is saved; the tests assert the exact text and do not save to a real `PointField`, since neither GEOS nor GDAL is installed where they run. A model form builds GeoDjango's own map field unless the developer declares this field, and GeoDjango's form module has a `PointField` of the same name that cleans to a GEOS point, which the README says. GeoDjango converts a point saved as WGS84 text into the spatial reference of the model's field when the two differ, so a model in another reference still receives a correct point; reading such a point back into the form is refused, as below.

### The point widget

- `PointInput(attrs=None)` is a `forms.MultiWidget` of two `CoordinateMaskInput` parts with the `aria-label` "Latitude" and "Longitude", drawn by `mvp_forms/widgets/point.html`. `get_context` moves each part's classes onto its frame, a `<label>` drawn with the pack's `input` classes and the half's name as a visible `label` span, so the size, colour, variant and error state the pack gives a part sit on the frame. The pack draws it as a multi-widget group, one fieldset with a legend (FS-002); because it has a template of its own, its parts are not joined (ADR 0063).
- `decompress` reads an object with `x` and `y` by duck typing (`srid` and `z` checked through `check_srid` and `getattr`), WKT text by `well_known_text`, a pair of a latitude and a longitude, or nothing, and returns two `Decimal` numbers written from the value's own digits. It raises `ValueError` for a spatial reference other than 4326, a height or text that is not a two-dimensional point; a point with no spatial reference is read as WGS84. It runs when the form is drawn and when `has_changed` compares, so a point the form cannot show is the developer's error, seen the first time the form is opened.

### What a project loads

- A form using any of the three fields loads what any mask widget needs (FS-016). A form using none of them is drawn as before and loads nothing it did not load before.
- The feature adds no model, model field, view, URL or migration, and no runtime dependency.
- The three fields, `CoordinateMaskInput` and `PointInput` are in the README's public surface under "Coordinates", and `mvp_forms/widgets/point.html` is in its list of templates under "Replacing one template".

### How it is tested

- `tests/test_fields.py` cleans values, bounds, options and points (`TestCoordinateField`, `TestCoordinateFieldOptions`, `TestPointField`, `TestPointFieldHasChanged`, with `Place`, a stand-in object with `x`, `y` and `srid`). `tests/test_widgets.py` reads what `CoordinateMaskInput` and `PointInput` draw and decompress. `tests/test_pack/test_coordinates.py` draws the fields through the pack and through Django's own rendering.
- `tests/test_coordinates_e2e.py` runs the `coordinate` kind in Chrome with IMask 7.6.1 served from `tests/data`, on pages it builds itself, marked `e2e` as FS-016's browser tests are (ADR 0046). No test imports GEOS.

### Where the demo shows it

- The demo project's Coordinate fields page, under Custom fields, shows the three fields (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **The point field cleans to WKT text with its spatial reference, not a pair of numbers**, so it drops onto a GeoDjango `PointField` with nothing imported.
- **It is named `PointField`**, as a GeoDjango developer expects, and the README says how it differs from GeoDjango's form field of the same name.
- **Empty cleans to `None`**, as Django's own number fields do, for the point field too.
- **A point that cannot be shown is the developer's error**, raised when the form is drawn, never converted.
- **A half-filled point is always an error**, whether or not the field is required.
- **The decimal mark is a full stop in every language.**
- **No range across the antimeridian**: a lower bound above its upper bound is refused, as everywhere in the package.
- **The coordinate kind checks its bounds in its own `validate` and never hands them to IMask**, so what a person typed is what is posted (ADR 0056).
- **The input has no `inputmode`**, because the decimal keypad of a phone has no minus key.
- **No test saves to a real GeoDjango field**: the tests assert the exact text, and the package takes on no spatial dependency.

## Out of scope

- How a mask widget is drawn, loaded and started, IMask itself, `NumberMaskInput` and its `number` kind: FS-016. The partial date field, whose way of telling its widget these fields follow: FS-017.
- The field frame, its label, help text, errors and required marker: FS-001. How the pack draws the parts of any multi-widget as a group: FS-002. How a size, colour and variant are stated: FS-006. `Modal`, `Tab` and `AccordionGroup`: FS-005. Formsets: FS-007. Whether the inputs can be read under every theme: FS-026. Replacing a template: FS-027.
- The demo project and its Coordinate fields page: FS-028.
- A map to pick a point from, which GeoDjango's own form field gives. Degrees, minutes and seconds, and hemisphere letters. Spatial references other than WGS84, and converting a point between them. Datums, projections and heights. A longitude range that crosses the antimeridian. Pasting a latitude and longitude together into one input.
- A model field, and storage of any kind. Any runtime dependency on GeoDjango, GEOS or GDAL. A change to the mask widgets of FS-016.

## Code

- `mvp_forms/fields.py` (`CoordinateField` with `limit`, `plain_number`, `get_bound_field` and `to_python`, `LatitudeField`, `LongitudeField`, `PointField` with `half`, `get_bound_field`, `clean`, `blank`, `fail` and `compress`)
- `mvp_forms/widgets/masks.py`, `mvp_forms/widgets/parts.py`, `mvp_forms/options.py` (`CoordinateMaskInput` with `mask_options`, `PointInput` with `get_context`, `decompress`, `check_srid` and `well_known_text`; `Check`, `NumberMaskInput`)
- `mvp_forms/templates/mvp_forms/widgets/point.html`
- `mvp_forms/static/mvp_forms/imask.js` (`coordinate`, `takes`, `wait`; the `coordinate` kind in `build` and `apply`)
- `mvp_forms/locale/en/LC_MESSAGES/django.po` (the fields' messages and the half names)
- Tests: `tests/test_fields.py` (`TestCoordinateField`, `TestCoordinateFieldOptions`, `Place`, `TestPointField`, `TestPointFieldHasChanged`), `tests/test_widgets.py` (`TestCoordinateMaskInput`, `TestPointInput`), `tests/test_pack/test_coordinates.py` (`TestCoordinateFields`, `TestPointField`), `tests/test_coordinates_e2e.py` (`TestCoordinateMask`, `TestNarrowedCoordinateMask`, `TestPointMask`); `tests/template_surface.py` (`PointInput.template_name`)
- Demo: `demo/docs/custom-fields/coordinate-fields.md`; `demo/examples/custom_fields/coordinate_fields.py`
- README: "Coordinates"
- `CONTEXT.md`: "Decimal degrees", "WGS84 bounds", "Coordinate fields", "WKT text"
- ADRs: `docs/adr/0056-the-coordinate-mask-checks-its-own-bounds.md`; `0049-a-field-tells-its-widget-when-a-form-first-reads-it.md` and `0050-the-partial-date-mask-has-a-rule-of-its-own.md`, whose patterns the fields and the waiting input follow; `0063-the-parts-of-a-multi-widget-are-joined.md`, which leaves the point's parts as its template draws them
