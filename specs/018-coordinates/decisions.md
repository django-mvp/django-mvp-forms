# FS-018 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/018-coordinate-fields/decisions.md (all of it: the opening and D1 to D7)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/018-coordinate-fields/spec.md (Clarifications: the opening and all five questions)

Each section below keeps its own D-numbers, note numbers and FR, US and SC numbers, which refer to the old 018 files linked above (latitude, longitude and point fields). A numbered planning note refers to the note of the same number in [planning-notes.md](planning-notes.md). Within these sections FS-016 names the input masks specification, which 018 called FS-015. The demo files the research names as a model were replaced; the demo project is FS-028.

## The reading of the request

From 018.

Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying.

## What the fields clean to

From 018.

### Clarifications (018, 2026-10-15)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 018 files linked above.

The maintainer confirmed the reading of the feature before this was written: three fields, decimal
degrees only, the WGS84 bounds checked in the browser and again on the server, a point field that
cleans to WKT text for a GeoDjango `PointField`, and no dependency on GeoDjango. He chose WKT text
over a pair of numbers for the point field, and chose the name `PointField` over `CoordinatesField`
so it reads as what a GeoDjango developer expects. Five ambiguities were then found while the specification was written.
Each was resolved from that conversation, the goals, the constitution and the earlier fields'
specifications. Longer rationale is in `decisions.md`.

- **Q: What does a latitude or longitude field put in the cleaned data when it is left empty?**
  A: `None`, as Django's own number fields do. The point field cleans to `None` too, rather than
  empty text, because a nullable GeoDjango `PointField` takes `None` and cannot read empty text.
  Recorded as FR-004 and FR-019.

- **Q: Is the decimal mark a full stop in every language?**
  A: Yes. Coordinates are written with a full stop almost everywhere, including in languages whose
  numbers use a comma, and WKT text has to use one. The field does not localise the number.
  Recorded as FR-007.

### D1. The point field cleans to WKT text, not a pair of numbers

The maintainer's choice, put to him with both options. A GeoDjango model's geometry attribute
takes a string and turns it into a geometry when the model is saved, so text with the spatial
reference in front drops straight onto a `PointField` with nothing imported. A pair of `Decimal`s
would have been neater for a project without GeoDjango, but would leave every GeoDjango user to
write the conversion the field exists to save them.

**ADR:** none — the field's contract, stated in the spec and the README; no other part of the package builds on it.

### D3. Empty cleans to `None`

Django's `DecimalField` cleans an empty value to `None`, and the latitude and longitude fields
follow it. The point field does too rather than cleaning to empty text like a `CharField`, because
a nullable `PointField` takes `None`, while empty text reaches GEOS on save and fails there.

**ADR:** none — follows Django's own `DecimalField`, nothing downstream inherits it.

## The point field

From 018.

### Clarifications (018, 2026-10-15)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 018 files linked above.

- **Q: A point is filled in by half: a latitude with no longitude. What happens?**
  A: The field reports an error that names the missing half, whether or not the field is required.
  A point with one coordinate is not a point, and saving nothing in its place would lose what the
  person typed without telling them. Recorded as FR-020.

- **Q: A form editing an existing record is handed a point stored in another spatial reference,
  such as Web Mercator. When is that refused, and how?**
  A: When the form is drawn, with an error that names the spatial reference it was given. The
  numbers of such a point are not degrees, so showing them would put wrong values in front of a
  person, and converting them would need GDAL. It is the developer's mistake, not the person's, so
  it is raised to the developer rather than shown on the form. A point with a height is refused in
  the same way, because saving the form would drop the height. Recorded as FR-024.

### D2. The name `PointField`

The maintainer's choice over `CoordinatesField`. GeoDjango's form module has a field of the same
name, so a form importing both renames one on import, and a developer expecting GeoDjango's field
should know this one cleans to text rather than a GEOS point. The README says both plainly. A
model's `PointField` takes either, so neither difference affects saving.

**ADR:** none — the field's name and what it returns are public surface, stated in the README, not an architectural choice.

### D4. A point that cannot be shown is the developer's error

