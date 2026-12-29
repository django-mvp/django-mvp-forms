# FS-017: Partial dates

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches)

Research data often records a date to the year or the month only, because that is all the source says: a letter dated 1894, a sample collected in March 2021. A developer adds `PartialDateField` to a form, and whatever a person submits, the form's cleaned data holds padded ISO text for a date that exists (`2021`, `2021-03` or `2021-03-14`), or the field reports an error with a code of its own. Every option is stated on the field: the lowest and highest resolution it accepts (`min_resolution`, `max_resolution`) and the earliest and latest date (`min_value`, `max_value`). With no widget named the field is a plain text input and its form needs no script. A developer may name one of three widgets, each taking `attrs` and nothing else, and the field tells whichever it is given what was stated, so changing widget is changing one name. `PartialDateMaskInput` is one text input masked through IMask by the mask script of FS-016, with a rule of its own for the calendar and the limits. `PartialDateInput` is a year, a month and a day as three joined parts with the year typed, and `PartialDateSelect` the same with the year chosen from a list; both are kept in step with the calendar by their own script, `mvp_forms/partial-date.js`, which needs no IMask. On a page with its script, no widget lets a person enter a date that does not exist or one outside the limits, and on a page without it every widget still submits and the field checks the same rules on the server.

## User stories

### US-1 — A developer adds a partial date field to a form — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`collected = PartialDateField(required=False)`.

**Acceptance scenarios**

1. **Given** a form with a partial date field, **When** it is submitted with a year, a year and month, or a full date, **Then** the cleaned data holds that value as padded ISO text.
2. **Given** such a form, **When** it is submitted with a month or a day written with one digit, such as `2021-3-4`, **Then** the cleaned data holds the padded form, `2021-03-04`.
3. **Given** such a form, **When** it is submitted with a value ending in one hyphen, such as `2021-` or `2021-03-`, or with space around it, **Then** the hyphen and the space are dropped and the value is read as `2021` or `2021-03`.
4. **Given** such a form, **When** it is submitted with a month above 12 or of `0` or `00`, a day the month does not have or of `0` or `00`, or the 29th of February in a year that is not a leap year, **Then** the field reports the error `month` or `day` and the form is invalid.
5. **Given** such a form, **When** it is submitted with a year not written with four digits or the year `0000`, a month or a day and no year, a day and no month, or text that is not a date written with the digits 0 to 9 and hyphens, **Then** the field reports `year`, `no_year`, `no_month` or `invalid`, so a value cut off inside a part, such as `202` or `2021-0`, is refused.
6. **Given** a partial date field that is not required, **When** it is submitted empty or holding only space, **Then** the cleaned data holds empty text and the form is valid.
7. **Given** a required partial date field, **When** it is submitted empty, **Then** the field reports that it is required.
8. **Given** a field whose initial value is a partial date as text, a Python date or a `datetime`, **When** the form is drawn, **Then** the input shows it as ISO text, the date of a `datetime` with no time.
9. **Given** a field with a Python date as its initial value, **When** the form is submitted with the same date as ISO text, **Then** the field reports no change, and with another value it reports one.
10. **Given** a developer's own message for an error code in `error_messages`, **When** the field refuses a value with that code, **Then** the developer's message is shown, and every default message can be translated.
11. **Given** a partial date field with `validators`, or one that is `disabled` with a partial date or a Python date as its initial value, **When** the form is submitted, **Then** the validators run on the cleaned text, and the disabled field keeps its initial value whatever was sent.
12. **Given** a partial date field with no widget named, **When** its form is drawn through the pack, **Then** it is drawn as the pack draws any text input, taking the size, colour and variant in force for the form or the field, and the form's media names no script.

### US-2 — A developer gives a partial date field one masked input — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`collected = PartialDateField(required=False, widget=PartialDateMaskInput(attrs={"placeholder": "2021-03-14"}))`.

**Acceptance scenarios**

