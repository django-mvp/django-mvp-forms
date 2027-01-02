"""The forms the suite draws."""

import datetime

from controlled_vocabularies.forms import (
    ConceptChoiceField,
    ConceptsByVocabularyField,
    MultiConceptChoiceField,
)
from crispy_forms.bootstrap import Alert, Modal
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Field, Layout, Submit
from django import forms
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import ValidationError
from django.forms import (
    BaseFormSet,
    formset_factory,
    inlineformset_factory,
    modelformset_factory,
    widgets,
)
from django.utils.safestring import mark_safe
from django_countries.fields import CountryField
from django_countries.widgets import CountrySelectWidget
from django_tomselect.app_settings import (
    PluginClearButton,
    PluginRemoveButton,
    TomSelectConfig,
)
from django_tomselect.forms import (
    TomSelectChoiceField,
    TomSelectModelChoiceField,
    TomSelectModelMultipleChoiceField,
    TomSelectMultipleChoiceField,
)
from quantityfield.fields import QuantityFormField
from timezone_field import TimeZoneFormField

from mvp_forms.countries import CountrySelect, CountrySelectMultiple
from mvp_forms.fields import PartialDateField
from mvp_forms.layout import (
    Accordion,
    AccordionGroup,
    Fieldset,
    Join,
    Tab,
    TabHolder,
    ToolbarDropdown,
)
from mvp_forms.widgets import (
    CardSelect,
    CardSelectMultiple,
    CharactersLeftInput,
    CharactersLeftTextarea,
    ChipSelect,
    ChipSelectMultiple,
    DateRangeInput,
    DateTimeRangeInput,
    DynamicMaskInput,
    EnumBlock,
    ImageInput,
    NumberMaskInput,
    PartialDateInput,
    PartialDateMaskInput,
    PartialDateSelect,
    PatternBlock,
    PatternMaskInput,
    PillSelect,
    PillSelectMultiple,
    RangeBlock,
    RangeInput,
    RegexMaskInput,
    ScaleSelect,
    TimeZoneSelect,
    TomSelect,
    TomSelectMultiple,
)


class TextInputsForm(forms.Form):
    text = forms.CharField()
    email = forms.EmailField()
    url = forms.URLField(assume_scheme="https")
    number = forms.IntegerField()
    password = forms.CharField(widget=forms.PasswordInput)
    date = forms.DateField()
    time = forms.TimeField()
    date_time = forms.DateTimeField()
    search = forms.CharField(widget=forms.SearchInput)
    tel = forms.CharField(widget=forms.TelInput)
    color = forms.CharField(widget=forms.ColorInput)
    message = forms.CharField(widget=forms.Textarea)


class DeveloperAttrsForm(forms.Form):
    name = forms.CharField(
        widget=forms.TextInput(attrs={"class": "wide", "placeholder": "Your name"})
    )
    born = forms.DateField(widget=forms.TextInput(attrs={"type": "date"}))
    notes = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}))


class SecretForm(forms.Form):
    hidden = forms.CharField(widget=forms.PasswordInput)
    shown = forms.CharField(widget=forms.PasswordInput(render_value=True))


class TextInputsWithLayoutForm(TextInputsForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)


class UncoveredInput(widgets.Input):
    input_type = "text"


class UncoveredWidgetsForm(forms.Form):
    first = forms.CharField(help_text="First help")
    choice = forms.ChoiceField(
        choices=[("a", "A")], widget=UncoveredInput, help_text="Choice help"
    )
    agree = forms.BooleanField(widget=UncoveredInput, help_text="Agree help")
    upload = forms.FileField(widget=UncoveredInput, help_text="Upload help")
    last = forms.CharField(help_text="Last help")


class NoFieldsForm(forms.Form):
    pass


class FormWideErrorsForm(forms.Form):
    name = forms.CharField(required=False)

    def clean(self):
        raise ValidationError(
            [
                ValidationError("The first failure", code="first"),
                ValidationError("The second failure", code="second"),
            ]
        )


class FormWideMarkupForm(forms.Form):
    name = forms.CharField(required=False)

    def clean(self):
        raise ValidationError("<script>alert(1)</script>", code="markup")


class HelpedForm(forms.Form):
    helped = forms.CharField(help_text="Some help")
    bare = forms.CharField()
    optional = forms.CharField(required=False)


class UploadForm(forms.Form):
    upload = forms.FileField(required=False)


class MediaWidget(forms.TextInput):
    class Media:
        js = ["tests/media.js"]


class MediaForm(forms.Form):
    name = forms.CharField(widget=MediaWidget)


class DeveloperLabelledForm(forms.Form):
    name = forms.CharField(widget=forms.TextInput(attrs={"aria-label": "Mine"}))


class FieldAndFormWideErrorsForm(HelpedForm):
    def clean(self):
        raise ValidationError("It failed as a whole", code="whole")


FRUIT = [("a", "Apple"), ("b", "Banana")]
GROUPED = [("Fruit", FRUIT), ("Vegetable", [("c", "Carrot")]), ("d", "Dill")]


class SelectsForm(forms.Form):
    choice = forms.ChoiceField(choices=FRUIT, help_text="Pick one")
    many = forms.MultipleChoiceField(choices=FRUIT)
    maybe = forms.NullBooleanField()
    grouped = forms.ChoiceField(choices=GROUPED)


class SelectEdgesForm(forms.Form):
    empty = forms.ChoiceField(choices=[], required=False)
    marked = forms.ChoiceField(
        choices=[("<b>", "<b>Bold</b>"), ("x", "Tom & Jerry")], required=False
    )
    marked_groups = forms.ChoiceField(
        choices=[("<i>Group</i>", [("y", "Yes")])], required=False
    )
    styled = forms.ChoiceField(
        choices=FRUIT,
        widget=forms.Select(attrs={"class": "mine", "data-role": "picker"}),
    )


class OwnTemplateDateWidget(forms.SelectDateWidget):
    template_name = "django/forms/widgets/multiwidget.html"


class DateSelectsForm(forms.Form):
    born = forms.DateField(
        widget=forms.SelectDateWidget(years=[2020, 2021]), help_text="Date of birth"
    )
    plain = forms.DateField(
        widget=forms.SelectDateWidget(years=[2020, 2021]), required=False
    )
    own = forms.DateField(
        widget=OwnTemplateDateWidget(years=[2020, 2021]), required=False
    )


class LabelledDateForm(forms.Form):
    born = forms.DateField(
        widget=forms.SelectDateWidget(years=[2020, 2021], attrs={"aria-label": "Mine"})
    )


class CheckboxForm(forms.Form):
    agree = forms.BooleanField(help_text="Read the terms first")
    news = forms.BooleanField(required=False)
    styled = forms.BooleanField(
        required=False, widget=forms.CheckboxInput(attrs={"class": "mine"})
    )


class SecondOptionDisabled:
    def create_option(self, name, value, *args, **kwargs):
        option = super().create_option(name, value, *args, **kwargs)
        if value == "b":
            option["attrs"]["disabled"] = True
        return option


class DisablingRadio(SecondOptionDisabled, forms.RadioSelect):
    pass


class DisablingCheckboxes(SecondOptionDisabled, forms.CheckboxSelectMultiple):
    pass


class OwnTemplateRadio(forms.RadioSelect):
    template_name = "django/forms/widgets/multiple_input.html"


class OwnOptionTemplateRadio(forms.RadioSelect):
    option_template_name = "django/forms/widgets/checkbox_option.html"


class OwnTemplateCheckboxes(forms.CheckboxSelectMultiple):
    template_name = "django/forms/widgets/multiple_input.html"


class OwnOptionTemplateCheckboxes(forms.CheckboxSelectMultiple):
    option_template_name = "django/forms/widgets/radio_option.html"


MARKED = [("<b>", "<b>Bold</b>"), ("x", "Tom & Jerry")]
MARKED_GROUPS = [("<i>Group</i>", [("y", "Yes")])]


class RadioGroupsForm(forms.Form):
    choice = forms.ChoiceField(
        choices=FRUIT, widget=forms.RadioSelect, help_text="Pick one"
    )
    grouped = forms.ChoiceField(
        choices=GROUPED, widget=forms.RadioSelect, required=False
    )
    empty = forms.ChoiceField(choices=[], widget=forms.RadioSelect, required=False)
    marked = forms.ChoiceField(choices=MARKED, widget=forms.RadioSelect, required=False)
    marked_groups = forms.ChoiceField(
        choices=MARKED_GROUPS, widget=forms.RadioSelect, required=False
    )
    locked = forms.ChoiceField(choices=FRUIT, widget=DisablingRadio, required=False)
    own = forms.ChoiceField(choices=FRUIT, widget=OwnTemplateRadio, required=False)
    own_option = forms.ChoiceField(
        choices=FRUIT, widget=OwnOptionTemplateRadio, required=False
    )


