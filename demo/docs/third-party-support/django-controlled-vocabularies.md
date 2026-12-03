# django-controlled-vocabularies

[django-controlled-vocabularies](https://github.com/FAIR-DM/django-controlled-vocabularies)
stores concepts from SKOS vocabularies. Its form fields search a vocabulary as you
type with django-tomselect's widgets: `ConceptChoiceField` takes one concept,
`MultiConceptChoiceField` takes several, and `ConceptsByVocabularyField` draws one
search box for each vocabulary it names and saves the concepts together. The pack
draws all three with nothing added to the field.

```{live-example} /examples/controlled-vocabularies/
:title: One concept, several concepts, and a box for each vocabulary

../../examples/third_party/vocabularies.py
../../templates/demo/examples/vocabularies_form.html
```

Each box of the keywords field is drawn as the pack draws a field: its label in
the pack's label style and the vocabulary's definition, or the help text you
gave the box, under it as help text. The form arrives already sent with the
main method left empty, so that box lists its error under itself and its border
is drawn in the theme's error colour. The other boxes keep what was chosen.

The pack follows each control with a link to `mvp_forms/tomselect.css`, so the
page loads only django-tomselect's own files. The per-vocabulary layout comes
from the pack's template `controlled_vocabularies/widgets/concepts_by_vocabulary.html`,
which Django finds when `mvp_forms` comes before `controlled_vocabularies` in
`INSTALLED_APPS`.