1. **Given** a partial date field using `PartialDateMaskInput`, **When** its form is drawn, **Then** the input is a text input carrying `data-imask` whose JSON holds the kind `partial-date` and the field's maximum resolution under `resolution`, with `inputmode="numeric"` unless the developer's `attrs` state an `inputmode`, and with every other attribute the developer gave kept.
2. **Given** such a field, **When** its form is drawn, **Then** the input's placeholder shows the shape the field's maximum resolution allows, `YYYY-MM-DD`, `YYYY-MM` or `YYYY`; **Given** a placeholder in the developer's `attrs`, **When** the form is drawn, **Then** that one is kept at every resolution.
3. **Given** a masked partial date field, **When** its form is drawn through the pack, **Then** the input is drawn as daisyUI's `input` with the size, colour and variant in force for the form or the field; **Given** the same field, **When** it is drawn through `{{ form|crispy }}`, `{% crispy form %}`, `{{ field|as_crispy_field }}` or Django's own form rendering, **Then** it carries the same options.
4. **Given** a formset of a form with a masked partial date field, **When** its empty form is drawn, **Then** the template row carries the same options as every other row.
5. **Given** the widget, **When** its media is read, **Then** it names `mvp_forms/imask.js`.
6. **Given** `PartialDateMaskInput` created with an option other than `attrs`, **When** the form class is defined, **Then** Python raises its own `TypeError`.
7. **Given** `PartialDateMaskInput` on a field that is not a `PartialDateField`, **When** the form is drawn and posted, **Then** the input writes a resolution of day, no limits and the placeholder `YYYY-MM-DD`, and the field receives the text as it was typed.

### US-3 — A person types a partial date into one masked input — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads IMask and the form's media, **When** a person types digits into the input, **Then** the hyphens between the year, the month and the day are placed for them.
2. **Given** such a page, **When** a person types a digit that would make the month `00` or above 12, or a day the typed month does not have in the typed year, **Then** the digit is not accepted, and February takes the 29th only in a leap year.
3. **Given** such a page, **When** a person types a first digit that can only be the whole month (2 to 9) or the whole day (4 to 9), **Then** it is given its leading zero, so `202145` gives `2021-04-05`; **Given** the same page, **When** a person pastes `2021-3-4` into an empty input, **Then** it is padded to `2021-03-04`.
4. **Given** such a page, **When** a person pastes text longer than one character that holds anything but digits and hyphens, such as `14.03.2021`, **Then** none of it is taken.
5. **Given** such a page, **When** a person stops after the year or after the month and submits, **Then** the form receives the year or the year and month, and the field accepts it.
6. **Given** such a page, **When** a person is in the input, **Then** each position not yet typed is shown in place as `Y`, `M` or `D` with the hyphens, `19YY-MM-DD` after `19`, and the caret waits at the first open position; **Given** the same input, **When** focus leaves, **Then** the input holds the partial date alone, and an input nothing was typed into is empty.
7. **Given** such a page, **When** the form is sent, by a button or by Enter while the input has focus, **Then** what the form receives holds no position that was not typed.
8. **Given** a full date in the input, **When** a person types a digit with the caret on a digit, or over a selection that stops short of the end, **Then** the typing writes over the positions it reaches from the start of the selection and moves no other digit, so selecting the month of `2020-12-25` and typing `03` gives `2020-03-25`.
9. **Given** a full date in the input, **When** a person makes a change to the year or the month that would leave the day with no date, or a deletion that would move a digit of another part into its place, **Then** the change is not applied and the input keeps the value and the selection it held; a digit deleted from a month without moving the day, as in `2020-02-25` from `2020-12-25`, can be typed back.
10. **Given** a field whose maximum resolution is month, **When** a person types into its masked input, **Then** it takes no day and shows `YYYY-MM` while in focus; **Given** a maximum resolution of year, **When** they type, **Then** it takes the year alone.
11. **Given** a form drawn with a partial date in a masked input, **When** the page opens, **Then** the value is shown under the mask at the resolution it has.
12. **Given** a form drawn holding a value the mask would cut, such as `2021-02-30` sent from a page without IMask, **When** the page opens, **Then** the input shows the value whole beside the field's error and stays unmasked, a later scan of the page leaves it alone, and it is masked once the person has changed it to a value the mask takes.
13. **Given** a masked input added to the page after it has loaded, **When** a person types into it, **Then** it is masked once, as the others are.
14. **Given** a page that loads the form's media and not IMask, **When** a person types and submits, **Then** the input behaves as a plain text input, no error is raised in the browser, and the field validates what was sent.

### US-4 — A developer asks for a partial date as a year, a month and a day — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`collected = PartialDateField(required=False, widget=PartialDateInput())`; `born = PartialDateField(required=False, widget=PartialDateSelect())`.

**Acceptance scenarios**