class CheckboxGroupsForm(forms.Form):
    choice = forms.MultipleChoiceField(
        choices=FRUIT, widget=forms.CheckboxSelectMultiple, help_text="Pick any"
    )
    grouped = forms.MultipleChoiceField(
        choices=GROUPED, widget=forms.CheckboxSelectMultiple, required=False
    )
    empty = forms.MultipleChoiceField(
        choices=[], widget=forms.CheckboxSelectMultiple, required=False
    )
    marked = forms.MultipleChoiceField(
        choices=MARKED, widget=forms.CheckboxSelectMultiple, required=False
    )
    marked_groups = forms.MultipleChoiceField(
        choices=MARKED_GROUPS, widget=forms.CheckboxSelectMultiple, required=False
    )
    locked = forms.MultipleChoiceField(
        choices=FRUIT, widget=DisablingCheckboxes, required=False
    )
    own = forms.MultipleChoiceField(
        choices=FRUIT, widget=OwnTemplateCheckboxes, required=False
    )
    own_option = forms.MultipleChoiceField(
        choices=FRUIT, widget=OwnOptionTemplateCheckboxes, required=False
    )


class HeldFile:
    def __init__(self, name):
        self.name = name
        self.url = f"/media/{name}"

    def __str__(self):
        return self.name

    def __bool__(self):
        return True


class SeveralFilesInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class OwnTemplateFileInput(forms.ClearableFileInput):
    template_name = "django/forms/widgets/file.html"


class FilesForm(forms.Form):
    plain = forms.FileField(widget=forms.FileInput, required=False, help_text="Plain")
    empty = forms.FileField(required=False, help_text="Nothing held")
    optional = forms.FileField(
        required=False, initial=HeldFile("report.pdf"), help_text="Optional"
    )
    needed = forms.FileField(initial=HeldFile("contract.pdf"))
    marked = forms.FileField(required=False, initial=HeldFile("<b>x</b>&.pdf"))
    several = forms.FileField(widget=SeveralFilesInput, required=False)
    own = forms.FileField(widget=OwnTemplateFileInput, required=False)
    locked = forms.FileField(
        required=False,
        initial=HeldFile("locked.pdf"),
        widget=forms.ClearableFileInput(attrs={"disabled": True}),
    )


class ImagesForm(forms.Form):
    photo = forms.ImageField(
        label="Profile photo",
        required=False,
        initial=HeldFile("ada.jpg"),
        widget=ImageInput,
    )
    badge = forms.ImageField(label="Badge", required=False, widget=ImageInput)
    picked = forms.ImageField(
        label="Logo",
        required=False,
        initial=HeldFile("logo.png"),
        widget=ImageInput(show_input=False),
    )
    marked = forms.ImageField(
        label=mark_safe("<b>Bold</b> & plain"),
        required=False,
        widget=ImageInput,
    )
    shaped = forms.ImageField(
        label="Banner",
        required=False,
        initial=HeldFile("banner.jpg"),
        widget=ImageInput(
            aspect_ratio=3, mask="squircle", horizontal=True, show_file_name=True
        ),
    )


# A stored image the browser tests' pages can show without a server to fetch it
# from: four red pixels.
STORED_IMAGE = (
    "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAQAAAAECAIAAAAmkwkpAAAAFElEQVR4"
    "nGM8oaHBAANMDEgANwcAOFQBICTvemsAAAAASUVORK5CYII="
)


class StoredImage(HeldFile):
    def __init__(self, name, url=STORED_IMAGE):
        super().__init__(name)
        self.url = url


class ImagePageForm(forms.Form):
    photo = forms.ImageField(
        label="Photo",
        required=False,
        initial=StoredImage("photo.png"),
        widget=ImageInput,
    )
    empty = forms.ImageField(label="Empty", required=False, widget=ImageInput)
    picked = forms.ImageField(
        label="Picked",
        required=False,
        initial=StoredImage("picked.png"),
        widget=ImageInput(show_input=False),
    )
    lost = forms.ImageField(
        label="Lost",
        required=False,
        initial=StoredImage("lost.png", url="/static/tests/no-such-image.png"),
        widget=ImageInput,
    )


def refuse_hidden(value):
    raise ValidationError(
        "<b>Refused</b> %(value)s", code="refused", params={"value": value}
    )


class HiddenInputsForm(forms.Form):
    token = forms.CharField(widget=forms.HiddenInput, initial="abc")
    ids = forms.MultipleChoiceField(
        choices=[("1", "One"), ("2", "Two")],
        widget=forms.MultipleHiddenInput,
        initial=["1", "2"],
    )
    name = forms.CharField(help_text="Visible help")


class HiddenOnlyForm(forms.Form):
    token = forms.CharField(widget=forms.HiddenInput, initial="abc")


class HiddenErrorForm(HiddenInputsForm):
    token = forms.CharField(widget=forms.HiddenInput, validators=[refuse_hidden])


class HiddenAndFormWideErrorsForm(HiddenErrorForm):
    def clean(self):
        raise ValidationError("It failed as a whole", code="whole")


class DisabledHiddenForm(forms.Form):
    token = forms.CharField(widget=forms.HiddenInput, initial="abc", disabled=True)


class SplitHiddenForm(forms.Form):
    moment = forms.SplitDateTimeField(
        widget=forms.SplitHiddenDateTimeWidget,
        initial=datetime.datetime(2026, 10, 3, 12, 30),
    )


class DisabledInputsForm(forms.Form):
    text = forms.CharField(initial="Ada", disabled=True)
    number = forms.IntegerField(initial=42, disabled=True)
    date = forms.DateField(initial=datetime.date(2026, 10, 3), disabled=True)
    message = forms.CharField(
        widget=forms.Textarea, initial="Hello there", disabled=True
    )
    choice = forms.ChoiceField(choices=FRUIT, initial="b", disabled=True)
    agree = forms.BooleanField(initial=True, disabled=True)
    upload = forms.FileField(
        required=False, initial=HeldFile("kept.pdf"), disabled=True
    )
    radios = forms.ChoiceField(
        choices=FRUIT, widget=forms.RadioSelect, initial="b", disabled=True
    )
    boxes = forms.MultipleChoiceField(
        choices=FRUIT,
        widget=forms.CheckboxSelectMultiple,
        initial=["a", "b"],
        disabled=True,
    )
    secret = forms.CharField(
        widget=forms.PasswordInput, initial="hunter2", disabled=True
    )


class ReadOnlyInputsForm(forms.Form):
    text = forms.CharField(
        initial="Ada", widget=forms.TextInput(attrs={"readonly": True})
    )
    message = forms.CharField(
        initial="Hello there", widget=forms.Textarea(attrs={"readonly": True})
    )
    choice = forms.ChoiceField(
        choices=FRUIT, initial="b", widget=forms.Select(attrs={"readonly": True})
    )
    agree = forms.BooleanField(
        initial=True, widget=forms.CheckboxInput(attrs={"readonly": True})
    )
    upload = forms.FileField(
        required=False, widget=forms.FileInput(attrs={"readonly": True})
    )


class DisabledAndReadOnlyForm(forms.Form):
    text = forms.CharField(
        initial="Ada", widget=forms.TextInput(attrs={"readonly": True}), disabled=True
    )


