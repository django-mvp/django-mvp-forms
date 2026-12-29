"""What the pack depends on and what it writes: daisyUI only, nothing of django-mvp."""

import ast
import re
from functools import partial
from pathlib import Path

import pytest
from crispy_forms.bootstrap import (
    Accordion,
    AccordionGroup,
    Alert,
    AppendedText,
    FieldWithButtons,
    FormActions,
    InlineCheckboxes,
    InlineField,
    InlineRadios,
    Modal,
    PrependedAppendedText,
    PrependedText,
    StrictButton,
    Tab,
    TabHolder,
    UneditableField,
)
from crispy_forms.helper import FormHelper
from crispy_forms.layout import (
    HTML,
    Button,
    ButtonHolder,
    Column,
    Div,
    Fieldset,
    Hidden,
    MultiField,
    MultiWidgetField,
    Reset,
    Row,
    Submit,
)
from django.apps import apps
from django.core.files.uploadedfile import SimpleUploadedFile

import mvp_forms
from mvp_forms.layout import Fieldset as PanelFieldset
from mvp_forms.layout import FormText, Join, ToolbarDropdown, ToolbarInline
from mvp_forms.modifiers import Choice, FormChoices, Modifiers
from tests.forms import (
    ButtonedForm,
    CheckboxForm,
    CheckboxGroupsForm,
    ChoiceWidgetsForm,
    CountriesForm,
    DateSelectsForm,
    DecoratedFieldsForm,
    DeveloperAttrsForm,
    DrawnBooleansForm,
    EveryInputForm,
    FieldAndFormWideErrorsForm,
    FilesForm,
    FloatingForm,
    FormWideErrorsForm,
    HelpedForm,
    ImagesForm,
    InlineCheckboxesForm,
    InlineFieldsForm,
    InlineRadiosForm,
    JoinedEdgesForm,
    JoinedForm,
    LineFormSet,
    MediaForm,
    MultiWidgetsForm,
    RadioGroupsForm,
    RangeInputsForm,
    RangesForm,
    RatingsForm,
    RequiredDrawnBooleanForm,
    RuledLineFormSet,
    SelectsForm,
    StructureForm,
    TextInputsForm,
    ToolbarForm,
    ToolbarInlineForm,
    UncoveredWidgetsForm,
    UneditableFieldsForm,
    UnlabelledSelectsForm,
    ruled_data,
)

PACKAGE = Path(mvp_forms.__file__).parent
TEMPLATES = sorted((PACKAGE / "templates").rglob("*.html"))
COTTON_COMPONENTS = PACKAGE / "templates" / "cotton"
PLAIN_TEMPLATES = [path for path in TEMPLATES if COTTON_COMPONENTS not in path.parents]
PACK_OWN_TEMPLATES = sorted((PACKAGE / "templates" / "daisyui").rglob("*.html"))
SUPPORTED_PACKAGE_TEMPLATES = sorted(
    (PACKAGE / "templates" / "django_tomselect").rglob("*.html")
)
FORBIDDEN_MODULES = {
    "mvp",
    "django_cotton",
    "daisy_cotton",
    "django_tomselect",
    "django_countries",
    "controlled_vocabularies",
    "timezone_field",
    "quantityfield",
    "pint",
}
# The one module that draws a supported package's fields and views may import it.
SUPPORTED_PACKAGE_MODULES = {"countries.py": {"django_countries", "django_tomselect"}}