1. **Given** a partial date field using `PartialDateInput` or `PartialDateSelect`, **When** its form is drawn through the pack, **Then** the parts are drawn as one joined group, inside one element that carries `data-partial-date`, in one fieldset whose legend is the field's label, with one help text and one set of errors.
2. **Given** such a field, **When** it is drawn, **Then** each part carries an `aria-label` that says whether it is the year, the month or the day and `data-partial-date-part` set to `year`, `month` or `day`, and only the year carries `required`.
3. **Given** `PartialDateInput`, **When** it is drawn, **Then** the year is a text input of four digits with a numeric keypad, the month a select of the twelve months named in the active language, and the day a select of 1 to 31.
4. **Given** `PartialDateSelect` on a field with no earliest or latest date, **When** it is drawn, **Then** the year is a select of the years from this year back a hundred years, latest first, stopping at `0001`, and the month and the day are drawn as beside a typed year.
5. **Given** `PartialDateSelect` holding a year that is not on its list, such as a stored `1850`, **When** it is drawn, **Then** that year is still an option, put first and chosen.
6. **Given** a form using either widget, **When** it is submitted with the year alone, the year and month, or all three parts, **Then** the parts, sent under the field's name followed by `_year`, `_month` and `_day`, are joined with hyphens, empty parts are left off from the right, and the cleaned data holds the padded ISO text.
7. **Given** such a form, **When** it is submitted with a day and no month, a month and no year, or a part holding a hyphen, as can happen on a page without the script, **Then** the field reports `no_month`, `no_year` or `invalid`.
8. **Given** an initial value as ISO text, a Python date or a `datetime`, **When** the form is drawn, **Then** each part the value has is shown in its place and the others are empty.
9. **Given** a form whose submission was refused on this field, **When** it is drawn again, **Then** each part shows what the person sent, including `2021-02-30`, a day with no month and a part holding a hyphen.
10. **Given** a size, colour or variant in force for the form or the field, **When** the field is drawn, **Then** every part takes it.
11. **Given** either widget with `attrs` of the developer's own, **When** the form is drawn, **Then** they reach every part; **Given** either widget created with an option other than `attrs`, **When** the form class is defined, **Then** Python raises its own `TypeError`.
12. **Given** either widget, **When** its media is read, **Then** it names `mvp_forms/partial-date.js` and no IMask.
13. **Given** a form drawn through `{{ form|crispy }}`, `{% crispy form %}`, `{{ field|as_crispy_field }}` or Django's own form rendering, **When** it is posted as drawn, **Then** the three controls submit what they were given and the field cleans it; only the pack draws the fieldset around them.
14. **Given** a formset of a form with either widget, **When** its empty form is drawn, **Then** it draws the three parts.
15. **Given** either widget on a field that is not a `PartialDateField`, **When** it is drawn, **Then** every part is drawn and the group carries no limits.

### US-5 — A person enters a partial date as a year, a month and a day — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads the form's media, **When** no whole four-digit year is entered, **Then** no month can be chosen; **Given** the same page, **When** no month is chosen, **Then** no day can be chosen; the parts that cannot be used yet are disabled and are not submitted.
2. **Given** such a page, **When** a person enters a year, by an `input` or a `change` event, **Then** the month opens, including in a group that ends at the month.
3. **Given** such a page, **When** a person chooses a month, **Then** the days on offer are the days that month has in the entered year, February offers the 29th only in a leap year, and a day the month does not have is not in the list at all.
4. **Given** a day already chosen, **When** the person changes the month or the year so that the day no longer exists, **Then** the day is cleared and never moved to another day; a day the new month still has is kept, and the days come back when the month has them again.
5. **Given** a month and a day chosen, **When** the person clears the year, **Then** the month and the day are closed and emptied.
6. **Given** a form drawn holding a value that is not a date, such as `2021-02-30`, a day with no month, or a month with no year, **When** the page opens, **Then** each part shows what was sent; **Given** the same form, **When** the person changes a part, **Then** the parts are put back in step with the calendar.
7. **Given** a form drawn holding a partial date, **When** the page opens, **Then** each part the value has is shown in its place.
8. **Given** such a page, **When** a person fills in the year and the month and submits, **Then** the form receives the year and the month as they stand.
9. **Given** a group added to the page after it has loaded, such as a formset's extra row, or a group inside a `Modal`, **When** a person fills it in, **Then** it behaves as the others do.
10. **Given** a page that holds the form's media several times, once for each form, **When** it loads, **Then** the script acts once and every group still follows the calendar.
11. **Given** a page that loads none of the script, **When** the form is drawn and submitted, **Then** every part is enabled, the month offers twelve months and the day 1 to 31, the form submits, and the field refuses a combination that is not a date, such as a day with no month.
12. **Given** a page that loads the form's media and no IMask, **When** a person fills in the parts, **Then** the script works.

