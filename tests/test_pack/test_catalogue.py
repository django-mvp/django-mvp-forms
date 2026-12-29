"""The English catalogue holds every message the package draws."""

import ast
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import mvp_forms

PACKAGE = Path(mvp_forms.__file__).parent
CATALOGUE = Path("locale", "en", "LC_MESSAGES", "django.po")
REPOSITORY = PACKAGE.parent


def msgids(catalogue):
    """Return the messages a catalogue lists, without its header."""
    found = []
    reading = False
    for line in catalogue.read_text(encoding="utf-8").splitlines():
        if line.startswith("msgid "):
            found.append(ast.literal_eval(line.removeprefix("msgid ")))
            reading = True
        elif reading and line.startswith('"'):
            found[-1] += ast.literal_eval(line)
        else:
            reading = False
    return {message for message in found if message}


class TestEnglishCatalogue:
    @pytest.mark.slow
    def test_it_holds_every_message_the_package_marks_for_translation(self, tmp_path):
        if shutil.which("xgettext") is None:
            message = "GNU gettext is not installed, and makemessages runs on it"
            if os.environ.get("CI"):
                pytest.fail(message)
            pytest.skip(message)
        copy = tmp_path / "mvp_forms"
        shutil.copytree(
            PACKAGE, copy, ignore=shutil.ignore_patterns("__pycache__", "static")
        )
        extract = [
            sys.executable,
            "-m",
            "django",
            "makemessages",
            "--locale=en",
            "--settings=tests.settings",
            "--verbosity=0",
        ]

        subprocess.run(  # noqa: S603
            extract,
            cwd=copy,
            env={"PYTHONPATH": str(REPOSITORY), "PATH": os.environ["PATH"]},
            check=True,
        )

        assert msgids(copy / CATALOGUE) == msgids(PACKAGE / CATALOGUE)
