# FS-017 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/016-partial-date-field/planning-notes.md (all of it: the opening and notes 1 to 5)

Notes for research and planning, kept exactly as the old specification recorded them. Research's second topic answers each by name and number. Each note keeps its own number, which the research uses.

## How it might be built

From 016.

Suggestions from the maintainer on how this might be built, in his words. Research answers each
one by name: adopted or not adopted, and why.

### 1. A regex or pattern IMask widget

"I propose two separate widgets. a) a regex or pattern IMask widget"

"A user should not be able to enter a month over 12 in the IMask widget. Allowed days in the
IMask should change based on month."

### 2. A multi-widget on a daisyUI join

"b) a multiwidget that uses a daisyui join and asks for year, month, day separately."

"The number of days in the day widget should react to the selection of both the month and year
field."

### 3. The partial date package

"This does not necessarily have to 'support' the partial_date package but it must validate and
return an ISO date partial string."

### 4. One field with a swappable widget

"On the python side, I would prefer if we use a single field with a swappable widget for a more
consistent experience for users that might wish to switch."

### 5. A select for the year

"the user should be able to designate a select box for the year field too."
