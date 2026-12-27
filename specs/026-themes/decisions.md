# FS-026 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/012-legible-under-every-theme/decisions.md (the opening and D1 to D25, D27 and D28; D26, the Themes page and its four demo forms, is FS-028's; D12, D21 and D28 name the demo page and are also FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/012-legible-under-every-theme/spec.md (Clarifications: their opening and all five questions)

Each section below keeps its own D-numbers and FR, US and SC numbers, which refer to the old 012 files linked above (forms stay legible under every daisyUI theme). Within these sections FS-006 names the specification of size, colour and variant (012 called it FS-007), FS-008 the checkbox, toggle and switch, and "the specifications then numbered 001 to 008" are the specifications 012 built on. An issue number with `#` is an issue of this repository. The plan and tasks some sections name are the old folder's `plan.md` and `tasks.md`, which stay there at the source commit and are not carried over. The decisions were taken against daisyUI 5.7.47 and the demo pages of the time; the section that closes this file says where the code now differs.

## The reading of the request

From 012.

Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
maintainer was not available for questions on this feature, so every reading of the issue below was
made without him and is his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (012, 2026-10-03)

Five ambiguities were found while the specification was written. The maintainer was not available to answer, so each was
resolved from the issue, the roadmap item, the goals, the constitution and the decision records.
Longer rationale is in `decisions.md`.

### D1. The reading of the issue was confirmed without the maintainer

**Chosen:** the feature is read as follows. Every form state the merged features draw is measured
for contrast under every theme built into the pinned daisyUI version. A state that falls short is
repaired by changing which stock daisyUI class the pack writes, where one passes. Where none does,
the shortfall is published as a known exception. The check stays in the test suite. A demo page
shows every state under a theme chosen on the page, and the README says what is promised. The host
project does nothing per theme. The feature serves G5 and is the whole of R8.

**Why:** the issue is one paragraph and the roadmap item is one sentence, and neither conflicts
with this reading. Each gap it fills is its own decision below.

**ADR:** none. This is the record of how the specification was written.

## The standard, and what is held to it

From 012.

### Clarifications (012, 2026-10-03)

- **Q: The issue says "anything that fails contrast". Fails against what?**
  A: The minimum contrast WCAG 2.2 sets at level AA, for text and for the parts of a control that
  identify it and show its state. It is the published standard most projects are held to, and it
  gives a figure that can be calculated. Recorded as FR-003.

- **Q: The issue names disabled fields. WCAG exempts a disabled control from its contrast
  minimum, and daisyUI dims one on purpose. Is a disabled field held to the standard?**
  A: Its label, its help text and everything else around it are. The dimmed content of the
  disabled control itself is measured and reported under every theme and is not held to the
  figure. Recorded as FR-004.

### D2. The standard is WCAG 2.2 level AA

**Chosen:** "fails contrast" means falling below the minimum contrast WCAG 2.2 sets at level AA,
for text, for large text and for the parts of a control that identify it and show its state
(FR-003).

**Rejected:**

- Level AAA. It is stricter than most projects are held to, and several daisyUI themes are
  designed below it on purpose. The list of known exceptions would swamp the README.
- A newer perceptual measure such as APCA. It is not a published standard yet, and a host project
  that has to show conformance is asked for WCAG.
- No figure, and a person's judgement. It cannot be tested, and it cannot be repeated when daisyUI
  changes a theme.

**Why defensible:** it is the standard a host project is most likely to be held to itself, and it
is a calculation, which the constitution's test rules need.

**ADR:** docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

### D5. A disabled control's own content is measured and not held to the figure

**Chosen:** the label, help text and surroundings of a disabled field meet the standard. The
dimmed content of the control is measured and reported for every theme and does not fail the
check (FR-004).

**Rejected:**

- Holding it to the standard. WCAG exempts disabled controls, daisyUI dims them from the
  `disabled` attribute (ADR 0013) and the pack adds no class for the state, so every theme would
  produce a known exception and the list would say nothing.
