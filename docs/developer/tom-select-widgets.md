# Tom Select widgets

A Django choice field whose options are known when the form is built can be drawn as a [Tom Select](https://tom-select.js.org/) control by naming a widget on it. The widget draws Django's own select, holding every choice of the field as an option, and a script the form's media names turns it into a searchable control in the browser. No view and no URL answer for the options, and no JavaScript of yours is needed. The widgets add nothing to validation, so a field cleans and validates exactly as it did.

This is the public surface:

- `mvp_forms.widgets.TomSelect`, for a field where a person picks one value
- `mvp_forms.widgets.TomSelectMultiple`, for a field where a person picks several values
- `mvp_forms.widgets.TimeZoneSelect`, a `TomSelect` that lists timezones under their regions, described under [django-timezone-field](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-timezone-field.md#django-timezone-field)
- the attribute `data-tom-select`, which holds the settings the script reads as JSON on the widget's `<select>`
- the attributes `data-none-text` and `data-count-text`, which hold the two words of a [counted control](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md#a-counted-control) on its `<select>`, and which the script copies to the box Tom Select builds to hold the chosen values
- the script `mvp_forms/tomselect.js` and the copy of Tom Select the package ships, which the widget names in its media with both stylesheets
- the event `mvp-forms:tomselect`, which the script sends from each select once its control has started, with the Tom Select instance in `event.detail.tomselect`

```python
from django import forms

from mvp_forms.widgets import TomSelect, TomSelectMultiple


class ArticleForm(forms.Form):
    topics = forms.MultipleChoiceField(
        choices=[("geology", "Geology"), ("volcanology", "Volcanology")],
        widget=TomSelectMultiple,
    )
    section = forms.ChoiceField(
        choices=[("", "No section"), ("earth", "Earth"), ("ice", "Ice")],
        required=False,
        widget=TomSelect,
    )
```

`TomSelectMultiple` works on every field Django draws with a multiple select: `MultipleChoiceField`, `TypedMultipleChoiceField` and `ModelMultipleChoiceField`. `TomSelect` works on every field Django draws with a single select: `ChoiceField`, `TypedChoiceField` and `ModelChoiceField`. Each field receives what the stock `SelectMultiple` or `Select` hands it. Choices written in groups are drawn as option groups, as Django draws them, and a subclass of either widget is drawn and started as its parent is. A `help_text`, an error and a label stay tied to the control, and a disabled field has a disabled control.

A control for a single value holds the choice a stock select would show as chosen. A required field with no empty choice starts out holding its first choice. An optional field needs an empty choice, which `ModelChoiceField` writes itself and a `ChoiceField` is given as `("", "No section")`. Tom Select leaves the empty choice out of its dropdown. A person returns the field to no value by focusing the control and pressing Backspace, and the form then submits an empty entry for it.

The pack draws the select as it draws any select, with the size, colour and variant stated for the form or the field and `select-error` on a field in error. The widget writes the attribute through `build_attrs`, so it is the same whether the form is drawn with `{{ form|crispy }}`, `{% crispy form %}`, `{{ field|as_crispy_field }}` or Django's own form rendering. The `attrs` you give the widget are kept. In Django's own rendering the classes come from you and not from the pack, so the control is in Tom Select's own look.

## Settings

These settings change the control. Each is a keyword-only argument of the widget, and a setting you do not state is not written, so Tom Select's own default applies.

| Argument | Widget | What it does |
| --- | --- | --- |
| `placeholder` | both | Text shown while the control holds no value. |
| `clear_button` | both | `True` adds a button that empties the control. |
| `open_list` | both | `True` keeps the list of options open under the search box, as [A list that stays open](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md#a-list-that-stays-open) describes. `"fill"` makes it take the room its container leaves. |
| `remove_button` | `TomSelectMultiple` | `True` adds a button to each chosen value that removes that value alone. |
| `max_items` | `TomSelectMultiple` | The largest number of values that can be chosen, a whole number above zero. |
| `counted` | `TomSelectMultiple` | `True` shows how many values are chosen in place of the values, as [A counted control](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md#a-counted-control) describes. |
| `none_text` | `TomSelectMultiple` | What a counted control shows while it holds no value. `"Nothing selected"` unless stated. |
| `count_text` | `TomSelectMultiple` | What a counted control shows after the number of values it holds. `"selected"` unless stated. |

```python
from django import forms
from django.utils.translation import gettext_lazy as _

from mvp_forms.widgets import TomSelect, TomSelectMultiple


class ArticleForm(forms.Form):
    topics = forms.MultipleChoiceField(
        choices=[("geology", "Geology"), ("volcanology", "Volcanology")],
        widget=TomSelectMultiple(
            placeholder=_("Pick up to three topics"),
            clear_button=True,
            remove_button=True,
            max_items=3,
        ),
    )
    section = forms.ChoiceField(
        choices=[("", "No section"), ("earth", "Earth"), ("ice", "Ice")],
        required=False,
        widget=TomSelect(placeholder=_("Pick a section"), clear_button=True),
    )
```

The settings arrive in `data-tom-select` under Tom Select's own names. The example above writes `placeholder` and `maxItems` for the first field, and a `plugins` list holding `clear_button` and `remove_button`. A lazy translation is accepted as a placeholder and is turned into text when the form is drawn, so it is in the language of the request. The settings are the same whichever way the form is drawn, and in the empty form of a formset.

A widget refuses a setting that cannot be right when the form class is defined, so the mistake shows at import and not on a page. A `ValueError` names the argument for a placeholder, a `none_text` or a `count_text` that is not text or is empty, for `clear_button`, `remove_button` or `counted` that is not `True` or `False`, and for a `max_items` that is a boolean, is not a whole number or is below one. It also names `none_text` or `count_text` given to a widget that is not counted, and `remove_button` on a counted widget, whose values are not shown. `TomSelect` has none of the settings only `TomSelectMultiple` has, and given one it raises `TypeError`.

Tom Select does not search a single control by typing while it holds a value, so a person clears it or clicks an option, and the clear button makes that visible. `max_items=1` makes Tom Select draw the control as a single one while the form still receives a list. The two buttons are Tom Select plugins, which the copy of Tom Select the package ships carries, as [What to load](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/tom-select-widgets.md#what-to-load-for-the-tom-select-widgets) says.

## A counted control

`counted=True` draws a multiple control that shows how many values it holds, such as "3 selected", in place of a tag for each. Each option in the dropdown has a tick beside it once it is chosen, and the search box sits at the top of the dropdown rather than in the control. It suits a list where the values chosen matter less than finding and ticking them, and where tags would push the form about as they are added.

```python
from django import forms
from django.utils.translation import gettext_lazy as _

from mvp_forms.widgets import TomSelectMultiple


class FieldworkForm(forms.Form):
    countries = forms.MultipleChoiceField(
        choices=[("de", "Germany"), ("fr", "France"), ("it", "Italy")],
        widget=TomSelectMultiple(
            counted=True,
            placeholder=_("Search"),
            clear_button=True,
            none_text=_("No country"),
            count_text=_("countries"),
        ),
    )
```

The setting turns on two of Tom Select's plugins, `checkbox_options` and `dropdown_input`, so `plugins` holds them after any button. The control shows `none_text` while it holds no value, and the number of values followed by `count_text` once it holds one. Both words are translated by default, and a lazy translation stated for either is turned into text when the form is drawn. The widget writes them on the select as `data-none-text` and `data-count-text`, the script copies them to the box Tom Select builds, and `mvp_forms/tomselect.css` draws the count from them, so a page without the stylesheet shows the tags as any multiple control does. A placeholder is shown in the search box.

Each chosen value stays in the control, out of sight, so a screen reader is still told each one by name. Backspace in an empty search box removes the value chosen last, as it does in every Tom Select control.

In a form that draws no labels, such as a row of filters above a list, a counted control would read only "2 selected". The pack draws the field's label inside its frame, so it reads "Category" and then "2 selected", in every state. Pressing the label opens the control, and the control is named by the label. A single control and a stock select are drawn the same way: see `form_show_labels` under [Template pack `daisyui`](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/template-pack.md#template-pack-daisyui).

## A list that stays open

For a long list that people browse as much as they search, `open_list=True` keeps the list of options shown directly under the search box. Picking an option, or leaving the box, empties the search and shows the whole list again, and the list never takes focus as the page loads. The list is drawn as an input is drawn, with the input's border, corners and inset shadow, and in the error colour on a field in error. The widget writes the attribute `data-open-list` on the select, and the script and `mvp_forms/tomselect.css` do the rest, so the page writes nothing. A select you mark `data-open-list` through `attrs` is drawn the same way.

The list is `14rem` high. Set `--open-list-height` to any length with a class or a `style` on the form or any element around the field, not on the select, since the list sits beside it. `open_list="fill"` makes the list take the height its container leaves, never less than `--open-list-height`, which then defaults to `8rem`: give the element around the form a height.

```python
organisation = forms.ChoiceField(
    choices=ORGANISATIONS,
    widget=TomSelect(placeholder="Search organisations", open_list=True),
)
```

## Groups and unavailable options

Write choices in groups as Django does, with a heading and a list of options as each pair. The control lists each option under its heading, in the order you wrote, and an option written outside every group is listed with no heading. The widget draws Django's own `<optgroup>` elements and Tom Select reads the headings from them, so there is nothing to set.

No argument of the widget marks an option unavailable. A subclass does it the way it is done for a stock select, by overriding `create_option` and giving the option the `disabled` attribute. Tom Select lists such an option and does not let a person choose it.

```python
from django import forms

from mvp_forms.widgets import TomSelectMultiple


class ClosedOfficeSelectMultiple(TomSelectMultiple):
    closed = "lyon"

    def create_option(self, name, value, *args, **kwargs):
        option = super().create_option(name, value, *args, **kwargs)
        if value == self.closed:
            option["attrs"]["disabled"] = True
        return option


class OfficesForm(forms.Form):
    offices = forms.MultipleChoiceField(
        choices=[
            ("Germany", [("berlin", "Berlin"), ("hamburg", "Hamburg")]),
            ("France", [("paris", "Paris"), ("lyon", "Lyon")]),
            ("remote", "Remote"),
        ],
        widget=ClosedOfficeSelectMultiple,
    )
```

The same override works on `TomSelect`. The attribute is for the browser. The field still checks a posted value against its choices and does not look at the attribute, as it does for a stock select, so a value that must never be accepted is refused in the field's `clean`.

## What to load for the Tom Select widgets

The form's media brings everything a control needs: a copy of [Tom Select](https://tom-select.js.org/) 2.7.0 that the package ships, Tom Select's own stylesheet, the pack's stylesheet `mvp_forms/tomselect.css`, and the script that starts each control. A page that renders the form's media needs nothing else, and a django-mvp page renders it for every form it draws.

```django
{{ form.media }}
```

The widget's media names these files, in this order:

| Kind | File |
|---|---|
| Stylesheet | `mvp_forms/vendor/tom-select/tom-select.min.css` |
| Stylesheet | `mvp_forms/tomselect.css` |
| Script | `mvp_forms/vendor/tom-select/tom-select.complete.min.js` |
| Script | `mvp_forms/tomselect.js` |

- The copy is Tom Select's complete build, which registers every plugin the widgets can name. Its licence, the Apache License 2.0, is beside it in `mvp_forms/vendor/tom-select/`. Tom Select is a static file inside the package, not a dependency to install.
- The copy runs only on a page that has no Tom Select yet. A page that loads its own Tom Select before the form's media keeps it, and the widgets' controls are started with it. That copy must be a complete build, or one that registers the plugins the widgets name.
- A page that also draws a django-tomselect field loads Tom Select twice and nothing breaks. django-tomselect's script carries its own copy, with plugins of its own. When its script comes first, the package's copy does not run and django-tomselect's is kept. When it comes after, it replaces the package's copy before any control has started. Either way both kinds of control start, and one stylesheet draws both.
- `{% crispy form %}` writes the form's media inside the form. `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write none, so render `{{ form.media }}` in the page template.
- The script waits until the page has been parsed before it starts the controls, which is after every classic and deferred script has run, and starts them with whichever Tom Select the page holds by then. A Tom Select the page loads later than that, with `async` for example, is not used, and with none by the time the page has loaded the script writes one warning to the browser's console and leaves each select as a stock select. That is what a page with an AMD loader, such as RequireJS, gets, because the loader takes the copy of Tom Select the package ships.
- The script is a file and the widget writes no inline script and no inline handler. A page whose Content Security Policy allows scripts from its own origin, and forbids inline script, starts every control.
- A project that uses none of these widgets never loads any of these files. The pack's own templates link a script only after a modal, an alert with its dismiss button and a toolbar dropdown.

A page that renders the script and not Tom Select, by loading `{% static 'mvp_forms/controls.js' %}` and `{% static 'mvp_forms/tomselect.js' %}` alone, draws every select as a stock select. Nothing is started, no error is raised in the browser, and the form submits.

## What the Tom Select script does

The script starts a control on each `select[data-tom-select]` on the page once the page has been parsed. It starts nothing on a select that lacks the attribute, so a stock select and a select drawn by django-tomselect's widgets are left alone. A page that includes the script more than once still starts one control on each select.

It then asks `mvp_forms/controls.js`, which watches the document, for each select that is added afterwards. A select that your own script inserts, a node that holds one, a row added to a formset and a form that a library swaps into the page all get their control with no script of yours, and so does a select in a `Modal`, which is started before the dialog is opened. Each select has one control. A select moved within the page keeps the control it has, and the elements Tom Select adds as it starts a control are not mistaken for new selects. A select inside a `<template>` is inert and is not started until a copy of it is inserted into the page. A select that htmx swaps in, including the page a boosted link brings, is started once the swap has settled, because until then htmx can give it the classes of a select with the same `id` on the page being left.

It destroys the control of a select that leaves the page, alone or inside an element that is removed, as a form swapped out by htmx is. Tom Select keeps listeners on the document and the window for each control until it is destroyed, so a page that swaps forms in and out would otherwise keep the listeners of every control it had shown. The script looks once each batch of changes has been made, so a select moved within the page is back in it by then and keeps its control. A select that is put back after it was removed gets a new control.

The attribute holds a JSON object, and a widget that states no setting writes `{}`. The script reads four names from it and hands them to Tom Select: `placeholder`, `maxItems`, `plugins` and `lockOptgroupOrder`, and it turns `render.option` and `render.item`, which a widget writes as templates, into functions that put each value of an option in escaped. Those templates are written with double-quoted attributes and with no `</`, because a value is escaped for text and for a double-quoted attribute only. It also hands Tom Select `maxOptions: null`, so that every option of the field can be found by typing however many there are. Nothing else in the attribute is passed on. A plugin named in `plugins` has to be in the Tom Select the page holds. The copy the package ships, Tom Select's complete build, and django-tomselect's script carry `clear_button`, `remove_button`, `checkbox_options` and `dropdown_input`, and Tom Select's base build does not. The script also copies `data-none-text` and `data-count-text`, where the select has them, to the box that holds the chosen values.

Tom Select moves the label's `for` to the control's own input, and the script copies the select's `aria-describedby` to that input, so the label, the help text and the errors name the element that takes focus. A select that Tom Select refuses is left as it is, the error is reported in the browser's console, and the script goes on to the next select.

The label of an option is shown as text, in the dropdown and once chosen, and is never read as markup.

## In a formset

A formset's empty form drawn into the page is itself a select the script starts, and a row copied from a row whose control has started carries Tom Select's wrapper with it. Keep the empty form in a `<template>` element and add a row from it, never by copying a started row. The script starts a control on each select of a row you add, whichever script adds the row, so long as you replace `__prefix__` in the row's markup with the form count before you insert it.

```django
<div id="lines">
  {{ formset.management_form }}
  {% for form in formset %}{{ form.as_div }}{% endfor %}
</div>
<template id="line-template">{{ formset.empty_form.as_div }}</template>
<button type="button" id="add-line">Add a line</button>
<script>
  document.getElementById("add-line").addEventListener("click", function () {
    const total = document.getElementById("id_{{ formset.prefix }}-TOTAL_FORMS");
    const markup = document.getElementById("line-template").innerHTML;
    document
      .getElementById("lines")
      .insertAdjacentHTML("beforeend", markup.replaceAll("__prefix__", total.value));
    total.value = Number(total.value) + 1;
  });
</script>
```

The row's select is submitted under the name of its row, and the control has the field's options and the settings its widget was given.

## The event

A Tom Select setting the widgets do not carry, or one that is a JavaScript function, is set in a few lines of your own script. The script sends the event `mvp-forms:tomselect` from each select once its control has started. The event bubbles, so a listener on the document hears every select, including one added after the page loaded, and `event.detail.tomselect` is the [Tom Select instance](https://tom-select.js.org/docs/api/). Call a method on it and the control changes.

```js
document.addEventListener("mvp-forms:tomselect", (event) => {
  if (event.target.id !== "id_topics") return;
  event.detail.tomselect.setValue(["geology"]);
});
```

The event is sent once for each select, and never for a select Tom Select refused. Register the listener while the page loads, in a script that comes before or after the form's media, and it hears the controls that are already on the page. A listener registered later hears only the controls started after it, and a control already started is reached through its select: `document.getElementById("id_topics").tomselect`. Where the page's Content Security Policy forbids inline script, the listener goes in a file or carries a nonce, like any other script.

## Which lists the widgets suit

Every option of the field is written into the page each time the form is drawn. The widgets suit a list short enough to send with the page: the days a shop opens, the topics of an article, the members of a small team. A `ModelMultipleChoiceField` over a large table writes every row, and nothing stops it. For a long list, use [django-tomselect](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-tomselect.md#django-tomselect), whose controls fetch their options from a view as a person types.

## What the Tom Select widgets do not support

- Adding a value that is not among the field's choices. The field would reject it.
- Options loaded from a view. That is django-tomselect's.
- A Tom Select setting other than `placeholder`, `maxItems`, `plugins`, `lockOptgroupOrder` and `render`, including every setting that is a JavaScript function. The event `mvp-forms:tomselect` is the way to reach those.
