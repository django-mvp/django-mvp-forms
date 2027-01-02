"""Draw a form through every layout object and widget, with the plain settings.

Run as ``python -m tests.plain.draw`` with ``DJANGO_SETTINGS_MODULE`` set to
``tests.plain.settings``. It prints one JSON object: the templates drawn, the
modules loaded and, when drawing failed, the error.
"""

import json
import sys
import traceback


def build_forms():
    """Return a form whose layout holds every layout object, and two formsets."""
    from crispy_forms.bootstrap import (
        FieldWithButtons,
        PrependedAppendedText,
    )
    from crispy_forms.helper import FormHelper
    from crispy_forms.layout import (
        HTML,
        Button,
        ButtonHolder,
        Column,
        Div,
        Field,
        Hidden,
        Layout,
        MultiField,
        MultiWidgetField,
        Reset,
        Row,
        Submit,
    )
    from django import forms

    from mvp_forms import widgets
    from mvp_forms.fields import PartialDateField
    from mvp_forms.layout import (
        Accordion,
        AccordionGroup,
        Alert,
        Choice,
        Fieldset,
        FormActions,
        FormText,
        InlineCheckboxes,
        InlineField,
        InlineRadios,
        Join,
        Modal,
        StrictButton,
        Tab,
        TabHolder,
        ToolbarDropdown,
        ToolbarInline,
        UneditableField,
    )

    choices = [("a", "A"), ("b", "B"), ("c", "C")]
    stars = [("1", "1"), ("2", "2"), ("3", "3")]

    class AmountWidget(forms.MultiWidget):
        def __init__(self):
            super().__init__([forms.NumberInput, forms.Select(choices=choices)])

        def decompress(self, value):
            return value or [None, None]

    class AmountField(forms.MultiValueField):
        def __init__(self, **kwargs):
            fields = (forms.DecimalField(), forms.ChoiceField(choices=choices))
            super().__init__(fields, widget=AmountWidget, **kwargs)

        def compress(self, data_list):
            return data_list

    class EverythingForm(forms.Form):
        text = forms.CharField(help_text="Some help")
        notes = forms.CharField(widget=forms.Textarea, required=False)
        amount = forms.DecimalField(required=False)
        when = forms.DateField(widget=forms.SelectDateWidget, required=False)
        moment = forms.SplitDateTimeField(required=False)
        agree = forms.BooleanField(required=False)
        switch = forms.BooleanField(required=False)
        radios = forms.ChoiceField(choices=choices, widget=forms.RadioSelect)
        boxes = forms.MultipleChoiceField(
            choices=choices, widget=forms.CheckboxSelectMultiple
        )
        inline_radios = forms.ChoiceField(choices=choices, widget=forms.RadioSelect)
        inline_boxes = forms.MultipleChoiceField(
            choices=choices, widget=forms.CheckboxSelectMultiple, required=False
        )
        pick = forms.ChoiceField(choices=choices)
        rating = forms.ChoiceField(choices=stars, required=False)
        upload = forms.FileField(required=False)
        account = forms.CharField(required=False, initial="acc-1")
        first = forms.CharField(required=False)
        last = forms.CharField(required=False)
        handle = forms.CharField(required=False)
        status = forms.MultipleChoiceField(choices=choices, required=False)
        filters = forms.MultipleChoiceField(choices=choices, required=False)
        token = forms.CharField(widget=forms.HiddenInput, required=False)
        cards = forms.ChoiceField(choices=choices, widget=widgets.CardSelect)
        chips = forms.MultipleChoiceField(
            choices=choices, widget=widgets.ChipSelectMultiple, required=False
        )
        pills = forms.ChoiceField(choices=choices, widget=widgets.PillSelect)
        scale = forms.ChoiceField(choices=choices, widget=widgets.ScaleSelect)
        image = forms.ImageField(widget=widgets.ImageInput, required=False)
        partial = PartialDateField(required=False)
        partial_select = PartialDateField(
            widget=widgets.PartialDateSelect, required=False
        )
        point = forms.CharField(widget=widgets.PointInput, required=False)
        span = forms.CharField(widget=widgets.RangeInput, required=False)
        dates = forms.CharField(widget=widgets.DateRangeInput, required=False)
        counted = forms.CharField(
            max_length=40, widget=widgets.CharactersLeftInput, required=False
        )
        masked = forms.CharField(widget=widgets.PatternMaskInput("000"), required=False)
        tom = forms.ChoiceField(choices=choices, widget=widgets.TomSelect)
        quantity = AmountField(required=False)

        def clean(self):
            raise forms.ValidationError("The form as a whole is refused.")

    layout = Layout(
        Alert("Mind this"),
        FormText("About the form."),
        Fieldset(
            "Fieldset",
            Row(Column(Field("text")), Column("notes")),
            Div(PrependedAppendedText("amount", "$", ".00")),
            "when",
            MultiWidgetField("moment", attrs=({}, {})),
        ),
        MultiField("Multi", "agree"),
        Choice("switch", drawing="toggle"),
        "radios",
        "boxes",
        InlineRadios("inline_radios"),
        InlineCheckboxes("inline_boxes"),
        InlineField("pick"),
        Choice("rating", drawing="rating"),
        "upload",
        UneditableField("account"),
        Join("first", "last", HTML("@"), StrictButton("Go"), label="Name"),
        FieldWithButtons("handle", StrictButton("Go")),
        TabHolder(Tab("One", "cards"), Tab("Two", "chips")),
        Accordion(AccordionGroup("Pills", "pills"), AccordionGroup("Scale", "scale")),
        Modal("image", title="Image", css_id="image-modal"),
        "partial",
        "partial_select",
        "point",
        "span",
        "dates",
        "counted",
        "masked",
        "tom",
        "quantity",
        ToolbarInline("status"),
        ToolbarDropdown("filters"),
        Hidden("extra", "1"),
        HTML("<p>Written by hand</p>"),
        ButtonHolder(Button("other", "Other")),
        FormActions(Submit("save", "Save"), Reset("reset", "Reset")),
    )
    form = EverythingForm({"text": "", "radios": "x"})
    form.helper = FormHelper()
    form.helper.layout = layout
    plain = EverythingForm()

    class LineForm(forms.Form):
        name = forms.CharField()
        token = forms.CharField(widget=forms.HiddenInput, required=False)

    line_formset = forms.formset_factory(LineForm, extra=2)
    data = {"form-TOTAL_FORMS": "1", "form-INITIAL_FORMS": "0", "form-0-name": ""}
    table_helper = FormHelper()
    table_helper.template = "daisyui/table_inline_formset.html"
    return form, plain, line_formset(data), line_formset(), table_helper


def draw():
    """Draw every form and formset, and return the names of the templates used."""
    from django.template import Context, Template
    from django.test.signals import template_rendered
    from django.test.utils import setup_test_environment

    setup_test_environment()
    drawn = set()
    template_rendered.connect(
        lambda sender, template, **kwargs: drawn.add(template.name), weak=False
    )

    form, plain, formset, empty_formset, table_helper = build_forms()
    template = Template(
        "{% load crispy_forms_tags %}"
        "{% crispy form %}{{ plain|crispy }}{{ plain.text|as_crispy_field }}"
        "{{ plain|as_crispy_errors }}{% crispy formset %}{{ empty_formset|crispy }}"
        "{% crispy formset table_helper %}{{ formset|as_crispy_errors }}"
    )
    markup = template.render(
        Context(
            {
                "form": form,
                "plain": plain,
                "formset": formset,
                "empty_formset": empty_formset,
                "table_helper": table_helper,
            }
        )
    )
    return drawn, markup


def main():
    import django

    django.setup()
    result = {}
    try:
        drawn, markup = draw()
        result["templates"] = sorted(name for name in drawn if name)
        result["length"] = len(markup)
    except Exception:
        result["error"] = traceback.format_exc()
    result["modules"] = sorted(sys.modules)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
