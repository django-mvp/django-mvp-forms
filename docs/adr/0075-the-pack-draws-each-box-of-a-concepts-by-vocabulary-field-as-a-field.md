# ADR 0075 — The pack draws each box of a per-vocabulary concept field as a field

**Status:** accepted

## Decision

The package ships `controlled_vocabularies/widgets/concepts_by_vocabulary.html`, which replaces
django-controlled-vocabularies' template for `ConceptsByVocabularyField`. Each search box is
framed, labelled and described with the classes the pack gives a field, and a box whose own field
fails lists its errors under itself as `<ul id="<box id>_error">` and is marked `data-invalid`.
The template reads only the context django-controlled-vocabularies hands it.

`mvp_forms/tomselect.css` draws any Tom Select control whose select carries
`aria-invalid="true"` in the theme's error colour, as `select-error` draws a stock select.

## Why

The field draws several boxes inside one field, so the pack's own field template frames the whole
field and cannot reach each box. Without the replacement each box's label and definition are
drawn unstyled, unlike every other label and help text in the form. The error list keeps
django-controlled-vocabularies' id because that package's script copies the box's
`aria-describedby` onto the Tom Select control, naming that list.

A box's errors never reach the field's own errors, so the pack cannot write `select-error` on the
box's select. django-controlled-vocabularies marks the select `aria-invalid="true"`, which is
what a reader is told, so the stylesheet draws the error state from it.

## Revisit if

django-controlled-vocabularies draws each box through a form field of its own that the pack can
draw, or changes the context it hands the template.