### US-6 — A developer sets how much of a date a field takes — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`analysed = PartialDateField(min_resolution="month")`; `published = PartialDateField(max_resolution="month")`; `founded = PartialDateField(max_resolution="year")`.

**Acceptance scenarios**

1. **Given** a field whose `min_resolution` is `"month"`, **When** it is submitted with a year alone, **Then** the field reports `needs_month`; **Given** a `min_resolution` of `"day"`, **When** it is submitted with a year or a year and month, **Then** it reports `needs_day`.
2. **Given** a field whose `max_resolution` is `"month"`, **When** it is submitted with a full date, **Then** the field reports `day_not_allowed`; **Given** a `max_resolution` of `"year"`, **When** it is submitted with a month, **Then** it reports `month_not_allowed`.
3. **Given** a field with resolutions stated, **When** it is submitted with a value that is not a date, **Then** the field reports that value's own code before it looks at the resolutions.
4. **Given** a field with nothing stated, **When** it is submitted at any of the three resolutions, **Then** it is accepted, as `min_resolution="year"` and `max_resolution="day"`.
5. **Given** a field whose `max_resolution` is `"month"`, **When** it is drawn with `PartialDateMaskInput`, **Then** the input writes the resolution month and the placeholder `YYYY-MM`; **Given** the same field, **When** it is drawn with `PartialDateInput` or `PartialDateSelect`, **Then** no day part is drawn, in a formset's empty form too, and a day sent anyway is refused with `day_not_allowed`.
6. **Given** a field whose `max_resolution` is `"year"`, **When** it is drawn with any of the three widgets, **Then** only a year can be entered.
7. **Given** a field whose `min_resolution` is `"month"`, **When** it is drawn with any widget, **Then** the widget still offers a year alone, and the field refuses it when it is sent.
8. **Given** a resolution that is not one of `"year"`, `"month"` and `"day"`, or a `max_resolution` lower than the `min_resolution`, **When** the form class is defined, **Then** a `ValueError` is raised whose message names the option, and both options when one is lower than the other.

### US-7 — A developer sets the earliest and latest date a field accepts — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`sample = PartialDateField(min_value="1998-03-15", max_value="2004-09")`; `filed = PartialDateField(min_value=datetime.date(2010, 1, 1))`.

**Acceptance scenarios**

1. **Given** a field with a `min_value`, **When** it is submitted with a value every day of which is earlier, **Then** the field reports `min_value`, with the limit as padded ISO text in the error's `params` as `limit`.
2. **Given** a field with a `max_value`, **When** it is submitted with a value every day of which is later, **Then** the field reports `max_value`, with the limit in `params` as `limit`.
3. **Given** a field whose earliest date is `1998-03-15`, **When** it is submitted with `1998`, `1998-03` or `1998-03-15`, **Then** it is accepted; **Given** the same field, **When** it is submitted with `1997`, `1998-02` or `1998-03-14`, **Then** it is refused.
4. **Given** a limit given to the year or the month, **When** a value is compared with it, **Then** an earliest date counts from its first day and a latest date to its last, so as a latest date `1998-03` means 31 March 1998.
5. **Given** a limit stated as a year, a year and month, a full date or a Python date, **When** the form class is defined, **Then** each is taken, and a Python date appears in an error as ISO text.
6. **Given** a limit that is not a partial date, or an earliest date later than the latest, **When** the form class is defined, **Then** a `ValueError` is raised whose message names the option, and both options when the earliest is the later.
7. **Given** a field with limits, **When** it is submitted empty and not required, **Then** nothing is compared with them; **Given** the same field, **When** it is submitted with a value that is not a date or not of a resolution the field allows, **Then** that value's own code is reported first.
8. **Given** a field with limits, **When** it is drawn with `PartialDateMaskInput`, **Then** the input writes `min` and `max` as padded ISO text in its `data-imask` for each limit stated and for no other; **Given** the same field, **When** it is drawn with `PartialDateInput` or `PartialDateSelect`, **Then** the element holding the parts carries `data-partial-date-min` and `data-partial-date-max` for each limit stated, in a formset's empty form too.
9. **Given** a field drawn with `PartialDateSelect`, **When** its form is drawn, **Then** the years on offer run from the year of the latest date down to the year of the earliest; with no latest date the list starts this year, or a hundred years on from the earliest date's year when that year is still to come; with no earliest date it reaches a hundred years back from where it starts, stopping at `0001`.
10. **Given** a limit that follows today's date, **When** the developer declares the field in the form's `__init__` with `max_value=datetime.date.today()`, **Then** every form gets the day it was built on.
11. **Given** a form submitted with a date outside the limits, **When** it is drawn again, **Then** every widget shows what was sent beside the error, and `PartialDateSelect` puts a held year outside the limits first and chooses it.

