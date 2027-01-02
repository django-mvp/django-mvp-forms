# Layout objects

The layout objects of django-crispy-forms are drawn as daisyUI too, so a form with a `Layout` needs nothing more than the pack selected. Import the structural and button objects from `crispy_forms.layout`, as django-crispy-forms' documentation says. Import the rest from `mvp_forms.layout`: `TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal`, `Alert`, `FormActions`, `StrictButton`, `InlineRadios`, `InlineCheckboxes`, `UneditableField` and `InlineField` are django-crispy-forms' own, passed through unchanged from its `crispy_forms.bootstrap` module, which is named for the framework its own templates were written for. This package adds its own as well: `Choice` (see [One field's own choice](one-fields-own-choice.md)) and `Join` (see [Joined groups](layout-objects-that-decorate-a-field.md#joined-groups)), a `Fieldset` that takes everything django-crispy-forms' `Fieldset` takes and can also collapse and carry a description (see [Collapsible fieldsets and descriptions](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects.md#collapsible-fieldsets-and-descriptions)), `FormText`, a passage of text about the form or a group of its fields (see [Form text](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects.md#form-text)), `ToolbarDropdown`, a button that opens a panel of fields, for a row of filters (see [Toolbar dropdown](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects.md#toolbar-dropdown)), and `ToolbarInline`, fields drawn in that row itself (see [Fields in the toolbar row](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects.md#fields-in-the-toolbar-row)). The structural and button objects are below:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column, Div, Fieldset, Layout, Row
from django import forms


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Fieldset(
                "Data for {{ user.username }}",
                Row(Column("first_name"), Column("last_name")),
                Div("email", css_id="contact"),
                css_class="profile",
            )
        )
```

Build the layout in the form's `__init__`, as above, so each form has its own. django-crispy-forms stores some rendered values back on its layout objects, so one shared between forms or kept on a class is drawn wrongly the second time.

- `Fieldset` is a daisyUI `fieldset` drawn as a panel, as daisyUI's fieldset documentation shows it: a `base-200` background, a `base-300` border and the theme's box radius, with space below it so that panels one after another do not touch. Its legend is a `fieldset-legend` on the border. An empty legend draws no `<legend>`. The legend is rendered as a template against the page's context, as in the example, and markup in a context value is escaped.
- `Div` is a plain `<div>` around its fields.
- `Row` is a `<div>` that sets its columns side by side on a wide page and stacks them on a narrow one. It uses Tailwind layout utilities, because daisyUI has no component for a row.
- `Column` is a `<div>` that takes an equal share of its row. Outside a `Row` it carries the same two layout classes, which do nothing unless its parent is a flex container. A `Row` that holds fields directly draws them in order, without columns.
- `MultiField` is a daisyUI `fieldset` whose `<legend>` is the label you give it, holding its fields in order. Each field is still drawn in its own frame, with its own label, help text and errors, so an error sits beside the field it belongs to and not at the top of the group. The label is drawn as you write it, markup included. Unlike a `Fieldset` legend it is not rendered as a template, so it cannot read the page's context. `css_id`, `css_class`, `label_class` and attributes are kept on the group, and the class names django-crispy-forms writes for other template packs, listed under the buttons below, are not drawn.

Each of the five holds its fields and further layout objects in the order the layout gives, and can be nested to any depth. The `css_id`, `css_class` and attributes you give one are kept on its element, and your classes come after the pack's. Every field inside is still drawn with its own label, help text and errors. An empty container is drawn, and `template=` draws a container with a template of your own.

## Collapsible fieldsets and descriptions

Import `Fieldset` from `mvp_forms.layout` for three options on top of django-crispy-forms' own, modelled on the fieldsets of the Django admin:

```python
from crispy_forms.layout import Layout
from mvp_forms.layout import Fieldset

layout = Layout(
    Fieldset(
        "Contact",
        "name",
        "email",
        collapsible=True,
        open=True,
        description="We use these only to send your booking confirmation.",
    ),
    Fieldset("Billing address", "street", "town", collapsible=True),
)
```

- `description` is text about the fieldset, drawn at the top of it, before its first field. It is drawn as form text with no size and no variant (see [Form text](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/layout-objects.md#form-text)), so a replaced `daisyui/layout/form_text.html` changes both. The fieldset's `aria-describedby` names it, so assistive technology reads it with the fieldset. It is drawn as you write it, with markup escaped.
- `collapsible=True` lets a person open and close the fieldset by its legend. Open, the legend sits on the border as on any fieldset. Closed, it is the title inside the panel and the fields are hidden. A minus or a plus beside the legend shows which way it will go.
- `open=True` draws a collapsible fieldset open at first, as the `open` attribute of `<details>` does. Without it the fieldset starts closed, as a collapsed fieldset does in the admin.
- A collapsible fieldset that holds a field in error, a hidden one included, is drawn open whatever `open` says, with an error mark beside its legend that assistive technology reads.
- `open=True` on a fieldset that is not collapsible, and a collapsible fieldset with no legend, raise `ValueError` when the layout is built.

The control is a checkbox, labelled by the legend, placed before it in the `<fieldset>`. Opening, closing and moving the legend are done by Tailwind utilities on the fieldset's parts, including the `peer-checked:` variant, so the page needs no script. A host project with its own Tailwind build gets them through the package's Tailwind source file, as for every class the pack writes. The ids the fieldset writes start with its `css_id`, or else with its legend made into a slug, and with the form's prefix, so the forms of a formset do not share them.

## Form text

`FormText` from `mvp_forms.layout` puts a passage of text in a layout: an introduction to the form, a note about the fields that follow, or the small print before the button. It is more prominent than a field's help text, which belongs to one field.

```python
from crispy_forms.layout import Layout
from mvp_forms.layout import Fieldset, FormText

layout = Layout(
    FormText("Tell us about the event you are planning.", size="large"),
    Fieldset(
        "About you",
        "name",
        FormText("We only use this to reply to you."),
        "email",
    ),
    FormText("Nothing is booked until we have replied.", size="small", variant="muted"),
)
```

- The text is drawn in a `<div>` at its place in the layout, inside any container, in the theme's text colour.
- With no `size` it is `text-sm`, the size of the text in an input. `size="small"` draws it `text-xs`, the size of a field's help text, and `size="large"` draws it `text-base`.
- `variant="muted"` draws it `text-base-content/90`, a lighter shade of the text colour for text a person can pass over. It is the lightest of daisyUI's shades, in steps of ten percent, that still reads at 4.5 to 1, on the page and on a fieldset's panel, under all 35 of its built-in themes.
- Any other size or variant raises `ValueError` when the layout is built.
- The text is rendered as a template against the page's context, as a `Fieldset` legend is. Markup you write in it is drawn, and markup in a context value is escaped. Text built from anything a person typed must be escaped before it goes in.
- `css_id`, `css_class` and other keyword arguments are kept on the `<div>`, and your classes come after the pack's. `template=` draws it with a template of your own.
- Form text is not tied to a field. It can sit above several, so assistive technology reads it in page order, like any paragraph. Text that belongs to one field is that field's `help_text`.
- The sizes and the muted shade are Tailwind utilities, as daisyUI has no text component. A host project with its own Tailwind build gets them through the package's Tailwind source file.

## Toolbar dropdown

`ToolbarDropdown` from `mvp_forms.layout` puts one or more fields behind a button, for a row of filters above a list. Closed, it is a button named by the field's label. Open, a panel under the button holds the fields drawn as they are anywhere else, with Clear and Apply at its foot.

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import ToolbarDropdown


class SiteFilterForm(forms.Form):
    category = forms.MultipleChoiceField(
        choices=[("wells", "Wells"), ("mines", "Mines")], required=False
    )
    status = forms.ChoiceField(
        choices=[("", "Any"), ("draft", "Draft"), ("published", "Published")],
        required=False,
    )
    depth_from = forms.IntegerField(required=False)
    depth_to = forms.IntegerField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_method = "get"
        self.helper.layout = Layout(
            ToolbarDropdown("category"),
            ToolbarDropdown("status", align="end"),
            ToolbarDropdown("depth_from", "depth_to", label="Depth", size="sm"),
        )
```

- It takes the fields, or layout objects holding them, and these keyword arguments: `label`, `size`, `align`, `apply_on_change`, `css_id`, `css_class` and `template`. Any other keyword argument is kept as an attribute of the element around the dropdown.
- `label` names the button and the panel. With none, the first field's label does. A panel holding more than one field shows the label as its title.
- `size` is the button's size, one daisyUI has for a button. With none, the size of a `Choice` around the dropdown is used, then the size stated for the form, then daisyUI's ordinary size. A size daisyUI does not have raises `InvalidChoice` naming it, when the dropdown is built and when it is drawn.
- `align="end"` opens the panel from the button's end edge, for a button at the end of a row. `"start"`, the default, opens it from the start edge. Any other value raises `ValueError`, and so does a dropdown that holds no field.
- `apply_on_change=True` sends the form and closes the panel as soon as a value is chosen in a single-choice field in the panel: a select, a Tom Select holding one value or a radio group. Clearing a Tom Select holding one value with its clear button sends the form too. A multiple-choice Tom Select, a text box and a range keep Apply, because each pick or keystroke would reload the list. It is off by default, and meant for a dropdown holding one single-choice field. In a panel with several fields, a choice in a single-choice one sends the form with the others as they stand.
- `css_id` is the panel's id. With none, it is built from the form's prefix, the first field's name and `dropdown`, such as `status-dropdown`, so two dropdowns on a page never share one. `css_class` and the other keyword arguments go on the element around the button and the panel.
- Every field in the panel is drawn with its label, help text and errors, even where the form hides labels in the row. The fields stay part of the form around the dropdown, so the form sends every filter in the row. A field the form does not have is passed by, as django-crispy-forms passes it in any layout object, and a dropdown holding none of the form's fields draws nothing.
- A dropdown counts as set when any field in it is drawn with a value that is not empty, whether the value comes from the request or from the field's initial value. A multiple-choice field counts each value chosen, a field of several parts counts once when any part holds a value, a choice whose value is empty, such as "Any", does not count, and an initial value of `0` does. A yes/no field (`NullBooleanField`, which is what django-filter's `BooleanFilter` draws) counts when either answer is chosen, "No" as well as "Yes". A set button is drawn in daisyUI's active state with a dot on its corner, and carries the class `mvp-toolbar-dropdown-chosen`. Its width does not change. A screen reader hears how many values are chosen.
- A dropdown holding a field with an error draws its button as daisyUI's error state, outlined with a red dot, marked `aria-invalid`, and never in the set state at once.
- `mvp-toolbar-dropdown-chosen` is the one class on the button the package promises you and never styles, so a project can give a set filter a look of its own. Every other class the dropdown writes belongs to the package. The button also still carries its former name, `toolbar-dropdown-chosen`, which is deprecated and is removed in the next minor version: move a rule written against it to the new name.
- The panel is a popover, so it opens, closes on Escape and closes on a press outside it with no script.
- Apply sends the form, with every filter in the row. Closing the panel with Escape or a press outside it sends the form too, once, when a field in that panel holds something other than it held when the panel opened, and sends nothing when nothing changed. Clear empties the fields of its own panel, a Tom Select control's chosen values included, leaves every other dropdown as it is, and sends the form. Each press sends the form once, whether it was made with the keyboard or a pointer, and a pointer press acts as it goes down.
- These behaviours are the script `mvp_forms/toolbar-dropdown.js`, and the template writes no inline handler, so they work under a Content Security Policy that forbids inline script. The script listens on the document, so a dropdown that htmx or another script draws into the page later works too.
- The panel is placed under its button with CSS anchor positioning, so it hangs under the button only in a browser that draws anchored popovers. In a browser that does not, it still opens, closes and sends the form as described, and the stylesheet does not say where it sits.
- The first dropdown a page draws writes a link to the stylesheet `mvp_forms/toolbar-dropdown.css` and the script `mvp_forms/toolbar-dropdown.js` straight after itself, and no other dropdown does, so a page needs nothing added and a page without a dropdown links neither. The stylesheet takes every colour from the theme.
- `template=` draws the dropdown with a template of your own, and a template at `daisyui/layout/toolbar_dropdown.html` in your project replaces the pack's for every dropdown.
- In a template with no `Layout`, the `<c-toolbar-dropdown>` component draws the same dropdown for bound fields. It takes `field`, one bound field, or `fields`, a list or tuple of bound fields of one form, each passed with a colon (`<c-toolbar-dropdown :field="form.status" />`), and `label`, `size`, `align`, `apply_on_change` and `id`, which mean what `label`, `size`, `align`, `apply_on_change` and `css_id` mean above. Pass `apply_on_change` with a colon: `:apply_on_change="True"`. It needs django-cotton installed in your project, which this package never requires. A project without it uses `ToolbarDropdown` in a `Layout`. With no bound field, a value that is not a bound field, or fields of more than one form, it raises an error that says what it needs. It adds no form of its own, and it links the stylesheet and the script once for the page like the layout object does.

## Fields in the toolbar row

`ToolbarInline` from `mvp_forms.layout` draws one or more fields in the toolbar row itself, beside its `ToolbarDropdown` buttons, for a filter a person sets without opening anything, such as an on/off toggle:

```python
from crispy_forms.layout import Layout
from mvp_forms.modifiers import Choice
from mvp_forms.layout import ToolbarDropdown, ToolbarInline

self.helper.layout = Layout(
    ToolbarDropdown("category"),
    ToolbarInline("status", Choice("deep_only", drawing="toggle")),
)
```

- It takes the fields, or layout objects holding them, and these keyword arguments: `size`, `css_id`, `css_class` and `template`. Any other keyword argument is kept as an attribute of the element around the fields. A `ToolbarInline` that holds no field raises `ValueError`, and one holding none of the form's fields draws nothing.
- The fields are drawn in a row, in order, each as the pack draws it anywhere else, except that no label is drawn above a field. The label stays the control's accessible name and, on a text input with no placeholder, is its placeholder. A checkbox or a toggle keeps its label beside it. Help text is never drawn. A field in error is drawn in error, with its message tied to it.
- `size` is the fields' size. With none, the size of a `Choice` around it is used, then the size stated for the form, the same order a `ToolbarDropdown` button takes its size in, so the row is one height. A size daisyUI does not have raises `InvalidChoice` naming it.
- Each field's frame loses its padding so its control lines up with the buttons. A `Field` stating a `wrapper_class` of its own keeps it.
- `template=` draws it with a template of your own, and a template at `daisyui/layout/toolbar_inline.html` in your project replaces the pack's.
- `ToolbarDropdown` and `ToolbarInline` are both a `ToolbarItem`. A page that draws a form's toolbar and its other fields in different places reads the layout once: `held_names(form)` names the form's fields an item holds, at any depth and in order.

```python
from mvp_forms.layout import ToolbarItem

toolbar = set()
for item in form.helper.layout:
    if isinstance(item, ToolbarItem):
        toolbar.update(item.held_names(form))
```

- In a template with no `Layout`, the `<c-toolbar-inline>` component draws the same for bound fields. It takes `field`, one bound field, or `fields`, a list or tuple of bound fields of one form, each passed with a colon (`<c-toolbar-inline :field="form.featured" />`), and `size` and `id`, which mean what `size` and `css_id` mean above. It needs django-cotton, as `<c-toolbar-dropdown>` does, raises the same errors when it is not given bound fields of one form, and adds no form of its own.

Tabs are daisyUI's `tabs`. `TabHolder` and `Tab` come from `mvp_forms.layout`:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Tab, TabHolder


class AccountForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            TabHolder(
                Tab("Name", "first_name", "last_name"),
                Tab("Contact", "email"),
            )
        )
```

- Each `Tab` is one daisyUI `tab` radio, named for assistive technology by the tab's name, followed by its `tab-content` element holding the tab's fields. The radios of one `TabHolder` form one group, so the Tab key reaches the tabs and the arrow keys move between them. No script is involved.
- Exactly one tab is open. It is the first tab that holds a field with an error, including a hidden field, and with no error it is the first tab, also when you gave the first `Tab` `active=True` or `active=False`. A form-wide error alone opens the first tab.
- Every tab that holds a field drawn with an error is marked, open or not, so a person sees all of them at once. A daisyUI `status-error` dot sits at the top corner of the tab, inside an `indicator`, and the tab's radio is described for assistive technology by hidden text saying that it contains a field with an error. The mark is always drawn, with nothing to turn on, also when the helper does not show errors, because the pack asks the form which fields are in error. A tab is not marked for an error on a hidden field or for a form-wide error, which are shown above the form.
- A tab's radio carries `form=""`, so it belongs to no form and is never submitted: the browser submits only the form's own fields.
- Each holder has a group name of its own, so two holders in one form, a holder in each of two forms on a page and a holder inside a tab do not open each other's tabs. A `Tab` is drawn only inside a `TabHolder`: on its own it has no group and no tab is open.
- The `css_id`, `css_class` and attributes you give a `TabHolder` are kept on its element, and those you give a `Tab` on its `tab-content` element. A `Tab` takes its id from its name unless you give one. The name is escaped. `active` and `tab-pane`, which django-crispy-forms writes for other template packs, are not drawn.
- A browser will not submit a form whose empty required input is in a tab that is not open. Set `self.helper.attrs = {"novalidate": True}` to let the server answer and open the tab that holds the error.

An accordion is a stack of daisyUI `collapse` elements. `Accordion` and `AccordionGroup` come from `mvp_forms.layout` too:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Accordion, AccordionGroup


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            Accordion(
                AccordionGroup("Name", "first_name", "last_name"),
                AccordionGroup("Contact", "email", active=True),
            )
        )
```

- Each `AccordionGroup` is a `<details class="collapse">` holding a `<summary class="collapse-title">` with the group's name and a `collapse-content` element with the group's fields. `<details>` and `<summary>` are the browser's own disclosure, so the keyboard and assistive technology work with no script and the accordion draws no input or button of its own.
- Each group opens and closes on its own: opening one does not close another, and no group is given a `name`.
- Which groups are open is decided by django-crispy-forms. Unbound, the first group is open, unless you gave it `active=False`, and a later group you gave `active=True` is open as well. With an error, the first group that holds a field with an error, including a hidden field, is open. A form-wide error alone leaves the first group open.
- Every group that holds a field drawn with an error is marked in the same way, open or closed: a `status-error` dot at the corner of the group's name, and hidden text describing the `<summary>`. An error on a hidden field or a form-wide error marks no group.
- An `Accordion` inside a `Tab` that holds a field with an error opens the tab and the group, and marks both.
- The `css_id`, `css_class` and attributes you give an `Accordion` are kept on its element, and those you give an `AccordionGroup` on its `<details>`. The group's name is escaped. An `Accordion` you give no id gets one from django-crispy-forms.
- A browser will not submit a form whose empty required input is in a group that is closed. Set `self.helper.attrs = {"novalidate": True}` to let the server answer and open the group that holds the error.

A modal is a daisyUI `modal`, drawn as a `<dialog>`. `Modal` comes from `mvp_forms.layout` too:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Modal


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            "email",
            Modal(
                "first_name",
                "last_name",
                css_id="name-modal",
                title="Your name",
                title_id="name-modal-title",
            ),
        )
