# Reference

Everything a project can set, load, call or import. The guides in [docs/developer](../developer)
explain each feature; this page lists the surface in one place.

## Settings

The package has no settings of its own. It reads two of django-crispy-forms':

| Setting | Value | What it does |
| --- | --- | --- |
| `CRISPY_TEMPLATE_PACK` | `"daisyui"`, in lower case | Selects this package's pack for every form drawn with `{{ form|crispy }}` or `{% crispy form %}`. |
| `CRISPY_ALLOWED_TEMPLATE_PACKS` | A list that includes `"daisyui"` | The packs crispy-forms accepts when a template names one, as in `{% crispy form "daisyui" %}`. |

## App configuration

`mvp_forms.apps.MvpFormsConfig` has the label `mvp_forms`. Its `tailwind_css` attribute names
`tailwind/index.css`, a Tailwind source file that scans the installed package for the classes the
pack writes. The [README](../../README.md#installation) shows how a project's build uses it.

## System checks

| ID | Raised when |
| --- | --- |
| `mvp_forms.W001` | `CRISPY_TEMPLATE_PACK` is not set, so forms are not drawn by this package. |
| `mvp_forms.W002` | `CRISPY_TEMPLATE_PACK` is a case variant of `"daisyui"`. The pack is named in lower case. |

## Template tags

`{% load daisyui %}` makes the tags of `mvp_forms.templatetags.daisyui` available. Two are public:
`daisyui_field` and `daisyui_button`. A release that renames either keeps the old name working for
one minor version, with a `DeprecationWarning`. Every other tag and filter in the library is
internal and any release may change it. [Replacing one template](../developer/replacing-one-template.md)
says what a replacement template reads from each.

## Templates and files the package loads

[Replacing one template](../developer/replacing-one-template.md) lists every template the pack
distributes and the names each is handed. The scripts and stylesheets the widgets bring, and the
widget or layout object that brings each, are in
[What the package loads](../../README.md#what-the-package-loads).

## Extras

| Extra | Brings in | For |
| --- | --- | --- |
| `timezone` | django-timezone-field 7.2 or later | [`TimeZoneSelect`](../developer/django-timezone-field.md) |
| `countries` | django-countries 9.1 or later | [`mvp_forms.countries`](../developer/django-countries.md) |
| `tomselect` | django-tomselect 2026.6.2 or later | The autocomplete view in `mvp_forms.countries` |

## Public names

Each module lists in `__all__` the names a project may import. Every widget is importable from
`mvp_forms.widgets`, and also from the module that defines it. `mvp_forms.choices` is the old home
of the modifiers, the `Choice` layout object and the formset panels: it still imports them, with a
`DeprecationWarning`, for one minor version. Import them from `mvp_forms.modifiers`,
`mvp_forms.layout` and `mvp_forms.formsets`.

### `mvp_forms.apps`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `MvpFormsConfig` | class | What a project gets when it adds this package to INSTALLED_APPS. | [Template pack `daisyui`](../developer/template-pack.md) |

### `mvp_forms.countries`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `CountrySelect` | class | A searchable control for one country, each option with its flag. | [django-countries](../developer/django-countries.md) |
| `CountrySelectMultiple` | class | A searchable control for several countries, each option with its flag. | [django-countries](../developer/django-countries.md) |
| `FlaggedOptions` | class | Write each country's flag on its option, and draw options with it. | [django-countries](../developer/django-countries.md) |
| `grouped_at_break` | function | Return country choices with the countries after the break in one group. | [django-countries](../developer/django-countries.md) |

### `mvp_forms.deprecation`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `host_template` | function | Return the path to draw where the pack used to draw `path`. | Listed in `__all__`; no guide describes it |
| `retiring_layout_object` | function | Warn that the pack is drawing a layout object it will stop drawing. | Listed in `__all__`; no guide describes it |

### `mvp_forms.drawing`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `DrawnButton` | class | Draw one button for one render, with the choices that apply to it. | [Replacing one template](../developer/replacing-one-template.md#the-objects-a-replacement-reads) |
| `FieldInput` | class | Draw one bound field's widget for one render. | [Replacing one template](../developer/replacing-one-template.md#the-objects-a-replacement-reads) |

### `mvp_forms.fields`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `CoordinateField` | class | What a latitude and a longitude share: a decimal degree inside a range. | [Coordinates](../developer/coordinates.md) |
| `LatitudeField` | class | A latitude in decimal degrees, from -90 to 90, cleaned to a `Decimal`. | [Coordinates](../developer/coordinates.md) |
| `LongitudeField` | class | A longitude in decimal degrees, from -180 to 180, cleaned to a `Decimal`. | [Coordinates](../developer/coordinates.md) |
| `PartialDateField` | class | A date known to the year, the month or the day, cleaned to ISO text. | [Partial dates](../developer/partial-dates.md) |
| `PointField` | class | A point from a latitude and a longitude, cleaned to WKT text. | [Coordinates](../developer/coordinates.md) |

### `mvp_forms.formsets`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `FormsetPanel` | class | How a formset's panels are set out: their legend, and whether they collapse. | [Formsets](../developer/formsets.md) |
| `FormsetTable` | class | Lay a formset's forms out as the rows and columns of one table. | [Replacing one template](../developer/replacing-one-template.md#the-objects-a-replacement-reads) |
| `StackedForms` | class | Each form of a stacked formset as a panel, stated as `FormChoices(forms=...)`. | [Formsets](../developer/formsets.md) |
| `TablePanel` | class | The panel a formset's table is drawn in, stated as `FormChoices(table=...)`. | [Formsets](../developer/formsets.md) |

### `mvp_forms.layout`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `Accordion` | class | An accordion, whose id carries the form's prefix when none was given. | [Layout objects](../developer/layout-objects.md) |
| `AccordionGroup` | class | An accordion group, whose id carries the form's prefix when none was given. | [Layout objects](../developer/layout-objects.md) |
| `Alert` | name |  | [Layout objects](../developer/layout-objects.md) |
| `Choice` | name |  | [One field's own choice](../developer/one-fields-own-choice.md) |
| `Fieldset` | class | A fieldset drawn as a panel, which can carry a description and collapse. | [Layout objects](../developer/layout-objects.md) |
| `FormActions` | name |  | [Layout objects](../developer/layout-objects.md) |
| `FormText` | class | Text about a form, a fieldset or a group of fields, drawn between them. | [Layout objects](../developer/layout-objects.md) |
| `GroupButton` | class | One button of a joined group, with the choice the group states for it. | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `GroupText` | class | Text of a joined group, with the choice the group states for it. | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `InlineCheckboxes` | name |  | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `InlineField` | name |  | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `InlineRadios` | name |  | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `InvalidMember` | class | Something in a joined group that cannot be joined. | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `Join` | class | Fields, text and buttons drawn as one daisyUI join under one label. | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `Member` | class | One field of a joined group, with what the group says about it. | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |
| `Modal` | class | A native dialog, whose ids carry the form's prefix when none were given. | [Layout objects](../developer/layout-objects.md) |
| `StrictButton` | name |  | [Layout objects](../developer/layout-objects.md) |
| `Tab` | class | A tab, whose id carries the form's prefix when the developer gave none. | [Layout objects](../developer/layout-objects.md) |
| `TabHolder` | class | Tabs, whose radios form one group named for the form and the render. | [Layout objects](../developer/layout-objects.md) |
| `ToolbarDropdown` | class | One or more fields behind a button, for a row of filters above a list. | [Layout objects](../developer/layout-objects.md) |
| `ToolbarInline` | class | One or more fields drawn in a toolbar row itself, beside its buttons. | [Layout objects](../developer/layout-objects.md) |
| `ToolbarItem` | class | A layout object that places the fields it holds in a toolbar row. | [Layout objects](../developer/layout-objects.md) |
| `UneditableField` | name |  | [Layout objects that decorate a field](../developer/layout-objects-that-decorate-a-field.md) |

### `mvp_forms.modifiers`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `INHERIT` | name |  | [Size, colour and variant](../developer/size-colour-and-variant.md) |
| `Choice` | class | A size, a colour, a variant, a drawing and a label stated for one field. | [One field's own choice](../developer/one-fields-own-choice.md) |
| `FormChoices` | class | The choices a form states once, set as `helper.daisyui`. | [Size, colour and variant](../developer/size-colour-and-variant.md) |
| `Inherit` | class | The type of `INHERIT`, so that a signature can say "a name, None or this". | [Size, colour and variant](../developer/size-colour-and-variant.md) |
| `InvalidChoice` | class | A size, colour, variant, drawing or label that cannot be drawn. | [One field's own choice](../developer/one-fields-own-choice.md) |
| `Modifiers` | class | The daisyUI class each choice means, for each kind of input and for buttons. | [Size, colour and variant](../developer/size-colour-and-variant.md) |
| `UnknownField` | class | A name in `FormChoices(fields=...)` that is not a field of the form. | [What is refused and what is passed over](../developer/what-is-refused-and-what-is-passed-over.md) |
| `write_size` | function | Write a size on every button in the markup that is waiting for one. | Listed in `__all__`; no guide describes it |

### `mvp_forms.templatetags.daisyui`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `daisyui_button` | function | Return the pack's drawing of a button. | [Buttons](../developer/buttons.md) |
| `daisyui_field` | function | Return the pack's drawing of a bound field's widget. | [Replacing one template](../developer/replacing-one-template.md) |

### `mvp_forms.widgets`

| Name | Kind | What it is | Guide |
| --- | --- | --- | --- |
| `CardChoices` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `CardSelect` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `CardSelectMultiple` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `CharactersLeft` | name |  | [Characters left](../developer/characters-left.md) |
| `CharactersLeftInput` | name |  | [Characters left](../developer/characters-left.md) |
| `CharactersLeftTextarea` | name |  | [Characters left](../developer/characters-left.md) |
| `ChipSelect` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `ChipSelectMultiple` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `ChoiceLayout` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `CoordinateMaskInput` | name |  | [Coordinates](../developer/coordinates.md) |
| `DateRangeInput` | name |  | [Range inputs](../developer/range-inputs.md) |
| `DateTimeRangeInput` | name |  | [Range inputs](../developer/range-inputs.md) |
| `DynamicMaskInput` | name |  | [Input masks](../developer/input-masks.md) |
| `EnumBlock` | name |  | [Input masks](../developer/input-masks.md) |
| `FoldedChoices` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `ImageInput` | name |  | [Image input](../developer/image-input.md) |
| `NumberMaskInput` | name |  | [Input masks](../developer/input-masks.md) |
| `PartialDateInput` | name |  | [Partial dates](../developer/partial-dates.md) |
| `PartialDateMaskInput` | name |  | [Partial dates](../developer/partial-dates.md) |
| `PartialDateSelect` | name |  | [Partial dates](../developer/partial-dates.md) |
| `PatternBlock` | name |  | [Input masks](../developer/input-masks.md) |
| `PatternMaskInput` | name |  | [Input masks](../developer/input-masks.md) |
| `PillSelect` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `PillSelectMultiple` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `PointInput` | name |  | [Coordinates](../developer/coordinates.md) |
| `RangeBlock` | name |  | [Input masks](../developer/input-masks.md) |
| `RangeInput` | name |  | [Range inputs](../developer/range-inputs.md) |
| `RegexMaskInput` | name |  | [Input masks](../developer/input-masks.md) |
| `ScaleSelect` | name |  | [Choice widgets](../developer/choice-widgets.md) |
| `TimeZoneSelect` | name |  | [django-timezone-field](../developer/django-timezone-field.md) |
| `TomSelect` | name |  | [Tom Select widgets](../developer/tom-select-widgets.md) |
| `TomSelectMultiple` | name |  | [Tom Select widgets](../developer/tom-select-widgets.md) |