### US-8 — A person is kept inside the earliest and latest date — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field with an earliest date of `1998-03-15` and a latest of `2004-09` drawn with `PartialDateMaskInput` on a page that loads IMask and the form's media, **When** a person types a digit from which no date inside the limits could follow, **Then** the digit is not accepted: `1997` keeps `199`, `19980314` keeps `1998-03-1`, `19980315` is taken whole and `200410` keeps `2004-0`.
2. **Given** such a field drawn with `PartialDateInput` or `PartialDateSelect` on a page that loads the form's media, **When** a year is entered, **Then** the months on offer are those holding an allowed day in that year, and the days on offer are the allowed days of the month chosen, so March 1998 offers the 15th onward and a year between the limits offers every month and day.
3. **Given** a month or a day already chosen, **When** the person changes the year so that it is no longer allowed, **Then** it is cleared, and a day the new year leaves inside the limits is kept.
4. **Given** such a field drawn with `PartialDateInput`, **When** a person types a year outside the limits, **Then** the month stays closed, and the field's error says which limit was crossed once the form is sent.
5. **Given** such a field drawn with `PartialDateSelect`, **When** a person opens the year, **Then** only the years inside the limits are listed, latest first.
6. **Given** a form drawn holding a date outside the limits, **When** the page opens, **Then** the masked input shows it whole and unmasked and the three parts show it as sent, and the first change the person makes is held to the limits.
7. **Given** a date inside the limits and one outside, **When** each is submitted, **Then** the first is accepted and the second refused; on a page without the script the field refuses a date outside the limits too.
8. **Given** a masked field with no limits stated, **When** a person types any date that exists, **Then** it is taken.

### US-9 — A developer changes a partial date field's widget by changing its name — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a partial date field with resolutions and limits stated, **When** any of the three widgets is named on it, **Then** that widget follows them, and the widget takes no option of its own.
2. **Given** a form whose `__init__` replaces the field's widget, as `self.fields["published"].widget = PartialDateSelect()`, **When** the form is drawn, **Then** the new widget is told the maximum resolution and the limits.
3. **Given** two forms of one class, one of which replaces the field's widget in its `__init__`, **When** both are drawn, **Then** neither affects the other's widget.

## Behaviour

### The field

- `PartialDateField` (`mvp_forms/fields.py`) is a `forms.CharField`. `parse` returns the padded ISO text of a partial date that exists or raises the field's error for the first fault it finds, through `fail`, which raises a `ValidationError` with the code and its `params`. A value is split on hyphens after one trailing hyphen is removed; each part must be made of the digits 0 to 9; the year must have four digits and not be `0000`; the length of a month is `calendar.monthrange`'s, so the Gregorian rules apply to every year from 0001 to 9999. `to_python` drops surrounding space as a `CharField` does, returns empty text for an empty value, parses, then checks the resolutions and then the limits.
- The error codes are `required`, `invalid`, `year`, `month`, `day`, `no_year`, `no_month`, `needs_month`, `needs_day`, `month_not_allowed`, `day_not_allowed`, `min_value` and `max_value`, each with a default message wrapped in `gettext_lazy` and in the English catalogue, and each replaceable through `error_messages`. A value cut off inside a part cannot be told from a part of one digit, so `2021-0` is a month of zero and `202` a year of three digits.
- The field returns text and never a `datetime.date`, since a year alone is no date. `prepare_value` writes a Python date, or the date of a `datetime`, as ISO text, and `has_changed` compares the initial value as the field shows it. A model's `CharField` with `max_length=10` takes the value, and so does a model field of a developer's own that stores a partial date; how a project stores it is the project's.
- Two gaps are open in https://github.com/django-mvp/django-mvp-forms/issues/334: a disabled field whose initial value is a `datetime` is refused as `invalid`, because `to_python` reads the `datetime` as `CharField` text before `prepare_value` sees it, and `empty_value` is not used, so the field cleans an empty value to empty text even where a model form asks for `None`.

