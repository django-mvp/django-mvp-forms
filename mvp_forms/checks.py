"""System checks for the settings the template pack needs."""

from typing import Any

from django.conf import settings
from django.core.checks import CheckMessage
from django.core.checks import Warning as CheckWarning

__all__ = []

PACK = "daisyui"


def check_template_pack(app_configs: Any, **kwargs: Any) -> list[CheckMessage]:
    """Warn when ``CRISPY_TEMPLATE_PACK`` is missing or misspelt.

    Without the setting, and with a name crispy-forms cannot find, a form fails
    with crispy-forms' own template errors, which do not say what to set. A
    project may name another pack, since a form can ask for ``daisyui`` itself
    with ``{% crispy form "daisyui" %}``, so no other name is a warning.

    Args:
        app_configs: The apps Django is checking. Not used.
        **kwargs: Whatever else Django passes.

    Returns:
        A warning for a missing setting, or for a case variant of ``daisyui``.
    """
    pack = getattr(settings, "CRISPY_TEMPLATE_PACK", None)
    if pack is None:
        return [
            CheckWarning(
                "CRISPY_TEMPLATE_PACK is not set, so forms are not drawn by "
                "django-mvp-forms.",
                hint=f'Add CRISPY_TEMPLATE_PACK = "{PACK}" to your settings.',
                id="mvp_forms.W001",
            )
        ]
    if isinstance(pack, str) and pack != PACK and pack.lower() == PACK:
        return [
            CheckWarning(
                f'CRISPY_TEMPLATE_PACK is "{pack}", which is not the name of a '
                "template pack.",
                hint=f'The pack is named "{PACK}", in lower case.',
                id="mvp_forms.W002",
            )
        ]
    return []
