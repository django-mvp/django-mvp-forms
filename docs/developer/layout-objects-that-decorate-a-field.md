# Layout objects that decorate a field

Some layout objects draw one field with something added to it. Text or buttons attached to an input are a `Join` of one field (see "Text or buttons attached to one field" under "Joined groups").

`wrapper_class` works on any field: it is added to the class of the frame's outer element, whether that is a `<div>` or a `<fieldset>`. `Field("name", wrapper_class="wide")` draws `class="fieldset wide"`.

## Choices in a line

`InlineRadios` and `InlineCheckboxes` come from `mvp_forms.layout`. They draw a radio group or a checkbox group with its options along a line instead of one under another:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import InlineCheckboxes, InlineRadios


class SurveyForm(forms.Form):
    size = forms.ChoiceField(
        choices=[("s", "Small"), ("m", "Medium"), ("l", "Large")],
        widget=forms.RadioSelect,
    )
    extras = forms.MultipleChoiceField(
        choices=[("a", "Ketchup"), ("b", "Mustard")],
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(InlineRadios("size"), InlineCheckboxes("extras"))
```

- Each option is a `radio` or a `checkbox` input inside a `<label>` of its own, tied to it by `for`, exactly as in a group drawn without the layout object. The options sit in a `<div>` that lets them run along a line and wrap onto the next one when the group has many options or long labels.
- The frame is the group's usual one: a `<fieldset>` with a `<legend>`, the required marker, the help text and the errors, described by the help text and the error. Initial and submitted values check the same options, disabled options stay disabled, choices with named groups sit under their names, and `cleaned_data` is what the group without the layout object gives.
- A widget that names a template or an option template of its own is drawn by it. A field with no choices is drawn with its frame and no option, and a field that is not a group, such as a text field, is drawn as it is without the layout object.
- `css_class` and extra attributes go to every option, as they do for `Field`. `wrapper_class` reaches the frame's outer element and `template=` draws your own template.

## An uneditable field

`UneditableField` comes from `mvp_forms.layout`. It draws one field with its current value shown and the input disabled, such as an account number on a profile form:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import UneditableField


class ProfileForm(forms.Form):
    account = forms.CharField(initial="AC-1001", help_text="Issued once")
    reference = forms.CharField(initial="R-7", disabled=True)
    nickname = forms.CharField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            UneditableField("account"),
            UneditableField("reference"),
            "nickname",
        )
```

- The field is drawn in its usual frame, with its label, help text and errors, and its input keeps its component class (`input`, `select`, `textarea`, `checkbox`) and shows the field's value. A field with no value is drawn empty. The value is escaped, as it is for any field.
- The input carries the `disabled` attribute and no class for it: daisyUI draws the disabled look from the attribute. A select, a checkbox and a textarea are disabled the same way, and every option of a radio group or a checkbox group is. The form's own field and widget are not changed, so the same field drawn without the layout object is editable.
- **The browser does not submit a disabled input.** Wrapping a field in `UneditableField` does not make Django ignore what comes back, so a required field left out of the submitted data fails with the `required` code. A form that needs the value kept declares the field disabled in the form class, `forms.CharField(initial="R-7", disabled=True)` as `reference` does above, and Django then uses the initial value whatever is submitted.
- `uneditable-input`, the class django-crispy-forms writes for other template packs, is not drawn on an input a person can see. It is the only name dropped from an input's own classes, so a class of yours called `active` or `error` on an input is still drawn.
- `css_class` and extra attributes go to the input, as they do for `Field`. `wrapper_class` reaches the frame's outer element and `template=` draws your own template.

## An inline field

`InlineField` comes from `mvp_forms.layout`. It draws one field with no visible label, for a form that sits in a line such as a search bar. The input is named by an `aria-label` and the label is offered as its placeholder:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import InlineField


class SearchForm(forms.Form):
    query = forms.CharField(label="Search", help_text="Names and numbers")
    remember = forms.BooleanField(label="Remember me", required=False)
    note = forms.CharField(label="Note", required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            InlineField("query"),
            InlineField("remember"),
            "note",
        )
```

- The frame holds no `<label>` for the field. The input has an `aria-label` equal to the field's label, and on a text input or a textarea a `placeholder` equal to it as well. A placeholder or an `aria-label` that the widget sets is kept. A label marked safe reaches both as plain text.
- The help text and the error element are still drawn, still described by the input, and a failing input has `aria-invalid` and its error modifier.
- A single checkbox keeps its `<label>`, with the checkbox inside it. A select and a radio group get no placeholder; a select is named by an `aria-label` and also shows its label as text inside its frame, as [ADR 0061](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/adr/0061-a-select-with-no-label-above-it-shows-its-label-in-its-frame.md) decides for every select with no label above it, and a group is named by an `aria-label` on its fieldset, without a legend.
- A field beside it that is not inline keeps its label. `css_class` and extra attributes go to the input, `wrapper_class` reaches the frame's outer element and `template=` draws your own template.

## A multi-widget field

`MultiWidgetField` comes from `crispy_forms.layout`. It draws a field whose widget is several widgets, such as a `SplitDateTimeField`, and lets you give each part attributes of its own:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, MultiWidgetField
from django import forms


class EventForm(forms.Form):
    starts = forms.SplitDateTimeField(label="Starts", help_text="Local time")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            MultiWidgetField(
                "starts",
                attrs=({"placeholder": "2026-10-03"}, {"class": "mine"}),
            ),
        )
```

- `attrs` is a sequence with one set of attributes for each part, in order, or one set that goes on every part. A sequence shorter than the parts leaves the last parts with none, and raises nothing. A part given `{"type": "hidden"}` is drawn as a hidden input.
- Each part is drawn as the daisyUI component of its kind: the two parts of a split date and time are `input`, with `input-error` when the field fails, and a class of your own on a part is kept beside it. A size, a colour and a variant stated for the form, or with a `Choice` around the layout object, reach every part as they reach any input, and a failing field's parts have the error modifier and not the colour.
- A multi-widget drawn through Django's own multi-widget template whose visible parts are all inputs or selects is drawn as one daisyUI join: the visible parts in `<div class="join w-full">`, then any hidden parts outside it. The joined parts take the widths of a `Join`'s members, an input `flex-1` and a select `w-auto`, in place of `w-full`. A widget with a template of its own, such as the split date and time, is not joined, and neither is one with a visible part that is not an input or a select.
- The frame is one `<fieldset>` with one `<legend>`, one help text and one error element, and the fieldset is described by the help text and the error. Each part has an `aria-label`: Date and Time for a split date and time, and the field's label for the parts of any other multi-widget. An `aria-label` you give a part is kept.
- A `SplitDateTimeField` with no layout object is drawn the same way. A split field whose widget is hidden is drawn as hidden inputs and nothing around them. On a field with one widget, `MultiWidgetField` draws the field with the attributes.
- The form's own widget and its parts are not changed: the classes and names are written on a copy for each render, so drawing a form twice gives the same markup. `wrapper_class` reaches the frame's outer element and `template=` draws your own template.
- Do not make a part of a `SplitDateTimeField` hidden: the hidden widget of that field is itself a multi-widget, and validating the form then fails. To hide the whole field, give it `widget=forms.SplitHiddenDateTimeWidget`.

## Joined groups

`Join` comes from `mvp_forms.layout`, and is the package's own, not django-crispy-forms'. It draws several fields, and any buttons you put with them, as one daisyUI join under one label, such as a country code and a phone number:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Field, Layout
from django import forms
from mvp_forms.layout import Join


class ContactForm(forms.Form):
    name = forms.CharField()
    country_code = forms.ChoiceField(choices=[("+49", "+49"), ("+44", "+44")])
    number = forms.CharField(help_text="Digits only")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            "name",
            Join("country_code", Field("number", autocomplete="tel"), label="Phone"),
        )
