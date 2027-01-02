# Image input

`ImageInput` draws an image field with its image. The stored image is a thumbnail, and a file the person chooses takes its place before the form is sent. It is chosen by name: the pack draws an `ImageField` with a plain clearable file input unless the field is given this widget, and a `FileField` always keeps that input.

This is the public surface:

- `mvp_forms.widgets.ImageInput`
- the template `mvp_forms/widgets/image.html` and the script `mvp_forms/image-input.js`

```python
from django import forms

from mvp_forms.widgets import ImageInput

from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["photo", "banner"]
        widgets = {
            "photo": ImageInput(show_input=False, aspect_ratio=1, mask="circle"),
            "banner": ImageInput(aspect_ratio=3, horizontal=True),
        }
```

## Options

`ImageInput(attrs=None, *, aspect_ratio=None, height=6, mask=None, show_input=True, show_file_name=False, horizontal=False, align="middle")`. Every option is keyword-only, and a value an option cannot take raises a `ValueError` that names it when the widget is made.

| Option | Takes | What it does |
|---|---|---|
| `aspect_ratio` | a number above zero, such as `1`, `3` or `16 / 9` | The thumbnail's width over its height. The image fills it, cropped as the site would show it. With none the thumbnail is square and the whole image is shown inside it, never enlarged past its own size. |
| `height` | a number above zero | The thumbnail's height in rem. |
| `mask` | the name of a daisyUI mask, such as `"squircle"`, `"circle"` or `"hexagon"` | Adds the classes `mask` and `mask-<name>` to the thumbnail, which drops its border. |
| `show_input` | `True` or `False` | `False` leaves the file input out of sight: the thumbnail is a button, named for the field, that opens the file picker. An empty one reads "Add image", and a stored image shows "Change image" over it while the pointer or the focus is on it. |
| `show_file_name` | `True` or `False` | `True` shows the stored file's name, without the folders it is stored in, as a link to the file. |
| `horizontal` | `True` or `False` | `True` sets the thumbnail beside the input where there is room, and the input under it where there is not. With `False` the thumbnail is always above. |
| `align` | `"top"`, `"middle"` or `"bottom"` | Where the input and its controls sit beside a horizontal thumbnail. |

`height` and `aspect_ratio` are written on the thumbnail as `data-height` and `data-ratio`, and `mvp_forms/image-input.js` sets `height: calc(<height> * 1rem)` and `aspect-ratio: calc(<aspect_ratio>)` on it when the page loads, so the page holds no `style` attribute that a strict Content Security Policy blocks. The browser works out the width from the two. No class has to exist in your stylesheet for any size or shape. Until the script has run, and always on a page without it, the thumbnail has no set size.

The mask classes daisyUI has today are written out in `mvp_forms/widgets/image.py`, so a Tailwind build that imports the package's source file, as [Installation](https://github.com/django-mvp/django-mvp-forms#installation) describes, finds them. A name daisyUI adds later is drawn the same way, and works once your stylesheet has its class.

## What the person sees

- The stored image, with the field's label as its alternative text. A field holding nothing shows a placeholder, and a stored file that will not load is shown as missing rather than as a broken image.
- An optional field holding an image keeps the removal checkbox of a clearable file input, labelled "Remove image", which takes the size and colour stated for the form. A required field has none.
- Choosing an image shows it in the thumbnail and offers "Revert changes", which puts the stored image back and empties the input. A file that is not an image is not previewed, and the person is told it cannot be shown as one. The field still validates what is sent.
- Ticking "Remove image" drops a chosen file and fades the thumbnail. Choosing a file unticks it, since Django refuses a form that asks for both.
- While a change waits, a line under the input says the form must be saved for it to take effect. It is announced politely to assistive technology.
- An error on the field marks the file input invalid, as for any file input. With `show_input=False` the thumbnail's border takes the error colour instead.

## What the image-input script does

`mvp_forms/image-input.js` comes with the form's media, with `mvp_forms/controls.js` before it, needs nothing else on the page and acts once however often the page includes it. It listens on the document, so an image input added later, by a formset or by htmx, is covered with nothing to call. Without it the stored image, the file input and the removal checkbox all work, and only the preview, the revert button, the status line and the thumbnail as a picker are missing.
