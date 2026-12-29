# FS-027: Replacing one template

**Serves**: G8 (A host project can replace one template without forking the pack)

A developer who wants one part of a form drawn their own way, the required marker, the frame around a field, how a radio group is set out, the table a formset is drawn as, copies that one template from the pack into their project at the same path and changes it. Django's own template loading finds it ahead of the pack's, so every form in the project draws that part their way, everything else is still the pack's, and the next release of the pack still reaches them for every template they did not touch. The replacement needs nothing but the file: no setting of the pack's, no Python and no change to a form. The README lists every template of the pack's own with what it draws, the names it is handed and the route by which a replacement is found, and a check fails when the list and the package differ. A listed template's path and the names it is handed are public: they change only through one minor version in which a replacement at the old path is still drawn and the host project is warned, and the two template tags a copied template relies on, `daisyui_field` and `daisyui_button`, are public in the same way. The markup and the class names inside a template are not, and change freely. The pack adds nothing to a replacement and does not check it: what the replacement draws is the host project's.

## User stories

### US-1 — A developer replaces one template and keeps the rest — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

The README's worked example: a file at `daisyui/required_marker.html` in a directory listed in `TEMPLATES`' `DIRS`, holding `{% load i18n %}{% if field.field.required %} <abbr title="{% translate "required" %}">*</abbr>{% endif %}`, puts that marker on every required field of the project.

**Acceptance scenarios**

1. **Given** a host project with a replacement at the path of the template that frames a field, **When** the pack draws a form, **Then** every field is framed by the replacement and the inputs, the form-wide errors and the buttons are drawn as the pack draws them.
2. **Given** a host project with a replacement at the path of one layout object's template, **When** the pack draws a layout holding that layout object and others, **Then** that layout object is drawn by the replacement and the others are drawn by the pack.
3. **Given** a host project with a replacement for one of the templates that draws a widget, placed where the list says the form renderer finds it, **When** the pack draws a field with that widget, **Then** the widget is drawn by the replacement and its frame is the pack's.
4. **Given** a host project with a replacement for a template that several pack templates include, **When** the pack draws a form through any of them, **Then** each of them draws the replacement in the place of the original.
5. **Given** a host project with a replacement for one template, **When** the same form is drawn through the crispy filter, through the crispy tag and as part of a formset, **Then** the replacement is used in all three.
6. **Given** a replacement that is a copy of the pack's template with a mark added, for any template the pack distributes, **When** the pack draws every form state through it, **Then** the output is the pack's own output plus the mark: every name the copy reads holds what it holds for the pack's template.
7. **Given** a host project whose replacement is taken away, **When** the pack draws the same form, **Then** the form is drawn as it was before the replacement existed.
8. **Given** a form that names a template of its own for one layout object (`template=`), for its fields (a helper's `field_template`) or for the whole form (a helper's `template`), **When** the host project also has a replacement for the pack template that would otherwise have been used, **Then** the form's own template is still the one drawn.
9. **Given** two replacements, one of a template that includes the other, **When** the pack draws a form, **Then** both replacements are used.
10. **Given** a replacement of the frame that leaves out the errors, **When** the pack draws a field in error, **Then** no error is drawn, nothing is added back and nothing is raised.
11. **Given** a widget subclass that names a template of its own, **When** the host project has a replacement for the pack's template for that widget's class, **Then** the subclass is still drawn by its own template.
12. **Given** a template of the host project's own under the pack's directory, at a path the pack does not ship, **When** the pack draws a form, **Then** nothing the pack draws changes.

### US-2 — A developer finds which template to replace and what it is handed — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** the README's "The templates", **When** it is compared with the templates the package distributes under `daisyui/` and `mvp_forms/`, **Then** every one of them has a row, and every row is a template the package distributes or a path on its way out.
2. **Given** any row of the list, **When** a developer reads it, **Then** it says what the template draws, names what the template is handed, and says whether a replacement is found through `TEMPLATES` or through `FORM_RENDERER`.
3. **Given** the names a row says a template is handed, **When** they are compared with the names the pack's own template reads, **Then** the pack's template reads nothing the row leaves out.
4. **Given** the README's worked example of replacing the required marker, **When** it is followed as written, **Then** every required field carries the example's marker, no optional field does, and the pack's own marker is not drawn.
5. **Given** a template found through the form renderer, **When** a developer reads "Replacing one template", **Then** they are told that with Django's default renderer a replacement is found only in an app listed before `mvp_forms`, and that one kept in a `DIRS` directory needs `FORM_RENDERER = "django.forms.renderers.TemplatesSetting"` and `"django.forms"` in `INSTALLED_APPS`.

