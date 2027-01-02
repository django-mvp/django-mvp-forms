### Changed

- The warning raised when the pack draws a retiring layout object now comes from `mvp_forms.templatetags.daisyui`, not from Django's template library, so a project can turn this package's deprecations into errors with `-W error::DeprecationWarning:mvp_forms`.