```

- The modal is a `<dialog class="modal">` with the `css_id` you give, holding a `modal-box` with the title, the fields and one close button. The dialog is where the layout puts it, inside the form element, so its fields are submitted with the rest of the form. Give two modals two ids and two `title_id` values: the title's id is built from `title_id`, so two modals left on the default share one title id and the second is named by the first one's title.
- The pack draws nothing that opens the modal. Your page does, by the modal's id. A button outside the dialog that calls `showModal()` on it is enough: `<button type="button" onclick="document.getElementById('name-modal').showModal()">Edit name</button>`. A `<dialog>` opened this way is shown above the page, can be closed with the Escape key and returns focus to the button.
- The close button is a `<button type="button">`, so it never submits the form, and closing the modal leaves what was typed in its fields as it was. The modal holds no submit button: submit with a button of the form.
- The close button closes its dialog through the `command` and `commandfor` attributes, with no script, in a browser that has them (Chrome 135, Firefox 144 and Safari 26.2 onwards). The modal also links `mvp_forms/dismiss.js`, which closes the dialog in a browser that does not, so a modal drawn open for an error can always be closed. Neither needs an inline handler.
- The close button takes the size stated for the form, `FormChoices(size="sm")`, so it matches the form's other buttons, and the size of a `Choice` around the `Modal` wins over the form's. It takes the size alone: `button_color` and `button_variant` do not reach it, and neither do the colour and variant of a `Choice`, because the button belongs to the modal and is not one you placed. With no size stated it carries none.
- The title is an `<h3>` with the id `<title_id>-label`, and the dialog's `aria-labelledby` names it, so it is the dialog's accessible name. The title is escaped. `title_class` is added to the title, which the pack gives no class of its own, and `title_id` defaults to `modal_title_id`.
- The modal is drawn open when a field inside it has an error, including inside a `Tab` or an `AccordionGroup` in the modal, and then the tab and the group that hold the error are open too. It opens even when the helper's `form_show_errors` is off. A modal that holds only an `HTML` object never opens, and an error in a field outside it does not open it. A modal drawn open this way takes the keyboard focus when the page arrives and is closed with its close button. It was not opened with `showModal()`, so the Escape key does not close it and the page behind it can still be reached with the Tab key.
- The `css_class` and attributes you give a `Modal` are kept on its `<dialog>`. A `Modal` you give no id gets `modal_id` from django-crispy-forms, so give each its own.
- A browser will not submit a form whose empty required input is in a closed modal. Set `self.helper.attrs = {"novalidate": True}` to let the server answer and open the modal that holds the error.

An alert is a daisyUI `alert`. `Alert` comes from `mvp_forms.layout` too:

```python
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from django import forms
from mvp_forms.layout import Alert


class ProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.layout = Layout(
            "first_name",
            Alert(
                "<strong>Check the spelling.</strong> Names are printed as written.",
                css_class="alert-warning",
                css_id="name-note",
            ),
            "last_name",
        )
```

- The alert is a `<div role="alert" class="alert">` where the layout puts it, holding its content in a `<span>`. It is drawn again when the form is bound, and two alerts in one form are each drawn.
- Colour it with a daisyUI modifier in `css_class`, as above: `alert-info`, `alert-success`, `alert-warning`, `alert-error`, `alert-soft`, `alert-outline` or `alert-dash`. The `css_id` and attributes you give are kept on the alert, and your classes come after the pack's.
- A dismiss button is drawn by default: a `<button type="button">` named by an `aria-label`, which removes the alert from the page through `mvp_forms/dismiss.js`, which the alert links after itself. It never submits the form. A dismissal is not remembered, so the alert is back the next time the page is drawn. Pass `dismiss=False` to draw the alert with no button.
- The dismiss button sits at the end of the alert, the right under left-to-right text and the left under right-to-left, with the content at the start. It carries Tailwind's `ms-auto` utility for that, because daisyUI's alert has no class that places a button there.
- The dismiss button is small, `btn-sm`, until a size is stated. It then takes the size stated for the form, or the size of a `Choice` around the `Alert`, which wins. `Choice(Alert(...), size=None)` draws it small again. Like a modal's close button it takes the size alone, never `button_color`, `button_variant` or the colour and variant of a `Choice`.
- `block=True` is accepted and changes nothing, because daisyUI has no counterpart to the Bootstrap class it adds. `alert-block` is never drawn.
- The content is trusted. It is written into the page as markup, as django-crispy-forms documents, so a tag in it is a tag in the page, and a context value in it is not filled in. Anything a person typed must be escaped before it is put there, for example with `django.utils.html.escape` or `format_html`.

Buttons are drawn as daisyUI buttons. `FormActions` and `StrictButton` come from `mvp_forms.layout`:

```python
from crispy_forms.layout import Button, ButtonHolder, Reset, Submit
from mvp_forms.layout import FormActions, StrictButton

