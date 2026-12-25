"""A row of filters above a list.

Every filter sits behind a dropdown button of the same size.
"""

import datetime
from decimal import Decimal

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Div, Field, Layout, Submit
from django import forms
from django_countries import countries

from demo.examples.custom_widgets.range_input import PairField
from mvp_forms.layout import ToolbarDropdown
from mvp_forms.widgets import RangeInput, TomSelect, TomSelectMultiple

CATEGORIES = [
    ("boreholes", "Boreholes"),
    ("marine", "Marine probes"),
    ("mines", "Mines"),
    ("tunnels", "Tunnels"),
    ("wells", "Wells"),
]
STATUSES = [
    ("", "Any"),
    ("draft", "Draft"),
    ("review", "In review"),
    ("published", "Published"),
]


class SiteToolbarForm(forms.Form):
    """The filters of a list of sites: a search, then one dropdown per filter."""

    q = forms.CharField(
        label="Search",
        required=False,
        widget=forms.TextInput({"placeholder": "Search sites", "type": "search"}),
    )
    category = forms.MultipleChoiceField(
        choices=CATEGORIES,
        required=False,
        widget=TomSelectMultiple(placeholder="Search categories", open_list=True),
    )
    country = forms.ChoiceField(
        choices=[("", ""), *countries],
        required=False,
        widget=TomSelect(placeholder="Search countries", open_list=True),
    )
    status = forms.ChoiceField(
        choices=STATUSES, required=False, widget=forms.RadioSelect
    )
    depth = PairField(
        forms.DecimalField, RangeInput(), label="Depth (m)", required=False
    )
    measured_after = forms.DateField(
        label="From",
        required=False,
        widget=forms.DateInput({"type": "date"}),
    )
    measured_before = forms.DateField(
        label="To",
        required=False,
        widget=forms.DateInput({"type": "date"}),
    )

    def __init__(self, *args, **kwargs):
        """Draw the search, then every filter as a dropdown in one row that wraps."""
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_method = "get"
        self.helper.form_show_labels = False
        self.helper.form_class = "flex flex-wrap items-start gap-2"
        self.helper.layout = Layout(
            Div(
                Field("q", wrapper_class="!p-0 !m-0 grow"),
                Submit("search", "Search", css_class="btn-neutral"),
                css_class=(
                    "flex items-start gap-2 w-full md:w-auto md:flex-1 md:min-w-60"
                ),
            ),
            ToolbarDropdown("category"),
            ToolbarDropdown("country"),
            ToolbarDropdown("status"),
            ToolbarDropdown("depth"),
            ToolbarDropdown("measured_after", "measured_before", label="Measured"),
        )

    def clean(self):
        """Refuse a date range that ends before it starts."""
        cleaned = super().clean()
        after = cleaned.get("measured_after")
        before = cleaned.get("measured_before")
        if after and before and after > before:
            self.add_error("measured_before", "The end is before the start.")
        return cleaned


class SiteComponentForm(SiteToolbarForm):
    """The same filters, drawn by the template with ``<c-toolbar-dropdown>``."""


class SiteApplyOnChangeForm(SiteToolbarForm):
    """The same filters, where a single choice is sent as soon as it is made."""

    def __init__(self, *args, **kwargs):
        """Draw the country and the status with ``apply_on_change``."""
        super().__init__(*args, **kwargs)
        self.helper.layout = Layout(
            ToolbarDropdown("country", apply_on_change=True),
            ToolbarDropdown("status", apply_on_change=True),
            ToolbarDropdown("category"),
            ToolbarDropdown("depth"),
        )


def site_row(name, category, country, status, depth, measured):
    """Return one site of the list as a row."""
    return {
        "name": name,
        "category": category,
        "country": country,
        "status": status,
        "depth": Decimal(depth),
        "measured": datetime.date.fromisoformat(measured),
    }


SITES = [
    site_row("Rhine Graben 4", "boreholes", "DE", "published", "2410", "2024-03-12"),
    site_row(
        "Soultz-sous-Forêts GPK2", "wells", "FR", "published", "5000", "2023-11-02"
    ),
    site_row("Larderello North", "wells", "IT", "review", "3200", "2025-01-18"),
    site_row("Gotthard Base 12", "tunnels", "CH", "published", "2300", "2022-06-30"),
    site_row("Kola SG-3", "boreholes", "RU", "draft", "12262", "2021-09-14"),
    site_row("North Sea Probe 7", "marine", "NO", "published", "180", "2024-07-21"),
    site_row("Baltic Probe 2", "marine", "SE", "review", "95", "2025-02-03"),
    site_row("Freiberg Reiche Zeche", "mines", "DE", "published", "230", "2023-05-09"),
    site_row("Konrad Shaft 2", "mines", "DE", "draft", "1232", "2025-04-11"),
    site_row("Groß Schönebeck E", "wells", "DE", "published", "4309", "2022-10-27"),
    site_row("Unterhaching Gt2", "wells", "DE", "review", "3590", "2024-12-01"),
    site_row("Mont Blanc 3", "tunnels", "IT", "published", "2480", "2021-03-19"),
    site_row("Hellisheiði HE-21", "wells", "IS", "published", "2200", "2024-08-08"),
    site_row("Krafla IDDP-1", "boreholes", "IS", "review", "2104", "2023-01-25"),
    site_row("Tyrrhenian Probe 4", "marine", "IT", "draft", "3400", "2025-03-30"),
    site_row("Outokumpu R2500", "boreholes", "FI", "published", "2516", "2022-02-15"),
    site_row("Kiruna Level 1365", "mines", "SE", "published", "1365", "2024-05-17"),
    site_row("Lötschberg Base 6", "tunnels", "CH", "review", "2000", "2023-09-06"),
    site_row("Bad Urach 3", "boreholes", "DE", "published", "4445", "2021-12-03"),
    site_row("Celtic Sea Probe 1", "marine", "IE", "published", "120", "2024-10-29"),
]


def filter_sites(form):
    """Return the sites a bound, valid form lets through, in name order."""
    sites = SITES
    if not form.is_bound or not form.is_valid():
        return sorted(sites, key=lambda site: site["name"])
    data = form.cleaned_data
    if data["q"]:
        sites = [s for s in sites if data["q"].lower() in s["name"].lower()]
    if data["category"]:
        sites = [s for s in sites if s["category"] in data["category"]]
    if data["country"]:
        sites = [s for s in sites if s["country"] == data["country"]]
    if data["status"]:
        sites = [s for s in sites if s["status"] == data["status"]]
    if data["depth"]:
        low, high = data["depth"].start, data["depth"].stop
        sites = [
            s
            for s in sites
            if (low is None or s["depth"] >= low)
            and (high is None or s["depth"] <= high)
        ]
    if data["measured_after"]:
        sites = [s for s in sites if s["measured"] >= data["measured_after"]]
    if data["measured_before"]:
        sites = [s for s in sites if s["measured"] <= data["measured_before"]]
    if data.get("deep_only"):
        sites = [s for s in sites if s["depth"] > 2000]
    return sorted(sites, key=lambda site: site["name"])
