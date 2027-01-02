"""The address of every live example. Each is a page of its own, without the shell."""

from django.urls import path

from demo.examples.custom_fields.coordinate_fields import SiteForm
from demo.examples.custom_fields.coordinate_rows import (
    PlaceModalForm,
    StationLineFormSet,
)
from demo.examples.custom_fields.partial_date_field import SampleForm
from demo.examples.custom_fields.partial_date_rows import (
    VISITS,
    DatesModalForm,
    VisitLineFormSet,
)
from demo.examples.custom_widgets.characters_left import (
    NoteLineFormSet,
    NoteLineHelper,
    OverTheLimitForm,
    SummaryForm,
    TitleForm,
)
from demo.examples.custom_widgets.choice_widgets import (
    CardMarkForm,
    CardsForm,
    ChipsForm,
    FoldedCardsForm,
    ParcelFormSet,
    ParcelHelper,
    PersonalFoldForm,
    PillsForm,
    ScaleForm,
)
from demo.examples.custom_widgets.choice_widgets import SmallForm as SmallChoicesForm
from demo.examples.custom_widgets.choice_widgets import StatesForm as ChoiceStatesForm
from demo.examples.custom_widgets.counted_select import FieldworkForm
from demo.examples.custom_widgets.dynamic_mask import PhoneForm as DynamicPhoneForm
from demo.examples.custom_widgets.image_input import (
    HorizontalForm,
    MasksForm,
    NewRecordForm,
    PickerForm,
    PickerSentBackForm,
    SentBackForm,
    ShapesForm,
    SizesForm,
    StatesForm,
)
from demo.examples.custom_widgets.image_input import (
    ProfileForm as ImageProfileForm,
)
from demo.examples.custom_widgets.mask_rows import PhoneLineFormSet, PhoneModalForm
from demo.examples.custom_widgets.number_mask import InvoiceForm
from demo.examples.custom_widgets.partial_date_input import PartDatesForm
from demo.examples.custom_widgets.partial_date_mask import MaskedDatesForm
from demo.examples.custom_widgets.partial_date_select import SelectDatesForm
from demo.examples.custom_widgets.pattern_mask import ContactForm
from demo.examples.custom_widgets.range_input import (
    CompactRangesForm,
    JoinedRangesForm,
    SearchRangesForm,
    SmallRangesForm,
)
from demo.examples.custom_widgets.regex_mask import AccountForm
from demo.examples.custom_widgets.tom_select import TopicsForm
from demo.examples.custom_widgets.tom_select_open_list import (
    FillOrganisationForm,
    OrganisationForm,
)
from demo.examples.custom_widgets.tom_select_rows import (
    BesideForm,
    TopicLineFormSet,
    TopicModalForm,
)
from demo.examples.formsets.collapsible import (
    MEMBERS,
    MemberFormSet,
    NamedHelper,
    NumberedHelper,
    TitledHelper,
    sent_back,
)
from demo.examples.formsets.stacked import (
    OrderHelper,
    OrderLineFormSet,
    sent_with_every_error,
)
from demo.examples.formsets.table import LINES, CollapsibleHelper
from demo.examples.formsets.table import OrderHelper as TableOrderHelper
from demo.examples.formsets.table import OrderLineFormSet as TableOrderLineFormSet
from demo.examples.formsets.table import TitledHelper as TableTitledHelper
from demo.examples.formsets.table import sent_back as table_sent_back
from demo.examples.formsets.table import (
    sent_with_every_error as table_sent_with_every_error,
)
from demo.examples.layout_objects.accordion import ChosenGroupForm, GroupWithAListForm
from demo.examples.layout_objects.accordion import ProfileForm as AccordionForm
from demo.examples.layout_objects.alert import NoticeForm
from demo.examples.layout_objects.buttons import ActionsForm, HolderForm
from demo.examples.layout_objects.collapsible_fieldsets import BookingForm
from demo.examples.layout_objects.fieldsets import OrderForm
from demo.examples.layout_objects.form_text import EnquiryForm
from demo.examples.layout_objects.form_text_sizes import FormTextSizesForm
from demo.examples.layout_objects.joined_groups import PhoneForm
from demo.examples.layout_objects.joined_search import JoinedSearchForm
from demo.examples.layout_objects.joined_states import JoinedStatesForm
from demo.examples.layout_objects.joined_text import HeatFlowForm
from demo.examples.layout_objects.marked_errors import ApplicationForm
from demo.examples.layout_objects.modal import AddressForm as ModalForm
from demo.examples.layout_objects.multi_field import DeliveryForm
from demo.examples.layout_objects.multi_widget_field import EventForm
from demo.examples.layout_objects.rows_columns import DetailsForm
from demo.examples.layout_objects.tabs import ProfileForm
from demo.examples.layout_objects.toolbar_dropdown import (
    SiteApplyOnChangeForm,
    SiteComponentForm,
    SiteToolbarForm,
)
from demo.examples.layout_objects.toolbar_inline import SiteInlineForm
from demo.examples.modifiers.attached_text import PriceForm
from demo.examples.modifiers.colour import ColouredForm
from demo.examples.modifiers.every_choice import (
    EveryColourForm,
    EverySizeForm,
    EveryVariantForm,
)
from demo.examples.modifiers.field_with_buttons import SearchForm
from demo.examples.modifiers.floating_field import NameForm
from demo.examples.modifiers.floating_labels import SignInForm
from demo.examples.modifiers.floating_states import FloatingStatesForm
from demo.examples.modifiers.inline_field import FilterForm
from demo.examples.modifiers.size import SmallForm
from demo.examples.modifiers.state import StateForm
from demo.examples.modifiers.uneditable_field import ProfileForm as UneditableForm
from demo.examples.modifiers.variant import GhostForm
from demo.examples.rows import RowsHelper
from demo.examples.special_fields.boolean_drawings import (
    CheckboxStatesForm,
    SwitchStatesForm,
    ToggleStatesForm,
)
from demo.examples.special_fields.checkbox_toggle_switch import NotificationsForm
from demo.examples.special_fields.inline_choices import SurveyForm
from demo.examples.special_fields.rating_and_range import ReviewForm
from demo.examples.special_fields.rating_range_choices import (
    RangeChoicesForm,
    RatingChoicesForm,
)
from demo.examples.standard_fields import DISAGREEING, StandardFieldsForm
from demo.examples.third_party.countries import (
    AddressForm,
    CountriesFirstForm,
    FetchedCountriesForm,
)
from demo.examples.third_party.pint import (
    SENT,
    DisabledForm,
    NamedUnitForm,
    QuantitiesForm,
    SizedForm,
)
from demo.examples.third_party.timezone import MeetingForm
from demo.examples.third_party.tomselect import (
    BesideStockForm,
    ResearchForm,
    VisitFormSet,
    VisitHelper,
)
from demo.examples.third_party.tomselect import ModalForm as TomSelectModalForm
from demo.examples.third_party.tomselect import ModifiersForm as TomSelectModifiersForm
from demo.examples.third_party.vocabularies import SENT as VOCABULARIES_SENT
from demo.examples.third_party.vocabularies import DatasetForm
from demo.examples.views import (
    CleanedExampleView,
    ExampleView,
    FormsetExampleView,
    StoredFilesExampleView,
    ToolbarListExampleView,
)