### US-3 — A developer places a replacement where Django finds it first — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a replacement of a page template in the `templates` directory of an app listed before `mvp_forms`, **When** the pack draws a form, **Then** the replacement is used.
2. **Given** a replacement of a page template, or of a widget template, in an app listed after `mvp_forms`, **When** the pack draws a form, **Then** the pack's own template is used.
3. **Given** a replacement of a widget template in an app listed before `mvp_forms`, **When** the pack draws a form under Django's default form renderer, **Then** the replacement is used.
4. **Given** a replacement of a widget template in a `DIRS` directory, **When** the pack draws a form under Django's default form renderer, **Then** the pack's own template is used.

### US-4 — A contributor is told by the checks when the list and the package disagree — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a template added to the package with no row, a row whose template has gone, a template renamed, or a path with two rows, **When** the test suite runs, **Then** the list check fails and names each path.
2. **Given** a pack template that starts reading a name its row does not give, **When** the test suite runs, **Then** the check fails and names the template and the name.
3. **Given** a widget template listed as found through `TEMPLATES`, or a page template listed as found through `FORM_RENDERER`, **When** the test suite runs, **Then** the check fails for that path.
4. **Given** a pack template that uses a template tag the check cannot read, **When** the test suite runs, **Then** the check refuses it until the check is taught the tag.
5. **Given** a path recorded as withdrawn that the table has no row for, or that the package still distributes, **When** the test suite runs, **Then** the check fails for that path.
6. **Given** a template of a supported package's directory listed in the pack's table, or one of the pack's own listed in the supported packages' table, **When** the test suite runs, **Then** the check fails for that path.

### US-5 — A developer keeps a replacement working across an upgrade — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a replacement written against one release of the pack, **When** the host project upgrades to a later patch or minor release that announces no change to that template, **Then** the replacement is found at the same path and is handed the same names.
2. **Given** a release in which the pack has moved a listed template to another path, **When** a host project still has a replacement at the old path, **Then** the replacement is drawn for that minor version, and a `DeprecationWarning` names the old path and the new one when a form is drawn.
3. **Given** a release in which the pack stops using a listed template, **When** a host project still has a replacement at that path, **Then** the replacement is drawn for that minor version, and a `DeprecationWarning` says nothing replaces it.
4. **Given** a host project with nothing at a path the pack has withdrawn, **When** the pack draws a form, **Then** the template that replaces it, or nothing, is drawn, and no warning is raised.
5. **Given** a release in which the pack renames or withdraws a name a listed template is handed, **When** a replacement still reads the old name, **Then** the old name holds what it held before for one minor version.
6. **Given** a release that changes a listed path or a name a listed template is handed, **When** a developer reads the CHANGELOG for that release and the list, **Then** the CHANGELOG says what changed and what replaces it, and the path on its way out keeps its row saying what replaces it.
7. **Given** a release that only changes the markup or the classes inside one of the pack's templates, **When** a host project has replaced a different template, **Then** the replacement keeps working and the change reaches the rest of the form.

### US-6 — A developer calls the two public template tags in a replacement — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A field template of the host project's own: `{% load daisyui %}{% daisyui_field field as drawn %}<div class="my-field">{{ drawn.render }}</div>`.

**Acceptance scenarios**

1. **Given** a field template of the host project's own that calls `{% daisyui_field field as drawn %}`, **When** the pack draws a form, **Then** `drawn` draws the pack's input for each field, with the pack's classes.
2. **Given** a button template of the host project's own that calls `{% daisyui_button input as drawn %}`, **When** the pack draws a form's buttons, **Then** `drawn.css_class` holds the pack's classes for each button.
3. **Given** a release that renames `daisyui_field` or `daisyui_button`, or one of the options the pack's templates pass `daisyui_field`, **When** a replacement still calls the old name, **Then** it keeps working for one minor version and raises a `DeprecationWarning` naming the new one.
4. **Given** a replacement that calls one of the pack's internal tags or filters, **When** the host project upgrades and that tag is gone, **Then** the template fails with `TemplateSyntaxError` the first time it is drawn.

