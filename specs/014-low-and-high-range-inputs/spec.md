# FS-014: Range inputs with a low and a high end

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches)

A developer whose list page filters by depth, by the date a sample was measured or by when it was logged wants a low and a high end entered as one field, either of which can be left empty, so that "at least 60" and "up to 2500" can both be written. They give the field `RangeInput`, `DateRangeInput` or `DateTimeRangeInput` from `mvp_forms.widgets`: a `MultiWidget` of two number, `date` or `datetime-local` inputs that reads a pair, or the `slice` django-filter's range fields give, so it is passed as the `widget` of django-filter's `RangeFilter` and `DateFromToRangeFilter`. By default each end sits in its own daisyUI `input` frame that shows its name, "Min" and "Max" or "From" and "To", side by side on a wide screen and one above the other on a narrow one; `joined=True` joins the two frames in one row, and `compact=True` puts both inputs in one frame with a separator between them. Through the pack the field is one fieldset under its label, each input is named by its end's name, and the frames take the form's size, colour, variant and error state. This is not daisyUI's range slider, which draws one number field as a slider (FS-009), and the package ships no range field.

## User stories

### US-1 — A developer gives a field a range input of two ends — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A filter for sites takes a depth and a date of measurement: `depth = django_filters.RangeFilter(widget=RangeInput())` and `measured = django_filters.DateFromToRangeFilter(widget=DateRangeInput())`.

**Acceptance scenarios**

1. **Given** a field with `RangeInput`, **When** the pack draws the form, **Then** it is one `<fieldset>` whose `<legend>` is the field's label, holding two `<input type="number">` named `<name>_0` and `<name>_1`, each inside a `<label>` of its own that carries daisyUI's `input` and shows the end's name, "Min" or "Max", and each input carries no `input` class and is named by an `aria-label` holding that name.
2. **Given** a field with `DateRangeInput` or `DateTimeRangeInput`, **When** the form is drawn, **Then** the ends are `date` or `datetime-local` inputs named "From" and "To", and a held date is written as its input reads it.
3. **Given** a value that is a pair, a `slice` or nothing, **When** the form is drawn, **Then** each end holds its part, and an end the value leaves out is empty.
4. **Given** django-filter's `RangeFilter` or `DateFromToRangeFilter` given one of these widgets, **When** its form is drawn and submitted, **Then** the widget reads the `slice` the filter holds and sends the two ends back for the filter to clean.
5. **Given** `joined` and `compact` both, `separator` without `compact`, or a setting given a value it cannot take, **When** the widget is made, **Then** it raises a `ValueError` that names the setting.

### US-2 — A developer lays the two ends out joined or compact — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a range input with no layout setting, **When** the form is drawn, **Then** the two frames sit in a grid, side by side from the small breakpoint up and one above the other below it.
2. **Given** `joined=True`, **When** the form is drawn, **Then** the two frames are the items of one daisyUI `join`, each carrying `join-item`, in one row at every width.
3. **Given** `compact=True`, **When** the form is drawn, **Then** both inputs sit in one daisyUI `input` frame with the separator between them, hidden from assistive technology, and each input shows its end's name as its placeholder.
4. **Given** a compact range input with no `separator`, **When** the form is drawn, **Then** the separator is an en dash; **Given** one with `separator` set to text or a lazy translation, **When** the form is drawn, **Then** that text is the separator, a lazy translation read when the field is drawn.

### US-3 — A person enters a low end, a high end or both — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a range input, **When** a person fills in only one end and submits the form, **Then** the other end is sent empty and the field receives it empty.
2. **Given** a range input in the default layout, **When** a person reads the page on a narrow screen, **Then** the two ends sit one above the other, each showing its name; **Given** the same range input, **When** a person reads the page on a wide screen, **Then** they sit side by side.
3. **Given** a range input, **When** a person using assistive technology reaches each end, **Then** it is named by its end's name, inside a group named by the field's label, and a compact range's separator is not read.
4. **Given** a range input in error, **When** a person reads the page, **Then** both frames are marked in the error colour, both ends are announced as invalid, and the error is drawn in the field's fieldset.

### US-4 — A developer's range input takes the form's size, colour, variant, errors and labels — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form with a size, a colour or a variant stated, **When** the pack draws a range input in any layout, **Then** every frame takes it as an input does, such as `input-lg`, `input-primary` or `input-ghost`.
2. **Given** a field with its own colour in a form that states a different one, **When** the pack draws it, **Then** every frame takes the field's own.
3. **Given** a field in error, **When** the pack draws it, **Then** every frame carries `input-error`, both inputs are `aria-invalid="true"`, and the error is drawn inside the field's fieldset.
4. **Given** a form that draws no labels, **When** the pack draws a range input, **Then** the fieldset has no legend and is named by an `aria-label` holding the field's label, the field's label is shown in the first frame, the second frame shows no name, and each end's name is its input's placeholder.

## Behaviour

### The widgets