```

- A group holds field names, `Field` objects, `Choice` objects, buttons and `HTML`, in the order they are drawn. A `Field` gives its attributes and its `css_class` to the input of each name it holds, and a `Choice` states its size, colour and variant for the names and buttons it holds. A member has no frame of its own, so a `Field` given a `wrapper_class` or a `template` raises `InvalidMember` with `Field` as `member`. Anything else in a group raises `InvalidMember` too, when the form is drawn, with the class name as `member`: a `Div`, an `InlineField`, a `Hidden`, another `Join`, and a subclass of `Field` such as `MultiWidgetField`. A subclass of `HTML` raises as well.
- A member is an input or a select drawn on its own. A checkbox, a toggle, a radio group, a checkbox group, a textarea, a file input, a multi-widget field, a date drawn as three selects, a rating, a range and a field whose widget the pack does not draw as an input raise `InvalidMember` with the field's name as `member`. A hidden field is accepted.
- A group of several fields is one `<fieldset>`. Its `label` is the `<legend>`, as escaped text, with the required marker when any member is required, and a group with no label has no legend. A group of one field is drawn differently, as the next section says. A member draws no label of its own: its input is named by an `aria-label` that is its own field's label, and an `aria-label` you wrote on the widget or on the `Field` is kept. With the helper's `form_show_labels` off the legend is not drawn and the fieldset takes the group's label as its `aria-label`.
- Each member keeps its own help text and errors. They are drawn after the join, inside the fieldset, once for each member, with the ids Django gives them, `<id>_helptext` and `<id>_error`. The members share one legend, so each help text and each error message starts with its member's label, as in "Number: This field is required." A member's input is described by its own help text and errors only, and only the member that failed is `aria-invalid`.
- The inputs are the direct children of the one element that carries `join`, in the order the group holds them. A hidden member is drawn as its hidden input after that element, inside the fieldset, because daisyUI squares the first and last child of a join whatever they are. A disabled member stays in its place disabled, and a read-only member keeps its attribute.
- The `css_id`, `css_class` and attributes you give `Join` are on the element that carries `join`, so `Join("width", "height", css_class="join-vertical")` stacks the inputs. A class written for another template pack is dropped. A name the form lacks is left to django-crispy-forms: it logs it, or raises when `CRISPY_FAIL_SILENTLY` is `False`, and draws nothing for it.
- `Join.members()` returns the fields a group holds as a list of `Member`, one for each field name in order, each with its `name`, the `attrs` of the `Field` that held it and the `choice` around it. `Join.contents()` returns the same members with a `GroupButton` in the place of each button, carrying the `button` and the `choice` around it, and a `GroupText` in the place of each `HTML`, carrying the `text` and the `choice` around it. Both raise `InvalidMember` for a layout object the group cannot hold, so a layout can be checked without drawing a form.
- A group that holds nothing draws nothing, and a group with no visible member and no button draws the hidden inputs of its members alone, even when it holds text.
- The join fills its width. An input takes the room the others leave and a select takes its own width. A width class of your own on a widget or a `Field`, such as `w-24`, is kept and the pack adds none.
- A floating label never applies to a member. The form's `label="floating"` passes it over, and the same statement on a member raises `InvalidChoice` with `kind="label"`.
- Size, colour and variant apply to each member as they do on any field, in the order in [One field's own choice](one-fields-own-choice.md). A `Choice` around the group states them for every member. A `Choice` around one member, or an entry for it in `FormChoices(fields=...)`, wins for that member, and the form's statement applies to every member the others leave alone. A member's own size wins for that member, and the group enforces no one size. A member in error carries its error modifier and no colour modifier, and the other members keep the colour.
- A form with no `Join` is drawn as before, and the form posts and cleans to the same data joined and not joined. In a formset drawn stacked every form draws the group. A formset drawn as a table shows each field as a column, so it draws no join and raises nothing.

A group can hold buttons as well as fields, so a select, a text input and a button make one search bar:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.modifiers import FormChoices
from mvp_forms.layout import Join, StrictButton


class SearchForm(forms.Form):
    scope = forms.ChoiceField(choices=[("all", "Everything"), ("people", "People")])
    query = forms.CharField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.daisyui = FormChoices(button_color="primary")
        self.helper.layout = Layout(
            Join(
                "scope", "query", StrictButton("Search", type="submit"), label="Search"
            ),
        )
```