## Behaviour

### What is public

- Every template the pack distributes under `mvp_forms/templates/daisyui/` and `mvp_forms/templates/mvp_forms/` is public API under Article XI, and there are no private templates among them (ADR 0029). For each, the pack promises its path, what it is asked to draw and the names it is handed. A host project can shadow any path whether the pack lists it or not, because that is how Django finds templates, so the list leaves none out.
- **What "handed" means.** The names the pack's own template reads from outside itself, found by compiling the template and walking its nodes. A value Django or django-crispy-forms supplies, such as `field`, `form` or `widget`, is promised by its name; `drawn` (a `FieldInput`) and `table` (a `FormsetTable`) are the pack's own objects, so each part of them a template reads is promised one level down, as `drawn.is_group` or `table.rows`. A template that sets `drawn` or `table` itself with a tag is not handed it; `daisyui/frame.html` and `daisyui/field_body.html` are handed `drawn` by whichever template includes them. `widget.removal_class` is the one part the pack adds to a value of Django's, named in words in the row of `daisyui/widgets/clearable_file_input.html`. What the pack's own tags read from the context in Python, such as `form_show_labels`, `form_show_errors` and `wrapper_class` for `daisyui_field`, is not written in a template and is outside the list; a replacement that calls a tag gets what the pack's template gets. A name a replacement reads that its row does not give is not promised.
- **Two template tags are public** (ADR 0058): `daisyui_field`, which hands a field's template `drawn`, with the options the pack's templates pass it, such as `prepended=`, `appended=`, `join=`, `disabled=True`, `unlabelled=True`, `inline=True` and `member=True`, and `daisyui_button`, which hands a button's template `drawn` with `drawn.css_class` and, for a `StrictButton`, `drawn.flat_attrs`. Every other tag and filter in `mvp_forms/templatetags/daisyui.py` is internal and may change in any release, a patch release included; a tag that no longer exists fails loudly with `TemplateSyntaxError`, unlike a renamed handed name, which Django draws as nothing.
- **The markup is not public.** The markup a template writes, its class names included, is not part of this surface and may change in any release (Article XI); the class names inside the rendered markup are not public interface, and the pack's name, `daisyui`, is (FS-001). A replacement that copied the old markup keeps drawing it until its owner updates it.
- **Two kinds of template are listed apart or not at all.** A template the pack ships under a supported package's directory, `django_tomselect/tomselect.html` and `controlled_vocabularies/widgets/concepts_by_vocabulary.html`, extends or replaces that package's template of the same path and is listed in the README's second table, "A supported package's templates", with what it draws and how it is found and no `Handed` column (FS-021). The django-cotton components under `mvp_forms/templates/cotton/`, `<c-toolbar-dropdown>` and `<c-toolbar-inline>`, are on neither table: each is documented with its component in the README's toolbar sections, where the component's name and what it takes are public (ADR 0079, FS-020), and `TemplateSurface.distributed` leaves out `cotton/`.

### How a replacement is found

- A replacement is found by Django's template loading and nothing else: the pack has no setting, registry or hook for it (ADR 0029). Every pack template that draws another names it by its listed path, in an `{% include %}` or in `FieldInput.templates` and `FieldInput.inline_templates`, so a replacement of the inner one is used by every template that draws it.
- **Through `TEMPLATES`.** The templates outside `daisyui/widgets/` and `mvp_forms/widgets/` are loaded through django-crispy-forms and the project's template engine: a replacement goes in a directory listed in `DIRS`, or in the `templates` directory of an app listed in `INSTALLED_APPS` before `mvp_forms`.
- **Through `FORM_RENDERER`.** The templates under `daisyui/widgets/` and `mvp_forms/widgets/`, and every template they include, are loaded by the form renderer on a copy of the widget (ADR 0012). Django's default renderer does not read `TEMPLATES`: it looks in Django's own form templates and then in each installed app's `templates` directory, in order, so a replacement is found only in an app listed before `mvp_forms`. A project that keeps it in a `DIRS` directory sets `FORM_RENDERER = "django.forms.renderers.TemplatesSetting"` and adds `"django.forms"` to `INSTALLED_APPS`. An app listed after `mvp_forms` is never used, on either route.
- django-crispy-forms keeps `daisyui/field.html`, `daisyui/uni_form.html`, `daisyui/uni_formset.html`, `daisyui/whole_uni_form.html` and `daisyui/whole_uni_formset.html` in memory once loaded, so a replacement of one of those five added or edited while the development server runs is picked up when it restarts; the README says so.
- `daisyui/layout/tab-link.html` is rendered by django-crispy-forms for every `Tab` and handed to `daisyui/layout/tab.html` as `links`, which the pack's tab template does not draw: a replacement of it shows only where a replacement of `tab.html` draws `links`.
- The README explains the placeholders a replacement must keep for the form's size to reach a container's buttons: the `daisyui-size` class on `daisyui/layout/modal.html`'s close button, which `{% daisyui_sized %}` in `daisyui/display_form.html` replaces (FS-005, FS-006).