FormActions(
    Submit("save", "Save"),
    Reset("clear", "Clear"),
    Button("help", "Help"),
    StrictButton("Save for {{ user.username }}", type="submit", css_class="btn-accent"),
)
```

- `Submit`, `Reset` and `Button` are `<input>` elements of type `submit`, `reset` and `button`, each carrying `btn` (a `Submit` also `btn-primary`). Their value can read the page's context, as in `Submit("save", "Save {{ user.username }}")`. Pass `disabled=True` to draw one disabled. Eight class names are never drawn, even when you give them yourself, because django-crispy-forms writes them for other template packs: `btn-inverse`, `ctrlHolder`, `blockLabel`, `error`, `tab-pane`, `active`, `alert-block` and `uneditable-input`. Every one of them is dropped from the `css_class` of these buttons, of a `MultiField` (and its `label_class`), of a `Tab` and of an `Alert`, so a class of your own called `active` on any of them is not drawn either.
- `StrictButton` is a `<button>` of type `button` unless you give another `type=`. Its content may hold markup and context values; the values are escaped.
- `ButtonHolder` and `FormActions` hold buttons side by side in one container, wrapping on a narrow page. `ButtonHolder` accepts an id and classes; `FormActions` also keeps any other attributes.
- A button added to the form helper with `self.helper.add_input(Submit("save", "Save"))` is drawn after the fields, inside the form element, in a container of its own. It is the same element as the same button in a layout, with two limits that are django-crispy-forms' own: the value of a `Submit`, `Reset` or `Button` added this way is drawn as written and is not rendered as a template, and `template=` applies to a button in a layout only. A `StrictButton` added to the helper is drawn as it is in a layout. A `Hidden` added to the helper is drawn inside the form, outside the container of the buttons. With `form_tag` off, the buttons of a layout are still drawn.

Raw markup and hidden values go in a layout as they do in django-crispy-forms:

```python
from crispy_forms.layout import HTML, Hidden

Layout(
    "first_name",
    HTML("<p>Prepared for {{ user.username }}.</p>"),
    "last_name",
    Hidden("step", "details"),
)
```

- `HTML` is drawn where you put it, between fields or inside a `Fieldset`, `Column`, `ButtonHolder` or `FormActions`. Your markup is kept as written, and a context value in it, as in the example, is filled in with any markup in the value escaped.
- `Hidden` is an `<input type="hidden">` with the name and value you give, inside the form element. It carries no class and no id, so `css_id` and `css_class` do nothing on it. Pass `id=` or any other attribute as a keyword argument to add it.