DEVELOPER_CLASS = "wide"
LABEL_CLASS = "supplied-by-label-class"
FIELD_CLASS = "supplied-by-field-class"
FORM_CLASS = "supplied-by-form-class"
HELPER_CLASSES = {LABEL_CLASS, FIELD_CLASS, FORM_CLASS}
MINE = frozenset({"mine"})
# The class django-countries writes on the flag its widget draws.
FLAG = frozenset({"country-select-flag"})
# The class marking a toolbar row of fields, which the package writes for a page to
# find the row by.
TOOLBAR_INLINE = frozenset({"mvp-toolbar-inline"})
# The classes the toolbar dropdown's own stylesheet styles, and the one a project may
# style (ADR on the toolbar dropdown's classes).
TOOLBAR_DROPDOWN = frozenset(
    {
        "mvp-toolbar-dropdown",
        "mvp-toolbar-dropdown-panel",
        "mvp-toolbar-dropdown-end",
        "mvp-toolbar-dropdown-body",
        "mvp-toolbar-dropdown-foot",
        "toolbar-dropdown-chosen",
    }
)
# Tailwind utilities the pack writes where daisyUI has no class for the job.
# Each is named here so that adding one is a reviewed change.
LAYOUT_UTILITIES = {
    # A range input's frames and separator: proportions and a divider that no
    # daisyUI class carries, written as classes so a policy that blocks inline
    # styles leaves them as they are.
    "[contain:inline-size]",
    "border-current/10",
    "border-solid",
    "border-x-(length:--border)",
    "flex-[2_1_0%]",
    "flex-[3_1_0%]",
    "grid-cols-[3fr_2fr]",
    "mx-3",
    "w-full",
    "flex",
    "flex-col",
    "gap-4",
    "md:flex-row",
    "flex-1",
    "min-w-0",
    "flex-wrap",
    "gap-2",
    "mt-4",
    "overflow-x-auto",
    "w-auto",
    "text-wrap",
    "ms-auto",
    # The toolbar dropdown's panel, sheet grab handle and foot (ADR 0076): spacing,
    # sizes, overflow and layout that no daisyUI class carries.
    "flex-nowrap",
    "mt-2",
    "px-4",
    "flex-auto",
    "flex-none",
    "overflow-visible",
    "mx-auto",
    "min-h-0",
    "max-sm:min-h-11",
    "fixed",
    "pt-3",
    "[&_fieldset:last-of-type]:mb-0",
    "max-sm:px-5",
    "whitespace-nowrap",
    "h-1.5",
    "py-2",
    "max-sm:block",
    "w-10",
    "*:last:mb-0",
    "open:flex",
    "text-[.875rem]",
    "rounded-[999px]",
    "m-0",
    "overflow-y-auto",
    "py-3",
    "border-t",
    # An image input's thumbnail, the band over a picker and the column beside it.
    # daisyUI's avatar has no class for any of them (ADR 0060).
    "absolute",
    "border",
    "bottom-0",
    "break-words",
    "cursor-pointer",
    "flex-row",
    "gap-1",
    "gap-3",
    "gap-x-4",
    "gap-y-1",
    "group",
    "group-focus-within:opacity-100",
    "group-hover:opacity-100",
    "h-auto",
    "inset-x-0",
    "items-center",
    "justify-center",
    "items-end",
    "items-start",
    "max-h-full",
    "max-w-full",
    "min-w-52",
    "object-contain",
    "object-cover",
    "opacity-0",
    "px-2",
    "py-1",
    "relative",
    "shrink-0",
    "size-8",
    "text-center",
    "text-sm",
    "text-xs",
    "transition-opacity",
    "w-fit",
    # The two ends of a range, side by side from the small breakpoint up.
    "grid",
    "sm:grid-cols-2",
    # A fieldset drawn as the panel daisyUI's fieldset documentation shows, and a
    # collapsible fieldset, whose legend daisyUI has no class to move (ADR 0066).
    "-translate-x-1/2",
    "-translate-y-1/2",
    "[.peer:checked~legend_&]:hidden",
    "bg-current",
    "float-left",
    "gap-1.5",
    "h-[0.125em]",
    "hidden",
    "inset-y-0",
    "items-baseline",
    "left-1/2",
    "mb-4",
    "mx-1",
    "p-0",
    "p-4",
    "peer",
    "peer-checked:float-none",
    "peer-checked:grid",
    "peer-checked:ms-3",
    "peer-checked:px-1",
    "peer-checked:py-2",
    "peer-checked:text-xs",
    "peer-checked:w-auto",
    "peer-focus-visible:outline-2",
    "size-[1cap]",
    "sr-only",
    # A toolbar dropdown's button text, chevron and panel surface.
    "font-normal",
    "opacity-60",
    "shadow-xl",
    "top-1/2",
    "w-[0.125em]",
    # A card whose input is disabled is faded and takes no pointer.
    "has-disabled:cursor-not-allowed",
    "has-disabled:opacity-60",
    # Form text, sized and shaded where daisyUI has no text component (ADR 0067).
    "text-base",
    # The scale, pills, chips and cards: what a chosen choice takes in each colour
    # and the layout around them, where daisyUI has no class for the job.
    "checked:bg-neutral",
    "checked:border-neutral",
    "checked:text-neutral-content",
    "has-checked:bg-neutral/10",
    "has-checked:border-neutral",
    "checked:bg-primary",
    "checked:border-primary",
    "checked:text-primary-content",
    "has-checked:bg-primary/10",
    "has-checked:border-primary",
    "checked:bg-secondary",
    "checked:border-secondary",
    "checked:text-secondary-content",
    "has-checked:bg-secondary/10",
    "has-checked:border-secondary",
    "checked:bg-accent",
    "checked:border-accent",
    "checked:text-accent-content",
    "has-checked:bg-accent/10",
    "has-checked:border-accent",
    "checked:bg-info",
    "checked:border-info",
    "checked:text-info-content",
    "has-checked:bg-info/10",
    "has-checked:border-info",
    "checked:bg-success",
    "checked:border-success",
    "checked:text-success-content",
    "has-checked:bg-success/10",
    "has-checked:border-success",
    "checked:bg-warning",
    "checked:border-warning",
    "checked:text-warning-content",
    "has-checked:bg-warning/10",
    "has-checked:border-warning",
    "checked:bg-error",
    "checked:border-error",
    "checked:text-error-content",
    "has-checked:bg-error/10",
    "has-checked:border-error",
    "border-current",
    "checked:before:content-['✓']",
    "font-medium",
    "font-semibold",
    "grid-cols-1",
    "group-has-checked:bg-primary",
    "group-has-checked:text-primary-content",
    "group-has-checked:text-base-content",
    "group-open:hidden",
    "group-open:inline",
    "grow",
    "h-11",
    "h-12",
    "has-focus-visible:outline",
    "inline-flex",
    "inline-grid",
    "justify-between",
    "leading-none",
    "min-h-11",
    "min-h-12",
    "p-3",
    "place-items-center",
    "pt-1",
    "rounded-3xl",
    "rounded-full",
    "size-5",
    "size-9",
    "sm:grid-cols-1",
    "sm:grid-cols-3",
    "text-end",
    "tracking-wide",
    "uppercase",
    "whitespace-normal",
}


