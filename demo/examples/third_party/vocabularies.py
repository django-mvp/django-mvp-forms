"""django-controlled-vocabularies' concept fields, drawn by this package with nothing added."""

from pathlib import Path

from controlled_vocabularies.forms import (
    ConceptChoiceField,
    ConceptsByVocabularyField,
    MultiConceptChoiceField,
)
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django import forms

DISCIPLINES = "http://example.org/disciplines/"
METHODS = "http://example.org/methods/"
REGIONS = "http://example.org/regions/"
# The three vocabularies, as SKOS files that `seed_demo` loads.
FILES = sorted((Path(__file__).parents[2] / "vocabularies").glob("*.ttl"))


class DatasetForm(forms.Form):
    """One concept, several concepts, and a box for each of three vocabularies."""

    discipline = ConceptChoiceField(
        label="Main discipline", help_text="One concept, searched as you type."
    )
    methods = MultiConceptChoiceField(
        required=False, help_text="Several concepts, each with a remove button."
    )
    keywords = ConceptsByVocabularyField(
        [DISCIPLINES, METHODS, REGIONS],
        fields={
            METHODS: ConceptChoiceField(label="Main method", required=True),
            REGIONS: MultiConceptChoiceField(
                required=False, help_text="Where the data was collected."
            ),
        },
        help_text="Keywords from every vocabulary are saved together.",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # A field on a plain form has no model field to take its vocabulary from.
        self.fields["discipline"].widget.vocabulary = DISCIPLINES
        self.fields["methods"].widget.vocabulary = METHODS
        self.helper = FormHelper()
        self.helper.add_input(Submit("submit", "Save"))
