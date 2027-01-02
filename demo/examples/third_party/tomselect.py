"""django-tomselect's autocomplete fields, drawn by this package with nothing added."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms
from django.forms import formset_factory
from django_tomselect.app_settings import (
    PluginClearButton,
    PluginRemoveButton,
    TomSelectConfig,
)
from django_tomselect.forms import TomSelectChoiceField, TomSelectMultipleChoiceField

from mvp_forms.layout import Choice, Modal
from mvp_forms.modifiers import FormChoices


class TagsField(TomSelectMultipleChoiceField):
    """A multiple field that keeps a value typed in, which the list never held."""

    def clean(self, value):
        """Accept every value, since a tag can be new."""
        if self.required and not value:
            raise forms.ValidationError(
                self.error_messages["required"], code="required"
            )
        return list(value or [])


def single(url, placeholder):
    """Configure a control that holds one value and can be cleared."""
    return TomSelectConfig(
        url=url,
        value_field="value",
        label_field="label",
        placeholder=placeholder,
        minimum_query_length=0,
        plugin_clear_button=PluginClearButton(),
    )


def multiple(url, placeholder, **kwargs):
    """Configure a control that holds several values, each with a remove button."""
    return TomSelectConfig(
        url=url,
        value_field="value",
        label_field="label",
        placeholder=placeholder,
        minimum_query_length=0,
        plugin_remove_button=PluginRemoveButton(),
        **kwargs,
    )


class ResearchForm(forms.Form):
    """One value, several values, tags that can be new, and grouped options."""

    country = TomSelectChoiceField(
        config=single("ac-countries", "Search for a country"),
        help_text="One value, fetched as you type.",
    )
    languages = TomSelectMultipleChoiceField(
        config=multiple("ac-languages", "Add a language"),
        help_text="Several values, each with a remove button.",
        required=False,
    )
    keywords = TagsField(
        config=multiple("ac-keywords", "Add a keyword", create=True),
        help_text="Type a keyword that is not listed to add it.",
        required=False,
    )
    rock = TomSelectChoiceField(
        config=single("ac-rocks", "Search for a rock"),
        help_text="Options are listed under the group each one names.",
        required=False,
    )

    def __init__(self, *args, **kwargs):
        """Add the helper and a submit button."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.include_media = False
        self.helper.add_input(Submit("submit", "Save"))


class BesideStockForm(forms.Form):
    """A single and a multiple control beside a stock select and a text input."""

    country = TomSelectChoiceField(
        config=single("ac-countries", "Search for a country"),
        label="Country (django-tomselect, one value)",
    )
    languages = TomSelectMultipleChoiceField(
        config=multiple("ac-languages", "Add a language"),
        label="Languages (django-tomselect, several values)",
        required=False,
    )
    continent = forms.ChoiceField(
        label="Continent (stock select)",
        choices=[("", "---------"), ("africa", "Africa"), ("europe", "Europe")],
    )
    city = forms.CharField(label="City (text input)")

    def __init__(self, *args, **kwargs):
        """Add the helper and a submit button."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.include_media = False
        self.helper.add_input(Submit("submit", "Save"))


SIZES = ["xs", "sm", "md", "lg", "xl"]
COLOURS = ["neutral", "primary", "secondary", "accent", "info", "success"]
COLOURS += ["warning", "error"]


class ModifiersForm(forms.Form):
    """One control for each size and colour, the ghost variant and each state.

    It opens as though sent with the required control left empty, so the error
    state shows.
    """

    def __init__(self, *args, **kwargs):
        """Build one control per size, colour and state, and state each one's choice."""
        super().__init__(*args, **kwargs)
        stated = {}

        def control(name, label, **options):
            self.fields[name] = TomSelectChoiceField(
                config=single("ac-countries", "Search for a country"),
                label=label,
                required=False,
                **options,
            )

        for size in SIZES:
            control(f"size_{size}", f"Size {size}")
            stated[f"size_{size}"] = Choice(size=size)
        for colour in COLOURS:
            control(f"colour_{colour}", f"Colour {colour}")
            stated[f"colour_{colour}"] = Choice(color=colour)
        control("ghost", "Variant ghost")
        stated["ghost"] = Choice(variant="ghost")
        control("disabled", "Disabled", disabled=True)
        control("in_error", "Required, left empty")
        self.fields["in_error"].required = True
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.include_media = False
        self.helper.daisyui = FormChoices(fields=stated)
        self.helper.add_input(Submit("submit", "Save"))


class ModalForm(forms.Form):
    """A name on the page, and a control in a modal."""

    name = forms.CharField(required=False)
    country = TomSelectChoiceField(
        config=single("ac-countries", "Search for a country")
    )

    def __init__(self, *args, **kwargs):
        """Put the control in a modal."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.include_media = False
        self.helper.layout = Layout(
            "name", Modal("country", css_id="country-dialog", title="Country")
        )
        self.helper.add_input(Submit("submit", "Save"))


class VisitForm(forms.Form):
    """One country visited."""

    country = TomSelectChoiceField(
        config=single("ac-countries", "Search for a country")
    )
    year = forms.IntegerField(min_value=1900, required=False)


VisitFormSet = formset_factory(VisitForm, extra=2)


class VisitHelper(FormHelper):
    """Draws the formset as a table, with one submit button."""

    template = "daisyui/table_inline_formset.html"

    def __init__(self, *args, **kwargs):
        """Add the button, leaving the media to the page."""
        super().__init__(*args, **kwargs)
        self.attrs = {"novalidate": True}
        self.include_media = False
        self.add_input(Submit("submit", "Save"))
