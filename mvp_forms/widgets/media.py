"""The media every widget script names: the shared start-up, then the script."""

from django.forms.widgets import Script

__all__ = []


def scripts(name: str) -> list[Script]:
    """Return the media of a widget script: the shared start-up, then the script.

    Both are deferred, so a form drawn in the middle of a page does not stop it
    being parsed, and they run in this order before the page is ready. Django's
    media merging puts the shared start-up on a page once, ahead of every script.

    Args:
        name: The file of the widget's script, in the package's static files.

    Returns:
        The two scripts, in the order they run.
    """
    return [
        Script("mvp_forms/controls.js", defer=True),
        Script(f"mvp_forms/{name}", defer=True),
    ]