def helped(form, **settings):
    form.helper = FormHelper()
    for name, value in settings.items():
        setattr(form.helper, name, value)
    return form


def stating(form, choices):
    form.helper.daisyui = choices
    return form


def supplying_classes(form):
    return helped(
        form, label_class=LABEL_CLASS, field_class=FIELD_CLASS, form_class=FORM_CLASS
    )


def classes_in(soup):
    return {name for tag in soup.find_all(class_=True) for name in tag["class"]}


def imported_modules(path):
    modules = set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            modules.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            modules.add(node.module.split(".")[0])
    return modules


def loaded_libraries(path):
    return {
        name
        for libraries in re.findall(r"{%\s*load\s+([^%]+?)\s*%}", path.read_text())
        for name in libraries.split()
    }


def structured(data=None):
    return StructureForm(
        data,
        layout=(
            Fieldset(
                "Account",
                Div(Row(Column("first"), Column("second")), css_id="box"),
                HTML("<p>Written for {{ who }}</p>"),
                "third",
            ),
            "fourth",
        ),
    )


def collapsed(data=None):
    return StructureForm(
        data,
        layout=(
            PanelFieldset(
                "Account",
                "first",
                collapsible=True,
                open=True,
                description="Only the holder can change these.",
            ),
            PanelFieldset("Contact", "second", collapsible=True),
            PanelFieldset("", "third", description="Kept private."),
        ),
    )


def texted(data=None):
    return StructureForm(
        data,
        layout=(
            FormText("Read this first.", size="large"),
            "first",
            FormText("Between the fields."),
            "second",
            FormText("The small print.", size="small", variant="muted"),
        ),
    )


def buttoned(data=None):
    return StructureForm(
        data,
        layout=(
            "first",
            Hidden("step", "two"),
            FormActions(
                Submit("save", "Save"),
                Reset("clear", "Clear"),
                Button("help", "Help"),
                StrictButton("More", css_id="more"),
            ),
            ButtonHolder(Submit("again", "Again")),
        ),
    )


def everything(data=None):
    return StructureForm(
        data,
        layout=(
            Fieldset(
                "Account",
                Div(Row(Column("first"), Column("second")), css_id="box"),
                HTML("<p>Written for {{ who }}</p>"),
            ),
            MultiField("Contact", "third", css_id="contact"),
            Hidden("step", "two"),
            FormActions(
                Submit("save", "Save"),
                Reset("clear", "Clear"),
                Button("help", "Help"),
                StrictButton("More", css_id="more"),
            ),
            ButtonHolder(Submit("again", "Again")),
        ),
    )


def tabbed(data=None):
    return StructureForm(
        data,
        layout=(
            TabHolder(
                Tab("One", "first", css_class="mine"),
                Tab("Two", Row("second"), Fieldset("Group", "third")),
                Tab("Three", TabHolder(Tab("Inner", "fourth"))),
                css_class="mine",
            ),
        ),
    )


def accordioned(data=None):
    return StructureForm(
        data,
        layout=(
            Accordion(
                AccordionGroup("One", "first", css_class="mine"),
                AccordionGroup("Two", Row("second"), Fieldset("Group", "third")),
                AccordionGroup("Three", "fourth", active=True),
                css_class="mine",
            ),
        ),
    )


def modalled(data=None):
    return StructureForm(
        data,
        layout=(
            Modal(
                "first",
                Row("second"),
                css_id="box",
                css_class="mine",
                title="Details",
                title_class="mine",
            ),
            "third",
        ),
    )


def alerted(data=None):
    return StructureForm(
        data,
        layout=(
            "first",
            Alert("Mind <b>this</b>", css_id="note", css_class="alert-warning mine"),
            Alert("Stay", dismiss=False, block=True),
            "second",
        ),
    )


def attached(data=None):
    return DecoratedFieldsForm(
        data,
        layout=(
            PrependedText("amount", "$"),
            AppendedText("country", "#"),
            PrependedAppendedText("other", "$", ".00"),
        ),
    )


def with_buttons(data=None):
    return DecoratedFieldsForm(
        data,
        layout=(
            FieldWithButtons("amount", StrictButton("Go")),
            FieldWithButtons(
                "country",
                Submit("search", "Search"),
                Button("clear", "Clear"),
                css_id="joined-country",
            ),
            FieldWithButtons("other"),
        ),
    )