### What a replacement is

- A replacement is a whole template: the pack's templates have no blocks to override, and the maintainer declined to add them (https://github.com/django-mvp/django-mvp-forms/issues/91). It stands in for that one template across the whole project.
- It is the host project's own. The pack draws what it draws and adds nothing to it: what it leaves out is left out, and the ties between a label, its input, help text and errors, and anything else the pack promises about its own markup, hold in a replacement only if its author keeps them. Everything outside the replacement is drawn as it is with no replacement in place. A host project that replaces nothing gets the pack's output unchanged.
- django-crispy-forms' own ways for one form to name a template, `template=` on a layout object, a helper's `field_template` and a helper's `template`, keep taking precedence for that form.

### When a listed template changes

- A listed path, and the names a template is handed, change only through one minor version in which the old one still works (ADR 0029). A release that moves a template or stops using one adds the old path to `WITHDRAWN` in `mvp_forms/deprecation.py`, with the path that replaces it or `None`; asks first, where the template is drawn, for the host project's template at the old path, with `{% daisyui_host_template "daisyui/old.html" as name %}` followed by `{% if name %}{% include name %}{% endif %}` in a template, or `host_template` with the form renderer's `get_template` in `FieldInput`; keeps the old path's row in the README's table, saying what replaces it in its `Draws` cell; and says what changed in the CHANGELOG. The release after removes all four.
- `host_template` asks the engine that would draw the template, the including template's engine or the form renderer's, whether a template exists at the old path. The pack no longer ships it, so one found there is the host project's: it is drawn, and a `DeprecationWarning` names the old path and what replaces it, or says nothing does. A project with nothing there is not warned, and Django's cached loader remembers the miss. Python shows a `DeprecationWarning` under a test runner or with `python -W default`.
- A release that renames a name a template is handed supplies both names for that version, with no warning, since the pack cannot see what a replacement reads. A release that renames `daisyui_field` or `daisyui_button`, or one of their options, keeps the old name registered for one minor version, doing what the new one does and raising a `DeprecationWarning` that names it (ADR 0058).
- `WITHDRAWN` is empty: no listed template has been moved or withdrawn, so no draw site asks `host_template` yet. The paths django-crispy-forms chooses, such as `daisyui/field.html` and `daisyui/layout/div.html`, change only if django-crispy-forms changes them, and the pack cannot intercept such a change from a template.

### The list and its checks

