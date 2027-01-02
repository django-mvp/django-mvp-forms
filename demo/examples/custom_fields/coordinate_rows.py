"""Coordinates in a formset whose rows can be added, and in a modal."""

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from django import forms
from django.forms import formset_factory

from mvp_forms.fields import LatitudeField, LongitudeField, PointField
from mvp_forms.layout import Modal

DIALOG_ID = "place-dialog"


class StationLineForm(forms.Form):
    """One station, placed by its latitude and longitude."""

    latitude = LatitudeField()
    longitude = LongitudeField()


StationLineFormSet = formset_factory(StationLineForm, extra=1)


class PlaceModalForm(forms.Form):
    """A name on the page, and the place in a modal."""

    name = forms.CharField(required=False)
    place = PointField(initial="SRID=4326;POINT(13.4050 52.5200)")

    def __init__(self, *args, **kwargs):
        """Put the place in a modal."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.attrs = {"novalidate": True}
        self.helper.layout = Layout(
            "name", Modal("place", css_id=DIALOG_ID, title="Place")
        )
        self.helper.add_input(Submit("submit", "Save"))
