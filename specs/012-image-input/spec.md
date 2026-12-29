# FS-012: Image input with a thumbnail

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

`ImageInput` is a widget a developer names for an image field, such as a profile photo or a banner. The person editing the record sees the stored image as a thumbnail, and an image they choose takes its place before the form is sent. They can put the stored image back, or ask for it to be removed, and are told that the form has to be saved for either to take effect. The developer gives the thumbnail the shape and height the image has on their site, a daisyUI mask, and a place beside the input, can leave the file input out so the thumbnail itself opens the file picker, and chooses whether the stored file's name is shown. The widget is a clearable file input underneath, drawn with daisyUI's `avatar`, and brings one script in its media; without the script the stored image, the file input and the removal checkbox all still work.

## User stories

### US-1 — A developer gives an image field a thumbnail — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

```python
widgets = {"photo": ImageInput(show_input=False, aspect_ratio=1, mask="circle")}
```

**Acceptance scenarios**

1. **Given** an image field with `ImageInput` holding an image, **When** the form is drawn by the pack, **Then** the stored image is shown as a thumbnail whose alternative text is the field's label as plain text, with the pack's file input and, where the field is optional, the removal checkbox labelled "Remove image".
2. **Given** the same field holding nothing, **When** the form is drawn, **Then** no image is shown, the thumbnail shows a placeholder, and no removal checkbox is offered. **Given** a required field holding an image, **When** the form is drawn, **Then** no removal checkbox is offered.
3. **Given** `aspect_ratio` and `height`, **When** the form is drawn, **Then** the thumbnail is that ratio and that height in rem, and the image fills it. **Given** neither, **When** the form is drawn, **Then** the thumbnail is square and six rem high, and the whole image is shown inside it.
4. **Given** `mask="<name>"`, **When** the form is drawn, **Then** the thumbnail carries daisyUI's `mask` and `mask-<name>` and no border.
5. **Given** `show_file_name=True` and a field holding an image, **When** the form is drawn, **Then** the stored file's name is shown without its folders, as text, as a link to the file. Without it no name is shown.
6. **Given** `horizontal=True`, **When** the form is drawn where there is room, **Then** the thumbnail sits beside the input, with the input under it where there is not, and `align` sets the input at the top, middle or bottom beside it. With `horizontal=False` the thumbnail is always above.
7. **Given** an option set to a value it cannot take, **When** the widget is made, **Then** a `ValueError` names the option.
8. **Given** the widget, **When** its media is read, **Then** it names `mvp_forms/image-input.js` and nothing else.
9. **Given** an error on the field, **When** the form is drawn, **Then** the file input is marked invalid, and with `show_input=False` the thumbnail's border takes the error colour. The removal checkbox takes the size and colour stated for the form (FS-006).

### US-2 — A person replaces, reverts or removes an image before saving — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a person who chooses an image file, **When** it is chosen, **Then** the thumbnail shows it, a line under the input says the form must be saved for the change to take effect, announced politely, and "Revert changes" is offered.
2. **Given** a chosen image, **When** the person reverts, **Then** the stored image is shown again, or the placeholder in a field that held none, and the file input is emptied.
3. **Given** a person who ticks "Remove image", **When** it is ticked, **Then** a chosen file is dropped, the thumbnail fades and the person is told the form must be saved. **When** they choose a file afterwards, **Then** the checkbox is unticked, because Django refuses a form that asks for both. **When** they untick it, **Then** the message goes.
4. **Given** a person who chooses a file that is not an image, **When** it is chosen, **Then** no preview is shown and the person is told the file cannot be shown as an image. The field still validates what is sent.
5. **Given** a stored image whose file can no longer be loaded, **When** the form is drawn, **Then** the thumbnail shows that the image is missing rather than a broken image.

### US-3 — A person opens the file picker from the thumbnail — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** `show_input=False`, **When** the form is drawn and its script has run, **Then** the file input is out of sight and out of the tab order, and the thumbnail is a button named for the field ("Photo: Add image", or "Photo: Change image" over a stored image) that opens the file picker from the pointer or the keyboard.
2. **Given** a stored image, **When** the pointer or the focus is on the thumbnail, **Then** "Change image" is shown over it.
3. **Given** a disabled field, **When** it is drawn, **Then** the thumbnail button is disabled.
4. **Given** an image input added to the page later, by a formset or htmx, **When** it appears, **Then** its thumbnail is prepared as a picker with nothing to call.
5. **Given** a page without the script, **When** the form is drawn, **Then** the file input stays where it is and works.