A point stored in another spatial reference holds numbers that are not degrees. The choices were to
show them anyway, to convert them, or to refuse. Showing them puts wrong values in front of a
person, who might save them. Converting needs GDAL, which is the dependency the feature exists to
avoid. A person cannot fix the cause, and Django has no way to put an error on an initial value,
so the field raises when the form is drawn. The developer sees it the first time they open the
form, and the message says what to do. A point with a height is refused for the same reason: the
form has no input for it and saving would drop it.

**ADR:** none — local to this field's starting values and stated in the README.

### D5. A half-filled point is always an error

A not-required point field with one half filled could have been cleaned to `None`, as if left
empty. That would throw away what the person typed without telling them, so it is an error that
names the missing half.

**ADR:** none — local to this field's cleaning.

## Bounds

From 018.

### Clarifications (018, 2026-10-15)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 018 files linked above.

- **Q: Can a developer narrow a longitude so that it crosses the antimeridian, such as 170 to
  -170 for the Pacific?**
  A: No. A lower bound above the upper bound is refused when the form class is defined, as it is
  for every other field in the package. A range across the antimeridian is listed under Out of
  scope. Recorded as FR-028.

### D6. No range across the antimeridian

Every other field in the package refuses a lower bound above its upper bound when the form class is
defined. Reading that as "wraps round the antimeridian" for a longitude alone would make one field
behave unlike the rest, and would make a typo silently valid. Nothing in the request needs it.

**ADR:** none — the package's existing rule for bounds, applied unchanged.

## Review of the plan

From 018.

### D7. Review of the plan, 2026-10-15

- **IMask is never handed the bounds.** It clamps to `min` and `max` on every commit, so a stored or half-typed value outside them would be changed and posted. The `coordinate` kind checks the bounds in its own `validate`, and an input drawn holding a value the mask would cut waits unmasked, as a partial date does (ADR 0050).
- **No `inputmode` on the coordinate input.** The decimal keypad on a phone has no minus key.
- **`PointField.clean` raises `incomplete` itself**, with one message per half in its own `error_messages`, because `MultiValueField` gives a missing half no error code.
- **`to_python` reads numbers as numbers**, so a float near zero written in exponent form is not refused.
- **`CoordinateMaskInput` carries class defaults** (ADR 0049).
- **A lone `-` is posted as typed** and the field refuses it as not a number. The code review found that IMask normalises zeros, which kept a stored `51.507400` unmasked; turning that off with `normalizeZeros: false` also stops IMask committing a lone `-` as `-0`, so no value the person never typed is posted.
- Watch items for the build: bound errors are asserted by `params["limit_value"]` as well as by code. The review suggested an ADR for the `coordinate` kind's own check in `data-imask`; it is written with the change that brings the narrower bounds, where the check is finished.

**ADR:** docs/adr/0056-the-coordinate-mask-checks-its-own-bounds.md

## Where the code differs

Checked against the code at the source commit.

- **Each half of a point sits in its own frame, not in a join.** The table under "What already exists" says the point widget does as the partial date widget's typed year does, with a placeholder and an `aria-label` in a daisyUI `join`. `mvp_forms/widgets/point.html` draws each input inside its own daisyUI `input` frame instead: a `<label>` that shows the half's name before the input, the two side by side on a wide screen. `PointInput.get_context` moves each part's classes onto its frame. The change was made before the merge, in 832c284 ("draw each half of a point in its own input frame with its name"), and the README describes it.
- **The widget reads the starting point.** Research note 1 says the field reads an existing point by duck typing. `PointInput.decompress` does, in `mvp_forms/widgets.py`, through `check_srid` and `getattr` for `srid` and `z`; `PointField.clean` calls it for a disabled field.
- **The demo files named as a model are gone.** The table names `demo/partial_date_forms.py` and `demo/partial_date_views.py`. They were removed with the old demo pages in 9ef9db5 (2026-10-16). The coordinate fields are now shown by `demo/docs/custom-fields/coordinate-fields.md` and `demo/examples/custom_fields/coordinate_fields.py` (FS-028).
- **The README cites no GeoDjango documentation.** Research note 2 says the README cites GeoDjango's documentation for assigning WKT to a geometry field. README "Coordinates" says that a GeoDjango model's `PointField` takes the text and turns it into a point when the model is saved, and links nothing.
