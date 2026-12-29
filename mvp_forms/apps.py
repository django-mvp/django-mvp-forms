"""App configuration for django-mvp-forms."""

from django.apps import AppConfig
from django.core.checks import register
from django.utils.translation import gettext_lazy as _

from mvp_forms.checks import check_template_pack

__all__ = [
    "MvpFormsConfig",
]


class MvpFormsConfig(AppConfig):
    """What a project gets when it adds this package to INSTALLED_APPS.

    The label is set explicitly rather than left to Django's default, which is
    the last segment of the module path. Two installed apps whose paths end in
    the same word collide on that default, and the error names neither of them
    clearly.
    """

    name = "mvp_forms"
    label = "mvp_forms"
    verbose_name = _("Forms")
    tailwind_css = "tailwind/index.css"
    default_auto_field = "django.db.models.BigAutoField"

    def ready(self) -> None:
        """Register the system checks."""
        register(check_template_pack)