- A button is a `StrictButton`, a `Submit`, a `Button` or a `Reset`, and it sits in the join in the place you gave it, among the inputs. It is drawn by the same code as a button anywhere else, so a `Submit` keeps its name and value, and the pack adds `join-item` to it, so the parts meet as one piece. A button after the `Join` in the layout is not part of the group and takes no `join-item`.
- A button in a group takes the form's `size`, `button_color` and `button_variant`, as any other button does. A `Choice` around the group is stated for its members and its buttons alike, so state only what both have: a variant that only buttons have, such as `outline`, raises `InvalidChoice` for an input. A `Choice` around one button inside the group is stated for that button alone, and wins over the one around the group.
- Your `css_class`, `css_id` and attributes are kept on every button, and a `join-item` you wrote is not written twice.
- The members of a group that holds buttons are drawn exactly as in a group that holds none: the label, the required marker, each member's help text and errors and the cleaned data are unchanged.

A group can hold text between its fields too, such as a measurement and its uncertainty written with a `±` between them. Put django-crispy-forms' own `HTML` where the text goes:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import HTML, Layout
from django import forms
from mvp_forms.layout import Join


class HeatFlowForm(forms.Form):
    value = forms.FloatField()
    uncertainty = forms.FloatField(min_value=0)
    unit = forms.ChoiceField(choices=[("mW/m²", "mW/m²"), ("W/m²", "W/m²")])

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Join("value", HTML("±"), "uncertainty", "unit", label="Heat flow"),
        )
