"""The pack installed as the README's install path says, with no django-mvp.

The rest of the suite runs under the demo project's settings, which install
django-mvp. This module draws a form through every layout object and widget in a
separate Python process, under settings that install only Django's
``contenttypes`` and ``auth``, django-crispy-forms and this package.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

import mvp_forms

pytestmark = pytest.mark.slow

REPOSITORY = Path(__file__).resolve().parent.parent
TEMPLATES = Path(mvp_forms.__file__).parent / "templates"
# Templates a supported package draws with; each needs that package installed.
NEEDS_ITS_PACKAGE = {
    "controlled_vocabularies/widgets/concepts_by_vocabulary.html",
    "django_tomselect/tomselect.html",
}
NOT_LOADED = {
    "mvp",
    "mvp_layout",
    "demo",
    "django_cotton",
    "daisy_cotton",
    "django_tomselect",
    "controlled_vocabularies",
    "django_countries",
    "timezone_field",
    "quantityfield",
}


@pytest.fixture(scope="module")
def plain():
    env = {**os.environ, "DJANGO_SETTINGS_MODULE": "tests.plain.settings"}
    env["PYTHONPATH"] = str(REPOSITORY)
    drawn = subprocess.run(
        [sys.executable, "-m", "tests.plain.draw"],
        cwd=REPOSITORY,
        env=env,
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )
    return json.loads(drawn.stdout)


def pack_templates():
    return {
        str(path.relative_to(TEMPLATES))
        for path in TEMPLATES.rglob("*.html")
        if "cotton" not in path.relative_to(TEMPLATES).parts
    }


class TestAPlainInstall:
    def test_every_layout_object_and_widget_is_drawn_without_error(self, plain):
        assert plain.get("error") is None
        assert plain["length"] > 0

    def test_every_pack_template_is_drawn(self, plain):
        missing = pack_templates() - NEEDS_ITS_PACKAGE - set(plain["templates"])

        assert missing == set()

    def test_nothing_of_django_mvp_cotton_or_a_supported_package_is_loaded(self, plain):
        loaded = {module.split(".")[0] for module in plain["modules"]}

        assert loaded & NOT_LOADED == set()
