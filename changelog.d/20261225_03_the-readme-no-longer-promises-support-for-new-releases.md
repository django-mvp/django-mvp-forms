### Removed

- The README no longer promises that a new Django, django-crispy-forms or daisyUI release is supported within thirty days, and it no longer lists releases as unsupported. Its "Tested versions" section states plainly what the test suite runs on: Python 3.12 to 3.14, Django 5.2, 6.0 and 6.1, django-crispy-forms 2.7 and daisyUI 5. The package metadata is unchanged.
- The `support_window.py` command, which checked the package's declared versions and looked for new releases, is gone from the repository, and so is the `support-window.toml` file it read. Neither was ever part of the installed package.