```

- The text sits in the join in the place you gave it, inside `<span class="input join-item w-auto">`, so it is framed and as tall as the inputs beside it and takes the width of its text. The `HTML` is rendered with the form's context, as it is anywhere else, and its markup is kept.
- The text takes the size, colour and variant an input of the group takes: the form's `size`, `color` and `variant`, then a `Choice` around the group or around the text. A `Choice` around the text that states a `label` or a `drawing` raises `InvalidChoice`, because text has neither.
- Text is not a member and has no label, help text or error, and it posts nothing. The members of a group that holds text are drawn and cleaned exactly as in a group that holds none.

## Text or buttons attached to one field

A group of one field is how text or a button is attached to an input, such as a currency, a unit or a search button:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import HTML, Layout
from django import forms
from mvp_forms.layout import Join, StrictButton


class PriceForm(forms.Form):
    amount = forms.DecimalField(help_text="Before tax")
    weight = forms.DecimalField()
    budget = forms.IntegerField()
    query = forms.CharField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Join(HTML("$"), "amount"),
            Join("weight", HTML("kg")),
            Join(HTML("$"), "budget", HTML(".00")),
            Join("query", StrictButton("Search", type="submit")),
        )
```

- A group whose one visible member is a field is drawn in that field's frame, as the field is drawn anywhere else: a `<label>` for its input, then the join, then the field's help text and errors. Its hidden members are drawn after the join. The frame's outer element is a `<div>` with the id `div_<id>`.
- The label is the group's `label` when you give one, and otherwise the field's own label, with the required marker when the field is required. A group's `label` also becomes the input's `aria-label`, unless you wrote one. With the helper's `form_show_labels` off no label is drawn and the input is named by its `aria-label`.
- The text and the buttons are items of the join, drawn as in any group. The text is not part of the input's name, so put a unit in the field's label if it has to be announced.
- A floating label never applies, as for any member.

## Attached text and a field with buttons, deprecated

django-crispy-forms' `PrependedText`, `AppendedText`, `PrependedAppendedText` and `FieldWithButtons` are deprecated. The pack still draws them in this version, with a `DeprecationWarning` each time, and stops in the next minor version. Each is a `Join` of one field:

| Deprecated | Write instead |
|---|---|
| `PrependedText("amount", "$")` | `Join(HTML("$"), "amount")` |
| `AppendedText("weight", "kg")` | `Join("weight", HTML("kg"))` |
| `PrependedAppendedText("budget", "$", ".00")` | `Join(HTML("$"), "budget", HTML(".00"))` |
| `FieldWithButtons("query", StrictButton("Go"))` | `Join("query", StrictButton("Go"))` |

The text was drawn inside the input's daisyUI wrapper and is now an item of the join beside the input. A `Field` as the first item of a `FieldWithButtons` becomes a `Field` member of the group, and its `css_id`, `css_class` and attributes go to the `Join`. A size, colour or variant reaches the input, the text and the buttons as described above.

Python shows a `DeprecationWarning` under a test runner, or when you run with `python -W default`, so run your tests to find the layouts that need changing. The warning is raised from the module `mvp_forms.templatetags.daisyui`, so `python -W error::DeprecationWarning:mvp_forms`, or the same entry under pytest's `filterwarnings`, turns every deprecation of this package into an error and no one else's. The pack records the four in `mvp_forms.deprecation.RETIRING`, with what replaces each, and warns through `mvp_forms.deprecation.retiring_layout_object` when it draws one, so you call neither.
