# django-mvp-forms

Domain vocabulary for django-mvp-forms, a daisyUI template pack for
django-crispy-forms with form fields and widgets for django-mvp projects.

The terms below are the ones to use in issues, commits and tests.

## Core concepts

**Host project**:
The Django project that installs this package. It owns the stylesheet, the
theme, the base template, the views and the URLs. This package renders into it
and decides none of those. A host project may or may not use django-mvp.
_Avoid_: consumer, client, downstream, user (a user is a person using the host
project, not the project itself).

**Template pack**:
The set of templates django-crispy-forms selects by name through
`CRISPY_TEMPLATE_PACK`, one template per thing it can draw. This package ships
one, and it emits daisyUI markup. "The pack" on its own always means this one.
_Avoid_: theme, skin, style.

**Replacement**:
A template a host project provides at the path of one of the pack's templates,
which Django's template loading finds ahead of the pack's. It stands in for that
one template across the whole project, and every other template stays the
pack's. It needs no setting, no Python and no change to a form.
_Avoid_: override, fork, theme, skin.

**Template list**:
The README's record of every template the pack distributes: its path, what it
draws, the names it is handed and where a replacement is found, and in a second
table the templates it distributes for a supported package. It is the statement
of what is public, and a test fails when it and the package differ.
_Avoid_: registry, manifest.

**Supported package**:
A third-party Django package whose widgets the pack undertakes to draw well in a
daisyUI form. Its templates, if the pack has any, are listed in the template
list's second table. A supported package whose controls are built by script gets
at most one stylesheet, which the pack links after each such control it draws, and
never shares it with another package. The package's own interactive layout
objects and components may have one stylesheet of the package's own, whose classes
are named `mvp-…`. The stylesheet for Tom Select controls also
arrives with the media of the package's own Tom Select widgets, which bring Tom
Select with them. django-tomselect is the first, django-countries the second and
django-controlled-vocabularies the third. A supported package is never a required dependency. An extra may name the
release the pack is tested against, as `timezone` does for django-timezone-field.
_Avoid_: integration, add-on.

**Country widget**:
`CountrySelect` or `CountrySelectMultiple`, the pack's Tom Select widgets for a
django-countries field. Each option and each chosen value shows the country's flag
before its name. Their module is the one that imports django-countries.
_Avoid_: flag select, country picker.

**Country autocomplete**:
`CountryAutocomplete`, a django-tomselect view that answers with every country, its
code, its name and the address of its flag, and `country_config`, which configures a
django-tomselect field to fetch from it. The host project routes the view.
_Avoid_: country picker, country API.

**Countries first**:
The countries django-countries lists ahead of the rest, through `first` and
`first_break`. The widgets and the autocomplete keep them at the top and put the rest
under a heading of the break's text.
_Avoid_: priority countries, pinned countries.

**Tagging**:
A multiple django-tomselect control that offers to add what was typed, each value
shown as a tag with a remove button. The pack draws it. Saving a new value is the
developer's, and the field must accept a value that is not among its choices.
_Avoid_: tags field (a field the developer writes, not a thing the pack ships).

**Option group**:
The heading a dropdown lists a set of options under. For a django-tomselect control
an option joins a group by carrying an `optgroup` key whose value is the heading.
The pack's template for django-tomselect reads that key, which needs `mvp_forms`
listed before `django_tomselect` in `INSTALLED_APPS`. For a Tom Select widget of
this package a group is one written as Django's grouped choices, and Tom Select reads
it from the `<optgroup>` elements of the select. `TimeZoneSelect` writes the groups
itself, one for each region: the part of a timezone's name before its first slash.
_Avoid_: category, optgroup (that is the key and the HTML element, not the term).