### Resolution and limits

- `RESOLUTIONS` is `("year", "month", "day")`. `min_resolution` (default `"year"`) and `max_resolution` (default `"day"`) are checked in `__init__`. `min_resolution` is enforced by the field alone; every widget follows `max_resolution`.
- `min_value` and `max_value` take a partial date as text or a Python date and are stored as padded ISO text through `limit`. `span` gives the first and last day a partial date could be, a missing month counting as 1 or 12 and a missing day as 1 or 31, and a value is refused by `min_value` when its last possible day is before the limit's first, and by `max_value` when its first possible day is after the limit's last. A limit is fixed when the form class is defined; one that follows today's date is given by declaring the field in the form's `__init__`, which the README shows. A limit that moves with another field's value is the form's own `clean`.

### How the field tells its widget

- `PartialDateField.get_bound_field` sets `max_resolution`, `min_value` and `max_value` as plain attributes on its widget each time a form first reads the field, and returns what Django returns (ADR 0049). Nothing is set in `__init__`. A form holds its own deep copy of the field and the widget, so one form cannot change another, and a form keeps the bound field it first made, so a widget is swapped before the form is first drawn or validated. Each widget carries class defaults, a resolution of day and no limits, which a widget on another field keeps.

### The masked input

- `PartialDateMaskInput(attrs=None)` (`mvp_forms/widgets/masks.py`) is a `MaskInput`, so it is drawn and loaded as every mask widget of FS-016 is: a text input the pack draws as daisyUI's `input`, its options in `data-imask`, the form's media naming `mvp_forms/imask.js`, IMask loaded by the page, one mask per input, inputs added later masked, and a page without IMask left with plain text inputs. `mask_options` writes `{"kind": "partial-date", "resolution": …}` with the field's `max_resolution`, and `min` and `max` for each limit stated. `build_attrs` adds a placeholder from `SHAPES`, which is not marked for translation (issue 334). `inputmode="numeric"` is set unless `attrs` state one.
- The script's `partialDate` builds IMask's pattern mask `Y-M-D` (or `Y-M`, `Y`) with three range blocks whose placeholder characters are `Y`, `M` and `D`, `lazy` off and `overwrite` on. The month and day blocks are `paddedRange` classes, subclasses of `IMask.MaskedRange` that override `_appendCharRaw` to give a single digit that can only be the whole part its leading zero; that method is not in IMask's guide, and the README names IMask 7.6.1 as the version the browser tests run against. `padPasted`, given as IMask's `prepare`, pads a pasted date and refuses pasted text that is not digits and hyphens. IMask's `validate` checks every keystroke with `reach`, the lowest and highest number a part cut off after some digits could still become: a digit is refused when no month, no day of the month typed, or no day inside the limits could follow (ADR 0050).
- `hold` records the mask's state and the selection at each `beforeinput`, and puts them back when an edit has changed text outside the range it may touch, so a change never alters a part the person did not touch. It also turns `lazy` off while the input has focus, showing the open positions, and on when focus leaves. The form's `formdata` listener sends `bare` of the shown value: the open positions and the parts nothing was typed into are left off.
- An input drawn holding a value the mask would change waits unmasked (`takes`, `wait`) until the person types into it, so a refused value is shown whole beside its error (ADR 0050).
- The mask refuses only what a calendar and the limits cannot have. The field checks the value whatever drew it: a check in the browser is never the only check.

### The three-part widgets

