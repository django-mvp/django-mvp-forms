"""The range widgets as the widgets of django-filter's range filters."""

import datetime
from decimal import Decimal

import django_filters
import pytest
from django.contrib.auth.models import Group

from mvp_forms.widgets import DateRangeInput, RangeInput


class SiteFilter(django_filters.FilterSet):
    depth = django_filters.RangeFilter(widget=RangeInput(compact=True))
    measured = django_filters.DateFromToRangeFilter(widget=DateRangeInput(joined=True))


NONE = Group.objects.none()
SOURCES = ["{{ form|crispy }}", "{% crispy form %}"]


class TestRangeFilters:
    @pytest.mark.parametrize("source", SOURCES)
    def test_each_filter_is_drawn_as_the_two_inputs_of_its_widget(self, draw, source):
        form = SiteFilter(queryset=NONE).form

        soup = draw(source, form=form)

        for name in ("depth", "measured"):
            assert soup.find("input", attrs={"name": f"{name}_0"}) is not None
            assert soup.find("input", attrs={"name": f"{name}_1"}) is not None

    @pytest.mark.parametrize("source", SOURCES)
    def test_the_widgets_own_layout_is_kept_through_the_pack(self, draw, source):
        soup = draw(source, form=SiteFilter(queryset=NONE).form)

        assert soup.find(id="id_depth_0").parent is soup.find(id="id_depth_1").parent
        assert soup.find(id="id_measured_0").find_parent(class_="join") is not None

    def test_a_number_range_with_one_end_empty_cleans_to_a_slice_open_at_that_end(
        self,
    ):
        form = SiteFilter({"depth_0": "5", "depth_1": ""}, queryset=NONE).form

        assert form.is_valid()
        assert form.cleaned_data["depth"] == slice(Decimal(5), None)

    def test_a_number_range_with_the_low_end_empty_cleans_to_a_slice_open_below(self):
        form = SiteFilter({"depth_0": "", "depth_1": "9"}, queryset=NONE).form

        assert form.is_valid()
        assert form.cleaned_data["depth"] == slice(None, Decimal(9))

    def test_a_date_range_with_one_end_empty_cleans_to_a_slice_open_at_that_end(self):
        form = SiteFilter(
            {"measured_0": "2025-03-04", "measured_1": ""}, queryset=NONE
        ).form

        assert form.is_valid()
        cleaned = form.cleaned_data["measured"]
        assert cleaned.start.date() == datetime.date(2025, 3, 4)
        assert cleaned.stop is None

    @pytest.mark.parametrize("source", SOURCES)
    def test_a_range_given_as_a_slice_is_drawn_in_its_two_inputs(self, draw, source):
        form = SiteFilter(queryset=NONE).form
        form.initial = {"depth": slice(5, None)}

        soup = draw(source, form=form)

        assert soup.find(id="id_depth_0")["value"] == "5"
        assert not soup.find(id="id_depth_1").has_attr("value")
