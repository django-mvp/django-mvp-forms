# django-controlled-vocabularies

The pack draws the concept fields of [django-controlled-vocabularies](https://github.com/FAIR-DM/django-controlled-vocabularies), which search a SKOS vocabulary as you type with django-tomselect's widgets. `ConceptChoiceField` and `MultiConceptChoiceField` are drawn as any django-tomselect select is, as [django-tomselect](https://github.com/django-mvp/django-mvp-forms/blob/main/docs/developer/django-tomselect.md#django-tomselect) describes, so install and load what it lists. django-controlled-vocabularies is not a dependency of the package and no module of the package imports it.

`ConceptsByVocabularyField` draws one search box for each vocabulary it names. The pack replaces its template, `controlled_vocabularies/widgets/concepts_by_vocabulary.html`, so that each box is drawn as the pack draws a field:

- the box is framed as a field and its label is drawn in the pack's label style
- the vocabulary's definition, or the help text given to the box's field, is drawn under it as the pack's help text
- a box whose own field fails lists its errors under itself as `<ul id="<box id>_error">`, the id its select names in `aria-describedby`, and is marked `data-invalid`, while its select carries `aria-invalid="true"` and its control is drawn in the theme's error colour

Django finds the pack's template when `mvp_forms` is listed before `controlled_vocabularies` in `INSTALLED_APPS`. The pack links `mvp_forms/tomselect.css` once after the field, so its boxes open below themselves and can be clicked.
