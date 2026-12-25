"""The class lists kept for the suite are read."""

import pytest

from tests.daisyui_classes.reader import class_list, newest, versions


class TestClassLists:
    def test_every_kept_list_is_not_empty(self, daisyui_classes):
        assert daisyui_classes

    def test_versions_are_listed_oldest_first_by_number(self, tmp_path):
        for version in ("5.10", "5.9", "5.0"):
            (tmp_path / f"daisyui-classes-{version}.txt").write_text("btn\n")

        assert versions(tmp_path) == ["5.0", "5.9", "5.10"]
        assert newest(tmp_path) == "5.10"

    def test_comment_lines_are_not_class_names(self, tmp_path):
        (tmp_path / "daisyui-classes-5.3.txt").write_text("# note\nbtn\n\ncard\n")

        assert class_list("5.3", tmp_path) == {"btn", "card"}

    def test_a_version_with_no_list_is_refused(self, tmp_path):
        with pytest.raises(LookupError, match=r"5\.3"):
            class_list("5.3", tmp_path)