- Leaving it out. The issue names disabled fields, and a theme where a disabled value all but
  vanishes is worth seeing in a report.

**ADR:** none. It is a detail of the standard and is noted in docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

### D10. Focus, hover and pressed are not form states

**Chosen:** only states a form can be in at rest are checked. Focus rings, hover and the pressed
moment are daisyUI's, are the same for every component, and the pack writes nothing for them.

**Revisit if:** a host project reports a focus ring it cannot see under a shipped theme.

**ADR:** none. It is a boundary of the spec, with its own revisit line here

### D17. Nothing the pack draws is large text

**Chosen:** WCAG's lower figure for large text applies to text of 24px, or 18.66px when bold. The
largest text the pack writes is a `btn-xl` at 22px and weight 600, which is neither. Every piece
of text is held to 4.5.

**Revisit if:** a later size or component draws text at 24px or more.

**ADR:** none. It is a reading of the standard in D2 for the sizes daisyUI has today.

### D18. Which parts of a control are held to the figure

**Chosen:** the border of an input, a select, a textarea and a file input; the border of a
checkbox and a radio that is off; a toggle that is off; the mark and the fill of each when on;
the arrow of a select and of an accordion group; the bar under the chosen tab. Each is what tells
a person the control is there or what state it is in. A button is identified by its text, so its
text is held and its outline is not, which is WCAG's own reading of a button.

**ADR:** docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

## What is measured, and against which surface

From 012.

### Clarifications (012, 2026-10-03)

- **Q: Contrast depends on what is behind the form, and the host project decides that. Which
  surfaces are checked?**
  A: The theme's page background, and every surface the pack draws itself, such as an accordion
  group, a modal's box, an alert or a table. A form the host project places on some other surface
  is the host project's to check. Recorded as FR-002.

- **Q: FS-006 lets a developer choose a colour and a variant, and left their contrast to this
  roadmap item. Are those choices checked?**
  A: Yes. Every colour and every variant the pack offers, on every kind of input and button that
  takes one, is a form state like any other. Recorded as FR-001.

### D3. The themes are those built into the daisyUI version the suite pins

**Chosen:** the check covers every theme in the daisyUI version the list of classes in
`tests/data/` is taken from, and is refreshed with it (FR-005, FR-015).

**Rejected:**

- A hand-written list of theme names. It would miss a theme daisyUI adds.
- Every daisyUI version the package supports. Which versions those are is #89, and that feature
  can widen the check when it lands.
- Custom themes. The pack cannot know them.

**ADR:** none. It follows the pin the suite already has.

### D6. Pairings are measured on the page background and on surfaces the pack draws

**Chosen:** the surface behind a pairing is the theme's page background, or whatever the pack
itself draws there, such as an accordion group, a modal's box, an alert or a table (FR-002).

**Rejected:** measuring against every surface colour a theme has. The host project decides where a
form sits, and a form on a coloured card is the host project's to check.

**ADR:** none. It restates FR-002 and nothing downstream inherits more than the spec says

### D7. Colour and variant choices are form states

**Chosen:** every colour, variant and size FS-006 offers, on every input and button that takes
it, and every drawing from FS-008, is checked (FR-001).

**Why:** FS-006's specification says in its assumptions that it does not check any combination for
contrast and that this roadmap item does. Shortfalls here are almost certainly daisyUI's own and
fall under D4.

**ADR:** none. It restates FR-001; FS-006's own records cover the choices

### D9. New inputs join the check when they are built