**Tom Select control**:
The searchable select Tom Select builds in the browser in place of a select element.
One built from a widget of this package and one built by django-tomselect are both
Tom Select controls, and one stylesheet, `mvp_forms/tomselect.css`, draws both.
_Avoid_: dropdown, combobox, autocomplete (an autocomplete fetches its options, and
a control of this package's widgets does not).

**Options that come with the form**:
The choices of a field, written into the page as option elements when the form is
drawn, as opposed to options a control requests from a view as a person types. The
Tom Select widgets of this package use these and make no request.
_Avoid_: static options, local options.

**Chosen value**:
A value a Tom Select control holds. A multiple control lists each one in the
control as an item of its own, with the remove button when the control has one.
_Avoid_: tag (a tag is a chosen value in a tagging control), selection.

**Counted control**:
A multiple Tom Select control that shows how many values it holds in place of the
values themselves, ticks each chosen option in its dropdown and has its search box
at the top of the dropdown. `TomSelectMultiple(counted=True)` draws one.
_Avoid_: checkbox select, summary select.

**Form's media**:
The scripts and stylesheets Django collects from a form's widgets, which the host
project's template renders with `{{ form.media }}`, or which `{% crispy form %}`
writes beside the form. A Tom Select widget names its script here.
_Avoid_: assets, static files.

**Layout object**:
A django-crispy-forms Python class placed in a form's `Layout` to say how part
of the form is arranged: `Fieldset`, `Row`, `Div`, `Submit` and the rest. Each
is drawn by a template in the pack. A pack is complete when every layout object
crispy-forms documents has one.
_Avoid_: component, element, and block (a block is a named part of a pattern).

**Formset**:
A Django formset: several forms of one kind, handed to the pack as a whole with
`{% crispy formset %}` or `{{ formset|crispy }}`, together with its management
form. A model formset and an inline formset are formsets. Drawing one is this
package's; handling one (the view, saving it, adding and removing rows in the
browser) is django-mvp's.
_Avoid_: form set, form list.

**Stacked layout**:
The way the pack draws a formset when nothing else is chosen: every form one
after another, each in a panel of its own, drawn as a fieldset is, holding the
form drawn exactly as a single form is.
_Avoid_: list layout, vertical layout.

**Table layout**:
The way the pack draws a formset when the helper chooses it: one table inside a
panel, a row per form and a column per visible field.
_Avoid_: grid, inline layout.

**Field**:
A Django form field class. It owns validation and cleaning, and names the
widget that draws it. Never a model field, which this package does not ship.
_Avoid_: input (that is the HTML element a widget emits).

**Widget**:
A Django form widget: the class and template that draw one field's input.
_Avoid_: component, control. Not django-mvp's navbar widgets, which are
unrelated.

**Theme**:
A daisyUI colour scheme, chosen by the host project. The pack reads the theme's
colours through daisyUI's classes and never sets or ships one.
_Avoid_: using "theme" for the template pack.

**Size**:
One of the sizes daisyUI defines for inputs and buttons, written with daisyUI's
own name for it: `xs`, `sm`, `md`, `lg` or `xl`.
_Avoid_: scale, dimension.

**Colour**:
One of daisyUI's semantic colour names, such as `primary` or `error`. The host
project's theme decides what each name looks like, and the pack never names an
actual colour. The keyword is spelt `color`, as daisyUI spells it.
_Avoid_: theme, palette.

**Variant**:
One of the alternatives daisyUI offers for the same input or button, which its
own documentation calls a style. Inputs have one, `ghost`. Buttons
have several.
_Avoid_: style, look.

**Choice**:
A size, a colour, a variant, a drawing or a label stated in Python, for a form,
for one field or for one button. The five are independent of each other. A
drawing is stated for one field at a time and never for a form. A label is
stated for a form or for one field and never for a button.
_Avoid_: option, setting, modifier (a modifier is the daisyUI class a choice
means).