- The list is the README's "Replacing one template", whose table "The templates" has one row per template, with the columns *Template*, *Draws*, *Handed* and *Found by*, and whose second table lists the supported packages' templates. It is the statement of what is public (`CONTEXT.md` "Template list"). A feature that adds a template adds its row in the same pull request.
- `TemplateSurface` in `tests/template_surface.py` reads the README's tables and the package. `TemplateSurface.names_read` compiles a template and walks its nodes for the names it reads from outside itself, with `{% for %}`, `{% with %}` and a tag's `as name` binding their own names, `{% include … with name=value %}` reading `value`, and `{% csrf_token %}` reading `csrf_token`; a tag it cannot read raises `UnreadTag`. `TemplateSurface.renderer_route` computes the form renderer route from `FieldInput` and the package's widgets and what they include, not from the directory name. `TemplateSurface.disagreements` returns every way the list and the package differ, and `tests/test_pack/test_template_list.py` requires there to be none.
- `tests/test_pack/test_replacements.py::TestEveryTemplate` replaces every distributed template in turn with a copy of itself and a mark, draws every entry of `STATES`, and requires the output, with the mark taken out and runs of whitespace collapsed, to equal the pack's own.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Every template of the pack's own is public, with the names it reads** (ADR 0029); promising the path alone would let a renamed name break a replacement silently.
- **"Handed" is what the pack's own template reads**, and the pack's objects one level down, found by compiling the template, so the list can be checked.
- **A replacement is found by Django's own template loading**; a setting that maps templates would be a second mechanism.
- **A change goes through one minor version**: a replacement at the old path is still drawn and warned about where the template is drawn, through `WITHDRAWN` and `host_template`.
- **The list lives in the README**, and a test reads it.
- **A replacement is a whole template**, and the host project's own; named blocks were declined.
- **`daisyui_field` and `daisyui_button` are public, and every other tag internal** (ADR 0058).
- **The Cotton components are documented with the component**, not on the template list (ADR 0079).
- **No demo page**: a replacement in the demo would change every page of it.

## Out of scope

- What each template draws: the frame, the form, its errors and the required marker: FS-001. Django's fields and the widget templates under `daisyui/widgets/`: FS-002. Layout objects and buttons: FS-003, FS-004, FS-005. Size and colour: FS-006. The `daisyui-size` placeholder on the modal's close button: FS-005. Formsets and the table a formset is drawn as: FS-007. Each package widget's own template: FS-009, FS-012, FS-014, FS-015, FS-017, FS-018. The retiring layout objects that share `mvp_forms/deprecation.py`: FS-011. The toolbar's templates and its Cotton components: FS-020. A supported package's templates and the rule for them: FS-021, FS-022.
- Legibility under every theme: FS-026. The demo project: FS-028.
- Changing part of a template through blocks; a setting or a registry of replacements; checking what a replacement draws.

## Code

- `mvp_forms/deprecation.py` (`WITHDRAWN`, `host_template`)
- `mvp_forms/drawing.py`, `mvp_forms/templatetags/daisyui.py` (`daisyui_host_template`, `daisyui_field`, `daisyui_button`; `FieldInput.templates`, `FieldInput.inline_templates`)
- `mvp_forms/templates/daisyui/`, `mvp_forms/templates/mvp_forms/` (the listed templates); `mvp_forms/templates/django_tomselect/`, `mvp_forms/templates/controlled_vocabularies/` (the second table); `mvp_forms/templates/cotton/` (not listed)
- Tests: `tests/template_surface.py` (`TemplateSurface`, `UnreadTag`, `SUPPORTED_DIRECTORIES`); `tests/test_pack/test_template_list.py` (`TestTheListMatchesThePackage`, `TestASupportedPackagesTemplates`); `tests/test_pack/test_template_surface.py` (`TestNamesRead`, `TestDistributed`, `TestRendererRoute`, `TestListed`, `TestDisagreements`); `tests/test_pack/test_replacements.py` (`TestEveryTemplate`, `TestTheReplaceFixture`, `TestReplacingOneTemplate`, `TestAReplacementCallingThePublicTags`, `TestWhereAReplacementIsFound`); `tests/test_pack/test_documented_examples.py` (`TestReadmeReplacement`); `tests/test_deprecation.py` (`TestHostTemplate`); `tests/test_templatetags/test_daisyui.py` (`TestDaisyuiHostTemplate`, `TestDaisyuiHostTemplateInAWidget`, `WithdrawnPathWidget`); `tests/test_pack/test_choice_layouts.py::TestPackDrawsTheWidgetAsItIs::test_a_host_projects_replacement_template_is_used`; `tests/host_app/`; `tests/conftest.py` (`replace`, `clear_crispy_template_caches`, `PACK_TEMPLATES`)
- README: "Replacing one template" ("A required marker of your own", "The templates", "A supported package's templates", "When a listed template changes", "The template tags a replacement calls")
- `CONTEXT.md`: "Replacement", "Template list"
- `CONSTITUTION.md`: Article XI
- ADRs: 0012, 0029, 0058, 0079
