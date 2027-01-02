"""The helper for a formset whose page adds rows, shared by the widget examples."""

from crispy_forms.helper import FormHelper


class RowsHelper(FormHelper):
    """Draws each row without a form tag, so the page can add rows between them."""

    def __init__(self, *args, **kwargs):
        """Leave out the form tag and the media, which the page draws once."""
        super().__init__(*args, **kwargs)
        self.form_tag = False
        self.include_media = False