def uneditable(data=None):
    return UneditableFieldsForm(
        data,
        layout=(
            UneditableField("account"),
            UneditableField("country"),
            UneditableField("agree"),
            UneditableField("pick"),
            UneditableField("boxes"),
            UneditableField("notes"),
            UneditableField("empty", css_class="mine"),
        ),
    )


def inlined_fields(data=None):
    return InlineFieldsForm(
        data,
        layout=(
            InlineField("name"),
            InlineField("own"),
            InlineField("named"),
            InlineField("marked"),
            InlineField("note"),
            InlineField("country"),
            InlineField("agree"),
            InlineField("pick"),
            InlineField("plain", css_class="mine"),
        ),
    )


def inlined_radios(data=None):
    return InlineRadiosForm(
        data,
        layout=(
            InlineRadios("choice"),
            InlineRadios("grouped"),
            InlineRadios("locked"),
        ),
    )


def inlined_checkboxes(data=None):
    return InlineCheckboxesForm(
        data,
        layout=(
            InlineCheckboxes("choice"),
            InlineCheckboxes("grouped"),
            InlineCheckboxes("locked"),
        ),
    )


def multi_widget(data=None):
    return MultiWidgetsForm(
        data,
        layout=(
            MultiWidgetField(
                "moment", attrs=({"class": "mine"}, {"placeholder": "12:30"})
            ),
            MultiWidgetField("phone", attrs={"data-part": "phone"}),
            "ends",
            "name",
        ),
    )


def helper_buttons():
    return ButtonedForm(
        buttons=(
            Submit("save", "Save"),
            Reset("clear", "Clear"),
            Button("help", "Help"),
        )
    )


def failing_lines():
    return RuledLineFormSet(
        ruled_data(
            {"name": "a", "quantity": "6"},
            {"name": "", "quantity": "6"},
            {"name": "whole", "ref": "bad"},
        )
    )


NOTHING = frozenset()
TOGGLE_AND_SWITCH = FormChoices(
    fields={"notify": Choice(drawing="toggle"), "publish": Choice(drawing="switch")}
)
TOGGLE_AND_SWITCH_IN_ERROR = FormChoices(
    fields={"agree": Choice(drawing="toggle"), "notify": Choice(drawing="switch")}
)
TOGGLE_AND_SWITCH_SIZED = FormChoices(
    size="sm",
    color="primary",
    fields={
        "notify": Choice(drawing="toggle"),
        "publish": Choice(drawing="switch", size="lg", color="accent"),
    },
)
TOGGLE_AND_SWITCH_SIZED_IN_ERROR = FormChoices(
    size="sm",
    color="primary",
    fields={
        "agree": Choice(drawing="toggle"),
        "notify": Choice(drawing="switch", size="xl", color="success"),
    },
)
RATINGS = FormChoices(
    fields={name: Choice(drawing="rating") for name in ("score", "again", "kind")}
)
RANGES = FormChoices(
    fields={name: Choice(drawing="range") for name in ("volume", "ratio", "price")}
)
RATINGS_SIZED = FormChoices(
    size="sm",
    color="primary",
    fields={
        "score": Choice(drawing="rating"),
        "again": Choice(drawing="rating", size="xl", color="success"),
        "kind": Choice(drawing="rating", color="accent"),
    },
)
RANGES_SIZED = FormChoices(
    size="sm",
    color="primary",
    fields={
        "volume": Choice(drawing="range"),
        "ratio": Choice(drawing="range", size="xl", color="success"),
        "price": Choice(drawing="range", color="accent"),
    },
)
EVERY_CHOICE = FormChoices(size="sm", color="primary", variant="ghost")
FLOATING_LABELS = FormChoices(label="floating")
EVERY_BUTTON_CHOICE = FormChoices(
    size="lg", color="accent", button_color="neutral", button_variant="outline"
)
CHOSEN = [
    (kind, name)
    for kind in ("size", "color", "variant")
    for name in Modifiers.names(kind, None)
]
CHOSEN_IN_ERROR = [(kind, name) for kind, name in CHOSEN if kind == "color"]
ONE_MEMBER_FAILS = {"country_code": "+49", "number": ""}
ERRORS_ONLY = "{{ form|as_crispy_errors }}"

CHOICE_WIDGETS_SIZED = FormChoices(size="sm", color="success")

