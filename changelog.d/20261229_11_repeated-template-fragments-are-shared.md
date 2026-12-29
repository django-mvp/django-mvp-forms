### Changed

- The help text and errors of a field, the error alert of a form or formset, the opening tag of a join, one input of a choice widget, the frames of a point's or range's parts and the hidden error text of a fieldset, tab or accordion group are each one template that the others include. A project that replaces one of the outer templates keeps working. The new templates are `daisyui/messages.html`, `daisyui/error_alert.html`, `daisyui/layout/join_element.html`, `daisyui/layout/error_mark.html`, `mvp_forms/widgets/choice_input.html` and `mvp_forms/widgets/framed_parts.html`.
- A tab, an accordion group and a modal now know that they hold a field in error from the form, and no longer search what they drew for an attribute. Their error marks are drawn as before for a tab, accordion group or modal imported from `mvp_forms.layout`, and by the old search for one imported from `crispy_forms.bootstrap`.
- The names of the parts of a point input are drawn in `text-base-content`, as the names of a range's parts are, in place of daisyUI's faded label colour.
- The help text and errors in the box of each vocabulary of a concepts field are paragraphs, as they are on every other field, in place of a list, and are left out when the form turns errors off, as on every other field.
- The template tag library keeps its tags. The classes they draw with are in `mvp_forms.drawing`, and the formset panels and table in `mvp_forms.formsets`.

### Deprecated

- `mvp_forms.choices` is renamed `mvp_forms.modifiers`. The old module still imports every name, with a `DeprecationWarning`, for one minor version. `StackedForms`, `TablePanel` and `FormsetPanel` are in `mvp_forms.formsets`, and `Choice` is also exported by `mvp_forms.layout`.