**Chosen:** the suite fails when a pack template draws something the check does not cover
(FR-016). Rating, range, floating labels and joined inputs (#86, #87) are specified alongside this
feature and do not depend on it, so whichever is built second adds those states.

**ADR:** none. It restates FR-016, and how it is held is in docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

### D11. Open questions on the tracker are measured as built

**Chosen:** #46, #70, #15 and #77 are not settled here. Each is measured as the pack draws it
today, and whatever they decide comes under the check through D9. #16 is not settled either: a fix
uses only what ADR 0003 already allows.

**ADR:** none. It defers to open issues and decides nothing

### D19. An alert whose colour the developer chose is not measured

**Chosen:** the pack writes `alert` alone and `alert alert-error alert-soft`. An `Alert` layout
object given another colour class carries the developer's class, and the spec's edge cases leave
its fill and its text to the developer. The dismiss button inside it is the pack's, so its text
is measured on the alert's fill.

**ADR:** none. It follows the spec's edge case.

### D23. A radio's ring and dot are the text ink, and only they are `own`

**Decision:** a radio's ring and dot are read in the inherited text ink, and are `own` when
that ink was chosen by the pack. Its faded border (20% of the ink) is not `own`.

**Why:** daisyUI draws a radio in the text colour it inherits, so a `label` around it at 60%
reaches the ring, and `text-base-content` on the label repairs it. The border at 20% falls
short whatever class the label carries, so it is a known exception and a repair cannot be asked
of it.

**Revisit if:** the pack draws a radio outside a label.

**ADR:** docs/adr/0035-text-the-pack-writes-is-drawn-in-the-themes-content-colour.md

### D27. A rating and a range are read from what daisyUI paints, star by star

**Decision:** the reader holds a rating by its stars. Each star, whatever the markup says is
chosen, is read lit, as a `mark` of the star's ink on the surface around the rating, and unlit,
as a `border` of that ink at 20% on the same surface. The ink is `base-content`, or the colour
the star carries as `bg-{colour}`, with the error colour winning over a chosen one. The
clearing choice, `rating-hidden`, is transparent and yields nothing, and `mask`, `mask-star-2`
and the sizes paint nothing. A range is read as a `mark` of its ink on the surface, for the
filled track and the ring of the thumb, and as a `border` of that ink at 10% on the surface,
for the empty track. Its ink is the colour it states or the text ink it inherits, and the mark
is `own` only when that ink was chosen by the pack and no colour was stated, as a radio's ring
is (D23). Neither is `own` otherwise: it is daisyUI's drawing or the developer's colour. A
disabled range is dimmed to 30% and not held. daisyUI has no disabled rule for a rating, so a
disabled star is read as an enabled one and is not held, because a disabled control's own
content is never held.

**Why:** the stylesheet paints a star in `base-content` at 20% opacity, at full opacity once it
is checked or comes before the checked one, and in a colour class's colour in place of
`base-content`. A range draws its track at 10% of `currentColor` and its progress and thumb
ring in `currentColor`. Reading both ways whatever the markup says follows what is done for a
checkbox, a radio and a toggle, and means the check holds every state a person can put the
control in. The empty track and the unlit star fall short under every shipped theme, so they
are published, never patched.

**Revisit if:** daisyUI paints a disabled rating, a half star or the thumb's own fill in a
way that a person has to make out.

**ADR:** docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

## Repairs and known exceptions

From 012.

### Clarifications (012, 2026-10-03)

- **Q: What happens when a pairing falls short and the cause is daisyUI's own theme, so that no
  stock daisyUI class passes?**
  A: The pack adds no stylesheet and no class of its own (Article XIV), so it cannot repair it. The
  pairing becomes a known exception: named in the README with its theme, and held by the check so
  the list can neither grow nor go stale without someone noticing. Recorded as FR-007 to FR-009.

### D4. A shortfall in daisyUI's own theme is published, never patched

**Chosen:** where no stock daisyUI class brings a pairing up to the standard under a theme, the
pack records a known exception and adds nothing of its own (FR-007). The check holds the list in
both directions: an unlisted shortfall fails, and so does a listed one that now passes (FR-008,
FR-009). The README carries the same list (FR-022, FR-023).

**Rejected:**

- Shipping a small stylesheet or inline styles to correct the theme. Article XIV and ADR 0003 say
  the pack ships no stylesheet and defines no class, and a host project on the CDN install would
  have to load something extra.
- Tailwind colour utilities chosen per theme. That is per-theme work inside the pack, it names
  actual colours, which `CONTEXT.md` says the pack never does, and it would drift from the host
  project's theme.
- Failing the feature until every theme passes. It would make the pack's delivery depend on
  changes in another project.
- Leaving shortfalls unrecorded. A developer choosing a theme should be able to find out.

**Why defensible:** it is the only reading that keeps the class rule and still tells the truth.
The issue says anything that fails "should be fixed"; the pack fixes what is in its power, and
names the rest precisely enough to be reported to daisyUI.

**Risk:** the list may be long. Error text in a theme's error colour and daisyUI's muted label
text are the likely places. If it is, the maintainer is told at the build with the numbers, and
the choice between living with it and loosening Article XIV is his.

**ADR:** docs/adr/0034-a-shortfall-in-daisyuis-own-drawing-is-published-never-patched.md

### D15. A repair changes the colour of text the pack writes, and never repaints a control

**Chosen:** a pairing is repaired when a stock daisyUI class brings it to the standard under
every shipped theme, which is the test acceptance scenario 8 of the first story sets. For text
that class is `text-base-content`, or dropping `text-error`. A control's border, fill and mark
are left as daisyUI's component and its modifiers draw them.

**Rejected:**

- `border-base-content` and the like on an input. It is in the stylesheet and it would pass, but
  it paints over daisyUI's component with a utility. Article XIV says the pack uses the component
  and does not assemble a look-alike, and ADR 0003 gives the reason: the pack should look like
  the rest of a daisyUI site.
- A colour modifier written by default, such as `input-neutral`. No colour passes under every
  theme (each fails under 11 to 20), and a colour is a choice FS-006 gives to the developer.
- Keeping error text in the theme's error colour. It falls short under 21 themes, and plain
  `base-content` passes under all 35. The error is still marked by the input's error modifier,
  by `aria-invalid`, by where the message sits and by the alert's tinted fill.
- A muted grade for help text. 90% passes everywhere and 80% does not, so nothing worth calling
  muted is left.

**Spec:** FR-006 said a class is written when it helps one theme and harms none. Read against a
colour modifier that would have the pack state a colour for the developer. FR-006 now carries
scenario 8's test, "under every shipped theme", and says a colour or variant modifier is the
developer's to state.

**ADR:** docs/adr/0035-text-the-pack-writes-is-drawn-in-the-themes-content-colour.md

### D16. The README table is the list of known exceptions

**Chosen:** a known exception is a pairing and a theme. A pairing is named by what is drawn, in
which of the theme's colours and on which surface, so form states that draw the same thing share
one row. The check parses the README's table and compares it with what it measured, both ways.

**Rejected:** a list in the test suite and a copy in the README. Two lists need a test that they
agree, and the README copy is the one that goes stale.

**ADR:** docs/adr/0034-a-shortfall-in-daisyuis-own-drawing-is-published-never-patched.md

### D20. The pre-existing tests change only by the class repaired

**Chosen:** a test from the specifications then numbered 001 to 008 that asserts `text-error` or a bare `label` on a
repaired element has that class name updated. Nothing else in it changes. The markup of every
drawn state with its `class` attributes stripped is compared before and after, and is identical.

**ADR:** none. It is how this feature shows FR-010.

## How the check is built

From 012.

### D8. The check is a calculation inside the existing test command

**Chosen:** whether a pairing passes is calculated from the theme's published colours, runs under
the documented test command, gives the same result every run, and needs nothing under `.github/`
(FR-012 to FR-014). How the calculation is done is left to planning.

**Rejected:**

- Judging pages by eye, or from pictures of them. It is not repeatable and proves nothing.
- A separate continuous-integration job. Nothing under `.github/` may change in this work. If
  planning finds the check cannot run inside the existing jobs, everything else is built and the
  workflow part is filed as a separate request for the maintainer.

**ADR:** docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

### D13. The contrast maths is written in the test suite

**Chosen:** the conversion from daisyUI's `oklch()` values to a WCAG contrast ratio is about
sixty lines under `tests/legibility/`, held by fixed vectors.

**Rejected:** `coloraide` as a development dependency. It does the same work and was used to
check the numbers. Article VII says development tooling comes from the shared bundle and is not
pinned package by package, and the change would sit in `pyproject.toml` and `uv.lock`, which four
sibling branches are also changing.

**Revisit if:** the shared bundle gains a colour library.

**ADR:** docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

### D14. The check reads the drawn markup through a table of what each class paints

**Chosen:** a reader walks each drawn form with the text colour and the surface inherited down
the tree, and one table says what each daisyUI class the pack writes does to them. A class with
no row is an error.

**Rejected:**

- A hand-written list of pairings. It would measure the list and not the pack, and a new template
  would never reach it.
- A headless browser reading computed styles. It needs a browser in continuous integration, which
  means a workflow change (FR-013), and D8 already settles on a calculation.
- Evaluating daisyUI's stylesheet itself. That is a CSS engine.

**Risk:** the table is a reading of daisyUI's stylesheet for one version. It was checked against
a browser for 5.7.47. When the pinned version moves, the rows are re-read with it.

**ADR:** docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

### D22. A see-through colour is composited before it is clipped to the gamut

**Decision:** `Colour.over` encodes the front colour to sRGB without clipping it, composites
on the surface, and leaves the clipping to `luminance` and `srgb`.

**Why:** daisyUI's `base-content` under the `dark` theme is outside the sRGB gamut in blue
(1.05 once encoded). Clipping first gives 170 for it at 60% on `base-100`; compositing first
gives 178, which is what research R4's vector and the browser give.

**Revisit if:** the vectors in research R4 are regenerated from a different engine.

**ADR:** docs/adr/0033-legibility-is-calculated-from-the-themes-published-colours.md

### D24. A measurement names its element by an `Element`, not a string

**Decision:** `Measurement.element` is an `Element` (tag, id, classes, kind) whose `str` is a
selector for a failure message, and whose `kind` is what the README's *Seen on* column lists.

**Why:** the table must say what a pairing is seen on by the kind of element, such as `input`
or `btn`, and never by a drawn state, and the reader is the one that knows the kind.

**Revisit if:** the table stops naming what a pairing is seen on.

**ADR:** none. A detail sealed inside the test helpers

### D25. The failure text is built by `KnownExceptions.failures`

**Decision:** the lines that `TestEveryTheme` shows when a held pairing falls short (form
state, theme, pairing, ratio and figure) are built by `KnownExceptions.failures(measurements,
theme, published)`. `TestEveryTheme` asserts that it is empty and `TestTheCheckCatches` asserts
that it names the state, the theme and the pairing of a help text that lost
`text-base-content`.

**Why:** a test that built its own copy of the message would pass while the real one lost a
field. The one method is the message a contributor reads.

**Revisit if:** the failure is reported another way than text.

**ADR:** none. A detail sealed inside the test helpers

## How the feature was built, and its reviews

From 012. D12, D21 and D28 also name the demo page of the time, which is FS-028's.

### D12. No sketch before the build

**Chosen:** the feature goes to the build without a prototype. The demo page gathers forms the
demo project already shows and adds a theme chooser, and the README section is text.

**ADR:** none. It is about how this feature was built, not about the pack

### D21. The findings of the review of the plan

One review of the plan before any code: approve, nothing critical or high. Four medium findings
and six low ones, all applied to the plan and the tasks.

- The scan of template classes now asks that each is drawn by a state, and not only known to the
  reader. What it still cannot catch is a new template that writes only classes another state
  already draws.
- The catalogue draws the disabled and read-only forms, a disabled file input, a disabled toggle
  and switch, a toggle in the sweep, and every button colour with every variant.
- The dismiss button the pack writes inside an alert is measured even when the developer
  coloured the alert.
- Attached text is read on its wrapper's fill. An input drawn with no daisyUI class yields its
  text and no border. A disabled button has a row.
- The published table is compared by pairing and themes only, and names what a pairing is seen
  on by the kind of element.
- The report loses its per-theme listing, and two assertions that could not fail are dropped.
- The demo page's test reads the element holding the forms. The radios override the shell's own
  chooser on that page.

**ADR:** none. It is the record of a review.

### D28. The code review's findings

One review of the whole change: approve, nothing critical or high. One medium finding and seven
low ones. Every one was closed by a change.

- The Themes page's test compared pairings by name alone, so one label stood for the tabs, the
  table header and the modal title. It now compares the kind of element with the pairing, and
  the page draws what that named as missing: a solid button in each colour, a disabled button,
  the link to a held file and a textarea with a placeholder. A modal draws nothing that another
  form on the page does not, so taking the modal off the page still passes; the reader has no
  kind for a modal.
- A disabled ghost field is read on `base-200` with its border, as daisyUI paints it. A multiple
  select yields no arrow.
- The README says a ghost field has no border to measure, and that only the errors of the form
  as a whole are gathered in an alert. The decision record on text colour says the same.
- FR-007 and the entity it defines said a known exception names the form state. The published
  table names the pairing, what it is seen on and the theme (D16, D24), and the specification now
  says so.
- No test matches the wording of an error. The Themes page's headings are translatable.
- The reader's row for `text-error`, which the pack no longer writes, and two members of
  `Element` that nothing read, are removed. A disabled button is drawn, so its row is reached.

**ADR:** none. It is the record of a review.

## Where the code differs

Checked against the code at the source commit. Each item names the old text that no longer matches, and what the code does instead.

- **daisyUI 5.8.3, and one class list for each minor version tested** (R1: "every class selector in daisyUI 5.7.47's CDN stylesheet (`tests/data/daisyui-classes.txt:1-3`)"; R2: "daisyUI 5.7.47 ships 35 themes", the file's banner `daisyUI 5.7.47`; R3 and D14: "a reading of daisyUI's stylesheet for one version … 5.7.47"; D3: "the list of classes in `tests/data/` is taken from"). The suite now tests daisyUI 5.8.3 ("Test the pack against daisyUI 5.8.3", be3648a, 2026-12-26). The class lists are one file for each daisyUI minor version tested, `tests/data/daisyui-classes-5.0.txt` and `tests/data/daisyui-classes-5.8.txt` (FS-001), and `tests/data/daisyui-themes.css` is the `themes.css` of the newest list's patch release: its banner reads `daisyUI 5.8.3`, and `tests/test_legibility/test_themes.py::TestThemes::test_the_themes_and_the_class_list_are_the_same_version` compares it with the newest list. There are still 35 themes (`TestThemes::test_thirty_five_themes_are_shipped`), and the README's "The daisyUI class lists" says to replace the themes file when the newest list changes. `Reader.paints` in `tests/legibility/reader.py` says it is read "from daisyUI 5.8.3". The reference vectors of R4 are unchanged in `tests/test_legibility/test_colours.py`. The supported-versions question (#89) that D3 deferred was the support window, retired by ADR 0080.
- **`STATES` has 110 entries, not 80, and the catalogue is a module of its own** (R1: "`STATES`, 80 entries"; R5). `STATES` in `tests/test_pack/test_independence.py` holds 110 `pytest.param` entries. `Catalogue.states` in `tests/legibility/catalogue.py` draws each of them, the disabled forms of `Catalogue.disabled`, and the sweeps of `Catalogue.inputs`, `Catalogue.sweeps`, `Catalogue.buttons` and `Catalogue.alerts`; `tests/test_pack/test_legibility.py` holds the check, and `python -m tests.legibility` (`tests/legibility/__main__.py`) prints the table and the dimmed pairings.
- **More is measured than the delivered features drew** (R1, R3, R5, D18). Since 012 the reader has learned the rating's stars and the range's track and thumb (D27; FS-009), the scale, pills, chips and cards, chosen and not, with a chosen card's text on its tint (FS-015, 71a56ad), the dot that marks a tab or an accordion group holding an error ("Mark every tab and accordion group that holds a field with an error", b47b7e0; FS-005), the collapsible fieldset's panel and its plus and minus (ce5b148; FS-003) and `FormText` (7b84290; FS-003). The README's "Themes" names the stars, the track and thumb and the error dot among the parts held to 3 to 1; ADR 0033's list of those parts does not (an issue draft).
- **The published table has 71 rows** (R7: "about 40 pairings still fall short somewhere"). The table between the markers in the README's "Themes" has 71 rows, every theme named in it a shipped theme (`TestPublishedExceptions::test_every_theme_the_list_names_is_a_shipped_theme`). D4's risk came true in the way it foresaw: the borders daisyUI draws at 20% of the text colour fall short under all 35 themes, and whether the pack should strengthen them is the open question https://github.com/django-mvp/django-mvp-forms/issues/119.
- **The Themes page, its radios and its four forms are gone** (D26; R2's last paragraph; R9; D12; D21's last bullet; D28's first bullet). The old demo pages, the Themes page among them, its standalone twin, its `theme-controller` radios and `ReadOnlyKindsForm`, `AlertColoursForm`, `LockedKindsForm` and `UneditableChoicesForm` in `demo/forms.py`, were removed with the old demo ("Remove the old demo pages, their forms and templates", 9ef9db5, 2026-10-16). The demo is now pages under `demo/docs/` served by django-mvp-sphinx, and its theme switch is django-mvp's, in the top bar, offering four themes, `light`, `dark`, `corporate` and `dracula` (`MVP_CONFIG["theme"]["choices"]` in `demo/settings.py`); each live example's frame follows it through a `storage` listener in `demo/templates/demo/examples/base.html`. No test reads a demo page against the catalogue any more. The demo project is FS-028's.
- **What the pack's scripts colour and what `tomselect.css` colours are not measured under every theme** (FR-001: "every form state the pack draws"; FR-016; R5: "A static scan of the class literals in the pack's templates and tables"). The reader skips `script` and `style` (`UNREAD` in `tests/legibility/reader.py`), and the catalogue draws the server's markup only, so the characters-left line, whose script swaps `text-base-content` for `text-error` over the limit (`mvp_forms/static/mvp_forms/characters-left.js`, `refresh`; FS-013), the image input's preview dimmed by `opacity-50` (`image-input.js`; FS-012) and every Tom Select control are outside the check. `TestCoverage::test_every_daisyui_class_a_template_writes_is_drawn_by_a_state` reads the templates' `class` attributes only. `mvp_forms/static/mvp_forms/tomselect.css`, a stylesheet of the package's that came after 012 (ADR 0042, carried on by ADR 0055 and ADR 0074), is checked for legibility under `light` and `dark` only (ADR 0043; FS-021's `TestTheLegibilityOfTheStylesheet`). Its group headings at 70% of `base-content` fall short under six other themes, and the over-limit line under 21: https://github.com/django-mvp/django-mvp-forms/issues/337.
- **The open questions D11 deferred are settled** (D11, the old spec's assumptions). #46 (every tab and accordion group holding an error is marked: b47b7e0, FS-005), #70 (search, telephone and colour inputs drawn as daisyUI inputs, FS-002), #15 and #77 (attached text and a container's buttons follow the form's size, FS-011 and FS-005) are closed as completed, and each result is drawn by a state the catalogue reads. #16 is closed as not planned; Article XIV has since been widened by ADRs 0066, 0067 and 0070 (FS-001), and every class a template writes is still checked against the class lists.
- **An error message is drawn in the text colour, and a request to colour it again is open** (D15; ADR 0035). `daisyui/field_messages.html` draws a field's errors as `<p>` with no colour class, as D15 decided. https://github.com/django-mvp/django-mvp-forms/issues/316 asks for the error colour back, and its last comment records that `text-error` conflicts with ADR 0035 and lists marks that would stay legible; nothing is decided.