STATES = [
    pytest.param(
        "{% crispy form %}", CountriesForm, FLAG, id="django-countries' fields"
    ),
    pytest.param("{% crispy form %}", RangeInputsForm, NOTHING, id="range inputs"),
    pytest.param(
        "{% crispy form %}",
        partial(RangeInputsForm, {}),
        NOTHING,
        id="range inputs in error",
    ),
    pytest.param(
        "{% crispy form %}",
        partial(RangeInputsForm, show_labels=False),
        NOTHING,
        id="range inputs with labels off",
    ),
    pytest.param(
        "{% crispy form %}",
        partial(RangeInputsForm, choices=FormChoices(size="sm", color="primary")),
        NOTHING,
        id="range inputs, small and coloured",
    ),
    pytest.param(
        "{% crispy form %}",
        partial(UnlabelledSelectsForm, layout=["plain", "single", "counted"]),
        NOTHING,
        id="selects with labels off",
    ),
    pytest.param(
        "{% crispy form %}",
        partial(ToolbarForm, layout=[ToolbarDropdown("status", "category")]),
        TOOLBAR_DROPDOWN,
        id="a toolbar dropdown",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: ToolbarForm(
            {"status": "draft", "depth": "500"},
            layout=[ToolbarDropdown("status"), ToolbarDropdown("depth", align="end")],
        ),
        TOOLBAR_DROPDOWN,
        id="toolbar dropdowns, one set and one in error",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: ToolbarInlineForm(
            {"name": "probe", "depth": "500"},
            layout=[ToolbarInline("status", "name", "depth", "verified")],
        ),
        TOOLBAR_INLINE,
        id="fields in the toolbar row, one in error",
    ),
    pytest.param("{{ form|crispy }}", TextInputsForm, NOTHING, id="unbound"),
    pytest.param(
        "{{ form|crispy }}", lambda: TextInputsForm({}), NOTHING, id="invalid"
    ),
    pytest.param("{{ form|crispy }}", lambda: HelpedForm({}), NOTHING, id="help text"),
    pytest.param(
        "{{ form|crispy }}",
        lambda: FormWideErrorsForm({}),
        NOTHING,
        id="form-wide errors",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: FieldAndFormWideErrorsForm({}),
        NOTHING,
        id="field and form-wide errors",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: DeveloperAttrsForm({}),
        {DEVELOPER_CLASS},
        id="developer class",
    ),
    pytest.param("{{ form|crispy }}", SelectsForm, NOTHING, id="selects"),
    pytest.param(
        "{{ form|crispy }}", lambda: SelectsForm({}), NOTHING, id="invalid selects"
    ),
    pytest.param("{{ form|crispy }}", DateSelectsForm, NOTHING, id="dates"),
    pytest.param(
        "{{ form|crispy }}", lambda: DateSelectsForm({}), NOTHING, id="invalid dates"
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(DateSelectsForm({}), form_show_labels=False),
        NOTHING,
        id="dates without labels",
    ),
    pytest.param("{{ form|crispy }}", CheckboxForm, MINE, id="checkboxes"),
    pytest.param(
        "{{ form|crispy }}", lambda: CheckboxForm({}), MINE, id="invalid checkboxes"
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(CheckboxForm({}), form_show_labels=False),
        MINE,
        id="checkboxes without labels",
    ),
    pytest.param("{{ form|crispy }}", RadioGroupsForm, NOTHING, id="radio groups"),
    pytest.param(
        "{{ form|crispy }}", lambda: RadioGroupsForm({}), NOTHING, id="invalid radios"
    ),
    pytest.param(
        "{{ form|crispy }}", CheckboxGroupsForm, NOTHING, id="checkbox groups"
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: CheckboxGroupsForm({}),
        NOTHING,
        id="invalid checkbox groups",
    ),
    pytest.param("{{ form|crispy }}", FilesForm, NOTHING, id="files"),
    pytest.param(
        "{{ form|crispy }}", lambda: FilesForm({}), NOTHING, id="invalid files"
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: UncoveredWidgetsForm({}),
        NOTHING,
        id="uncovered widgets",
    ),
    pytest.param(
        ERRORS_ONLY, lambda: FormWideErrorsForm({}), NOTHING, id="errors on their own"
    ),
    pytest.param(
        "{{ form.text|as_crispy_field }}",
        lambda: TextInputsForm({}),
        NOTHING,
        id="one field",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(FieldAndFormWideErrorsForm({})),
        NOTHING,
        id="tag",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: supplying_classes(DeveloperAttrsForm({})),
        {DEVELOPER_CLASS} | HELPER_CLASSES,
        id="tag with the helper's classes",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(FormWideErrorsForm({}), form_error_title="Mind this"),
        NOTHING,
        id="tag with a title",
    ),
    pytest.param(
        "{% crispy form %}", structured, NOTHING, id="structural layout objects"
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: structured({}),
        NOTHING,
        id="structural layout objects, invalid",
    ),
    pytest.param("{% crispy form %}", everything, NOTHING, id="all thirteen objects"),
    pytest.param(
        "{% crispy form %}",
        lambda: everything({}),
        NOTHING,
        id="all thirteen objects, invalid",
    ),
    pytest.param("{% crispy form %}", collapsed, NOTHING, id="collapsible fieldsets"),
    pytest.param("{% crispy form %}", texted, NOTHING, id="form text at each size"),
    pytest.param(
        "{% crispy form %}",
        lambda: collapsed({}),
        NOTHING,
        id="collapsible fieldsets, invalid",
    ),
    pytest.param("{% crispy form %}", tabbed, MINE, id="tabs"),
    pytest.param("{% crispy form %}", lambda: tabbed({}), MINE, id="tabs, invalid"),
    pytest.param("{% crispy form %}", accordioned, MINE, id="accordion"),
    pytest.param(
        "{% crispy form %}", lambda: accordioned({}), MINE, id="accordion, invalid"
    ),
    pytest.param("{% crispy form %}", modalled, MINE, id="modal"),
    pytest.param("{% crispy form %}", lambda: modalled({}), MINE, id="modal, invalid"),
    pytest.param("{% crispy form %}", alerted, MINE, id="alert"),
    pytest.param("{% crispy form %}", lambda: alerted({}), MINE, id="alert, invalid"),
    pytest.param("{% crispy form %}", attached, NOTHING, id="attached text"),
    pytest.param(
        "{% crispy form %}",
        lambda: attached({}),
        NOTHING,
        id="attached text, invalid",
    ),
    pytest.param("{% crispy form %}", with_buttons, NOTHING, id="field with buttons"),
    pytest.param(
        "{% crispy form %}",
        lambda: with_buttons({}),
        NOTHING,
        id="field with buttons, invalid",
    ),
    pytest.param("{% crispy form %}", uneditable, MINE, id="uneditable fields"),
    pytest.param(
        "{% crispy form %}",
        lambda: uneditable({}),
        MINE,
        id="uneditable fields, invalid",
    ),
    pytest.param("{% crispy form %}", inlined_fields, MINE, id="inline fields"),
    pytest.param(
        "{% crispy form %}",
        lambda: inlined_fields({}),
        MINE,
        id="inline fields, invalid",
    ),
    pytest.param("{% crispy form %}", multi_widget, MINE, id="multi-widget fields"),
    pytest.param(
        "{% crispy form %}",
        lambda: multi_widget({}),
        MINE,
        id="multi-widget fields, invalid",
    ),
    pytest.param(
        "{{ form|crispy }}", MultiWidgetsForm, NOTHING, id="split date and time"
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: MultiWidgetsForm({}),
        NOTHING,
        id="split date and time, invalid",
    ),
    pytest.param("{% crispy form %}", buttoned, NOTHING, id="buttons in a layout"),
    pytest.param(
        "{% crispy form %}",
        lambda: buttoned({}),
        NOTHING,
        id="buttons in a layout, invalid",
    ),
    pytest.param("{% crispy form %}", inlined_radios, NOTHING, id="inline radios"),
    pytest.param(
        "{% crispy form %}",
        lambda: inlined_radios({}),
        NOTHING,
        id="inline radios, invalid",
    ),
    pytest.param(
        "{% crispy form %}", inlined_checkboxes, NOTHING, id="inline checkboxes"
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: inlined_checkboxes({}),
        NOTHING,
        id="inline checkboxes, invalid",
    ),
    pytest.param(
        "{% crispy form %}", helper_buttons, NOTHING, id="buttons added to the helper"
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(TextInputsForm({}), form_show_labels=False),
        NOTHING,
        id="tag without labels",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(FieldAndFormWideErrorsForm({}), form_show_errors=False),
        NOTHING,
        id="tag without errors",
    ),
    pytest.param(
        "{% crispy form %}",
        ImagesForm,
        NOTHING,
        id="image inputs",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: ImagesForm({}, {"picked": SimpleUploadedFile("notes.txt", b"text")}),
        NOTHING,
        id="image inputs, invalid",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: stating(EveryInputForm(), EVERY_CHOICE),
        NOTHING,
        id="every choice stated, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: stating(EveryInputForm({}), EVERY_CHOICE),
        NOTHING,
        id="every choice stated, invalid, through the tag",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: stating(
            ButtonedForm(
                buttons=(
                    Submit("save", "Save"),
                    Reset("clear", "Clear"),
                    Button("help", "Help"),
                    StrictButton("More"),
                )
            ),
            EVERY_BUTTON_CHOICE,
        ),
        NOTHING,
        id="buttons with every choice stated",
    ),
    pytest.param("{% crispy form %}", LineFormSet, NOTHING, id="stacked formset"),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(LineFormSet(), template="daisyui/table_inline_formset.html"),
        NOTHING,
        id="table formset",
    ),
    pytest.param(
        "{% crispy form %}",
        failing_lines,
        NOTHING,
        id="stacked formset with all three kinds of error",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: helped(failing_lines(), template="daisyui/table_inline_formset.html"),
        NOTHING,
        id="table formset with all three kinds of error",
    ),
    pytest.param(
        "{{ form|as_crispy_errors }}",
        failing_lines,
        NOTHING,
        id="formset-wide errors on their own",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: DrawnBooleansForm(choices=TOGGLE_AND_SWITCH),
        NOTHING,
        id="a toggle and a switch, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: DrawnBooleansForm({}, choices=TOGGLE_AND_SWITCH),
        NOTHING,
        id="a toggle and a switch, bound, through the tag",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: RequiredDrawnBooleanForm({}, choices=TOGGLE_AND_SWITCH_IN_ERROR),
        NOTHING,
        id="a toggle and a switch in error, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: RequiredDrawnBooleanForm({}, choices=TOGGLE_AND_SWITCH_IN_ERROR),
        NOTHING,
        id="a toggle and a switch in error, through the tag",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: DrawnBooleansForm(choices=TOGGLE_AND_SWITCH_SIZED),
        NOTHING,
        id="a toggle and a switch with a size and a colour, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: RequiredDrawnBooleanForm({}, choices=TOGGLE_AND_SWITCH_SIZED_IN_ERROR),
        NOTHING,
        id="a toggle and a switch with a size and a colour in error, through the tag",
    ),
    pytest.param(
        "{% crispy form %}",
        ChoiceWidgetsForm,
        NOTHING,
        id="choice widgets, through the tag",
    ),
    pytest.param(
        "{{ form|crispy }}",
        partial(ChoiceWidgetsForm, {"pill": "2"}, choices=CHOICE_WIDGETS_SIZED),
        NOTHING,
        id="choice widgets with a size and a colour, one in error, through the filter",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: RatingsForm(choices=RATINGS),
        NOTHING,
        id="ratings, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: RatingsForm({"again": "2"}, choices=RATINGS),
        NOTHING,
        id="ratings in error, through the tag",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: RangesForm(choices=RANGES),
        NOTHING,
        id="ranges, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: RangesForm({"volume": "500", "ratio": "2"}, choices=RANGES),
        NOTHING,
        id="ranges in error, through the tag",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: RatingsForm(choices=RATINGS_SIZED),
        NOTHING,
        id="ratings with a size and a colour, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: RatingsForm({"again": "9", "score": "3"}, choices=RATINGS_SIZED),
        NOTHING,
        id="ratings with a size and a colour, in error, through the tag",
    ),
    pytest.param(
        "{{ form|crispy }}",
        lambda: RangesForm(choices=RANGES_SIZED),
        NOTHING,
        id="ranges with a size and a colour, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: RangesForm({"volume": "500", "ratio": "2"}, choices=RANGES_SIZED),
        NOTHING,
        id="ranges with a size and a colour, in error, through the tag",
    ),
    pytest.param(
        "{{ form|crispy }}", MediaForm, NOTHING, id="media, through the filter"
    ),
    pytest.param("{% crispy form %}", MediaForm, NOTHING, id="media, through the tag"),
    pytest.param(
        "{{ form|crispy }}",
        lambda: FloatingForm(choices=FLOATING_LABELS),
        NOTHING,
        id="floating labels, through the filter",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: FloatingForm({}, choices=FLOATING_LABELS),
        NOTHING,
        id="floating labels, invalid, through the tag",
    ),
    pytest.param("{% crispy form %}", JoinedForm, NOTHING, id="joined group"),
    pytest.param(
        "{% crispy form %}",
        lambda: JoinedForm({"country_code": "+99"}),
        NOTHING,
        id="joined group, invalid",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: JoinedForm(show_labels=False),
        NOTHING,
        id="joined group without labels",
    ),
    pytest.param(
        "{% crispy form %}",
        lambda: JoinedEdgesForm(
            {"country_code": "+99"},
            layout=[Join("country_code", "locked", "fixed", "token", css_class="mine")],
        ),
        MINE,
        id="joined group with a disabled, a read-only and a hidden member, invalid",
    ),
    *[
        pytest.param(
            "{% crispy form %}",
            partial(
                JoinedForm,
                layout=[Join("number", HTML("±"), "extension")],
                choices=FormChoices(**{kind: name}),
            ),
            NOTHING,
            id=f"joined group with text at {kind} {name}",
        )
        for kind, name in CHOSEN
    ],
    *[
        pytest.param(
            "{{ form|crispy }}",
            partial(
                FloatingForm, choices=FormChoices(label="floating", **{kind: name})
            ),
            NOTHING,
            id=f"floating labels at {kind} {name}",
        )
        for kind, name in CHOSEN
    ],
    *[
        pytest.param(
            "{% crispy form %}",
            partial(
                FloatingForm, {}, choices=FormChoices(label="floating", **{kind: name})
            ),
            NOTHING,
            id=f"floating labels at {kind} {name}, invalid",
        )
        for kind, name in CHOSEN_IN_ERROR
    ],
    *[
        pytest.param(
            "{% crispy form %}",
            partial(JoinedForm, choices=FormChoices(**{kind: name})),
            NOTHING,
            id=f"joined group at {kind} {name}",
        )
        for kind, name in CHOSEN
    ],
    *[
        pytest.param(
            "{% crispy form %}",
            partial(JoinedForm, ONE_MEMBER_FAILS, choices=FormChoices(**{kind: name})),
            NOTHING,
            id=f"joined group at {kind} {name}, one member invalid",
        )
        for kind, name in CHOSEN_IN_ERROR
    ],
]


