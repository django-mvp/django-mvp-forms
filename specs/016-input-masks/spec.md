# FS-016: Input masks

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches)

A developer puts an input mask on a text field from Python by naming a widget, so a person filling in the form gets a formatted phone number, a postcode, a number with separators or a restricted set of characters as they type. There is one widget for each kind of mask that can be written as data: `PatternMaskInput` for IMask's pattern text, with three kinds of block (`RangeBlock`, `EnumBlock`, `PatternBlock`); `RegexMaskInput` for a regular expression in JavaScript's dialect; `NumberMaskInput` for a number with separators; and `DynamicMaskInput` for a list of these from which IMask applies the best fit. Each takes only its own options, as keyword arguments, refuses a value that cannot be right when the form class is defined, and writes its options on the input as JSON in `data-imask`. The pack draws the input as any daisyUI text input, with the form's or the field's size, colour and variant. The masking itself is done in the browser by [IMask](https://imask.js.org/), which the host project loads, and by one script, `mvp_forms/imask.js`, that each widget names in its media: it acts once however often a page includes it, masks inputs added after the page loads, and sends an `mvp-forms:imask` event carrying the IMask instance, so a developer can set the options that need JavaScript. A pattern, a regular expression and a list of masks hand the field the text as the person saw it; a number widget hands it the plain number. The widgets add no validation, and a page without IMask draws and submits an ordinary text input.

## User stories

### US-1 — A developer masks a text field with a pattern — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`phone = forms.CharField(widget=PatternMaskInput("+{49} 000 0000000"))`, or a postcode shown in full before anything is typed: `PatternMaskInput("00000", lazy=False, placeholder_char="#")`.

**Acceptance scenarios**

1. **Given** a field using `PatternMaskInput` with a pattern, **When** its form is drawn, **Then** the input is a text input carrying `data-imask`, whose JSON holds the kind `pattern` and the pattern unchanged.
2. **Given** a pattern widget with options stated, **When** its form is drawn, **Then** each option is written under IMask's own name (`definitions`, `blocks`, `lazy`, `placeholderChar`, `overwrite`, `eager`, `displayChar`), and an option the developer did not state is not written, so IMask's default applies.
3. **Given** definitions of the developer's own, each a single character and the regular expression it stands for as text, **When** the form is drawn, **Then** each character is written with its expression.
4. **Given** `placeholder_char` stated as a mapping from a definition's character to the character shown for it, **When** the form is drawn, **Then** that definition is written with its own placeholder character, and one of IMask's built-in definitions (`0`, `a`, `*`) is written with the placeholder character alone, its expression left to IMask.
5. **Given** blocks named in the pattern, each a `RangeBlock`, an `EnumBlock` or a `PatternBlock`, **When** the form is drawn, **Then** each block is written under its name with its kind and only the options stated for it.
6. **Given** a pattern widget given a value that cannot be right (an empty or non-text pattern, a definition that is not one character and text, a placeholder or display character that is not one character, a placeholder mapping that names a character no definition has, a `blocks` that is not a mapping or holds something other than the three blocks, an `overwrite` or `eager` that is not one of its values), **When** the form class is defined, **Then** a `ValueError` is raised whose message names the option.
7. **Given** a `RangeBlock` whose bound or length is not a whole number or whose minimum is above its maximum, an `EnumBlock` with an empty list or one that is not a list of text, a `PatternBlock` with an empty or non-text pattern, or any block with a placeholder character that is not one character, **When** the form class is defined, **Then** a `ValueError` is raised whose message names the option.
8. **Given** a pattern widget, or a block, given an option it does not have, **When** the form class is defined, **Then** Python raises its own `TypeError`, which names the option.
9. **Given** a pattern widget with `attrs` of the developer's own, such as a `placeholder` or a class, **When** the form is drawn, **Then** they are kept.
10. **Given** a pattern, a definition or an allowed value holding a quote or an angle bracket, **When** the form is drawn, **Then** it is escaped as any attribute value is and stays inside the attribute.
11. **Given** a form whose masked field holds a value, **When** it is drawn, **Then** the value is the input's value, unchanged.
12. **Given** a form using the pattern widget, **When** it is posted, **Then** the field receives the text as posted, fixed characters included, and cleans and validates it as it would any text.
13. **Given** the widget, **When** its media is read, **Then** it names `mvp_forms/imask.js`.

### US-2 — A person types into a field masked with a pattern — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a person types into a pattern-masked field, **Then** the fixed characters appear as they type and a character that does not fit its position is not accepted.
2. **Given** a pattern with a definition of the developer's own, **When** a person types at a position holding that character, **Then** only what the definition allows is accepted.
3. **Given** a pattern with blocks, **When** a person types into a block, **Then** it accepts only what its kind allows: a range refuses a number that no value within its bounds starts with, a list of values completes a value from the list, a nested pattern accepts only what its own pattern allows, and a repeated pattern stops after its last repeat.
4. **Given** a pattern shown always (`lazy=False`) with a placeholder character, **When** the field is empty, **Then** the whole shape is shown with that character in each open position.
5. **Given** a placeholder character stated for a definition, **When** the placeholder is shown, **Then** each position of that definition shows that character, and a built-in definition given one still accepts what it did.
6. **Given** a form drawn with a value in a masked field, **When** the page opens, **Then** the value is shown under the mask.
7. **Given** a pattern with a display character, **When** a person types, **Then** that character is shown in place of each character typed.

### US-3 — A developer restricts what can be typed with a regular expression — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`customer_number = forms.CharField(widget=RegexMaskInput(r"^\d{0,8}$"))`; `colour = forms.CharField(widget=RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i"))`.

**Acceptance scenarios**

1. **Given** a field using `RegexMaskInput` with an expression, **When** its form is drawn, **Then** `data-imask` holds the kind `regex`, the expression as text and, when stated, its flags.
2. **Given** an expression Python's own `re` would refuse, **When** the form class is defined and drawn, **Then** nothing is raised and the expression is written unchanged, since Python never compiles it.
3. **Given** a regular expression widget given an empty or non-text expression (a compiled Python pattern included), flags that are not text, or a flag JavaScript does not have (`d`, `g`, `i`, `m`, `s`, `u`, `v` and `y` are the ones it has), **When** the form class is defined, **Then** a `ValueError` is raised whose message names the option.
4. **Given** a regular expression widget created with no expression, or with an option it does not have, **When** the form class is defined, **Then** Python raises its own `TypeError`, which names the argument.
5. **Given** a regular expression widget with `attrs` of the developer's own, **When** the form is drawn, **Then** they are kept, and the widget's media names `mvp_forms/imask.js`.
6. **Given** a form using the regular expression widget, **When** it is posted, **Then** the field receives the text as it was typed.

### US-4 — A person types into a field restricted by a regular expression — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a person types a character that would make the value stop matching the expression, **Then** the character is not accepted.
2. **Given** an expression stated as case-insensitive with `flags="i"`, **When** a person types a letter in either case, **Then** both are accepted where the expression allows the letter.

### US-5 — A developer formats a number as it is typed — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`amount = forms.DecimalField(widget=NumberMaskInput(scale=2, thousands_separator=" ", radix=","))`.

**Acceptance scenarios**

1. **Given** a field using `NumberMaskInput`, **When** its form is drawn, **Then** the input is a text input whose `data-imask` holds the kind `number` and each option stated under IMask's own name (`scale`, `thousandsSeparator`, `radix`, `mapToRadix`, `padFractionalZeros`, `normalizeZeros`, `min`, `max`, `autofix`), and an option not stated is not written.
2. **Given** a smallest or largest value stated as an `int`, a `float` or a `Decimal`, **When** the form is drawn, **Then** it is written as a JSON number, a `Decimal` as a float.
3. **Given** a number widget, **When** its form is drawn, **Then** the input asks a touch device for a decimal keypad, or a numeric one when `scale=0`; **Given** an `inputmode` in the developer's `attrs`, **When** the form is drawn, **Then** that one is kept instead.
4. **Given** a number widget with a thousands separator and a decimal mark that is not a full stop, **When** the form is posted with a number written that way, such as `1 234,56`, **Then** the field receives the same number with no thousands separator and a full stop as its decimal mark, `1234.56`, and a `DecimalField` or an `IntegerField` cleans it with no code of the developer's.
5. **Given** a number field left empty, **When** the form is posted, **Then** the field receives an empty value, as from any text input.
6. **Given** a form whose number field holds an initial or bound value, a `Decimal`, a number or a plain string such as `"1234.5"`, **When** the form is drawn, **Then** the value is written with the widget's decimal mark and no thousands separator, `1234,5`, whatever the field's `localize` says.
7. **Given** a value the number widget drew, **When** it is posted back as it stands from a page without IMask, **Then** the field receives the same number.
8. **Given** a number widget given a value that cannot be right (a negative `scale`, a `radix` that is not one character, a `thousands_separator` of more than one character, a `thousands_separator` that is the decimal mark in force (a comma when no `radix` is stated), a `map_to_radix` that is not a list of single characters, a smallest or largest value that is not a finite `int`, `float` or `Decimal` or is a boolean, or a smallest value above the largest), **When** the form class is defined, **Then** a `ValueError` is raised whose message names the option.
9. **Given** a number widget given IMask's own names for the bounds, `min` or `max`, or another option it does not have, **When** the form class is defined, **Then** Python raises its own `TypeError`.
10. **Given** the widget, **When** its media is read, **Then** it names `mvp_forms/imask.js`.

### US-6 — A person types a number and sees its separators — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a person types a number into a number-masked field, **Then** it is shown with the separators and decimal places the developer stated.
2. **Given** a number widget with a smallest and a largest value, **When** a person types a number outside them, **Then** IMask refuses it, or corrects it to the nearest bound when the developer stated `autofix=True`.
3. **Given** a form drawn with a value in a number-masked field, **When** the page opens, **Then** the value is shown with the separators the developer stated.
4. **Given** a person who types `1 234 567,5` into a field whose thousands separator is a space and whose decimal mark is a comma, **When** they submit the form, **Then** the field cleans `1234567.5`.

### US-7 — A developer offers several masks and lets the best fit apply — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`phone = forms.CharField(widget=DynamicMaskInput([PatternMaskInput("000-0000"), PatternMaskInput("(000) 000-0000")]))`.

**Acceptance scenarios**

1. **Given** a field using `DynamicMaskInput` with a list of `PatternMaskInput`, `RegexMaskInput` and `NumberMaskInput` widgets, **When** its form is drawn, **Then** `data-imask` holds the kind `dynamic` and, under `mask`, each widget's own options in the order stated; a tuple is written as a list.
2. **Given** a list holding a widget with `attrs`, or a `NumberMaskInput`, **When** the form is drawn and posted, **Then** only each widget's options are used: its `attrs` are not drawn, and the field receives the submitted text unchanged and is drawn with its value unchanged, as from a pattern.
3. **Given** `DynamicMaskInput` given an empty list, a value that is not a list or a tuple, or an item that is not one of the three widgets (another `DynamicMaskInput` included), **When** the form class is defined, **Then** a `ValueError` is raised whose message names `masks`.
4. **Given** `DynamicMaskInput` given an option it does not have, **When** the form class is defined, **Then** Python raises its own `TypeError`.
5. **Given** `DynamicMaskInput` with `attrs` of the developer's own, **When** the form is drawn, **Then** they are kept, and the widget's media names `mvp_forms/imask.js`.

### US-8 — A person types into a field that takes values of more than one shape — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a person types into a field with several masks, **Then** IMask applies the mask from the list that takes the most of what has been typed, and the earlier one where two take the same, so the mask in place changes as more is typed.
2. **Given** a list holding a regular expression and a number mask, **When** a person types a value either one takes, **Then** that mask's rule applies.
3. **Given** a list holding a pattern with a display character, **When** a person types and submits the form, **Then** the display character is shown and the form receives what was typed.

### US-9 — A developer puts masked fields on a page — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** the document has finished loading, **Then** the script applies a mask to each input carrying `data-imask`, with the options written on it.
2. **Given** a form drawn with `{% crispy form %}`, **When** the page is drawn, **Then** the form's media is written inside the form, so the page template adds only IMask; **Given** a form drawn with `{{ form|crispy }}`, `{{ field|as_crispy_field }}` or Django's own form rendering, **When** the page is drawn, **Then** no media is written and the page template renders `{{ form.media }}` or loads `mvp_forms/imask.js` by its static path.
3. **Given** a form drawn through `{{ form|crispy }}`, `{% crispy form %}`, `{{ field|as_crispy_field }}` or Django's own form rendering, **When** it is drawn, **Then** each masked input carries the same options.
4. **Given** a masked field with a size, colour or variant stated for the form or for the field, **When** the form is drawn, **Then** the input is drawn as daisyUI's `input` and takes it as any text input does.
5. **Given** a page holding the script once for each of several forms, **When** it loads, **Then** the script acts once and each input gets one mask.
6. **Given** a page that writes the script before the tag that loads IMask, **When** the document finishes loading, **Then** the script finds IMask and masks every field.
7. **Given** a page whose Content Security Policy allows scripts from its own origin and from the origin serving IMask and forbids inline script, **When** it loads, **Then** every masked field is masked, since the widgets write no inline script and no inline handler.
8. **Given** a page that loads the form's media and does not load IMask, **When** it loads, **Then** every masked input is an ordinary text input, no error is raised in the browser, and the form submits what was typed.
9. **Given** an input whose options IMask refuses, such as a regular expression JavaScript cannot compile, **When** the script meets it, **Then** that input is left unmasked and the error is reported in the browser's console, and every other input on the page is masked.
10. **Given** a form that uses none of these widgets, **When** it is drawn, **Then** its media does not name `mvp_forms/imask.js`.

### US-10 — A developer's field receives what the person typed — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a pattern with a display character, **When** the form's data is read, by a native submit or by a script that builds a `FormData` from the form, **Then** the field's entry is what was typed and not the display character.
2. **Given** a pattern shown always (`lazy=False`) that nothing was typed into, **When** the form is submitted, **Then** the field's entry is empty, so a required field left untouched is reported as empty.
3. **Given** a pattern shown always that was partly filled in, **When** the form is submitted, **Then** the field receives what is shown, placeholder characters included, and its own validation decides whether that is acceptable.
4. **Given** a form reset by a reset button, or a masked input whose value a script assigned, **When** the form is submitted, **Then** the form receives what the input then shows.
5. **Given** a masked input that has been removed from its form, is disabled by itself or by a `<fieldset>`, or has no name, **When** the form is submitted, **Then** it adds no entry.
6. **Given** any of the four widgets on a field, **When** the form is cleaned, **Then** the field validates exactly as it does without the widget: the widgets add no validation and change none.

### US-11 — A developer uses a masked field in a formset, a modal and content added later — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** an input carrying `data-imask`, or a node holding one, is added to the page after it has loaded, by a formset's script, an htmx swap or the developer's own script, **Then** the mask is applied to it once.
2. **Given** a formset with a masked field, **When** its empty form is drawn, **Then** the template row carries the same options as every other row.
3. **Given** an input whose mask has been applied, **When** it is moved within the page, **Then** it keeps one mask.
4. **Given** a masked field in a `Modal`, **When** the dialog is opened, **Then** the mask is in place.
5. **Given** a masked field in a `Tab` or an `AccordionGroup`, **When** the tab or the group is opened, **Then** the mask is in place.
6. **Given** a masked field that is disabled or read-only, **When** the form is drawn on such a page, **Then** its value is shown under the mask and it stays disabled or read-only.

### US-12 — A developer sets an option that needs JavaScript — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A listener that turns every letter typed into a reference to upper case: `event.detail.mask.updateOptions({prepareChar: (char) => char.toUpperCase()})`.

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a mask is applied to an input, **Then** an `mvp-forms:imask` event is sent from that input, bubbles to a listener on the document, and carries the IMask instance in `event.detail.mask`.
2. **Given** an input added to the page after it has loaded, **When** its mask is applied, **Then** the same event is sent from it.
3. **Given** a listener that updates the options of the instance, **When** a person types, **Then** the updated options apply to what is typed next.

### US-13 — A person fills in a masked field on a page where IMask did not load — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that does not load IMask, **When** a person types into a masked field, **Then** it takes what they type as an ordinary text input does, and nothing is masked.
2. **Given** the same page, **When** the person submits the form, **Then** the form receives what they typed, and a number field reads it by the one rule the number widget always uses.
3. **Given** a number field whose thousands separator is a full stop and whose decimal mark is a comma, on such a page, **When** the person types `1234.56` and submits, **Then** the field receives `123456`, since the full stop is dropped as a separator, and only the field's own validation can catch a number that is not what was meant.

## Behaviour

### The widgets

- `MaskInput` (`mvp_forms/widgets/masks.py`) is a `forms.TextInput` whose `Media` names `mvp_forms/imask.js`. It keeps the options a subclass states, drops those left as `None`, and `build_attrs` writes `mask_options()`, the subclass's `kind` and the options, as JSON in `data-imask`. Every way a form is drawn calls `build_attrs`, so the attribute is the same through the pack, another template pack or Django's own form rendering, and Django escapes it as any attribute value.
- `PatternMaskInput(mask, attrs=None, *, definitions=None, blocks=None, lazy=None, placeholder_char=None, overwrite=None, eager=None, display_char=None)` writes the kind `pattern`. `write_definitions` writes a definition as its expression, or as an object holding `mask` and `placeholderChar` when a placeholder character is stated for it; for a built-in definition (`built_in_definitions`: `0`, `a`, `*`) the object holds `placeholderChar` alone. `write_blocks` refuses anything but the three blocks and writes each block's `mask_options()`.
- `MaskBlock` is what the blocks share: a `kind` and the options stated. `RangeBlock(minimum, maximum, *, max_length=None, autofix=None, placeholder_char=None)` writes the kind `range` with IMask's `from`, `to`, `maxLength`, `autofix` and `placeholderChar`; `EnumBlock(values, *, placeholder_char=None)` the kind `enum` with `enum`; `PatternBlock(mask, *, repeat=None, placeholder_char=None)` the kind `pattern` with `mask` and `repeat`. A block's bounds are named `minimum` and `maximum` because `from` is a Python keyword.
- `RegexMaskInput(mask, attrs=None, *, flags=None)` writes the kind `regex`, the expression as text and its flags, checked against `javascript_flags`. Python never compiles the expression; a difference between Python's and JavaScript's dialects is the developer's to mind. IMask tests the value after every keystroke, so the expression has to accept every partial value on the way to a whole one: one that matches only a finished value, such as `^\d{5}$`, accepts no first character, and the README says to write `^\d{0,5}$` and let the field's own validation require five digits.
- `NumberMaskInput(attrs=None, *, scale=None, thousands_separator=None, radix=None, map_to_radix=None, pad_fractional_zeros=None, normalize_zeros=None, min_value=None, max_value=None, autofix=None)` writes the kind `number`. Where the separator and the mark are not stated they are IMask's own: no thousands separator and a comma (`default_radix`). `write_bound` writes a `Decimal` bound as a float. The bounds are `min_value` and `max_value`, as on Django's number fields.
- `DynamicMaskInput(masks, attrs=None)` writes the kind `dynamic` and, under `mask`, each listed widget's `mask_options()`. It takes no option of its own: which mask applies is IMask's choice.
- A developer's subclass of a widget is drawn and masked as its parent is; the package's own `PartialDateMaskInput` and `CoordinateMaskInput` subclass `MaskInput` and `NumberMaskInput` (FS-017, FS-018).
- The widget and block classes, the attribute `data-imask`, the script's path and the event's name are in the README's public surface.
- Every refusal is a `ValueError` whose message names the option, raised through the `Check` helpers (`text`, `character`, `of_type`, `one_of`, `whole_number`, `separator`, `number`). An option a widget does not have is Python's own `TypeError`. Some options are written as given and not checked: `lazy`, `autofix`, `pad_fractional_zeros`, `normalize_zeros` and a `PatternBlock`'s `repeat` take any value, and `scale` takes `True` and `False` (https://github.com/django-mvp/django-mvp-forms/issues/350).

### How the pack draws a masked input

- `FieldInput.components` maps `forms.TextInput` to daisyUI's `input` by `isinstance`, so every mask widget is drawn as the pack draws any text input: the field frame, `input` with the size, colour and variant in force for the form or the field (FS-006), and `w-full`. Nothing in the pack names the mask widgets. The widgets use Django's own input template.

### What the form receives

- On the server, `PatternMaskInput`, `RegexMaskInput` and `DynamicMaskInput` hand the field the submitted text unchanged. `NumberMaskInput.value_from_datadict` removes the thousands separator and writes the decimal mark as a full stop, and `NumberMaskInput.format_value` writes a value with the decimal mark and no thousands separator, unlocalised, so a number round-trips with or without IMask. The rule cannot tell a full stop typed as a decimal mark from one typed as a separator (https://github.com/django-mvp/django-mvp-forms/issues/332 proposes reading only correctly grouped text).
- In the browser, the script listens for the form's `formdata` event and changes a masked input's entry in two cases only: a display character, where the form receives what was typed, and a placeholder nothing was typed into, where it receives an empty value. In every other case, and whenever the mask is out of step with what the input shows, the browser's own entry stands (`entry` in the script; ADR 0045). An input that has left its form, is disabled or has no name is passed over.

### The script

- `mvp_forms/imask.js` sets `window.mvpFormsImask` the first time it runs and returns at once on every later run. It asks the shared start-up, `mvp_forms/controls.js`, for each `input[data-imask]` (`mvpForms.whenAdded`), on the page as it loads and as inputs are added, and that start-up lists the media before it; without it the script logs one error to the console and does nothing. A `WeakMap` keeps one mask for each input, and an input that leaves the page lets go of its mask and of its `formdata` listener. `build` turns the JSON into IMask's options: a regular expression is rebuilt with `new RegExp`, a number is given `Number`, a range and an enum block `IMask.MaskedRange` and `IMask.MaskedEnum`, a built-in definition's expression is read from `IMask.MaskedPattern.InputDefinition.DEFAULT_DEFINITIONS`, and each item of a dynamic list is built the same way. It uses the `IMask` the page exposes on `window`, whether loaded from a CDN or bundled by the host project.
- A value the form was drawn with that does not fit the mask is shown as far as IMask takes it; what is shown is IMask's to decide.
- Options IMask refuses cost that input its mask and are reported with `console.error`; every other input is masked. On a page without IMask the script does nothing and raises nothing.
- Once a mask is applied the script sends `mvp-forms:imask` from the input, bubbling, with the IMask instance in `detail.mask`. An event sent before a listener exists is not sent again, so the README tells a developer to register the listener in a script that comes before the form's media.
- A masked input removed from the page is not released: the `formdata` listener on its form keeps it (https://github.com/django-mvp/django-mvp-forms/issues/351).
- The same script also builds the kinds `partial-date` and `coordinate`, which `PartialDateMaskInput` (FS-017) and `CoordinateMaskInput` (FS-018) write; for those two kinds an input holding a value the mask would change is left unmasked until the person types into it.

### IMask and what a page loads

- IMask is not a dependency of the package and is not distributed with it: the wheel and the sdist hold `mvp_forms`, the README and the licence. The widgets are written for IMask 7. The README's "Input masks" gives the tag that loads `imask@7.6.1` from jsDelivr with its `integrity` value, and says what each way of drawing a form needs: IMask alone under `{% crispy form %}`, IMask and `{{ form.media }}` otherwise. IMask is not among the README's tested versions.
- The script is a file, and the widgets write no inline script and no inline handler. A project that uses none of the widgets never loads the script, and the pack's own templates need no script (ADR 0045, narrowing ADR 0014 and ADR 0041).

### What the widgets leave out

- No option whose value is a JavaScript function: function masks, `prepare`, `prepareChar`, `commit`, `validate`, `dispatch`, `format` and `parse`. So none of the four widgets is a date widget, since IMask's date mask needs two of them for any format but its default: a date is a pattern of range blocks, which a `DateField` reads through `input_formats` (ADR 0047). The event is the route to those options.
- No widget for one particular format, such as a phone number or an IBAN; no IMask pipes; no validation on the server; no option to submit a pattern without its fixed characters; no field, model, view or URL.

### How it is tested

- `tests/test_widgets.py` reads what each widget and block writes and refuses, and what the number widget reads and draws. `tests/test_pack/test_masked_inputs.py` draws a masked form through the pack and Django's own rendering.
- `tests/test_imask_e2e.py` runs the script in Chrome against pages of the test project (`MaskedPage` in `tests/urls.py`, `tests/templates/tests/masked_page.html`), with IMask served from `tests/data/imask-7.6.1.min.js` by answering the page's request for it, so no test uses the network. Chrome is launched by channel; the tests are marked `e2e`, skipped where Chrome cannot be launched and failing in CI (ADR 0046). They test what this package's script does, not IMask's own rules beyond the keystroke that shows the options arrived.

### Where the demo shows it

- The demo project's Input masks page, under Custom widgets, shows each of the four widgets in a live example (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **One widget for each kind of mask**, each taking only its own options by name and refusing a wrong one when the form class is defined, as Django separates `TextInput`, `NumberInput` and `EmailInput` (ADR 0047).
- **What is supported is what can be written as data.** An option that is a JavaScript function is left to the developer, through the event (ADR 0047).
- **A pattern submits what is shown, and a number submits a number.** The number rule runs on the server, so it holds when IMask is absent (ADR 0047).
- **The widgets bring one script, a file named in their media, and it acts once** however often a page includes it; the pack's own templates still need no script (ADR 0045).
- **The script changes what the form receives in two cases only**: a display character and a placeholder nothing was typed into (ADR 0045).
- **No validation on the server**, and no widget for one particular format.
- **A placeholder character may be stated for each definition**, so a placeholder can say what each position takes.
- **Blocks are small classes** with checked, named options, and the number bounds are `min_value` and `max_value`.
- **An initial number is written in the widget's own format**, so it round-trips with or without IMask.
- **The script is tested in Chrome**, against a copy of IMask kept with the tests (ADR 0046).
- **IMask is not a dependency, is not distributed, and is not among the tested versions**; the README names the major version and the release the tests use.

## Out of scope

- `PartialDateMaskInput` and the partial date field it draws, with the `partial-date` kind of the same script: FS-017. `CoordinateMaskInput`, the latitude, longitude and point fields, and the `coordinate` kind: FS-018.
- The field frame, its label, help text, errors and required marker, and the pack's account of the scripts and stylesheets it ships: FS-001. Django's own text input as the pack draws it: FS-002.
- How a size, colour and variant are stated: FS-006. `Modal`, `Tab` and `AccordionGroup`: FS-005. Formsets: FS-007.
- Tom Select controls, which bring their own script and event: FS-019. Whether a masked input can be read under every theme: FS-026. Replacing a template: FS-027.
- The demo project and its Input masks page: FS-028.
- IMask itself: the package does not distribute it, load it or name a CDN outside the README's example and the demo.

## Code

- `mvp_forms/widgets/masks.py`, `mvp_forms/options.py` (`Check`, `MaskBlock`, `RangeBlock`, `EnumBlock`, `PatternBlock`, `MaskInput`, `PatternMaskInput` with `write_definitions` and `write_blocks`, `RegexMaskInput`, `NumberMaskInput` with `write_bound`, `value_from_datadict` and `format_value`, `DynamicMaskInput`)
- `mvp_forms/static/mvp_forms/imask.js` (`build`, `definition`, `block`, `entry`, `apply`, `scan`, `start`)
- `mvp_forms/drawing.py` (`FieldInput.components`)
- Tests: `tests/test_widgets.py` (`TestPatternMaskInput`, `TestRangeBlock`, `TestEnumBlock`, `TestPatternBlock`, `TestRegexMaskInput`, `TestNumberMaskInput`, `TestWhatTheNumberFieldReceives`, `TestHowTheNumberFieldIsDrawn`, `TestDynamicMaskInput`), `tests/test_pack/test_masked_inputs.py` (`TestMaskedInputs`), `tests/test_imask_e2e.py` (`TestMaskedInputs`, `TestRegexMaskedInputs`, `TestNumberMaskedInputs`, `TestDynamicMaskedInputs`, `TestOneMaskForEachInput`, `TestInputsAddedAfterThePageLoads`, `TestAnInputIMaskRefuses`, `TestDisabledAndReadOnlyInputs`, `TestTheEvent`, `TestAPageWithoutIMask`, `TestWhatTheFormReceives`, `TestAStrictContentSecurityPolicy`), `tests/test_pack/test_independence.py` (`TestDistributedFiles`); forms in `tests/forms.py` (`MaskedForm`, `MaskedLineForm`, `MaskedLineFormSet`, `MaskedDialogForm`, `MaskedPageForm`); `tests/urls.py` (`MaskedPage`, `IMASK_URL`); `tests/templates/tests/masked_page.html`; `tests/data/imask-7.6.1.min.js`; `tests/conftest.py` (`chrome`, `chrome_may_be_missing`)
- Demo: `demo/docs/custom-widgets/input-masks.md`; `demo/examples/custom_widgets/pattern_mask.py`, `number_mask.py`, `regex_mask.py`, `dynamic_mask.py`; `demo/templates/demo/examples/masked_form.html`
- README: "Input masks"
- `CONTEXT.md`: "Mask", "Pattern", "Definition", "Block", "Fixed character", "Form's media"
- ADRs: `docs/adr/0045-mask-widgets-bring-one-script-that-acts-once.md`, `0046-the-mask-script-is-tested-in-a-browser.md`, `0047-one-mask-widget-for-each-kind-of-mask.md`; `0041-a-policy-that-forbids-inline-handlers-is-the-host-projects-to-open.md` and `0014-interactive-layout-objects-need-only-daisyui.md`, which ADR 0045 narrows
