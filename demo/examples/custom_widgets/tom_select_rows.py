"""Tom Select controls in a formset, in a modal, and beside django-tomselect's."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms
from django.forms import formset_factory
from django_tomselect.forms import TomSelectChoiceField

from demo.examples.custom_widgets.tom_select import TOPICS
from demo.examples.third_party.tomselect import single
from mvp_forms.layout import Modal
from mvp_forms.widgets import TomSelect

DIALOG_ID = "topic-dialog"


class TopicLineForm(forms.Form):
    """One topic in a list."""

    topic = forms.ChoiceField(
        choices=[("", "No topic"), *TOPICS],
        widget=TomSelect(placeholder="Pick a topic"),
    )


TopicLineFormSet = formset_factory(TopicLineForm, extra=1)


class TopicModalForm(forms.Form):
    """A name on the page, and the topic in a modal."""

    name = forms.CharField(required=False)
    topic = forms.ChoiceField(
        choices=[("", "No topic"), *TOPICS],
        widget=TomSelect(placeholder="Pick a topic"),
    )

    def __init__(self, *args, **kwargs):
        """Put the topic in a modal."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.layout = Layout(
            "name", Modal("topic", css_id=DIALOG_ID, title="Topic")
        )
        self.helper.add_input(Submit("submit", "Save"))


class BesideForm(forms.Form):
    """This package's control, django-tomselect's and a stock select, one above the next."""

    topic = forms.ChoiceField(
        label="Topic (TomSelect of this package)",
        choices=[("", "No topic"), *TOPICS],
        widget=TomSelect(placeholder="Pick a topic"),
    )
    country = TomSelectChoiceField(
        label="Country (django-tomselect)",
        config=single("ac-countries", "Search for a country"),
    )
    stock = forms.ChoiceField(
        label="Topic (stock Select)", choices=[("", "---------"), *TOPICS]
    )

    def __init__(self, *args, **kwargs):
        """Add the helper and a submit button, leaving the media to the page."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.include_media = False
        self.helper.add_input(Submit("submit", "Save"))

    @property
    def own_media(self):
        """The media of this package's control, which the page writes after the form."""
        return self.fields["topic"].widget.media