- `RangeInput(attrs=None, *, joined=None, compact=None, separator=None)` in `mvp_forms/widgets/parts.py` is a `forms.MultiWidget` of two ends made by `RangeInput.end`: a `forms.NumberInput`; `DateRangeInput.end` makes a `forms.DateInput` of type `date` written as `%Y-%m-%d`, and `DateTimeRangeInput.end` a `forms.DateTimeInput` of type `datetime-local` written as `%Y-%m-%dT%H:%M`. Each end is given an `aria-label` from `ends`, "Min" and "Max", or "From" and "To", which are translatable. `attrs` reaches both ends.
- `RangeInput.decompress` reads a pair, a `slice`, as django-filter's range fields give it, or `None`, and either end may be `None`. The ends are sent back as `<name>_0` and `<name>_1` for the field to clean. The package ships no range field: a plain Django form takes the widget on a `MultiValueField` of two number or date fields (ADR 0062).
- Every setting is keyword-only and checked when the widget is made: `joined` and `compact` must be `True` or `False` (`Check.one_of`), `joined` and `compact` cannot both be set, `separator` is refused without `compact`, and a `separator` that is not a lazy translation must be text that is not empty (`Check.text`). Each raises a `ValueError` naming the setting. The separator is an en dash by default.
- `RangeInput.get_context` moves each end's class onto the frame drawn around it (`frame_class`), keeps its name for the frame (`frame_name`), gives each end of a compact range its name as its placeholder, and gives the inputs of a joined or compact range `w-full min-w-0`, so a pair in one row can be narrower than a browser would draw each alone.

### How it is drawn

- `mvp_forms/templates/mvp_forms/widgets/range.html` draws the default layout as `<div class="grid gap-2 sm:grid-cols-2">` holding a `<label>` frame for each end with a `<span class="label text-base-content">` for its name; a joined range as `<div class="join w-full">` whose frames carry `join-item min-w-0`; a compact range as one frame holding both inputs, with the separator in a `<span … aria-hidden="true">` between them. The end's name is drawn in the theme's full text colour, `text-base-content`, as attached text is, because daisyUI's faded label colour falls below 4.5 to 1 in some themes (ADR 0062; FS-026).
- Through the pack, `FieldInput.widget` draws a deep copy of the multi-widget, and `FieldInput.decorate_part` gives each end the classes of an input: daisyUI's `input`, the size, colour and variant stated for the form or the field, and `input-error` when the field is in error, which `RangeInput.get_context` then moves onto the frame. `FieldInput.add_range_context` adds the field's label and whether the form draws labels (`unlabelled`); with labels off, the label is drawn in the first frame and each end's name becomes its input's placeholder. The frame draws the field as a fieldset, as any multi-widget is drawn, with one help text and one set of errors (FS-001, FS-002).
- With labels off, the default layout shares the row 3 to 2 at every width, `grid-template-columns: 3fr 2fr`, the first frame holding the label, and a joined range gives its frames `flex: 3 1 0%` and `flex: 2 1 0%`.
- The proportions, `contain: inline-size` on a joined row and a compact frame, and the margin and border around the separator are Tailwind classes written in the template (`flex-[3_1_0%]`, `flex-[2_1_0%]`, `grid-cols-[3fr_2fr]`, `[contain:inline-size]`, `mx-3`, `border-x-(length:--border)` and `border-current/10`), which the package's Tailwind source lists, so the template writes no `style` attribute and a Content Security Policy that forbids inline styles leaves it whole (ADR 0062).
- Drawn without the pack, the frames carry no daisyUI class. The widgets need no script and no stylesheet of the package's. `mvp_forms/widgets/range.html` is one of the pack's public templates, listed in the README's table (FS-027).

### Where it is used

- A range input can be one of the filter fields in a toolbar (FS-020); the demo's toolbar dropdown page holds one for depth. The demo project shows each layout on its Range inputs page (Custom widgets; FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **One widget per kind of input carries every layout as a setting**, because the three layouts draw the same two inputs and send the same two values (ADR 0062).
- **The widgets read a pair or a `slice`, so django-filter's range filters take them as their `widget`**; the package ships no range field, and the pack does not restyle django-filter's own range widgets.
- **The default layout is the point input's**: two frames that show their names (FS-018).
- **With labels off, the field's label is shown in the first frame**, and each end's name becomes its input's placeholder.
- **A frame's text is drawn in the theme's full text colour, and sizes the pack cannot express as a class are written in `style` attributes.**
- **A range input is not the slider** (FS-009): two inputs, either of which can be left empty, where a slider always submits one number.

## Out of scope

- The field frame, its fieldset, help text and errors: FS-001. Django's number and date inputs, and the parts of a multi-widget drawn as one join: FS-002.
- Size, colour and variant, and what is refused and passed over: FS-006. daisyUI's range slider: FS-009.
- The point input, whose two ends are framed the same way: FS-018. Filter fields in a toolbar: FS-020.
- Whether the frames can be read under every theme: FS-026. Replacing the range's template: FS-027. The demo project and its pages: FS-028.

## Code

- `mvp_forms/widgets/parts.py`, `mvp_forms/options.py` (`RangeInput` with `end`, `get_context` and `decompress`; `DateRangeInput`; `DateTimeRangeInput`; `Check.one_of`, `Check.text`)
- `mvp_forms/drawing.py` (`FieldInput.widget`, `FieldInput.decorate_part`, `FieldInput.add_range_context`)
- Template: `mvp_forms/templates/mvp_forms/widgets/range.html`
- `mvp_forms/locale/en/LC_MESSAGES/django.po` ("Min", "Max", "From", "To")
- Tests: `tests/test_widgets.py` (`TestRangeInput`), `tests/test_pack/test_range_inputs.py` (`TestARange`, `TestARangeWithLabelsOff`), `tests/test_pack/test_independence.py` (the range input states, and `grid` and `sm:grid-cols-2` in `LAYOUT_UTILITIES`), `tests/template_surface.py`; forms in `tests/forms.py` (`RangeInputsForm`)
- Demo: `demo/docs/custom-widgets/range-inputs.md`; `demo/examples/custom_widgets/range_input.py`
- README: "Range inputs" and its "Layouts", the `mvp_forms/widgets/range.html` row in "The templates"
- ADR: `docs/adr/0062-a-range-is-one-widget-with-three-layouts.md`
