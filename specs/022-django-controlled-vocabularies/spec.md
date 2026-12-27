# FS-022: django-controlled-vocabularies concept fields

**Serves**: G12 (Fields and widgets from popular third-party Django packages draw well in the pack, where the maintainers judge the package worth supporting), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A developer whose project stores concepts from SKOS vocabularies with [django-controlled-vocabularies](https://github.com/FAIR-DM/django-controlled-vocabularies) uses its form fields as they are, and the pack draws them with nothing added. `ConceptChoiceField` and `MultiConceptChoiceField` search a vocabulary as a person types with django-tomselect's widgets, so the pack draws each as any django-tomselect select (FS-021): daisyUI's `select` with the form's size, colour and variant, and a link to `mvp_forms/tomselect.css` after the control, so its list opens below it and can be clicked. `ConceptsByVocabularyField` draws one search box for each vocabulary it names inside one field, which the pack's own field template cannot reach, so the package ships `controlled_vocabularies/widgets/concepts_by_vocabulary.html` in place of django-controlled-vocabularies' own: each box is framed as a field, its label drawn in the pack's label style and the vocabulary's definition, or the help text given to the box's field, drawn under it as the pack's help text; a box whose own field fails lists its errors under itself as `<ul id="<box id>_error">`, the id its select names in `aria-describedby`, and is marked `data-invalid`; and its control is drawn in the theme's error colour from the `aria-invalid="true"` django-controlled-vocabularies writes on its select. Django finds the template when `mvp_forms` is listed before `controlled_vocabularies` in `INSTALLED_APPS`. django-controlled-vocabularies is no dependency of the package, and no module imports it.

## User stories

### US-1 — A developer draws a field that takes one concept or several — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`discipline = ConceptChoiceField(label="Main discipline")` and `methods = MultiConceptChoiceField(required=False)`, each widget given its vocabulary in the form's `__init__`.

**Acceptance scenarios**

1. **Given** a form with a `ConceptChoiceField` or a `MultiConceptChoiceField`, **When** it is drawn through `{{ form|crispy }}` or `{% crispy form %}` while django-tomselect's middleware holds the request, **Then** the field is drawn as any django-tomselect select is, and one link to `mvp_forms/tomselect.css` follows it.
2. **Given** a stock select in the same form, **When** it is drawn, **Then** no link follows it.
3. **Given** a project in which django-controlled-vocabularies is not installed, **When** the pack is installed and a form is drawn, **Then** it is drawn as before, and no module of the package imports django-controlled-vocabularies.

### US-2 — A developer draws a field with a search box for each vocabulary — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`keywords = ConceptsByVocabularyField([ROCKS, MINERALS], fields={ROCKS: ConceptChoiceField(label="Main rock", required=True), MINERALS: MultiConceptChoiceField(required=False)}, help_text="Keywords from both vocabularies")`, with `mvp_forms` listed before `controlled_vocabularies` in `INSTALLED_APPS`.

**Acceptance scenarios**

1. **Given** a form with a `ConceptsByVocabularyField`, **When** it is drawn, **Then** each box is framed with the classes of a field of the pack, and its label, the box's own label or else the vocabulary's name, takes the classes of a field's label and is tied to the box's select.
2. **Given** a vocabulary with a definition, **When** its box is drawn, **Then** the definition is drawn under the box as the pack draws a field's help text, with the id `<box id>_helptext`.
3. **Given** a box whose field was given help text, **When** it is drawn, **Then** that help text is drawn in place of the vocabulary's definition.
4. **Given** each box's select, **When** the field is drawn, **Then** it carries daisyUI's `select` and `w-full`.
5. **Given** a submitted form whose required box was left empty while another box was filled, **When** it is drawn again, **Then** the empty box lists its errors under its help text as `<ul id="<box id>_error">`, is marked `data-invalid`, and its select carries `aria-invalid="true"`.
6. **Given** the same form, **When** the box that was filled is drawn, **Then** it lists no errors and is not marked.
7. **Given** the field, **When** it is drawn, **Then** one link to `mvp_forms/tomselect.css` follows it, however many boxes it holds.

### US-3 — A person searches a vocabulary and picks a concept — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a concept field or a vocabulary's box on a page that loads django-tomselect's files, **When** a person opens its control, **Then** its list opens below the box, above what follows, and the first option can be clicked and becomes the select's value.
2. **Given** a control that takes one concept, **When** it is drawn, **Then** it shows one caret.
3. **Given** a control, **When** a person picks a concept, **Then** the line django-tomselect announces the choice in is read to a screen reader and not shown on the page.

### US-4 — A person sees which vocabulary's box needs attention — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field with a box for each vocabulary, sent with its required box empty, **When** the page is drawn, **Then** that box's border is drawn in the theme's error colour and its errors are listed under it, while the other boxes are not.
2. **Given** that box, **When** a screen reader reads its control, **Then** it is described by the box's help text and errors, through the `aria-describedby` django-controlled-vocabularies' script copies from the select.

## Behaviour

### The fields that take one concept or several

- `ConceptChoiceField` and `MultiConceptChoiceField` are django-tomselect model fields, `TomSelectModelChoiceField` and `TomSelectModelMultipleChoiceField`, with widgets of django-controlled-vocabularies' own that subclass django-tomselect's, so `FieldInput.is_django_tomselect` recognises them and the pack draws them, and links the stylesheet, as FS-021 describes. The developer installs and loads what FS-021 lists for django-tomselect, its middleware included.

### The field with a box for each vocabulary

- `ConceptsByVocabularyField` is a `MultiValueField` whose widget, `ConceptsByVocabularyWidget`, is a `MultiWidget` with a template of its own, so it is not joined (ADR 0063) and the pack frames the whole field. Its parts are django-tomselect widgets, so `FieldInput.stylesheet` writes one link after the field.
- `mvp_forms/templates/controlled_vocabularies/widgets/concepts_by_vocabulary.html` replaces django-controlled-vocabularies' template and reads only the context it hands over: `widget.boxes`, each with `uri`, `id`, `label`, `html`, `help_text` and `errors`. It writes a `<div data-concepts-by-vocabulary>` holding, for each box, a `<div data-vocabulary="<uri>" class="fieldset">`, marked `data-invalid` when the box has errors, with a `<label for="<box id>" class="fieldset-legend">`, the box's control, its help text as `<p id="<box id>_helptext" class="label text-base-content text-wrap">`, and its errors as `<ul id="<box id>_error">`, one `<li>` each (ADR 0075). Which label and which help text a box has, its own or its vocabulary's, is decided by django-controlled-vocabularies.
- A box's errors never reach the field's own errors, so the pack cannot write `select-error` on its select. django-controlled-vocabularies marks the select `aria-invalid="true"`, and `mvp_forms/tomselect.css` draws a Tom Select control over such a select in the theme's error colour (FS-021). The error list keeps django-controlled-vocabularies' id because its script copies the select's `aria-describedby`, which names that list, onto the Tom Select control.
- Django finds the template ahead of django-controlled-vocabularies' only when `mvp_forms` is listed before `controlled_vocabularies` in `INSTALLED_APPS`. It is listed in the README's table "A supported package's templates" (FS-021).

### django-controlled-vocabularies and the package

- No module of the package imports django-controlled-vocabularies (FS-021's shared rules). The development dependencies name `django-controlled-vocabularies>=0.4.0`; no extra names it (https://github.com/django-mvp/django-mvp-forms/issues/341).
- The README's "django-controlled-vocabularies" section describes the three fields and the template.

### How it is tested

- `tests/test_pack/test_controlled_vocabularies.py` draws `ConceptsForm`, a stock select beside the three fields, through both renderers under django-tomselect's middleware, with two small vocabularies loaded by `tests/vocabularies.py` (`load_vocabularies`): each box's frame, label, definition, select class, errors, order of help text and errors, and the one link after each field and none after the stock select.
- `tests/test_controlled_vocabularies_e2e.py` opens the test project's vocabularies page in Chrome (`e2e`, ADR 0046): each control's list can be clicked, a single control draws one caret, the status line is hidden, and a box in error is drawn in the error colour while the other is not.

### Where the demo shows it

- The demo project's django-controlled-vocabularies page, under Third-party support, shows one concept, several concepts and a box for each of three vocabularies, sent with one box left empty (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **The pack replaces the per-vocabulary template** so each box is framed, labelled and described as a field, reading only the context django-controlled-vocabularies hands it (ADR 0075).
- **A box's error state comes from `aria-invalid`**, which the stylesheet draws in the error colour, since the box's errors never reach the field (ADR 0075).
- **The error list keeps django-controlled-vocabularies' id**, which its script names in the control's `aria-describedby`.
- **The single and multiple fields need nothing of their own**: they are django-tomselect controls, linked to the stylesheet as every other is (ADR 0074).

## Out of scope

- How the pack draws a django-tomselect control, the stylesheet, the link it writes after each control, and the rules every supported package shares: FS-021. The rules of `mvp_forms/tomselect.css` all Tom Select controls share: FS-019.
- django-countries: FS-023. django-timezone-field: FS-024. django-pint: FS-025.
- The field frame, label, help text and errors: FS-001. Joined multi-widget parts: FS-002. Replacing one of the pack's own templates: FS-027. Legibility under every theme: FS-026. The demo project and its django-controlled-vocabularies page: FS-028.
- Searching, storing and validating concepts, and the script that copies `aria-describedby`: django-controlled-vocabularies'.

## Code

- `mvp_forms/templates/controlled_vocabularies/widgets/concepts_by_vocabulary.html`
- `mvp_forms/static/mvp_forms/tomselect.css` (`html:root .ts-wrapper:is([aria-invalid="true"] + *)`)
- `mvp_forms/templatetags/daisyui.py` (`FieldInput.is_django_tomselect`, `FieldInput.stylesheet`)
- `pyproject.toml` (`django-controlled-vocabularies>=0.4.0` in the development dependencies)
- Tests: `tests/test_pack/test_controlled_vocabularies.py` (`TestEachBox`, `TestTheSingleFields`), `tests/test_controlled_vocabularies_e2e.py` (`TestTheList`, `TestTheBox`), `tests/vocabularies.py` (`load_vocabularies`), `tests/test_pack/test_tomselect_stylesheet.py` (`TestAControlInError`); forms in `tests/forms.py` (`ConceptsForm`); `tests/urls.py` (`VocabulariesPage`); `tests/template_surface.py` (`SUPPORTED_DIRECTORIES`)
- Demo: `demo/docs/third-party-support/django-controlled-vocabularies.md`; `demo/examples/third_party/vocabularies.py` (`DatasetForm`)
- README: "django-controlled-vocabularies"; "A supported package's templates"
- `CONTEXT.md`: "Supported package"
- ADRs: `docs/adr/0075-the-pack-draws-each-box-of-a-concepts-by-vocabulary-field-as-a-field.md`; `0074-the-pack-links-the-tom-select-stylesheet-after-each-django-tomselect-control.md`, which it follows
