"""django-controlled-vocabularies' concept fields, drawn as crispy-forms draws them."""

import pytest
from controlled_vocabularies.forms import (
    ConceptChoiceField,
    ConceptsByVocabularyField,
    MultiConceptChoiceField,
)
from crispy_forms.helper import FormHelper
from django import forms
from django.contrib.auth.models import AnonymousUser
from django.http import HttpResponse
from django.template import Context, Template
from django.templatetags.static import static
from django_tomselect.middleware import TomSelectMiddleware

from tests.forms import MINERALS, ROCKS, ConceptsForm
from tests.vocabularies import load_vocabularies

SOURCES = ["{{ form|crispy }}", "{% crispy form %}"]
BOXES = ["id_keywords_0", "id_keywords_1"]
STYLESHEET = static("mvp_forms/tomselect.css")

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def vocabularies():
    load_vocabularies()


@pytest.fixture
def draw_with_request(rf, parse):
    # django-tomselect draws a model-backed widget in full only while its middleware
    # holds a request.
    def drawing(source, form):
        request = rf.get("/")
        request.user = AnonymousUser()
        template = Template("{% load crispy_forms_tags %}" + source)
        drawn = []

        def respond(request):
            drawn.append(
                template.render(Context({"csrf_token": "token", "form": form}))
            )
            return HttpResponse()

        TomSelectMiddleware(respond)(request)
        return parse(drawn[0])

    return drawing


def box(soup, box_id):
    return soup.find(id=box_id).find_parent(attrs={"data-vocabulary": True})


def box_in_error():
    """A form whose required box is empty while the other box is filled."""
    form = ConceptsForm(
        {"rock": f"{MINERALS}quartz", "keywords_1": [f"{MINERALS}quartz"]}
    )
    form.is_valid()
    return form


def stylesheet_links(element):
    return [
        link["href"] for link in element.find_all("link", attrs={"rel": "stylesheet"})
    ]


@pytest.mark.parametrize("source", SOURCES)
class TestEachBox:
    def test_each_box_is_framed_and_labelled_as_a_field_of_the_pack(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, ConceptsForm())
        stock = soup.find(id="div_id_stock")
        stock_label = stock.find("label", attrs={"for": "id_stock"})

        for box_id in BOXES:
            framed = box(soup, box_id)
            label = framed.find("label", attrs={"for": box_id})
            assert framed["class"] == stock["class"]
            assert label["class"] == stock_label["class"]

    def test_each_box_is_labelled_with_its_own_label(self, draw_with_request, source):
        soup = draw_with_request(source, ConceptsForm())

        labels = [
            box(soup, box_id).find("label", attrs={"for": box_id}).get_text(strip=True)
            for box_id in BOXES
        ]

        assert labels == ["Main rock", "Minerals"]

    def test_each_definition_is_drawn_as_the_help_text_of_the_pack(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, ConceptsForm())
        stock_help = soup.find(id="id_stock_helptext")

        for box_id, definition in zip(
            BOXES, ["Kinds of rock.", "Kinds of mineral."], strict=True
        ):
            help_text = box(soup, box_id).find(id=f"{box_id}_helptext")
            assert help_text.name == stock_help.name
            assert help_text["class"] == stock_help["class"]
            assert help_text.get_text(strip=True) == definition

    def test_each_select_carries_the_packs_select_class(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, ConceptsForm())

        for box_id in BOXES:
            assert {"select", "w-full"} <= set(soup.find(id=box_id)["class"])

    def test_a_box_with_errors_lists_them_under_it_with_their_id(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, box_in_error())

        failed = box(soup, "id_keywords_0")
        errors = failed.find(id="id_keywords_0_error")
        assert errors.name == "div"
        assert [item.get_text(strip=True) for item in errors.find_all("p")] == [
            "Choose a concept in Main rock."
        ]
        assert failed.has_attr("data-invalid")
        assert soup.find(id="id_keywords_0")["aria-invalid"] == "true"

    def test_a_box_describes_its_control_by_its_errors(self, draw_with_request, source):
        soup = draw_with_request(source, box_in_error())

        described = soup.find(id="id_keywords_0")["aria-describedby"].split()

        assert "id_keywords_0_error" in described
        assert all(soup.find(id=each) is not None for each in described)

    def test_a_box_with_no_errors_names_no_error_list_in_its_description(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, box_in_error())

        described = soup.find(id="id_keywords_1").get("aria-describedby", "").split()

        assert "id_keywords_1_error" not in described

    def test_the_help_text_given_to_a_boxs_field_is_drawn_under_it(
        self, draw_with_request, source
    ):
        class HelpedBoxes(forms.Form):
            keywords = ConceptsByVocabularyField(
                [ROCKS, MINERALS],
                fields={
                    ROCKS: ConceptChoiceField(help_text="Pick the main rock"),
                    MINERALS: MultiConceptChoiceField(required=False),
                },
            )

        form = HelpedBoxes()
        form.helper = FormHelper(form)
        form.helper.form_tag = False

        soup = draw_with_request(source, form)

        helped = box(soup, "id_keywords_0").find(id="id_keywords_0_helptext")
        assert helped.get_text(strip=True) == "Pick the main rock"

    def test_a_box_without_errors_lists_none_and_is_not_marked(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, box_in_error())

        passed = box(soup, "id_keywords_1")
        assert passed.find(id="id_keywords_1_error") is None
        assert not passed.has_attr("data-invalid")

    def test_a_boxs_help_text_comes_before_its_errors_as_a_fields_does(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, box_in_error())

        failed = box(soup, "id_keywords_0")
        ids = [element.get("id") for element in failed.find_all(id=True)]
        assert ids.index("id_keywords_0_helptext") < ids.index("id_keywords_0_error")

    def test_the_field_brings_one_link_to_the_stylesheet(
        self, draw_with_request, source
    ):
        soup = draw_with_request(source, ConceptsForm())

        assert stylesheet_links(soup.find(id="div_id_keywords")) == [STYLESHEET]


@pytest.mark.parametrize("source", SOURCES)
class TestTheSingleFields:
    @pytest.mark.parametrize("name", ["rock", "rocks"])
    def test_each_brings_a_link_to_the_stylesheet(
        self, draw_with_request, source, name
    ):
        soup = draw_with_request(source, ConceptsForm())

        assert stylesheet_links(soup.find(id=f"div_id_{name}")) == [STYLESHEET]

    @pytest.mark.parametrize("name", ["rock", "rocks"])
    def test_each_select_carries_the_packs_select_and_width_classes(
        self, draw_with_request, source, name
    ):
        soup = draw_with_request(source, ConceptsForm())

        assert {"select", "w-full"} <= set(soup.find(id=f"id_{name}")["class"])

    def test_a_stock_select_brings_none(self, draw_with_request, source):
        soup = draw_with_request(source, ConceptsForm())

        assert stylesheet_links(soup.find(id="div_id_stock")) == []