class TestEmittedClasses:
    @pytest.mark.parametrize(("source", "build", "supplied"), STATES)
    def test_every_class_the_pack_wrote_is_one_daisyui_defines(
        self, draw, daisyui_classes, source, build, supplied
    ):
        soup = draw(source, form=build())

        written = classes_in(soup) - supplied

        assert written
        assert written <= daisyui_classes | LAYOUT_UTILITIES, written - daisyui_classes

    def test_the_classes_the_forms_supplied_are_drawn(self, draw):
        soup = draw("{% crispy form %}", form=supplying_classes(DeveloperAttrsForm({})))

        assert {DEVELOPER_CLASS} | HELPER_CLASSES <= classes_in(soup)


class TestModifierTables:
    @pytest.mark.parametrize("kind", ["size", "color", "variant"])
    def test_every_class_in_the_table_is_one_daisyui_defines(
        self, daisyui_classes, kind
    ):
        written = {
            name
            for modifiers in Modifiers.tables[kind].values()
            for entry in modifiers.values()
            for name in entry.split()
            if name not in LAYOUT_UTILITIES
        }

        assert written
        assert written <= daisyui_classes, written - daisyui_classes

    def test_every_class_a_label_means_is_one_daisyui_defines(self, daisyui_classes):
        written = set(Modifiers.labels.values())

        assert written
        assert written <= daisyui_classes, written - daisyui_classes


