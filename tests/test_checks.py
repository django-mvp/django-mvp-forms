"""The system checks of the template pack setting."""

import pytest
from django.apps import apps
from django.core.checks import Warning as CheckWarning
from django.core.checks.registry import registry
from django.test import override_settings

from mvp_forms.checks import check_template_pack


class TestTheTemplatePackSetting:
    def test_the_pack_selected_by_its_name_raises_nothing(self):
        with override_settings(CRISPY_TEMPLATE_PACK="daisyui"):
            assert check_template_pack(None) == []

    @pytest.mark.parametrize("pack", ["bootstrap5", "tailwind", "daisyui-custom"])
    def test_another_pack_raises_nothing_because_a_form_may_name_the_pack(self, pack):
        with override_settings(CRISPY_TEMPLATE_PACK=pack):
            assert check_template_pack(None) == []

    def test_a_missing_setting_is_a_warning_that_names_it(self):
        with override_settings():
            from django.conf import settings

            del settings.CRISPY_TEMPLATE_PACK

            (warning,) = check_template_pack(None)

        assert isinstance(warning, CheckWarning)
        assert warning.id == "mvp_forms.W001"
        assert "CRISPY_TEMPLATE_PACK" in warning.msg

    @pytest.mark.parametrize("pack", ["DaisyUI", "DAISYUI", "daisyUI"])
    def test_a_case_variant_of_the_name_is_a_warning_that_gives_the_name(self, pack):
        with override_settings(CRISPY_TEMPLATE_PACK=pack):
            (warning,) = check_template_pack(None)

        assert warning.id == "mvp_forms.W002"
        assert '"daisyui"' in warning.hint

    def test_the_app_registers_the_check_with_django_when_it_is_ready(self):
        registry.registered_checks.discard(check_template_pack)

        apps.get_app_config("mvp_forms").ready()

        assert check_template_pack in registry.registered_checks