## Behaviour

### The widget

- `ImageInput(attrs=None, *, aspect_ratio=None, show_input=True, show_file_name=False, horizontal=False, align="middle", height=6, mask=None)` (`mvp_forms/widgets/image.py`) subclasses `ClearableFileInput`, with `template_name = "mvp_forms/widgets/image.html"`, `clear_checkbox_label` "Remove image" and `initial_text` "Current image". The pack does not draw every `ImageField` with it: it is chosen by name, and a `FileField` keeps the clearable file input (FS-002 US-6). Every option is keyword-only and checked when the widget is made: `aspect_ratio` and `height` a number above zero, `show_input`, `show_file_name` and `horizontal` `True` or `False`, `align` one of `"top"`, `"middle"` and `"bottom"`, `mask` text (ADR 0060).
- The thumbnail is daisyUI's `avatar` with `avatar-placeholder`. Its height and ratio are written as `data-height` and `data-ratio`, with a point under any language, and `image-input.js` sets `height: calc(<height> * 1rem)` and `aspect-ratio: calc(<aspect_ratio>)` on it when the page loads, with no width. The page holds no `style` attribute, so a Content-Security-Policy that forbids inline styles leaves the size and shape as they are; until the script has run, and on a page without it, the thumbnail has no set size.
- The mask classes daisyUI has are written out in `mvp_forms/widgets/image.py`, so a Tailwind build that imports the package's source file finds them (FS-001 US-7). A mask name daisyUI adds later is drawn the same way and works once the project's stylesheet has its class.
- The pack draws the widget through its file-input path: the file input carries `file-input` and its modifiers, and `FieldInput.add_file_context` adds the removal checkbox's classes and the label as plain text to the widget's context. The thumbnail's border, layout and the band shown over a picker are Tailwind utilities named in the class test.
- Every word it draws ("Remove image", "Current image", "No image", "Add image", "Change image", "Image not found", "No preview", "Revert changes", the saving and unreadable messages, and the picker's name) is in the package's catalogue (FS-001 US-10).

### The script

- `mvp_forms/image-input.js` comes with the form's media and needs nothing else on the page. It acts once however often the page includes it, and listens on the document, so an input added later is covered. It previews a chosen image, offers to revert it, keeps choosing a file and ticking the removal checkbox apart, writes the status line into a polite live region, shows a stored image that will not load as missing, and with `show_input=False` hides the file input and reveals the thumbnail as a button. It is tested in Chrome (ADR 0046).
- The status region is shown at the moment it is written, so a screen reader may miss its first announcement (https://github.com/django-mvp/django-mvp-forms/issues/346).

### Where to see it

- The demo project's Image input page, under Custom widgets, shows the widget with each of its options (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **The widget is chosen by name**, because a preview needs a script, and a script reaches the page only through a widget's media.
- **The thumbnail is daisyUI's `avatar`**, sized by the script from its options, so no class has to exist for any size or shape, and no width is written that could disagree with the ratio.
- **The script never lets a chosen file and a ticked removal checkbox stand together**, because Django refuses the form.
- **Without the script, everything but the preview works.**

## Out of scope

- The clearable file input every other file field keeps: FS-002. Size and colour of the removal checkbox: FS-006. The demo page: FS-028.
- Cropping an image in the browser before it is sent (https://github.com/django-mvp/django-mvp-forms/issues/326).

## Code

- `mvp_forms/widgets/image.py` (`ImageInput`), `mvp_forms/templates/mvp_forms/widgets/image.html`, `mvp_forms/static/mvp_forms/image-input.js`
- `mvp_forms/drawing.py` (`FieldInput.add_file_context`)
- Tests: `tests/test_widgets.py` (`TestImageInput`), `tests/test_pack/test_file_inputs.py` (`TestImageInput`), `tests/test_image_input_e2e.py` (`TestChoosingAFile`, `TestRemovingTheStoredImage`, `TestAStoredFileThatIsGone`, `TestTheThumbnailAsThePicker`, `TestThePage`)
- Demo: `demo/docs/custom-widgets/image-input.md`, `demo/examples/custom_widgets/image_input.py`
- README: "Image input"
- ADR: `docs/adr/0060-an-image-input-draws-its-thumbnail-from-its-options.md`