class TestWithoutDjangoMvp:
    def test_the_fixture_leaves_only_the_pack_and_crispy_installed(
        self, without_django_mvp
    ):
        assert {config.name for config in apps.get_app_configs()} == {
            "crispy_forms",
            "mvp_forms",
        }

    @pytest.mark.parametrize("source", ["{{ form|crispy }}", "{% crispy form %}"])
    def test_a_form_is_drawn_with_its_fields_and_its_alert(
        self, draw, without_django_mvp, source
    ):
        soup = draw(source, form=helped(FieldAndFormWideErrorsForm({})))

        assert soup.find(id="id_helped") is not None
        assert soup.find(attrs={"role": "alert"}) is not None

    def test_the_form_wide_errors_are_drawn_on_their_own(
        self, draw, without_django_mvp
    ):
        soup = draw(ERRORS_ONLY, form=FormWideErrorsForm({}))

        assert soup.find(attrs={"role": "alert"}) is not None


class TestDistributedFiles:
    def test_the_package_has_templates_to_check(self):
        assert TEMPLATES

    @pytest.mark.parametrize("path", TEMPLATES, ids=lambda path: path.name)
    def test_no_template_loads_django_mvp_tags(self, path):
        assert not loaded_libraries(path) & {"mvp"}

    @pytest.mark.parametrize("path", PLAIN_TEMPLATES, ids=lambda path: path.name)
    def test_no_template_outside_the_cotton_components_uses_cotton(self, path):
        assert not re.search(r"<c-", path.read_text())
        assert not loaded_libraries(path) & {"cotton"}

    def test_every_template_named_by_a_template_is_the_packs_own(self):
        named = [
            path
            for template in PACK_OWN_TEMPLATES
            for path in re.findall(
                r"{%\s*(?:extends|include)\s+[\"']([^\"']+)[\"']", template.read_text()
            )
        ]

        assert named
        assert all(path.startswith("daisyui/") for path in named)

    def test_a_supported_packages_template_names_only_its_own_path(self):
        named = {
            template: re.findall(
                r"{%\s*(?:extends|include)\s+[\"']([^\"']+)[\"']", template.read_text()
            )
            for template in SUPPORTED_PACKAGE_TEMPLATES
        }

        assert named
        assert all(
            paths == [template.relative_to(PACKAGE / "templates").as_posix()]
            for template, paths in named.items()
        )

    @pytest.mark.parametrize(
        "path", sorted(PACKAGE.rglob("*.py")), ids=lambda path: path.name
    )
    def test_no_module_imports_django_mvp_or_cotton(self, path):
        allowed = SUPPORTED_PACKAGE_MODULES.get(str(path.relative_to(PACKAGE)), set())
        assert not imported_modules(path) & (FORBIDDEN_MODULES - allowed)

    def test_the_package_static_directory_holds_its_own_files_and_tom_select(self):
        files = sorted(
            path.relative_to(PACKAGE / "static").as_posix()
            for path in (PACKAGE / "static").rglob("*")
            if path.is_file()
        )

        assert files == [
            "mvp_forms/characters-left.js",
            "mvp_forms/choice-fold.js",
            "mvp_forms/controls.js",
            "mvp_forms/image-input.js",
            "mvp_forms/imask.js",
            "mvp_forms/partial-date.js",
            "mvp_forms/tomselect.css",
            "mvp_forms/tomselect.js",
            "mvp_forms/toolbar-dropdown.css",
            "mvp_forms/vendor/tom-select/LICENSE",
            "mvp_forms/vendor/tom-select/README.md",
            "mvp_forms/vendor/tom-select/tom-select.complete.min.js",
            "mvp_forms/vendor/tom-select/tom-select.min.css",
        ]
        assert [path for path in PACKAGE.rglob("static") if path.is_dir()] == [
            PACKAGE / "static"
        ]

    def test_no_template_or_module_writes_a_theme(self):
        written = [
            path.name
            for path in [*TEMPLATES, *PACKAGE.rglob("*.py")]
            if re.search(r"data-theme|theme-controller", path.read_text())
        ]

        assert not written
