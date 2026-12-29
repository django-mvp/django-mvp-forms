### Changed

- `mvp_forms.widgets` is a package of the mask, multi-part, Tom Select, image, choice and counting widgets. Every name is still imported from `mvp_forms.widgets`. The option checks the widgets and fields share are `mvp_forms.options.Check`, which also takes `Check.positive_number`.

### Added

- Each module of the package states its public names in `__all__`: the names the README documents. Any other name a module defines is internal. Every tag and filter of the `daisyui` tag library other than `daisyui_field` and `daisyui_button` is internal.
