# How the package fits with django-mvp

django-mvp draws its pages with daisyUI and its forms with django-crispy-forms. crispy-forms
decides what a form is made of and where each part goes. A template pack decides what markup each
part is drawn as. This package is the pack that draws them as daisyUI.

| Belongs to | What it does |
| --- | --- |
| django-mvp | The application shell, form views, adding and removing formset rows, and the page templates a form sits in |
| django-crispy-forms | The form helper, the layout objects, `{{ form|crispy }}` and `{% crispy form %}` |
| django-mvp-forms | The daisyUI markup for every field, layout object and formset, plus the widgets and fields that need daisyUI to look right |

The package adds no models, URLs or migrations, and it does not depend on django-mvp. The pack's
templates are plain Django templates, so it works in any project that loads daisyUI 5, with or
without django-cotton. Where django-cotton is installed the package also ships components, which
the guides describe beside the features they serve.

To replace part of what the pack draws, see
[Replacing one template](../developer/replacing-one-template.md).