class StructureForm(forms.Form):
    first = forms.CharField()
    second = forms.CharField()
    third = forms.CharField()
    fourth = forms.CharField()

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class ToolbarForm(forms.Form):
    status = forms.ChoiceField(
        choices=[("", "Any"), ("draft", "Draft"), ("published", "Published")],
        required=False,
    )
    category = forms.MultipleChoiceField(
        choices=[("boreholes", "Boreholes"), ("mines", "Mines"), ("wells", "Wells")],
        required=False,
    )
    period = forms.SplitDateTimeField(required=False)
    depth = forms.IntegerField(required=False, max_value=100)
    verified = forms.BooleanField(required=False)

    def __init__(self, *args, layout=(), show_labels=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        self.helper.layout = Layout(*layout)


class ToolbarInlineForm(ToolbarForm):
    name = forms.CharField(required=False, help_text="Part of the site's name")
    depth = forms.IntegerField(required=False, max_value=100, help_text="In metres")


class StructureWideErrorForm(StructureForm):
    def clean(self):
        raise ValidationError("It failed as a whole", code="whole")


class StructureHiddenForm(StructureForm):
    token = forms.CharField(widget=forms.HiddenInput)


class ButtonedForm(forms.Form):
    first = forms.CharField()
    second = forms.CharField()

    def __init__(self, *args, buttons=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        for button in buttons:
            self.helper.add_input(button)


class DocumentedExamplesForm(forms.Form):
    form_field = forms.CharField()
    form_field_1 = forms.CharField()
    form_field_2 = forms.CharField()
    form_field_3 = forms.CharField()
    form_field_split = forms.SplitDateTimeField()

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class DecoratedFieldsForm(forms.Form):
    amount = forms.CharField(label="Amount", help_text="In whole units")
    other = forms.CharField(label="Other", required=False)
    country = forms.ChoiceField(choices=FRUIT, label="Fruit")
    agree = forms.BooleanField()
    pick = forms.ChoiceField(choices=FRUIT, widget=forms.RadioSelect)
    born = forms.DateField(widget=forms.SelectDateWidget)
    notes = forms.CharField(widget=forms.Textarea)
    upload = forms.FileField()
    token = forms.CharField(widget=forms.HiddenInput)

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class UneditableFieldsForm(forms.Form):
    account = forms.CharField(
        label="Account", initial="AC-1001", help_text="Issued once"
    )
    empty = forms.CharField(required=False)
    markup = forms.CharField(initial='<b onclick="x()">&amp;</b>')
    country = forms.ChoiceField(choices=FRUIT, initial="b")
    agree = forms.BooleanField(initial=True)
    pick = forms.ChoiceField(choices=FRUIT, widget=forms.RadioSelect, initial="b")
    boxes = forms.MultipleChoiceField(
        choices=FRUIT, widget=forms.CheckboxSelectMultiple, initial=["a"]
    )
    notes = forms.CharField(widget=forms.Textarea, initial="Hello")
    locked = forms.CharField(initial="Ada", disabled=True)
    kept = forms.CharField(initial="Kept")

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class InlineFieldsForm(forms.Form):
    name = forms.CharField(label="Your name", help_text="As on your card")
    own = forms.CharField(
        label="Own", widget=forms.TextInput(attrs={"placeholder": "Mine"})
    )
    named = forms.CharField(
        label="Named", widget=forms.TextInput(attrs={"aria-label": "Mine"})
    )
    marked = forms.CharField(label=mark_safe("<b>Marked</b> &amp; bold"))
    note = forms.CharField(label="Note", widget=forms.Textarea)
    country = forms.ChoiceField(choices=FRUIT, label="Fruit")
    agree = forms.BooleanField(label="I agree")
    pick = forms.ChoiceField(choices=FRUIT, widget=forms.RadioSelect, label="Pick")
    plain = forms.CharField(label="Plain")
    unlabelled = forms.CharField(label="", required=False)
    token = forms.CharField(widget=forms.HiddenInput)

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class PhoneWidget(forms.MultiWidget):
    def __init__(self, attrs=None):
        parts = (forms.TextInput, forms.TextInput, forms.TextInput)
        super().__init__(parts, attrs)

    def decompress(self, value):
        return value.split("-") if value else [None, None, None]


class PhoneField(forms.MultiValueField):
    widget = PhoneWidget

    def __init__(self, **kwargs):
        parts = (forms.CharField(), forms.CharField(), forms.CharField())
        super().__init__(parts, **kwargs)

    def compress(self, data_list):
        return "-".join(data_list)


def refuse_moment(value):
    raise ValidationError("Not that moment", code="moment")


class MultiWidgetsForm(forms.Form):
    moment = forms.SplitDateTimeField(label="Starts", help_text="Local time")
    ends = forms.SplitDateTimeField(label="Ends", required=False)
    phone = PhoneField(label="Phone")
    name = forms.CharField(label="Name")
    token = forms.CharField(widget=forms.HiddenInput, required=False)

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class AmountWidget(forms.MultiWidget):
    """A number and a unit on Django's own multi-widget template."""

    def __init__(self, attrs=None, parts=None):
        parts = parts or (forms.NumberInput, forms.Select(choices=[("kg", "kg")]))
        super().__init__(parts, attrs)

    def decompress(self, value):
        return value.split(" ") if value else [None, None]


class AmountField(forms.MultiValueField):
    widget = AmountWidget

    def __init__(self, **kwargs):
        super().__init__((forms.CharField(), forms.CharField()), **kwargs)

    def compress(self, data_list):
        return " ".join(data_list)


class AmountsForm(forms.Form):
    amount = AmountField(label="Amount")

    def __init__(self, *args, parts=None, **kwargs):
        super().__init__(*args, **kwargs)
        if parts:
            self.fields["amount"].widget = AmountWidget(parts=parts)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class RefusedMomentForm(MultiWidgetsForm):
    moment = forms.SplitDateTimeField(
        label="Starts", help_text="Local time", validators=[refuse_moment]
    )


class InlineRadiosForm(RadioGroupsForm):
    text = forms.CharField(required=False)
    fixed = forms.ChoiceField(
        choices=FRUIT, widget=forms.RadioSelect, disabled=True, initial="a"
    )

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class InlineCheckboxesForm(CheckboxGroupsForm):
    text = forms.CharField(required=False)
    fixed = forms.MultipleChoiceField(
        choices=FRUIT,
        widget=forms.CheckboxSelectMultiple,
        disabled=True,
        initial=["a"],
    )

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


def refuse_markup(value):
    raise ValidationError("<script>alert(1)</script>", code="markup")


class MarkedUpDecoratedForm(forms.Form):
    amount = forms.CharField(
        label="<b>Amount</b>", help_text="<i>Help</i>", validators=[refuse_markup]
    )

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


class EveryInputForm(forms.Form):
    text = forms.CharField(help_text="Some help")
    message = forms.CharField(widget=forms.Textarea)
    choice = forms.ChoiceField(choices=FRUIT)
    born = forms.DateField(widget=forms.SelectDateWidget(years=[2020, 2021]))
    agree = forms.BooleanField(required=False)
    radios = forms.ChoiceField(choices=FRUIT, widget=forms.RadioSelect)
    boxes = forms.MultipleChoiceField(
        choices=FRUIT, widget=forms.CheckboxSelectMultiple
    )
    upload = forms.FileField(widget=forms.FileInput, required=False)
    held = forms.FileField(required=False, initial=HeldFile("report.pdf"))
    locked = forms.CharField(initial="Ada", disabled=True)
    readonly = forms.CharField(
        initial="Ada", widget=forms.TextInput(attrs={"readonly": True})
    )
    token = forms.CharField(widget=forms.HiddenInput, initial="abc")

    def __init__(self, *args, layout=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        if layout is not None:
            self.helper.layout = Layout(*layout)


class LineForm(forms.Form):
    name = forms.CharField(help_text="What it is")
    quantity = forms.IntegerField(required=False)
    ref = forms.CharField(required=False, widget=forms.HiddenInput)


class ChoiceLineForm(forms.Form):
    fruit = forms.ChoiceField(
        choices=FRUIT, widget=forms.RadioSelect, help_text="Pick one"
    )
    extras = forms.MultipleChoiceField(
        choices=FRUIT, widget=forms.CheckboxSelectMultiple, required=False
    )


class RuledLineForm(LineForm):
    def clean_ref(self):
        if self.cleaned_data["ref"] == "bad":
            raise ValidationError("The reference is refused", code="refused")
        return self.cleaned_data["ref"]

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("name") == "whole":
            raise ValidationError("The line failed as a whole", code="whole")
        return cleaned


class RuledBaseFormSet(BaseFormSet):
    refusal = "The lines add up to too much"
    limit = 10

    def clean(self):
        super().clean()
        total = sum(form.cleaned_data.get("quantity") or 0 for form in self.forms)
        if total > self.limit:
            raise ValidationError(self.refusal, code="too_much")


class MarkupRuledBaseFormSet(RuledBaseFormSet):
    refusal = "<script>alert(1)</script>"


class MarkupLineForm(LineForm):
    refusal = "<script>alert(2)</script>"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["name"].label = "<script>alert(3)</script>"

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("name") == "whole":
            raise ValidationError(self.refusal, code="whole")
        return cleaned


LineFormSet = formset_factory(LineForm, extra=3)
OrderedLineFormSet = formset_factory(LineForm, extra=3, can_delete=True, can_order=True)
KeptLineFormSet = formset_factory(
    LineForm, extra=1, can_delete=True, can_delete_extra=False, can_order=True
)
RuledLineFormSet = formset_factory(RuledLineForm, RuledBaseFormSet, extra=3)
MarkupRuledLineFormSet = formset_factory(RuledLineForm, MarkupRuledBaseFormSet, extra=3)
MarkupLineFormSet = formset_factory(MarkupLineForm, extra=3)
ChoiceLineFormSet = formset_factory(ChoiceLineForm, extra=2)
NoLinesFormSet = formset_factory(LineForm, extra=0)
MediaFormSet = formset_factory(MediaForm, extra=2)
GroupFormSet = modelformset_factory(Group, fields=["name"], extra=1)
PermissionFormSet = inlineformset_factory(
    ContentType, Permission, fields=["name", "codename"], extra=1
)


def formset_helper(*layout, buttons=(), **settings):
    helper = FormHelper()
    for name, value in settings.items():
        setattr(helper, name, value)
    if layout:
        helper.layout = Layout(*layout)
    for button in buttons:
        helper.add_input(button)
    return helper


def ruled_data(*lines, prefix="form"):
    data = {
        f"{prefix}-TOTAL_FORMS": str(len(lines)),
        f"{prefix}-INITIAL_FORMS": "0",
        f"{prefix}-MIN_NUM_FORMS": "0",
        f"{prefix}-MAX_NUM_FORMS": "1000",
    }
    for index, line in enumerate(lines):
        for name, value in line.items():
            data[f"{prefix}-{index}-{name}"] = value
    return data


class DrawnBooleansForm(forms.Form):
    remember = forms.BooleanField(required=False)
    notify = forms.BooleanField(required=False)
    publish = forms.BooleanField(required=False)
    title = forms.CharField(required=False)
    token = forms.BooleanField(required=False, widget=forms.HiddenInput)

    def __init__(self, *args, layout=None, choices=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        if layout is not None:
            self.helper.layout = Layout(*layout)
        if choices is not None:
            self.helper.daisyui = choices


class RoledSwitchForm(DrawnBooleansForm):
    publish = forms.BooleanField(
        required=False, widget=forms.CheckboxInput(attrs={"role": "checkbox"})
    )


class DrawnBooleanLineForm(forms.Form):
    name = forms.CharField(required=False)
    done = forms.BooleanField(required=False)


DrawnBooleanLineFormSet = formset_factory(DrawnBooleanLineForm, extra=3)


class RequiredDrawnBooleanForm(forms.Form):
    agree = forms.BooleanField()
    notify = forms.BooleanField(required=False)

    def __init__(self, *args, choices=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        if choices is not None:
            self.helper.daisyui = choices


class KeptBooleansForm(forms.Form):
    agree = forms.BooleanField(label="Agree", help_text="Read the terms first")
    news = forms.BooleanField(label="News", required=False)
    locked = forms.BooleanField(label="Locked", required=False, disabled=True)

    def __init__(self, *args, choices=None, show_labels=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        if choices is not None:
            self.helper.daisyui = choices


STAR_CHOICES = [(str(count), f"{count} stars") for count in range(1, 6)]
CLEARABLE_STARS = [("", "No answer"), (1, "Poor"), (2, "Fair"), (3, "Good")]


class RatingsForm(forms.Form):
    score = forms.ChoiceField(choices=STAR_CHOICES, label="How would you rate this?")
    again = forms.TypedChoiceField(
        choices=CLEARABLE_STARS, coerce=int, empty_value=None, required=False
    )
    other = forms.ChoiceField(choices=STAR_CHOICES, required=False)
    kind = forms.ChoiceField(
        choices=STAR_CHOICES, widget=forms.RadioSelect, required=False
    )
    title = forms.CharField(required=False)

    def __init__(self, *args, layout=None, choices=None, show_labels=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        if layout is not None:
            self.helper.layout = Layout(*layout)
        if choices is not None:
            self.helper.daisyui = choices


class RadioRatingsForm(RatingsForm):
    score = forms.ChoiceField(
        choices=STAR_CHOICES,
        label="How would you rate this?",
        widget=forms.RadioSelect,
    )
    again = forms.TypedChoiceField(
        choices=CLEARABLE_STARS,
        coerce=int,
        empty_value=None,
        required=False,
        widget=forms.RadioSelect,
    )


class KeptRatingsForm(RatingsForm):
    score = forms.ChoiceField(
        choices=STAR_CHOICES, label="Score", help_text="Pick a star"
    )
    kind = forms.ChoiceField(
        choices=STAR_CHOICES,
        label="Kind",
        help_text="Pick a star",
        widget=forms.RadioSelect,
    )
    locked = forms.ChoiceField(
        choices=STAR_CHOICES, label="Locked", required=False, disabled=True
    )


class EdgeChoicesForm(RatingsForm):
    zero_first = forms.TypedChoiceField(
        choices=[(0, "Zero"), (1, "One"), (2, "Two")], coerce=int
    )
    empty_last = forms.ChoiceField(
        choices=[*STAR_CHOICES, ("", "No answer")], required=False
    )
    named = forms.ChoiceField(
        choices=[
            ("First group", [("1", "One"), ("2", "Two")]),
            ("Second group", [("3", "Three")]),
        ]
    )
    none = forms.ChoiceField(choices=[], required=False)


class DevelopersRatingForm(RatingsForm):
    score = forms.ChoiceField(
        choices=CLEARABLE_STARS,
        required=False,
        widget=forms.Select(attrs={"class": "mine", "data-own": "yes"}),
    )
    kind = forms.ChoiceField(
        choices=CLEARABLE_STARS,
        required=False,
        widget=forms.RadioSelect(attrs={"class": "mine", "data-own": "yes"}),
    )


class ModelRatingForm(RatingsForm):
    group = forms.ModelChoiceField(
        queryset=Group.objects.all(), empty_label="Nobody", required=False
    )


class RefusedRatingsForm(RatingsForm):
    many = forms.MultipleChoiceField(choices=STAR_CHOICES, required=False)
    boxes = forms.MultipleChoiceField(
        choices=STAR_CHOICES, widget=forms.CheckboxSelectMultiple, required=False
    )
    maybe = forms.NullBooleanField()
    flag = forms.BooleanField(required=False)
    secret = forms.ChoiceField(choices=STAR_CHOICES, widget=forms.HiddenInput)


class OwnTemplateSelect(forms.Select):
    template_name = "django/forms/widgets/radio.html"


class OwnOptionTemplateRadios(forms.RadioSelect):
    option_template_name = "django/forms/widgets/select_option.html"


class OwnTemplateRatingsForm(RatingsForm):
    own_select = forms.ChoiceField(
        choices=STAR_CHOICES, required=False, widget=OwnTemplateSelect
    )
    own_group = forms.ChoiceField(
        choices=STAR_CHOICES, required=False, widget=OwnOptionTemplateRadios
    )


class RatedLineForm(forms.Form):
    name = forms.CharField(required=False)
    score = forms.ChoiceField(choices=STAR_CHOICES, required=False)


RatedLineFormSet = formset_factory(RatedLineForm, extra=3)


class RangesForm(forms.Form):
    volume = forms.IntegerField(
        label="Volume", min_value=0, max_value=100, step_size=5, initial=20
    )
    bare = forms.IntegerField(required=False)
    ratio = forms.FloatField(required=False, min_value=0, max_value=1)
    price = forms.DecimalField(
        required=False, min_value=0, max_value=99, max_digits=4, decimal_places=2
    )
    title = forms.CharField(required=False)

    def __init__(self, *args, layout=None, choices=None, show_labels=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        if layout is not None:
            self.helper.layout = Layout(*layout)
        if choices is not None:
            self.helper.daisyui = choices


class KeptRangesForm(RangesForm):
    volume = forms.IntegerField(
        label="Volume",
        min_value=0,
        max_value=100,
        step_size=5,
        help_text="Between 0 and 100",
    )
    locked = forms.IntegerField(label="Locked", required=False, disabled=True)


class DevelopersRangeForm(RangesForm):
    volume = forms.IntegerField(
        min_value=0,
        max_value=100,
        widget=forms.NumberInput(attrs={"class": "mine", "data-own": "yes"}),
    )


class OwnNumberWidget(forms.NumberInput):
    pass


class OwnNumberRangeForm(RangesForm):
    volume = forms.IntegerField(min_value=0, max_value=10, widget=OwnNumberWidget)


class RefusedRangesForm(RangesForm):
    many = forms.MultipleChoiceField(choices=STAR_CHOICES, required=False)
    pick = forms.ChoiceField(choices=STAR_CHOICES, required=False)
    flag = forms.BooleanField(required=False)
    local_count = forms.IntegerField(required=False, localize=True)
    local_price = forms.DecimalField(required=False, localize=True)
    secret = forms.IntegerField(widget=forms.HiddenInput, required=False)


class RangedLineForm(forms.Form):
    name = forms.CharField(required=False)
    level = forms.IntegerField(min_value=0, max_value=10, required=False)


RangedLineFormSet = formset_factory(RangedLineForm, extra=3)


class RestingLineForm(forms.Form):
    name = forms.CharField()
    level = forms.IntegerField(min_value=0, max_value=10, initial=5)


RestingLineFormSet = formset_factory(RestingLineForm, extra=2)


class FloatingForm(forms.Form):
    name = forms.CharField(label="Name", help_text="As on your card")
    notes = forms.CharField(label="Notes", widget=forms.Textarea, required=False)
    country = forms.ChoiceField(choices=FRUIT, label="Fruit")
    agree = forms.BooleanField(label="Agree", required=False)
    nickname = forms.CharField(
        label="Nickname",
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "Mine"}),
    )
    locked = forms.CharField(
        label="Locked", required=False, disabled=True, initial="Ada"
    )
    markup = forms.CharField(label="<b>Marked</b> & up", required=False)
    token = forms.CharField(widget=forms.HiddenInput, required=False)

    def __init__(self, *args, layout=None, choices=None, show_labels=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        if layout is not None:
            self.helper.layout = Layout(*layout)
        if choices is not None:
            self.helper.daisyui = choices


CODES = [("+49", "+49"), ("+44", "+44")]


class JoinedForm(forms.Form):
    notes = forms.CharField(label="Notes", required=False)
    country_code = forms.ChoiceField(choices=CODES, label="Country code")
    number = forms.CharField(label="Number", help_text="Digits only")
    extension = forms.CharField(label="Extension", required=False)
    token = forms.CharField(widget=forms.HiddenInput, required=False)

    def __init__(self, *args, layout=None, choices=None, show_labels=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        self.helper.layout = Layout(
            *(
                layout
                if layout is not None
                else (
                    "notes",
                    Join(
                        "country_code",
                        Field("number", autocomplete="tel"),
                        "extension",
                        "token",
                        label="Phone",
                    ),
                )
            )
        )
        if choices is not None:
            self.helper.daisyui = choices


class JoinedEdgesForm(forms.Form):
    country_code = forms.ChoiceField(choices=CODES, label="Country code")
    locked = forms.CharField(label="Locked", required=False, disabled=True)
    fixed = forms.CharField(
        label="Fixed",
        required=False,
        initial="Ada",
        widget=forms.TextInput(attrs={"readonly": True}),
    )
    bio = forms.CharField(label="Bio", required=False, widget=forms.Textarea)
    agree = forms.BooleanField(label="Agree", required=False)
    token = forms.CharField(widget=forms.HiddenInput, required=False)

    def __init__(self, *args, layout=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(*layout)


GROUPS = TomSelectConfig(url="ac-groups", value_field="id", label_field="name")
COUNTRIES = TomSelectConfig(
    url="ac-countries", value_field="value", label_field="label"
)


class TomSelectForm(forms.Form):
    group = TomSelectModelChoiceField(config=GROUPS, help_text="One group")
    groups = TomSelectModelMultipleChoiceField(config=GROUPS, help_text="Some groups")
    country = TomSelectChoiceField(config=COUNTRIES, help_text="One country")
    countries = TomSelectMultipleChoiceField(
        config=COUNTRIES, help_text="Some countries"
    )
    place = TomSelectChoiceField(
        config=TomSelectConfig(
            url="ac-countries",
            value_field="value",
            label_field="label",
            plugin_clear_button=PluginClearButton(),
        ),
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class CountriesForm(forms.Form):
    country = CountryField().formfield(help_text="One country")
    countries = CountryField(multiple=True).formfield(help_text="Some countries")
    flagged = CountryField().formfield(
        widget=CountrySelectWidget(), help_text="One country, with its flag"
    )
    searched = CountryField().formfield(
        widget=CountrySelect(), help_text="One country, searched"
    )
    searched_many = CountryField(multiple=True).formfield(
        widget=CountrySelectMultiple(), help_text="Some countries, searched"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class CountriesPageForm(forms.Form):
    country = CountryField().formfield(
        widget=CountrySelect(placeholder="Pick one", clear_button=True),
        required=False,
    )
    countries = CountryField(multiple=True).formfield(
        widget=CountrySelectMultiple(remove_button=True), required=False
    )
    counted = CountryField(multiple=True).formfield(
        widget=CountrySelectMultiple(counted=True), required=False
    )


CountriesPageLineFormSet = formset_factory(CountriesPageForm, extra=1)


class QuantityForm(forms.Form):
    weight = QuantityFormField(
        base_units="kilogram",
        unit_choices=["kilogram", "gram", "pound"],
        help_text="Dry weight",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class MaskedForm(forms.Form):
    phone = forms.CharField(
        required=False,
        widget=PatternMaskInput("+{49} 000 0000000", attrs={"placeholder": "Phone"}),
    )
    postcode = forms.CharField(
        required=False,
        widget=PatternMaskInput("00000", lazy=False, placeholder_char="#"),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class MaskedLineForm(forms.Form):
    article = forms.CharField(widget=PatternMaskInput("aa-0000"))


MaskedLineFormSet = formset_factory(MaskedLineForm, extra=2)


class MaskedDialogForm(forms.Form):
    name = forms.CharField(required=False)
    mobile = forms.CharField(
        required=False, widget=PatternMaskInput("+{49} 000 0000000")
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(
            "name", Modal("mobile", css_id="contact-dialog", title="Contact")
        )


class MaskedPanelsForm(forms.Form):
    tabbed = forms.CharField(required=False, widget=PatternMaskInput("000"))
    folded = forms.CharField(required=False, widget=PatternMaskInput("000"))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(
            TabHolder(
                Tab("First", css_id="first-tab"),
                Tab("Second", "tabbed", css_id="second-tab"),
            ),
            Accordion(
                AccordionGroup("Open", css_id="open-group"),
                AccordionGroup("Folded", "folded", css_id="folded-group"),
            ),
        )


class MaskedPageForm(forms.Form):
    phone = forms.CharField(
        required=False, widget=PatternMaskInput("+{49} 000 0000000")
    )
    postcode = forms.CharField(
        required=False,
        widget=PatternMaskInput("00000", lazy=False, placeholder_char="#"),
    )
    reference = forms.CharField(
        required=False,
        widget=PatternMaskInput(
            "aa-0000", lazy=False, placeholder_char={"0": "#", "a": "a"}
        ),
    )
    shelf = forms.CharField(
        required=False,
        widget=PatternMaskInput("S-00", definitions={"S": "[1-6]"}),
    )
    day = forms.CharField(
        required=False,
        widget=PatternMaskInput("d", blocks={"d": RangeBlock(1, 31, max_length=2)}),
    )
    resolution = forms.CharField(
        required=False,
        widget=PatternMaskInput("Q", blocks={"Q": EnumBlock(["HD", "TV"])}),
    )
    serial = forms.CharField(
        required=False,
        widget=PatternMaskInput("N", blocks={"N": PatternBlock("0", repeat=3)}),
    )
    pin = forms.CharField(
        required=False, widget=PatternMaskInput("0000", display_char="•")
    )
    customer = forms.CharField(required=False, widget=RegexMaskInput(r"^\d{0,8}$"))
    colour = forms.CharField(
        required=False, widget=RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i")
    )
    amount = forms.DecimalField(
        required=False,
        widget=NumberMaskInput(scale=2, thousands_separator=" ", radix=","),
    )
    locked = forms.CharField(
        required=False, disabled=True, widget=PatternMaskInput("000-000")
    )
    frozen = forms.CharField(
        required=False, widget=PatternMaskInput("000-000", attrs={"readonly": True})
    )
    telephone = forms.CharField(
        required=False,
        widget=DynamicMaskInput(
            [PatternMaskInput("000-0000"), PatternMaskInput("(000) 000-0000")]
        ),
    )
    code = forms.CharField(
        required=False,
        widget=DynamicMaskInput(
            [
                RegexMaskInput("^#[0-9a-f]{0,6}$", flags="i"),
                NumberMaskInput(scale=0, max_value=999),
            ]
        ),
    )
    secret = forms.CharField(
        required=False,
        widget=DynamicMaskInput(
            [
                PatternMaskInput("0000", display_char="•"),
                PatternMaskInput("000000", display_char="•"),
            ]
        ),
    )
    born = PartialDateField(required=False, widget=PartialDateMaskInput())
    born_month = PartialDateField(
        required=False, max_resolution="month", widget=PartialDateMaskInput()
    )
    born_year = PartialDateField(
        required=False, max_resolution="year", widget=PartialDateMaskInput()
    )
    born_limited = PartialDateField(
        required=False,
        min_value="1998-03-15",
        max_value="2004-09",
        widget=PartialDateMaskInput(),
    )


class PartialDateForm(forms.Form):
    born = PartialDateField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class PartialDateLineForm(forms.Form):
    born = PartialDateField()


PartialDateLineFormSet = formset_factory(PartialDateLineForm, extra=2)


class PartialDateMaskForm(forms.Form):
    born = PartialDateField(
        required=False, widget=PartialDateMaskInput(attrs={"placeholder": "Born"})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class PartialDateMaskLineForm(forms.Form):
    born = PartialDateField(widget=PartialDateMaskInput())


PartialDateMaskLineFormSet = formset_factory(PartialDateMaskLineForm, extra=2)


class PartialDatePartsForm(forms.Form):
    born = PartialDateField(
        help_text="Known to the year, the month or the day.",
        widget=PartialDateInput(attrs={"data-note": "kept"}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class PartialDateSelectPartsForm(PartialDatePartsForm):
    born = PartialDateField(
        help_text="Known to the year, the month or the day.",
        widget=PartialDateSelect(attrs={"data-note": "kept"}),
    )


class PartialDatePartsLineForm(forms.Form):
    born = PartialDateField(widget=PartialDateInput())


class PartialDateSelectLineForm(forms.Form):
    born = PartialDateField(widget=PartialDateSelect())


PartialDatePartsLineFormSet = formset_factory(PartialDatePartsLineForm, extra=2)
PartialDateSelectLineFormSet = formset_factory(PartialDateSelectLineForm, extra=2)


class PartialDatePageForm(forms.Form):
    month_typed = PartialDateField(
        required=False, max_resolution="month", widget=PartialDateInput()
    )
    year_typed = PartialDateField(
        required=False, max_resolution="year", widget=PartialDateInput()
    )
    typed = PartialDateField(required=False, widget=PartialDateInput())
    listed = PartialDateField(required=False, widget=PartialDateSelect())
    limited_typed = PartialDateField(
        required=False,
        min_value="1998-03-15",
        max_value="2004-09",
        widget=PartialDateInput(),
    )
    limited_listed = PartialDateField(
        required=False,
        min_value="1998-03-15",
        max_value="2004-09",
        widget=PartialDateSelect(),
    )


PartialDatePageLineFormSet = formset_factory(PartialDatePageForm, extra=1)


class PartialDateDialogForm(forms.Form):
    dialog_typed = PartialDateField(required=False, widget=PartialDateInput())
    dialog_listed = PartialDateField(required=False, widget=PartialDateSelect())

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.include_media = False
        self.helper.layout = Layout(
            Modal("dialog_typed", "dialog_listed", css_id="date-dialog", title="Dates")
        )


def partial_date_form(**options):
    """Return a form class holding one partial date field built from the options."""
    return type(
        "PartialDateOptionsForm", (forms.Form,), {"born": PartialDateField(**options)}
    )


class TomSelectMultipleForm(forms.Form):
    fruit = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, help_text="Pick some"
    )
    grouped = forms.MultipleChoiceField(
        choices=GROUPED, widget=TomSelectMultiple, required=False
    )
    own = forms.MultipleChoiceField(
        choices=FRUIT,
        required=False,
        widget=TomSelectMultiple(attrs={"class": "mine", "data-role": "picker"}),
    )
    off = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, required=False, disabled=True
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class StockMultipleForm(forms.Form):
    fruit = forms.MultipleChoiceField(
        choices=FRUIT, widget=forms.SelectMultiple, help_text="Pick some"
    )
    grouped = forms.MultipleChoiceField(
        choices=GROUPED, widget=forms.SelectMultiple, required=False
    )
    own = forms.MultipleChoiceField(
        choices=FRUIT,
        required=False,
        widget=forms.SelectMultiple(attrs={"class": "mine", "data-role": "picker"}),
    )
    off = forms.MultipleChoiceField(
        choices=FRUIT, widget=forms.SelectMultiple, required=False, disabled=True
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class TomSelectSingleForm(forms.Form):
    fruit = forms.ChoiceField(choices=FRUIT, widget=TomSelect, help_text="Pick one")
    grouped = forms.ChoiceField(choices=GROUPED, widget=TomSelect, required=False)
    own = forms.ChoiceField(
        choices=FRUIT,
        required=False,
        widget=TomSelect(attrs={"class": "mine", "data-role": "picker"}),
    )
    off = forms.ChoiceField(
        choices=FRUIT, widget=TomSelect, required=False, disabled=True
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class StockSingleForm(forms.Form):
    fruit = forms.ChoiceField(choices=FRUIT, widget=forms.Select, help_text="Pick one")
    grouped = forms.ChoiceField(choices=GROUPED, widget=forms.Select, required=False)
    own = forms.ChoiceField(
        choices=FRUIT,
        required=False,
        widget=forms.Select(attrs={"class": "mine", "data-role": "picker"}),
    )
    off = forms.ChoiceField(
        choices=FRUIT, widget=forms.Select, required=False, disabled=True
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class TomSelectSettingsForm(forms.Form):
    topic = forms.ChoiceField(
        choices=[("", "None"), *FRUIT],
        widget=TomSelect(placeholder="Pick one", clear_button=True),
        required=False,
    )
    topics = forms.MultipleChoiceField(
        choices=FRUIT,
        widget=TomSelectMultiple(
            placeholder="Pick some", clear_button=True, remove_button=True, max_items=2
        ),
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False


TomSelectSettingsFormSet = formset_factory(TomSelectSettingsForm, extra=1)


CITIES = [(f"c{number:03}", f"City {number:03}") for number in range(1, 121)]


class DisablingTomSelectMultiple(SecondOptionDisabled, TomSelectMultiple):
    pass


class TomSelectPageForm(forms.Form):
    fruit = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, required=False, help_text="Pick some"
    )
    cities = forms.MultipleChoiceField(
        choices=CITIES, widget=TomSelectMultiple, required=False
    )
    marked = forms.MultipleChoiceField(
        choices=[("m", "<b>Bold</b> & Tom")], widget=TomSelectMultiple, required=False
    )
    off = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, required=False, disabled=True
    )
    plain = forms.MultipleChoiceField(
        choices=FRUIT, widget=forms.SelectMultiple, required=False
    )
    single = forms.ChoiceField(
        choices=[*FRUIT, ("c", "Cherry")], widget=TomSelect, required=False
    )
    optional = forms.ChoiceField(
        choices=[("", "None"), *FRUIT], widget=TomSelect, required=False
    )
    placeheld = forms.MultipleChoiceField(
        choices=FRUIT,
        widget=TomSelectMultiple(placeholder="Pick fruit"),
        required=False,
    )
    placeheld_single = forms.ChoiceField(
        choices=[("", ""), *FRUIT],
        widget=TomSelect(placeholder="Pick one fruit"),
        required=False,
    )
    clearable = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple(clear_button=True), required=False
    )
    clearable_single = forms.ChoiceField(
        choices=[("", "None"), *FRUIT],
        widget=TomSelect(clear_button=True),
        required=False,
    )
    removable = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple(remove_button=True), required=False
    )
    limited = forms.MultipleChoiceField(
        choices=[*FRUIT, ("c", "Cherry")],
        widget=TomSelectMultiple(max_items=2),
        required=False,
    )
    grouped = forms.MultipleChoiceField(
        choices=GROUPED, widget=TomSelectMultiple, required=False
    )
    unavailable = forms.MultipleChoiceField(
        choices=FRUIT, widget=DisablingTomSelectMultiple, required=False
    )
    listed = forms.ChoiceField(
        choices=[("", ""), *FRUIT], widget=TomSelect(open_list=True), required=False
    )
    listed_multiple = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple(open_list=True), required=False
    )
    listed_by_attribute = forms.ChoiceField(
        choices=[("", ""), *FRUIT],
        widget=TomSelect(attrs={"data-open-list": True}),
        required=False,
    )
    counted = forms.MultipleChoiceField(
        choices=FRUIT,
        widget=TomSelectMultiple(
            counted=True, none_text="None yet", count_text="chosen"
        ),
        required=False,
    )
    zone = TimeZoneFormField(widget=TimeZoneSelect, required=False)


class TomSelectLineForm(forms.Form):
    fruit = forms.MultipleChoiceField(
        choices=FRUIT,
        widget=TomSelectMultiple(placeholder="Pick fruit", max_items=1),
        required=False,
        help_text="Pick one",
    )


TomSelectLineFormSet = formset_factory(TomSelectLineForm, extra=1)


class TomSelectTagsForm(forms.Form):
    tags = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, required=False
    )


class TomSelectDialogForm(forms.Form):
    nearby = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, required=False
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.include_media = False
        self.helper.layout = Layout(
            Modal("nearby", css_id="nearby-dialog", title="Nearby")
        )


class TomSelectAccordionForm(forms.Form):
    """A Tom Select control in an open accordion group, and a field after it."""

    fruit = forms.MultipleChoiceField(
        choices=[*FRUIT, ("c", "Cherry"), ("d", "Date"), ("e", "Elderberry")],
        widget=TomSelectMultiple,
        required=False,
    )
    note = forms.CharField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.include_media = False
        self.helper.layout = Layout(
            Accordion(AccordionGroup("Fruit", "fruit", active=True)), "note"
        )


FRUITS_MORE = [(name[0].lower() * 2, name) for name in ("Elderberry", "Fig", "Grape")]
FRUITS = [(name[0].lower(), name) for name in ("Apple", "Banana", "Cherry", "Date")]


class TomSelectPanelsForm(forms.Form):
    """Controls where a stylesheet and a layout meet: panels, counts and lists."""

    tabbed = forms.MultipleChoiceField(
        choices=FRUITS, widget=TomSelectMultiple, required=False
    )
    folded = forms.MultipleChoiceField(
        choices=FRUITS, widget=TomSelectMultiple, required=False
    )
    counted = forms.MultipleChoiceField(
        choices=FRUITS,
        widget=TomSelectMultiple(
            counted=True, none_text="None yet", count_text="chosen"
        ),
        required=False,
    )
    searched = forms.ChoiceField(choices=GROUPED, widget=TomSelect, required=False)
    first = forms.ChoiceField(choices=FRUITS, widget=TomSelect)
    none = forms.ChoiceField(choices=[], widget=TomSelect, required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(
            TabHolder(
                Tab("First", css_id="first-tab"),
                Tab("Second", "tabbed", css_id="second-tab"),
            ),
            Accordion(
                AccordionGroup("Open", css_id="open-group"),
                AccordionGroup("Folded", "folded", css_id="folded-group"),
            ),
            "counted",
            "searched",
            "first",
            "none",
        )


class TomSelectOpenListForm(forms.Form):
    """A list that stays open, drawn alone as a form of its own."""

    listed = forms.ChoiceField(
        choices=[("", ""), *FRUITS],
        widget=TomSelect(open_list=True),
        required=False,
    )
    filled = forms.ChoiceField(
        choices=[("", ""), *FRUITS],
        widget=TomSelect(open_list="fill"),
        required=False,
    )
    failing = forms.ChoiceField(
        choices=[("", ""), *FRUITS], widget=TomSelect(open_list=True)
    )

    def __init__(self, *args, field, **kwargs):
        super().__init__(*args, **kwargs)
        for name in [name for name in self.fields if name != field]:
            del self.fields[name]


class TomSelectLowDialogForm(forms.Form):
    """A control in a dialog whose box is hardly taller than the control."""

    low = forms.ChoiceField(choices=[*FRUITS, *FRUITS_MORE], widget=TomSelect)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.layout = Layout(Modal("low", css_id="low-dialog", title="Low"))


def django_tomselect_config(url, **options):
    """Return the settings of a django-tomselect control fetching from the url."""
    return TomSelectConfig(url=url, value_field="value", label_field="label", **options)


class DjangoTomSelectPageForm(forms.Form):
    """django-tomselect controls the browser tests answer the requests of."""

    tags = TomSelectMultipleChoiceField(
        config=django_tomselect_config(
            "ac-countries", create=True, plugin_remove_button=PluginRemoveButton()
        ),
        required=False,
    )
    grouped = TomSelectChoiceField(
        config=django_tomselect_config("ac-languages"), required=False
    )
    slow = TomSelectChoiceField(
        config=django_tomselect_config("ac-keywords"), required=False
    )


class UnlabelledSelectsForm(forms.Form):
    """Selects of every kind, drawn by a form with its labels off."""

    plain = forms.ChoiceField(choices=[("", "Any"), *FRUIT], required=False)
    single = forms.ChoiceField(
        choices=[("", ""), *FRUIT], widget=TomSelect, required=False
    )
    counted = forms.MultipleChoiceField(
        label="Kind <b>&</b> sort",
        choices=FRUIT,
        widget=TomSelectMultiple(counted=True),
        required=False,
    )
    foreign = TomSelectChoiceField(config=COUNTRIES, required=False)
    unnamed = forms.ChoiceField(choices=FRUIT, label="", required=False)

    def __init__(self, *args, layout=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = False
        if layout:
            self.helper.layout = Layout(*layout)


class PairField(forms.MultiValueField):
    """A low and a high end, either of which may be empty, cleaned to a slice."""

    def __init__(self, end, widget, **kwargs):
        super().__init__(
            fields=(end(required=False), end(required=False)),
            widget=widget,
            require_all_fields=False,
            **kwargs,
        )

    def compress(self, data_list):
        if not data_list or all(value in (None, "") for value in data_list):
            return None
        return slice(*data_list)


class RangeInputsForm(forms.Form):
    depth = PairField(
        forms.DecimalField,
        RangeInput(),
        label="Depth",
        help_text="Metres",
        required=False,
    )
    measured = PairField(forms.DateField, DateRangeInput(), required=False)
    logged = PairField(forms.DateTimeField, DateTimeRangeInput(), required=False)
    joined = PairField(forms.IntegerField, RangeInput(joined=True), required=False)
    compact = PairField(forms.IntegerField, RangeInput(compact=True), required=False)
    worded = PairField(
        forms.DateField,
        DateRangeInput(compact=True, separator="to"),
        required=False,
    )
    needed = PairField(forms.IntegerField, RangeInput())

    def __init__(self, *args, show_labels=True, choices=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        if choices:
            self.helper.daisyui = choices


WIDGET_CHOICES = [("1", "One"), ("2", "Two"), ("3", "Three"), ("4", "Four")]
CLEARABLE_WIDGET_CHOICES = [*WIDGET_CHOICES, ("", "None")]


class ChoiceWidgetsForm(forms.Form):
    """Every choice widget: some required, a fold, a clearing choice, one locked."""

    scale = forms.ChoiceField(
        choices=WIDGET_CHOICES,
        widget=ScaleSelect(low="Low", high="High"),
        help_text="Pick one",
    )
    pill = forms.ChoiceField(
        choices=CLEARABLE_WIDGET_CHOICES, widget=PillSelect, required=False
    )
    pills = forms.MultipleChoiceField(
        choices=WIDGET_CHOICES, widget=PillSelectMultiple, required=False
    )
    chip = forms.ChoiceField(
        choices=CLEARABLE_WIDGET_CHOICES,
        widget=ChipSelect(show={"1"}),
        required=False,
    )
    chips = forms.MultipleChoiceField(
        choices=WIDGET_CHOICES,
        widget=ChipSelectMultiple(show={"1"}, fold_label="Others"),
        required=False,
    )
    card = forms.ChoiceField(
        choices=CLEARABLE_WIDGET_CHOICES,
        widget=CardSelect(
            show={"1", "2"},
            descriptions={"1": "First"},
            icons={"1": mark_safe("<svg></svg>")},
            meta={"1": "Short"},
        ),
        help_text="Pick a card",
    )
    cards = forms.MultipleChoiceField(
        choices=WIDGET_CHOICES,
        widget=CardSelectMultiple(show={"1"}, columns=3),
    )
    locked = forms.ChoiceField(
        choices=WIDGET_CHOICES, widget=PillSelect, required=False, disabled=True
    )

    def __init__(self, *args, layout=None, choices=None, show_labels=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.form_show_labels = show_labels
        if layout is not None:
            self.helper.layout = Layout(*layout)
        if choices is not None:
            self.helper.daisyui = choices


class ChoiceWidgetLineForm(forms.Form):
    """One line of a formset: a pill choice and a chip choice."""

    pill = forms.ChoiceField(choices=WIDGET_CHOICES, widget=PillSelect)
    chips = forms.MultipleChoiceField(
        choices=WIDGET_CHOICES, widget=ChipSelectMultiple, required=False
    )


ChoiceWidgetLineFormSet = formset_factory(ChoiceWidgetLineForm, extra=2)


class ChoiceFoldLineForm(forms.Form):
    """One line of a formset whose chips keep one choice on show and fold the rest."""

    chips = forms.MultipleChoiceField(
        choices=WIDGET_CHOICES,
        widget=ChipSelectMultiple(show={"1"}),
        required=False,
    )
    card = forms.ChoiceField(
        choices=WIDGET_CHOICES, widget=CardSelect(show={"1"}), required=False
    )


ChoiceFoldLineFormSet = formset_factory(ChoiceFoldLineForm, extra=1)


class ChoiceLongLabelForm(forms.Form):
    """A chip choice whose label is long, and a disabled chip field with a fold."""

    chip = forms.ChoiceField(
        choices=[
            ("short", "Short"),
            ("long", "A label long enough that it has to run over several lines"),
        ],
        widget=ChipSelect,
        required=False,
    )
    locked_chips = forms.MultipleChoiceField(
        choices=WIDGET_CHOICES,
        widget=ChipSelectMultiple(show={"1"}),
        required=False,
        disabled=True,
    )


class CharactersLeftPageForm(forms.Form):
    title = forms.CharField(
        required=False, max_length=20, widget=CharactersLeftInput(show_from=8)
    )
    note = forms.CharField(
        required=False, max_length=20, widget=CharactersLeftTextarea(show_from=8)
    )
    free = forms.CharField(required=False, max_length=20, widget=CharactersLeftInput)
    long = forms.CharField(required=False, max_length=500, widget=CharactersLeftInput)
    first = forms.CharField(required=False, max_length=10, widget=CharactersLeftInput)
    second = forms.CharField(required=False, max_length=10, widget=CharactersLeftInput)
    choice = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, required=False
    )
    frozen = forms.CharField(
        required=False,
        disabled=True,
        max_length=20,
        widget=CharactersLeftInput(show_from=8),
    )
    fixed = forms.CharField(
        required=False,
        max_length=20,
        widget=CharactersLeftInput(attrs={"readonly": True}, show_from=8),
    )
    near = forms.CharField(
        required=False, max_length=20, widget=CharactersLeftInput(show_from=30)
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.include_media = False
        self.helper.layout = Layout(
            "title",
            "note",
            "free",
            "long",
            Join("first", "second", label="Pair"),
            "choice",
            "frozen",
            "fixed",
            "near",
        )


class CharactersLeftLineForm(forms.Form):
    code = forms.CharField(max_length=20, widget=CharactersLeftInput)


CharactersLeftLineFormSet = formset_factory(CharactersLeftLineForm, extra=1)


class CharactersLeftDialogForm(forms.Form):
    aside = forms.CharField(required=False, max_length=20, widget=CharactersLeftInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_tag = False
        self.helper.include_media = False
        self.helper.layout = Layout(
            Modal("aside", css_id="aside-dialog", title="Aside")
        )


ROCKS = "https://example.org/rocks/"
MINERALS = "https://example.org/minerals/"


class ConceptsForm(forms.Form):
    """django-controlled-vocabularies' three concept fields, beside a stock select."""

    stock = forms.ChoiceField(
        choices=[("a", "A"), ("b", "B")], help_text="A stock select"
    )
    rock = ConceptChoiceField(help_text="One rock")
    rocks = MultiConceptChoiceField(required=False, help_text="Some rocks")
    keywords = ConceptsByVocabularyField(
        [ROCKS, MINERALS],
        fields={
            ROCKS: ConceptChoiceField(label="Main rock", required=True),
            MINERALS: MultiConceptChoiceField(required=False),
        },
        help_text="Keywords from both vocabularies",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["rock"].widget.vocabulary = ROCKS
        self.fields["rocks"].widget.vocabulary = ROCKS
        self.helper = FormHelper(self)
        self.helper.form_tag = False


class ToolbarPageForm(forms.Form):
    """A row of filters, each behind a toolbar dropdown, sent by GET."""

    bound = forms.CharField(widget=forms.HiddenInput, initial="1", required=False)
    kind = forms.ChoiceField(
        choices=[("", "Any"), ("well", "Well"), ("mine", "Mine")], required=False
    )
    tags = forms.MultipleChoiceField(
        choices=FRUIT,
        widget=TomSelectMultiple(open_list=True),
        required=False,
    )
    state = forms.ChoiceField(
        choices=[("", "Any"), ("draft", "Draft"), ("live", "Live")],
        widget=forms.RadioSelect,
        required=False,
    )
    place = forms.ChoiceField(
        choices=[("", ""), *CITIES], widget=TomSelect, required=False
    )
    depth_from = forms.IntegerField(required=False)
    depth_to = forms.IntegerField(required=False)
    keep = forms.CharField(widget=forms.HiddenInput, initial="3", required=False)
    search = forms.CharField(required=False)
    quick_kind = forms.ChoiceField(
        choices=[("", "Any"), ("well", "Well"), ("mine", "Mine")], required=False
    )
    quick_state = forms.ChoiceField(
        choices=[("", "Any"), ("draft", "Draft"), ("live", "Live")],
        widget=forms.RadioSelect,
        required=False,
    )
    quick_place = forms.ChoiceField(
        choices=[("", ""), *CITIES],
        widget=TomSelect(clear_button=True),
        required=False,
    )
    quick_tags = forms.MultipleChoiceField(
        choices=FRUIT, widget=TomSelectMultiple, required=False
    )
    quick_depth = forms.IntegerField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_id = "page"
        self.helper.form_method = "get"
        self.helper.layout = Layout(
            "bound",
            "search",
            ToolbarDropdown("kind"),
            ToolbarDropdown("tags"),
            ToolbarDropdown("state"),
            ToolbarDropdown("place"),
            ToolbarDropdown(
                "depth_from", "depth_to", "keep", label="Depth", align="end"
            ),
            ToolbarDropdown("quick_kind", apply_on_change=True),
            ToolbarDropdown("quick_state", apply_on_change=True),
            ToolbarDropdown("quick_place", apply_on_change=True),
            ToolbarDropdown("quick_tags", apply_on_change=True),
            ToolbarDropdown("quick_depth", apply_on_change=True),
        )


class LayoutPageForm(forms.Form):
    """Fields laid out in every interactive layout object, for a browser to use."""

    closed_field = forms.CharField(required=False)
    open_field = forms.CharField(required=False)
    tab_a1 = forms.CharField(required=False)
    tab_a2 = forms.CharField(required=False)
    tab_b1 = forms.CharField(required=False)
    group_a1 = forms.CharField(required=False)
    group_a2 = forms.CharField(required=False)
    group_b1 = forms.CharField(required=False)
    modal_field = forms.CharField(required=False, max_length=3)
    typed = forms.CharField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_id = "layout-form"
        self.helper.layout = Layout(
            Fieldset("Closed", "closed_field", css_id="closed", collapsible=True),
            Fieldset("Open", "open_field", css_id="open", collapsible=True, open=True),
            TabHolder(
                Tab("One", "tab_a1", css_id="tab-a1"),
                Tab("Two", "tab_a2", css_id="tab-a2"),
                css_id="tabs-a",
            ),
            TabHolder(Tab("Other", "tab_b1", css_id="tab-b1"), css_id="tabs-b"),
            Accordion(
                AccordionGroup("First", "group_a1", css_id="group-a1"),
                AccordionGroup("Second", "group_a2", css_id="group-a2"),
                css_id="accordion-a",
            ),
            Accordion(
                AccordionGroup("Third", "group_b1", css_id="group-b1"),
                css_id="accordion-b",
            ),
            Modal("modal_field", css_id="box", title="Details"),
            Alert("Heads up", css_id="notice", dismiss=True),
            "typed",
            Submit("send", "Send"),
        )
