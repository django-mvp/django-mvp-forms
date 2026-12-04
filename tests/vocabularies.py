"""Two small vocabularies for the tests of django-controlled-vocabularies' fields."""

from controlled_vocabularies.models import ConceptScheme, Record

from tests.forms import MINERALS, ROCKS

VOCABULARIES = {
    ROCKS: ("Rocks", "Kinds of rock.", ["Basalt", "Granite", "Shale"]),
    MINERALS: ("Minerals", "Kinds of mineral.", ["Feldspar", "Quartz"]),
}


def labelled(name, **statements):
    """Return the document of a row named ``name`` in English."""
    return {"skos:prefLabel": [{"@value": name, "@language": "en"}], **statements}


def load_vocabularies():
    """Save both vocabularies and their concepts."""
    for uri, (name, definition, concepts) in VOCABULARIES.items():
        scheme = ConceptScheme.objects.create(
            uri=uri,
            default_language="en",
            data=labelled(
                name,
                **{"skos:definition": [{"@value": definition, "@language": "en"}]},
            ),
        )
        for concept in concepts:
            Record.objects.create(
                uri=f"{uri}{concept.lower()}",
                scheme=scheme,
                type=Record.Type.CONCEPT,
                data=labelled(concept),
            )
