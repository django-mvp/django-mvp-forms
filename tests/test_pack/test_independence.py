"""What the pack depends on and what it writes: daisyUI only, nothing of django-mvp."""

import ast
import re
from pathlib import Path

import pytest
from django.apps import apps

import mvp_forms
from mvp_forms.modifiers import Modifiers
from tests.forms import (
    DeveloperAttrsForm,
    FieldAndFormWideErrorsForm,
    FormWideErrorsForm,
)
from tests.states import (
    DEVELOPER_CLASS,
    ERRORS_ONLY,
    HELPER_CLASSES,
    classes_in,
    helped,
    supplying_classes,
)

PACKAGE = Path(mvp_forms.__file__).parent
TEMPLATES = sorted((PACKAGE / "templates").rglob("*.html"))
COTTON_COMPONENTS = PACKAGE / "templates" / "cotton"
PLAIN_TEMPLATES = [path for path in TEMPLATES if COTTON_COMPONENTS not in path.parents]
PACK_OWN_TEMPLATES = sorted((PACKAGE / "templates" / "daisyui").rglob("*.html"))
SUPPORTED_PACKAGE_TEMPLATES = sorted(
    (PACKAGE / "templates" / "django_tomselect").rglob("*.html")
)
INLINE_HANDLER = re.compile(r"(?<![\w-])on[a-z]+\s*=", re.IGNORECASE)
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


class TestEmittedClasses:
    def test_the_classes_the_forms_supplied_are_drawn(self, draw):
        soup = draw("{% crispy form %}", form=supplying_classes(DeveloperAttrsForm({})))

        assert {DEVELOPER_CLASS} | HELPER_CLASSES <= classes_in(soup)


class TestModifierTables:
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

    def test_no_template_writes_an_inline_event_handler(self):
        # A policy that forbids inline script blocks every handler written in
        # an attribute, so the control it drives stops working.
        handlers = {
            path.relative_to(PACKAGE).as_posix(): found
            for path in TEMPLATES
            if (found := INLINE_HANDLER.findall(path.read_text()))
        }

        assert handlers == {}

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
            "mvp_forms/dismiss.js",
            "mvp_forms/image-input.js",
            "mvp_forms/imask.js",
            "mvp_forms/partial-date.js",
            "mvp_forms/tomselect.css",
            "mvp_forms/tomselect.js",
            "mvp_forms/toolbar-dropdown.css",
            "mvp_forms/toolbar-dropdown.js",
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
