# FS-013 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/020-characters-left/planning-notes.md (all of it)

Notes for research and planning, kept exactly as the old specification recorded them. Research's second topic answers each by name. A D-number refers to the section of the same number in [decisions.md](decisions.md).

## Notes for planning

From 020.

Things to consider when this feature is planned. Each one is answered by name in `research.md`.

### The line and the fields it acts on

The design of the line is settled: hidden until a few characters are left, then a line under the
field saying how many, driven by `data-` attributes on the input and a script that listens on the
document, so it survives htmx swaps and rows added later. Eight characters left is the number it
was designed and tried with.

The line is not offered on Tom Select controls (`decisions.md`, D4). The script must leave a Tom
Select control's typing box alone, including one inside a field that also has a text input with
the line turned on.

### What assistive technology hears

The line is announced to screen readers politely, not on every keystroke.

### How the line is turned on

How the line is turned on is open: a setting on the package's widgets, widgets of the package's
own for a text input and a textarea, or attributes a helper returns. Whatever is chosen has to put
the script in the form's media, as the README promises for every widget that needs one, and a
helper that returns attributes alone cannot.

### Line breaks in a textarea

A textarea's line breaks are counted as one by the browser and as two by Django's `max_length`
validation (checked, `research.md`). The line has to follow the field's count, so either the
script counts the breaks as the field will, or the field counts them as the browser does. Look at
how Django itself and other packages have handled this before choosing.

### Translations

Translations need the plural forms of the language. A pair of "one" and "other" strings is wrong
in many languages. Writing the line's words for each count the line can show, or Django's
JavaScript catalogue, are two ways to look at.