**Drawing**:
How a field is drawn when its widget allows more than one way. A boolean field
takes `checkbox`, `toggle` or `switch`, a single-choice field takes `rating`
and a number field takes `range`. A toggle and a switch are both
daisyUI's toggle, and a switch also tells assistive technology it is a switch.
A field that states none is drawn as its widget is: a boolean field as a
checkbox, a single-choice field as a select or a radio group, a number field as
a number input. Any other field takes none.
_Avoid_: style, look, type (an input's type is the HTML attribute).

**Floating label**:
An input's label drawn as daisyUI's `floating-label`: its text is the empty
input's placeholder and moves to the field's edge once the field is focused or
holds a value. It is the one name of the label kind of choice, `"floating"`, and
only a lone input, textarea or select takes one.
_Avoid_: animated label, placeholder label.

**Joined group**:
Several fields a developer names in a layout with `Join`, drawn as one daisyUI
join under one label. It is the package's own layout object. Its inputs sit side
by side as the direct children of one element, in one fieldset whose legend is
the group's label, and only an input or a select can be one. It can hold buttons
and text as well, each drawn in its place in the join.
_Avoid_: input group (that is Bootstrap's name), compound field, field group.

**Member**:
One field of a joined group. It has no label of its own and is named by an
`aria-label` that is its field's label, and it keeps its own help text, errors
and place in the cleaned data. A hidden member is drawn beside the join and takes
no place in it. A button or text in the group is not a member.
_Avoid_: item, child, part (a part is one widget of a multi-widget field).

**Boolean field**:
A field whose widget is a Django `CheckboxInput`, or a subclass of one, such as
a `BooleanField`. It takes the drawings `checkbox`, `toggle` and `switch`. A
null-boolean select and a checkbox group are not boolean fields.
_Avoid_: checkbox field, switch field.

**Single-choice field**:
A field whose widget is a Django `Select` or `RadioSelect`, or a subclass of
either that still uses Django's own templates, and that holds one value, such as
a `ChoiceField` or a `ModelChoiceField`. It takes the drawing `rating`. A
multiple select, a checkbox group and a null-boolean select are not
single-choice fields.
_Avoid_: dropdown field, radio field.

**Rating**:
The drawing of a single-choice field as daisyUI's rating: one star for each
choice that has a value, drawn as bare radio inputs in the field's order. The
choice whose value is the empty string is not a star but the way to clear the
rating. A rating is a group, framed by a fieldset and a legend as a radio group
is.
_Avoid_: stars, star field.

**Number field**:
A field whose widget is a Django `NumberInput`, or a subclass of one, such as an
`IntegerField`, a `FloatField` or a `DecimalField`. It takes the drawing
`range`. A localised number field has a text input, so it is not a number field.
_Avoid_: numeric field, slider field.

**Range**:
The drawing of a number field as daisyUI's range: one input of type `range`,
drawn through a copy of the field's widget by Django's own input template. Its
lowest value, highest value and step are the ones Django already writes on the
widget. A range always submits a number, so an optional number field drawn as a
range is never submitted empty.
_Avoid_: slider field.

**Scale**:
The `ScaleSelect` widget: a single choice drawn as one row of segments, one radio
input for each choice, with optional words under the first and the last segment.
It suits an ordered set of up to eleven short choices.
_Avoid_: slider, stepper.

**Pill**:
A choice drawn by `PillSelect` or `PillSelectMultiple` as a rounded toggle in a
wrapping row, for a short set of short labels. A pill of a multiple field shows a
tick when chosen.
_Avoid_: tag, badge.

**Chip**:
A choice drawn by `ChipSelect` or `ChipSelectMultiple` as a large toggle that
shows a label of any length in full. A chip widget can keep some of its choices
in a fold.
_Avoid_: token.

**Card**:
A choice drawn by `CardSelect` or `CardSelectMultiple` as a card that holds the
choice's label with, where the developer gives them, an icon, a short line above
the label and a description under it. A card widget can keep some of its choices
in a fold.
_Avoid_: tile.

**Fold**:
The choices of a chip or card widget that are not on show. They are drawn in the
same row or grid as the others and marked, with a "More options" button after
them. One script hides them and shows the button, and the button shows them
again in place. Without the script every choice is shown.
_Avoid_: accordion, "show more" link.

**Choices on show**:
The choices of a chip or card widget that are not folded: those whose
values the developer names in `show`, and every chosen choice. Naming none puts
every choice on show.
_Avoid_: visible choices, pinned choices.

**Form state**:
One thing the pack draws, in one condition a person can meet it in: a text input
that is empty, filled, invalid, disabled or read-only, a help text, a field error,
a form-wide error, a required marker, a button, a tab that is selected or not, an
accordion group open or closed, and so on.
_Avoid_: case, scenario.

**Shipped theme**:
A theme built into the daisyUI version the test suite is pinned to, used as
daisyUI publishes it. Each one is either light or dark.
_Avoid_: using it for a theme a host project writes, which the suite never
measures.

**Pairing**:
One thing a person has to make out, together with the surface directly behind
it: a piece of text and its background, or the part of a control that shows what
it is and what state it is in and the surface around it.
_Avoid_: contrast pair, combination.

**Standard**:
The minimum contrast WCAG 2.2 sets at level AA: one figure for text, a lower one
for large text, and one for the parts of a control that identify it and show its
state. The pack draws no large text, so text is held to 4.5 to 1 and those parts
to 3 to 1.
_Avoid_: threshold, guideline.

**Known exception**:
A pairing that falls short of the standard under a named shipped theme, that no
stock daisyUI class would bring up to it, and that is published in the README.
The README's table is the only list, and the test suite compares it with what it
measures in both directions.
_Avoid_: bug, waiver, ignore list.

**Support window**:
The versions of Django, django-crispy-forms and daisyUI this package states it
works with and checks itself against, with the rule by which a version enters
and the rule by which one leaves. It is declared once, in `support-window.toml`,
and stated in the README's "Supported versions".
_Avoid_: compatibility matrix, supported range.

**Named version**:
One version inside the support window, written at the level a host project
chooses it: Django 5.2 is a named version and Django 5.2.17 is a patch release
of it.
_Avoid_: pinned version, tested version.

**Period**:
The time from a new release's final publication within which the package
supports it or says that it does not yet. It is thirty days.
_Avoid_: grace period, SLA, deadline.

**Dropped version**:
A version that has left the support window, kept on record with the last
release of this package that supported it.
_Avoid_: deprecated version, end-of-life version, removed version.

**Mask**:
A rule IMask applies to a text input as a person types, which decides what can
be typed and how it is shown. A mask lives in the browser: the widgets only
write its options on the input and the package's script hands them to IMask.
_Avoid_: format, filter, validator (a mask never validates on the server).

**Pattern**:
A mask written as text in which some characters stand for what may be typed at
that position and the rest are fixed. `PatternMaskInput` takes it as IMask's
pattern text, unchanged.
_Avoid_: template (that is a Django template), format string.

**Definition**:
The meaning of one character in a pattern, such as `0` for any digit. IMask has
three of its own, `0`, `a` and `*`, and a developer states others by name with
the regular expression each stands for.
_Avoid_: rule, symbol, token.

**Block**:
A named part of a pattern with a rule of its own: a number range, a list of
allowed values, or a pattern of its own that may be repeated. A developer states
one with `RangeBlock`, `EnumBlock` or `PatternBlock` and writes its name in the
pattern. It is not a layout object.
_Avoid_: segment, section, group (a group is a framed set of fields).

**Fixed character**:
A character of a pattern that IMask writes and the person does not type, such as
the hyphen in `aa-0000`.
_Avoid_: literal, separator, constant.

**Decimal degrees**:
A latitude or a longitude written as one number with a fractional part, such as
`51.507401`, as map libraries and GeoJSON write it. Degrees, minutes and seconds
are not decimal degrees.
_Avoid_: DMS, decimal coordinates.

**WGS84 bounds**:
The range the earth allows a coordinate: a latitude from -90 to 90 and a
longitude from -180 to 180, both ends included. A value outside it is refused,
never wrapped round to the other side.
_Avoid_: valid range, limits (a field's own narrower `min_value` and `max_value`
are its bounds).

**Coordinate fields**:
`LatitudeField` and `LongitudeField`. Each cleans one number in decimal degrees
to a `Decimal`. `PointField` is made of one of each.
_Avoid_: geo fields, location fields.

**WKT text**:
A point written as `SRID=4326;POINT(<longitude> <latitude>)`, longitude first,
which a GeoDjango model's `PointField` takes from a string. `PointField` cleans
to it.
_Avoid_: EWKT (this is the name of the form with the spatial reference), point
string.

**Partial date**:
A date known to the year, to the month or to the day, written as ISO text:
`2021`, `2021-03` or `2021-03-14`. A part is only ever left out from the right,
so a month with no year is not one. `PartialDateField` cleans to it.
_Avoid_: incomplete date, fuzzy date, date range (a partial date is one date,
known only so far).

**Resolution**:
How much of a partial date is given: one of year, month and day, from lowest
to highest. `2021-03` has the resolution month. A developer states two options
on the field: `min_resolution`, the lowest resolution it accepts, and
`max_resolution`, the highest.
_Avoid_: granularity, accuracy, format.

**Earliest date** and **latest date**:
The limits a field accepts, stated as `min_value` and `max_value`, each a
partial date or a `datetime.date`. A partial value is inside them when any day
it could be is, and a limit given to the month stands for the whole month.
_Avoid_: minimum, maximum, bounds, range.

**Part**:
The year, the month or the day of a partial date. In the three-part widget each
is one widget of a multi-widget field.
_Avoid_: segment, unit, field (the field is the whole partial date).

**Characters-left line**:
The line under a text input or a textarea that says how many characters the
field has left before its limit. It is hidden until only a few are left, and
says by how many characters a value is over its limit.
_Avoid_: counter, character count, remaining text.

**Limit**:
The most characters a field takes, which is its `max_length` and nothing else.
_Avoid_: maximum, cap, maxlength (that is the attribute that carries the limit).

**Toolbar dropdown**:
One filter in a row of filters, drawn as a button that opens a panel holding one
or more of the form's fields. Distinct from a Tom Select control's dropdown, which
is the list of options of one control. Drawn by the `ToolbarDropdown` layout
object, or by the `<c-toolbar-dropdown>` component where there is no layout.
_Avoid_: filter button, popover.

**Panel**:
What a toolbar dropdown's button opens: the fields, then Clear and Apply. A sheet
across the foot of the screen on a phone.
_Avoid_: popup, menu.

**Set filter**:
A toolbar dropdown holding at least one field drawn with a value that is not empty.
_Avoid_: active filter, selected filter.

**Toolbar row field**:
A field drawn in the toolbar row itself, beside the toolbar dropdowns, with no
label above it and no help text. Drawn by the `ToolbarInline` layout object, or
by the `<c-toolbar-inline>` component where there is no layout.
_Avoid_: inline filter, quick filter.

**Toolbar item**:
A layout object that places the fields it holds in the toolbar: a
`ToolbarDropdown` or a `ToolbarInline`. Both are a `ToolbarItem`, and
`held_names(form)` names the form's fields each one holds.
_Avoid_: toolbar control, toolbar widget.

## Terms deliberately not used

**Component**:
A django-cotton component placed with a `<c-...>` tag. The package may ship them
under `mvp_forms/templates/cotton/`, for projects that have django-cotton
installed, but never as the only way to use a feature. A widget or a layout
object is not a component, and the pack's own templates use none.

**Form view**:
A real thing, but django-mvp's. An issue here that needs this word is probably
filed against the wrong repository. The same line runs through formsets: this
package draws one, and the view that handles it, the saving, and adding and
removing rows in the browser stay with django-mvp.