MASKED = "demo/examples/masked_form.html"
TOM_SELECT = "demo/examples/tom_select_form.html"
ROWS = "demo/examples/rows_formset.html"
MODAL = "demo/examples/modal_form.html"
DJANGO_TOMSELECT = "demo/examples/django_tomselect_form.html"

urlpatterns = [
    path(
        "standard-fields/",
        ExampleView.as_view(
            form_class=StandardFieldsForm,
            template_name="demo/examples/plain_form.html",
        ),
    ),
    path(
        "standard-fields-sent/",
        ExampleView.as_view(
            form_class=StandardFieldsForm,
            template_name="demo/examples/plain_form.html",
            sent_data=DISAGREEING,
        ),
    ),
    path(
        "checkbox-toggle-switch/",
        ExampleView.as_view(form_class=NotificationsForm),
    ),
    path("inline-choices/", ExampleView.as_view(form_class=SurveyForm)),
    path("rating-and-range/", ExampleView.as_view(form_class=ReviewForm)),
    path("attached-text/", ExampleView.as_view(form_class=PriceForm)),
    path("field-with-buttons/", ExampleView.as_view(form_class=SearchForm)),
    path("floating-labels/", ExampleView.as_view(form_class=SignInForm)),
    path("floating-field/", ExampleView.as_view(form_class=NameForm)),
    path("inline-field/", ExampleView.as_view(form_class=FilterForm)),
    path("state/", ExampleView.as_view(form_class=StateForm)),
    path("uneditable-field/", ExampleView.as_view(form_class=UneditableForm)),
    path("size/", ExampleView.as_view(form_class=SmallForm)),
    path("colour/", ExampleView.as_view(form_class=ColouredForm)),
    path("variant/", ExampleView.as_view(form_class=GhostForm)),
    path("every-size/", ExampleView.as_view(form_class=EverySizeForm)),
    path("every-colour/", ExampleView.as_view(form_class=EveryColourForm)),
    path("every-variant/", ExampleView.as_view(form_class=EveryVariantForm)),
    path(
        "checkbox-states/",
        ExampleView.as_view(form_class=CheckboxStatesForm, sent_empty=True),
    ),
    path(
        "toggle-states/",
        ExampleView.as_view(form_class=ToggleStatesForm, sent_empty=True),
    ),
    path(
        "switch-states/",
        ExampleView.as_view(form_class=SwitchStatesForm, sent_empty=True),
    ),
    path("rating-choices/", ExampleView.as_view(form_class=RatingChoicesForm)),
    path("range-choices/", ExampleView.as_view(form_class=RangeChoicesForm)),
    path(
        "floating-states/",
        ExampleView.as_view(form_class=FloatingStatesForm, sent_empty=True),
    ),
    path(
        "joined-states/",
        ExampleView.as_view(form_class=JoinedStatesForm, sent_empty=True),
    ),
    path("tabs/", ExampleView.as_view(form_class=ProfileForm)),
    path(
        "marked-errors/",
        ExampleView.as_view(form_class=ApplicationForm, sent_empty=True),
    ),
    path("fieldsets/", ExampleView.as_view(form_class=OrderForm)),
    path("collapsible-fieldsets/", ExampleView.as_view(form_class=BookingForm)),
    path("form-text/", ExampleView.as_view(form_class=EnquiryForm)),
    path("form-text-sizes/", ExampleView.as_view(form_class=FormTextSizesForm)),
    path("rows-columns/", ExampleView.as_view(form_class=DetailsForm)),
    path("multi-field/", ExampleView.as_view(form_class=DeliveryForm)),
    path("button-holder/", ExampleView.as_view(form_class=HolderForm)),
    path("form-actions/", ExampleView.as_view(form_class=ActionsForm)),
    path("joined-groups/", ExampleView.as_view(form_class=PhoneForm)),
    path("joined-search/", ExampleView.as_view(form_class=JoinedSearchForm)),
    path("joined-text/", ExampleView.as_view(form_class=HeatFlowForm)),
    path("multi-widget-field/", ExampleView.as_view(form_class=EventForm)),
    path("accordion/", ExampleView.as_view(form_class=AccordionForm)),
    path("accordion-chosen/", ExampleView.as_view(form_class=ChosenGroupForm)),
    path("accordion-list/", ExampleView.as_view(form_class=GroupWithAListForm)),
    path(
        "modal/",
        ExampleView.as_view(
            form_class=ModalForm, template_name="demo/examples/modal_form.html"
        ),
    ),
    path("alert/", ExampleView.as_view(form_class=NoticeForm)),
    path(
        "formset-stacked/",
        FormsetExampleView.as_view(
            form_class=OrderLineFormSet, helper_class=OrderHelper
        ),
    ),
    path(
        "formset-stacked-errors/",
        FormsetExampleView.as_view(
            form_class=OrderLineFormSet,
            helper_class=OrderHelper,
            sent_data=sent_with_every_error(),
        ),
    ),
    path(
        "formset-collapsible/",
        FormsetExampleView.as_view(
            form_class=MemberFormSet, helper_class=NamedHelper, initial=MEMBERS
        ),
    ),
    path(
        "formset-collapsible-numbered/",
        FormsetExampleView.as_view(
            form_class=MemberFormSet, helper_class=NumberedHelper, initial=MEMBERS
        ),
    ),
    path(
        "formset-collapsible-error/",
        FormsetExampleView.as_view(
            form_class=MemberFormSet,
            helper_class=NamedHelper,
            initial=MEMBERS,
            sent_data=sent_back(),
        ),
    ),
    path(
        "formset-titled/",
        FormsetExampleView.as_view(
            form_class=MemberFormSet, helper_class=TitledHelper, initial=MEMBERS
        ),
    ),
    path(
        "formset-table/",
        FormsetExampleView.as_view(
            form_class=TableOrderLineFormSet, helper_class=TableOrderHelper
        ),
    ),
    path(
        "formset-table-errors/",
        FormsetExampleView.as_view(
            form_class=TableOrderLineFormSet,
            helper_class=TableOrderHelper,
            sent_data=table_sent_with_every_error(),
        ),
    ),
    path(
        "formset-table-titled/",
        FormsetExampleView.as_view(
            form_class=TableOrderLineFormSet,
            helper_class=TableTitledHelper,
            initial=LINES,
        ),
    ),
    path(
        "formset-table-collapsible/",
        FormsetExampleView.as_view(
            form_class=TableOrderLineFormSet,
            helper_class=CollapsibleHelper,
            initial=LINES,
        ),
    ),
    path(
        "formset-table-collapsible-error/",
        FormsetExampleView.as_view(
            form_class=TableOrderLineFormSet,
            helper_class=CollapsibleHelper,
            initial=LINES,
            sent_data=table_sent_back(),
        ),
    ),
    path("partial-date-field/", ExampleView.as_view(form_class=SampleForm)),
    path(
        "coordinate-fields/",
        ExampleView.as_view(form_class=SiteForm, template_name=MASKED),
    ),
    path(
        "pattern-mask/",
        ExampleView.as_view(form_class=ContactForm, template_name=MASKED),
    ),
    path(
        "number-mask/",
        ExampleView.as_view(form_class=InvoiceForm, template_name=MASKED),
    ),
    path(
        "regex-mask/",
        ExampleView.as_view(form_class=AccountForm, template_name=MASKED),
    ),
    path(
        "dynamic-mask/",
        ExampleView.as_view(form_class=DynamicPhoneForm, template_name=MASKED),
    ),
    path(
        "partial-date-mask/",
        ExampleView.as_view(form_class=MaskedDatesForm, template_name=MASKED),
    ),
    path("characters-left/", ExampleView.as_view(form_class=TitleForm)),
    path("characters-left-textarea/", ExampleView.as_view(form_class=SummaryForm)),
    path(
        "characters-left-formset/",
        FormsetExampleView.as_view(
            form_class=NoteLineFormSet,
            helper_class=NoteLineHelper,
            template_name="demo/examples/rows_formset.html",
        ),
    ),
    path(
        "characters-left-over/",
        StoredFilesExampleView.as_view(form_class=OverTheLimitForm),
    ),
    path(
        "image-input/",
        StoredFilesExampleView.as_view(form_class=ImageProfileForm),
    ),
    path(
        "image-input-new/",
        StoredFilesExampleView.as_view(form_class=NewRecordForm),
    ),
    path(
        "image-input-states/",
        StoredFilesExampleView.as_view(form_class=StatesForm),
    ),
    path(
        "image-input-shapes/",
        StoredFilesExampleView.as_view(form_class=ShapesForm),
    ),
    path(
        "image-input-picker/",
        StoredFilesExampleView.as_view(form_class=PickerForm),
    ),
    path(
        "image-input-horizontal/",
        StoredFilesExampleView.as_view(form_class=HorizontalForm),
    ),
    path(
        "image-input-masks/",
        StoredFilesExampleView.as_view(form_class=MasksForm),
    ),
    path(
        "image-input-sizes/",
        StoredFilesExampleView.as_view(form_class=SizesForm),
    ),
    path(
        "image-input-picker-sent-back/",
        StoredFilesExampleView.as_view(form_class=PickerSentBackForm),
    ),
    path(
        "image-input-sent-back/",
        StoredFilesExampleView.as_view(form_class=SentBackForm),
    ),
    path("partial-date-input/", ExampleView.as_view(form_class=PartDatesForm)),
    path("partial-date-select/", ExampleView.as_view(form_class=SelectDatesForm)),
    path(
        "pattern-mask-rows/",
        FormsetExampleView.as_view(
            form_class=PhoneLineFormSet,
            helper_class=RowsHelper,
            template_name=ROWS,
            extra_context={"needs_imask": True},
        ),
    ),
    path(
        "pattern-mask-modal/",
        ExampleView.as_view(
            form_class=PhoneModalForm,
            template_name=MODAL,
            extra_context={
                "needs_imask": True,
                "dialog": "phone-dialog",
                "opens": "Edit the phone number",
            },
        ),
    ),
    path(
        "partial-date-rows/",
        FormsetExampleView.as_view(
            form_class=VisitLineFormSet,
            helper_class=RowsHelper,
            template_name=ROWS,
            initial=VISITS,
        ),
    ),
    path(
        "partial-date-modal/",
        ExampleView.as_view(
            form_class=DatesModalForm,
            template_name=MODAL,
            extra_context={
                "needs_imask": True,
                "dialog": "dates-dialog",
                "opens": "Edit the dates",
            },
        ),
    ),
    path(
        "coordinate-rows/",
        FormsetExampleView.as_view(
            form_class=StationLineFormSet,
            helper_class=RowsHelper,
            template_name=ROWS,
            extra_context={"needs_imask": True},
        ),
    ),
    path(
        "coordinate-modal/",
        ExampleView.as_view(
            form_class=PlaceModalForm,
            template_name=MODAL,
            extra_context={
                "needs_imask": True,
                "dialog": "place-dialog",
                "opens": "Edit the place",
            },
        ),
    ),
    path(
        "tom-select-rows/",
        FormsetExampleView.as_view(
            form_class=TopicLineFormSet, helper_class=RowsHelper, template_name=ROWS
        ),
    ),
    path(
        "tom-select-modal/",
        ExampleView.as_view(
            form_class=TopicModalForm,
            template_name=MODAL,
            extra_context={"dialog": "topic-dialog", "opens": "Edit the topic"},
        ),
    ),
    path(
        "tom-select-beside/",
        ExampleView.as_view(form_class=BesideForm, template_name=DJANGO_TOMSELECT),
    ),
    path(
        "tom-select/",
        ExampleView.as_view(form_class=TopicsForm, template_name=TOM_SELECT),
    ),
    path(
        "tom-select-open-list/",
        ExampleView.as_view(
            form_class=OrganisationForm,
            template_name="demo/examples/tom_select_open_list.html",
        ),
    ),
    path(
        "tom-select-open-list-fill/",
        ExampleView.as_view(
            form_class=FillOrganisationForm,
            template_name="demo/examples/tom_select_open_list_fill.html",
        ),
    ),
    path(
        "tom-select-counted/",
        ExampleView.as_view(form_class=FieldworkForm, template_name=TOM_SELECT),
    ),
    path(
        "toolbar-dropdown/",
        ToolbarListExampleView.as_view(form_class=SiteToolbarForm),
    ),
    path(
        "toolbar-dropdown-component/",
        ToolbarListExampleView.as_view(
            form_class=SiteComponentForm,
            template_name="demo/examples/toolbar_component.html",
        ),
    ),
    path(
        "toolbar-dropdown-apply-on-change/",
        ToolbarListExampleView.as_view(form_class=SiteApplyOnChangeForm),
    ),
    path(
        "toolbar-dropdown-chosen/",
        ToolbarListExampleView.as_view(
            form_class=SiteToolbarForm,
            preset={
                "category": ["boreholes", "wells"],
                "country": "DE",
                "status": "published",
                "measured_after": "2022-01-01",
            },
        ),
    ),
    path(
        "toolbar-dropdown-error/",
        ToolbarListExampleView.as_view(
            form_class=SiteToolbarForm,
            preset={"measured_after": "2025-01-01", "measured_before": "2024-01-01"},
        ),
    ),
    path(
        "toolbar-inline/",
        ToolbarListExampleView.as_view(form_class=SiteInlineForm),
    ),
    path(
        "toolbar-inline-chosen/",
        ToolbarListExampleView.as_view(
            form_class=SiteInlineForm,
            preset={"status": "published", "deep_only": "on", "country": "DE"},
        ),
    ),
    path(
        "toolbar-inline-error/",
        ToolbarListExampleView.as_view(
            form_class=SiteInlineForm, preset={"status": "archived"}
        ),
    ),
    path("range-input/", ExampleView.as_view(form_class=SearchRangesForm)),
    path("range-input-small/", ExampleView.as_view(form_class=SmallRangesForm)),
    path("range-input-joined/", ExampleView.as_view(form_class=JoinedRangesForm)),
    path("range-input-compact/", ExampleView.as_view(form_class=CompactRangesForm)),
    path("choice-scale/", ExampleView.as_view(form_class=ScaleForm)),
    path("choice-pills/", ExampleView.as_view(form_class=PillsForm)),
    path("choice-chips/", ExampleView.as_view(form_class=ChipsForm)),
    path("choice-fold-in-init/", ExampleView.as_view(form_class=PersonalFoldForm)),
    path("choice-cards/", ExampleView.as_view(form_class=CardsForm)),
    path("choice-cards-mark-start/", ExampleView.as_view(form_class=CardMarkForm)),
    path("choice-cards-folded/", ExampleView.as_view(form_class=FoldedCardsForm)),
    path(
        "choice-states/",
        ExampleView.as_view(form_class=ChoiceStatesForm, sent_empty=True),
    ),
    path("choice-small/", ExampleView.as_view(form_class=SmallChoicesForm)),
    path(
        "choice-formset/",
        FormsetExampleView.as_view(
            form_class=ParcelFormSet,
            helper_class=ParcelHelper,
            template_name="demo/examples/choice_formset.html",
        ),
    ),
    path(
        "django-tomselect/",
        CleanedExampleView.as_view(
            form_class=ResearchForm, template_name=DJANGO_TOMSELECT
        ),
    ),
    path(
        "django-tomselect/beside/",
        CleanedExampleView.as_view(
            form_class=BesideStockForm, template_name=DJANGO_TOMSELECT
        ),
    ),
    path(
        "django-tomselect/modifiers/",
        ExampleView.as_view(
            form_class=TomSelectModifiersForm,
            template_name=DJANGO_TOMSELECT,
            sent_data={},
        ),
    ),
    path(
        "django-tomselect/modal/",
        ExampleView.as_view(
            form_class=TomSelectModalForm,
            template_name=DJANGO_TOMSELECT,
            extra_context={"opens": "Edit the country", "dialog": "country-dialog"},
        ),
    ),
    path(
        "django-tomselect/table/",
        FormsetExampleView.as_view(
            form_class=VisitFormSet,
            helper_class=VisitHelper,
            template_name="demo/examples/django_tomselect_formset.html",
        ),
    ),
    path(
        "django-tomselect/fetched/",
        ExampleView.as_view(
            form_class=BesideStockForm,
            template_name="demo/examples/django_tomselect_fetched.html",
        ),
    ),
    path(
        "controlled-vocabularies/",
        ExampleView.as_view(
            form_class=DatasetForm,
            sent_data=VOCABULARIES_SENT,
            template_name="demo/examples/vocabularies_form.html",
        ),
    ),
    path("countries/", ExampleView.as_view(form_class=AddressForm)),
    path("countries/first/", ExampleView.as_view(form_class=CountriesFirstForm)),
    path(
        "countries/fetched/",
        ExampleView.as_view(
            form_class=FetchedCountriesForm, template_name=DJANGO_TOMSELECT
        ),
    ),
    path("pint/", ExampleView.as_view(form_class=QuantitiesForm, sent_data=SENT)),
    path("pint-sizes/", ExampleView.as_view(form_class=SizedForm)),
    path("pint-disabled/", ExampleView.as_view(form_class=DisabledForm)),
    path("pint-named-unit/", ExampleView.as_view(form_class=NamedUnitForm)),
    path("timezone/", ExampleView.as_view(form_class=MeetingForm)),
]