- `PartialDateInput(attrs=None)` is a `forms.MultiWidget` drawn by `mvp_forms/widgets/partial_date.html`, which wraps the parts in one `<div class="join">` carrying `data-partial-date`, with `data-partial-date-min` and `data-partial-date-max` for each limit stated. The pack draws a multi-widget as one fieldset with a legend, one help text and one set of errors and gives every part its size, colour, variant and error state (FS-002); because the widget has a template of its own, the pack does not join its parts a second time (ADR 0063). The parts are `year_part` (a text input with `maxlength` 4, `pattern="[0-9]{4}"`, `inputmode="numeric"` and the placeholder "Year"), a month select whose names come from `django.utils.dates.MONTHS`, and a day select of 1 to 31, each with a translatable `aria-label` and the class `join-item`.
- `decompress` splits ISO text, a Python date or the date of a `datetime` into its parts; `value_from_datadict` joins what the parts hold and drops empty parts from the right, and returns the parts unjoined when one holds a hyphen, so the field refuses them as `invalid`; `get_context` draws the parts down to the `max_resolution` and keeps `required` on the year alone.
- `PartialDateSelect` replaces `year_part` with a select, and `years` lists the years latest first, from the year of `max_value` (or this year, or a hundred years on from a future `min_value`) down to the year of `min_value` (or a hundred years back, never before `0001`). It is counted from `datetime.date.today()` each time the widget is drawn, and a held year that is not on the list is put first.
- Both name `mvp_forms/partial-date.js` in their media (ADR 0051). The script sets `window.mvpFormsPartialDate` the first time it runs and returns at once after that; it listens for `input` and `change` on the document and asks the shared start-up, `mvp_forms/controls.js`, for each group on the page as it loads and as groups are added; it needs that script before it. `sync` opens the month only under a whole year whose days the limits allow, opens the day only under a month, offers through `offer` only the options that can be chosen, and clears a month or a day the change has left without a date. `LISTS` keeps each select's full list of options the first time the script meets it, since Safari ignores `hidden` on an `option`; so a formset row is added from the formset's empty form, and a clone of a row in use would keep the clone's cut-down list. A group drawn holding a value is left as it was sent until the person changes a part. The script writes no inline script or handler and makes no request.
- `imask.js` and `partial-date.js` each hold the few lines that know the calendar, `daysIn` and `limit`, because a page may load only one of them (ADR 0051; https://github.com/django-mvp/django-mvp-forms/issues/351 proposes sharing them).

### What a project loads

- A form using the field with no widget, or with a three-part widget, needs no IMask; a form using `PartialDateMaskInput` needs what every mask widget needs (FS-016). The pack's own templates still need no script, and a form that uses none of these widgets loads nothing of theirs.
- The feature adds no model, model field, view, URL or migration, and no runtime dependency; `calendar` and `datetime` are the standard library's.
- The field, the three widgets, the template `mvp_forms/widgets/partial_date.html` and the script `mvp_forms/partial-date.js` are in the README's public surface under "Partial dates", and the template is in its list of templates under "Replacing one template".

### How it is tested

- `tests/test_fields.py::TestPartialDateField` cleans values, codes, resolutions and limits, and what the field tells its widget. `tests/test_widgets.py` reads what each widget draws and posts. `tests/test_pack/test_partial_dates.py` draws each widget through the pack and through Django's own rendering, at each resolution and with limits.
- `tests/test_imask_e2e.py` runs the masked input in Chrome on the test project's masked page, and `tests/test_partial_date_e2e.py` runs the three-part script on its own page (`PartialDatePage` in `tests/urls.py`, `tests/templates/tests/partial_date_page.html`), which loads no IMask; both are marked `e2e`, as FS-016's browser tests are (ADR 0046).

### Where the demo shows it

- The demo project's Partial date field page, under Custom fields, shows the field with each rule, and its Partial date widgets page, under Custom widgets, shows each widget (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **A field owns the rule and every option, and its widgets take none** but `attrs`; a variation in how the value is entered, such as a select for the year, is a widget of its own (ADR 0048).
- **The field tells its widget through `get_bound_field`**, so a widget named in a form's `__init__` follows the field too (ADR 0049).
- **The options are `min_resolution`, `max_resolution`, `min_value` and `max_value`**, beside Django's own `min_value` and `max_value`.
- **A month or a day of one digit is accepted and padded, and one trailing hyphen is ignored**; a year must have four digits.
- **A partial value is inside the limits when any day it could be is.**
- **The masked input is a fifth mask widget with a rule of its own in the script**, and it keeps a subclass of IMask's range block for the padding, because IMask's published options lose part of a value changed in the middle (ADR 0050).
- **A change inside a masked date never alters a part the person did not touch**: typing writes over in place, and a change that would is not applied.
- **A value the widgets would cut or change is shown whole**, beside its error, until the person changes it.
- **A day that stops existing is cleared**, never moved.
- **The three-part widgets bring their own script, which needs no IMask**, and options that cannot be chosen are taken out of a list, not hidden (ADR 0051).
- **No partial date package is a dependency**: the field returns plain ISO text.

## Out of scope

- How a mask widget is drawn, loaded and started, IMask itself, and the mask script's event and behaviour on a page without IMask: FS-016. The latitude, longitude and point fields, which follow this field's way of telling its widget: FS-018.
- The field frame, its label, help text, errors and required marker: FS-001. How the pack draws and joins the parts of any multi-widget, and Django's own `SelectDateWidget`: FS-002. `MultiWidgetField`: FS-004. How a size, colour and variant are stated: FS-006. `Modal`, `Tab` and `AccordionGroup`: FS-005. Formsets: FS-007. Range inputs with a low and a high end, `DateRangeInput` among them: FS-014. Whether the parts can be read under every theme: FS-026. Replacing a template: FS-027.
- The demo project and its Partial date pages: FS-028.
- A model field, and storage of any kind; support for a particular partial date package, such as [django-partial-dates](https://github.com/FAIR-DM/django-partial-dates), whose model field reads the same ISO text.
- Any order of parts but year, month, day, and any separator but a hyphen. An earliest or latest date that moves with another field's value. Years before 0001 or after 9999, historical calendars, seasons, quarters, decades, date ranges, and approximate or uncertain dates. A time of day or a time zone. A calendar to pick from. A change to the four mask widgets of FS-016, which still take plain data only.

## Code

- `mvp_forms/fields.py` (`RESOLUTIONS`, `PartialDateField` with `limit`, `get_bound_field`, `span`, `prepare_value`, `has_changed`, `fail`, `to_python`, `parse`)
- `mvp_forms/widgets/masks.py`, `mvp_forms/widgets/parts.py` (`SHAPES`, `PartialDateMaskInput` with `mask_options` and `build_attrs`, `PartialDateInput` with `year_part`, `decompress`, `value_from_datadict` and `get_context`, `PartialDateSelect` with `year_part`, `years` and `get_context`)
- `mvp_forms/templates/mvp_forms/widgets/partial_date.html`
- `mvp_forms/static/mvp_forms/partial-date.js` (`daysIn`, `part`, `limit`, `LISTS`, `offer`, `sync`, `scan`, `changed`, `start`)
- `mvp_forms/static/mvp_forms/imask.js` (`daysIn`, `paddedRange`, `limit`, `reach`, `padPasted`, `partialDate`, `bare`, `takes`, `hold`, `wait`; the `partial-date` kind in `build` and `apply`)
- `mvp_forms/locale/en/LC_MESSAGES/django.po` (the field's messages and the part names)
- Tests: `tests/test_fields.py` (`TestPartialDateField`), `tests/test_widgets.py` (`TestPartialDateMaskInput`, `ThreePartWidget`, `TestPartialDateInput`, `TestPartialDateSelect`), `tests/test_pack/test_partial_dates.py` (`TestPartialDateField`, `TestPartialDateMaskInput`, `ThreePartDateDrawn`, `TestPartialDateInput`, `TestPartialDateSelect`, `TestResolution`, `TestLimits`), `tests/test_imask_e2e.py` (`TestPartialDateMaskedInput`, `TestPartialDateMaskedInputOpenPositions`, `TestPartialDateMaskedInputTypedOver`, `TestPartialDateMaskedInputLimits`), `tests/test_partial_date_e2e.py` (`TestPartialDateScript`, `TestPartialDateScriptLimits`); forms in `tests/forms.py` (`PartialDateForm`, `PartialDateLineForm`, `PartialDateMaskForm`, `PartialDateMaskLineForm`, `PartialDatePartsForm`, `PartialDateSelectPartsForm`, `PartialDatePartsLineForm`, `PartialDateSelectLineForm`, `PartialDatePageForm`, `partial_date_form`, and the limited fields of `MaskedPageForm`); `tests/urls.py` (`PartialDatePage`); `tests/templates/tests/partial_date_page.html`; `tests/template_surface.py` (the package's own `mvp_forms/` templates)
- Demo: `demo/docs/custom-fields/partial-date-field.md`, `demo/docs/custom-widgets/partial-date-widgets.md`; `demo/examples/custom_fields/partial_date_field.py`, `demo/examples/custom_widgets/partial_date_mask.py`, `partial_date_input.py`, `partial_date_select.py`
- README: "Partial dates"
- `CONTEXT.md`: "Partial date", "Resolution", "Earliest date and latest date", "Part"
- ADRs: `docs/adr/0048-a-field-owns-the-rule-and-every-option.md`, `0049-a-field-tells-its-widget-when-a-form-first-reads-it.md`, `0050-the-partial-date-mask-has-a-rule-of-its-own.md`, `0051-the-three-part-widgets-bring-a-script-that-needs-no-imask.md`; `0047-one-mask-widget-for-each-kind-of-mask.md`, which names the partial date widget, and `0063-the-parts-of-a-multi-widget-are-joined.md`, which leaves its parts as its template draws them
