# FS-013 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/020-characters-left/decisions.md (all of it)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/020-characters-left/spec.md (Clarifications: the lead paragraph and every question)

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old 020 files linked above. A D-number in research.md or planning-notes.md refers to the decisions section of the same number in [decisions.md](decisions.md). The old specification is named by its number: 020 (characters left under a text field). It has no section about the demo project alone. Within these sections FS-019 names the specification of the Tom Select controls, which the old text called FS-017, and FS-016 the input masks, which it called FS-015.

## The reading of the issue

From 020. Rationale too long to inline in `spec.md`, and every place the issue was silent and a reading was
chosen. None of these was ruled on by the maintainer. Each is his to overturn when he reviews the
specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (020, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 020 files linked above.

The reading of the feature was settled before this was written: one setting a developer turns on
for a field, the line it adds, where it works, and what is left out. Reading the request for gaps then found
six ambiguities. Each was resolved from the issue, the goals, the constitution and the decision
records. Longer rationale is in the decisions below.

### D1. It is a feature, with two stories

**Chosen:** a developer gains a way to show the characters left under a field, and a person
filling in a form gains a line that tells them. One story for each, since what a developer
configures and what a person then does are kept apart.

**Why:** work is a feature when someone gains a new way to do something. Both
do. Turning the line on for a Tom Select control, stating the number from which it appears, and
the line's behaviour in a formset or under a screen reader are settings and variants of those two
things, so they are scenarios rather than stories.

**Self-resolved.**

**ADR:** none — the shape of the work, nothing downstream inherits it

## Where the line appears and what it counts against

From 020.

### Clarifications (020, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 020 files linked above.

- **Q: Is the line there all the time, or only near the limit?**
  A: There from the start. A line that appears only near the limit gives no sign that a limit
  exists until a person is close to it. A developer can state from how many characters left it
  appears for one field. Recorded as FR-004 and FR-005.

- **Q: Where does the limit come from?**
  A: From the field's own `max_length` and nowhere else, so the line can never promise more than
  the field accepts. Recorded as FR-002.

### D2. The line appears only near the limit

**Chosen:** the line is hidden until the characters left reach a number the package sets, and a
developer can state another number per field.

**Why:** a count that is always shown is noise on a field that is nowhere near its limit, and a
short name field would carry it from the first keystroke. The issue asks for a line "counting
down", which matters only once there is little left. A developer who wants it from the first
character states a number at least as large as the limit.

**Self-resolved.**

**ADR:** docs/adr/0071-the-characters-left-line-follows-max-length-and-appears-near-the-limit.md

### D3. The limit on a text field is `max_length` and nothing else

**Chosen:** a text input or a textarea takes its limit from the field's `max_length`. A limit
stated on one of them is refused.

**Why:** the issue says the line follows the field's own `max_length`. A second limit would let
the line and the browser promise more, or less, than the field accepts. Django already writes
`max_length` on the input as `maxlength`, so the line adds no limit of its own.

**Self-resolved.**

**ADR:** docs/adr/0071-the-characters-left-line-follows-max-length-and-appears-near-the-limit.md

## What the line is offered on

From 020.

### Clarifications (020, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 020 files linked above.

- **Q: Is the line offered on the package's Tom Select widgets, as the issue asks?**
  A: Not by this feature. On a Tom Select control the line matters only where a person can create
  an option by typing it, and its limit would then be the length of a new option's text. The
  package's `TomSelect` and `TomSelectMultiple` let a person choose only among the field's
  choices (FS-019), so their typing box only searches, and the line is not offered on them. It is
  added with the setting that lets a person create an option, if one is ever specified. Recorded
  under Out of scope.

### D4. No Tom Select control in this feature

**Chosen:** the line is not offered on the package's `TomSelect` and `TomSelectMultiple`, though the
issue names them. django-tomselect's controls are not covered either.

**Why:** on a Tom Select control the line matters only where a person can create an option by
typing it, as on a tags field that accepts new entries, and there its limit is the length of a new
option's text. Where creating is off, the typing box only searches and a count bounds nothing a
person keeps, so the line is not offered. The package's widgets let a person choose only among
the field's choices (FS-019), so creating is off on all of them. If a setting that lets a person
create an option is ever specified, the line comes with it, with that limit.

**Decided at the specification's review.** Replaces the first reading, which offered the line on
the package's widgets with a limit the developer stated.

**ADR:** none — a scope boundary the specification states, not a design others build on

### D9. No masked inputs

**Chosen:** the line is not promised on the input mask widgets of FS-016.

**Why:** a mask already fixes what can be typed, often to a fixed length, so a count adds nothing
a person can act on. Promising it would make the line answer to every mask kind.

**Self-resolved.**

**ADR:** none — a scope boundary the specification states

## What a person hears and sees

From 020.

### Clarifications (020, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 020 files linked above.

- **Q: What does assistive technology hear?**
  A: The number left, announced politely, when the line first appears, when the person stops
  typing, and when no characters are left. Never once for every key. Recorded as FR-011.

- **Q: What does the line say about a value that is already over the limit, such as initial data
  written before the limit was lowered?**
  A: That it is over, and by how many characters. The box does not cut the value, and the field's
  validation reports it as it does today. Recorded as FR-008.

### D5. Polite announcements at a few moments

**Chosen:** assistive technology hears the number when the line first appears, when the person
stops typing, and when none are left. Never for each key.

**Why:** a live region that changes on every keystroke interrupts a screen reader user with a
number each time they type, which WCAG's guidance on status messages (4.1.3) and the ARIA
authoring practices both warn against. The moments chosen are the ones that change what a person
would do next.

**Self-resolved.**

**ADR:** none — the spec's requirement says enough

### D7. A value over the limit is reported, not cut

**Chosen:** the line says the value is over and by how many characters. Nothing cuts it.

**Why:** a value drawn with the form can be longer than the limit, from data saved before the
limit was lowered or a script that set it. Cutting it silently loses the person's text. The
field's own validation already refuses it on submit, so the line only has to make that visible
before then.

**Self-resolved.**

**ADR:** none — local to this feature and visible in its requirements

### D8. No wording setting

**Chosen:** the line's words are the package's, translated with their plural forms. A developer
cannot state their own.

**Why:** there is no project need for other words yet (Article XV), and a project can still change
them through its own translation catalogue. Plural forms are required because a one-or-many pair
is wrong in many languages.

**Self-resolved.**

**ADR:** none — a scope boundary with no cross-cutting effect

## Counting

From 020.

### Clarifications (020, session 2026-11-22)

Questions taken from the old specification's clarifications. FR numbers in them refer to the old 020 files linked above.

- **Q: A textarea with line breaks: the browser counts each break as one character and the
  submitted text holds two. Which count does the line follow?**
  A: The field's. A text the line says fits must be accepted when it is submitted. Recorded as
  FR-009.

### D6. The line follows the field's count, line breaks included

**Chosen:** a text the line says fits must be accepted by the field on submit.

**Why:** checked on Django 6.1 (`research.md`, Assumptions checked): a textarea limited to 5
characters takes `ab`, a line break and `cd` in the browser, which counts the break as one, and
submits it with the break as two characters, which the field refuses. A line that says "0 left"
before an error on submit would be worse than no line. How the two counts are reconciled is for
planning.

**Self-resolved.**

**ADR:** docs/adr/0072-a-textarea-with-the-characters-left-line-counts-line-breaks-as-the-browser-does.md

### D10. The line counts as the browser's limit counts

**Chosen:** the script counts UTF-16 code units (`input.value.length`), as the browser's
`maxlength` does, and not code points.

**Why:** found at the review of the plan, checked in Chromium: with an emoji in the text the field
stops taking characters while a code-point count still says some are left, which is the silent
stop this feature exists to end. A code-unit count is never smaller than a code-point count, so a
text the line says fits is still accepted by the field's validation. Replaces the first reading
of D6's count for characters outside the Basic Multilingual Plane. A value drawn with such
characters can be within `max_length` by Django's count and over by the browser's, and the line
then says it is over while the field accepts it.

**Self-resolved at the review of the plan.** Amends FR-009 and one edge case of the specification.

**ADR:** docs/adr/0071-the-characters-left-line-follows-max-length-and-appears-near-the-limit.md

## Review of the plan

From 020.

### D11. Findings of the review of the plan, carried into the plan

**Chosen:** the line records which input it serves, so two marked fields in one joined group each
keep their own line. The script opens with the once-only window flag the package's other scripts
use. The textarea normalises with Django's `normalize_newlines`. A value stored with CRLF reads as
changed until saved once, and the README says so, as it says a `show_from` near a long limit makes
the page heavier.

**Why:** findings DR-002 to DR-007 of the review of the plan.

**Self-resolved.**

**ADR:** none — carries review findings into this plan only

## Where the code differs

Checked against the code at the source commit. What the sections above say and the code no longer does:

- **The line is shown from the start (D2; research "Planning notes, answered", its first bullet; the first planning note).** D2 chose a line hidden until a few characters are left, and research adopted eight as the package's number. Pull request #264, which closed #259 to #263, made the line shown from the start, and ADR 0071 was rewritten to say so: "A line that appears only near the limit gives a person no sign that a limit exists until they are close to it, and a field drawn full, near the limit, shifts the page when the line appears." The package's number, the `CHARACTERS_LEFT_FROM` setting of eight, was removed in the same pull request. `CharactersLeft.__init__` (`mvp_forms/widgets.py`) takes `show_from=None`, and `CharactersLeft.get_context` writes `data-characters-left-from` only when a number is stated; the script then hides the line while more characters than that are left (`refresh` in `mvp_forms/static/mvp_forms/characters-left.js`). D2's way to have the line from the first character, a number at least as large as the limit, is no longer needed.
- **The marker the script finds a control by (research "Planning notes, answered", first bullet).** It is `data-characters-left-words`, which every control drawn by the widgets carries (`SELECTOR` in the script), and not `data-characters-left-from`, which is written only when `show_from` is stated.
- **The words (research "Planning notes, answered", the translations bullet; D11's note on `show_from`).** The widget writes one sentence for each count from 0 up to the smaller of the limit and 199 (`CharactersLeft.WORDS_UP_TO`), not up to the number from which the line appears, and the script says a count of 200 or more with the sentence for 100 plus the count's last two digits (`textFor` in the script; ADR 0071, with a test against the plural formula of every catalogue Django ships, `tests/test_pack/test_characters_left.py::TestPluralFormsOfEveryLocale`). So the weight of the page follows the limit, not `show_from`, and the README says nothing about `show_from` making the page heavier. https://github.com/django-mvp/django-mvp-forms/issues/351 proposes writing the sentences once per page. The over-the-limit words are no longer a phrase of their own ("Over the limit by 3"): the same sentence is used with a minus before the number, "-24 characters remaining" (#264, ADR 0071).
- **Line breaks are read in the mixin (research "Planning notes, answered", the line-breaks bullet; D11).** "The textarea widget turns `\r\n` and `\r` … into `\n`" is done by `CharactersLeft.value_from_datadict`, which both widgets and any widget built on the mixin share (ADR 0072).
- **The moments of the announcement (D5).** "When the person stops typing" is one second after the last key (`PAUSE` in the script). "When the line first appears" is when it appears from typing, which only a widget with `show_from` does; a value drawn near or over the limit shows the line on load and is not announced (`tests/test_characters_left_e2e.py::TestTheStatusRegion::test_it_is_not_written_for_a_value_drawn_near_the_limit`).
- **The error colour (D7).** A value over its limit is drawn with `text-error` in place of `text-base-content` (`refresh` in the script), as the old specification asked. https://github.com/django-mvp/django-mvp-forms/issues/337 reports that the error colour as text falls below the contrast the pack's legibility check asks for under some themes, which ADR 0035 avoided for field errors, and that the legibility catalogue draws no characters-left line. It is not settled.
