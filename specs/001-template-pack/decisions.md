# FS-001 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/001-text-inputs/decisions.md (the opening, the agreed statement, D1, D2, D4, D5, D6, D8, D9, D11, D12, D13, D15, D16, D17, D18, D19, D22, D23 and D25; the opening, the agreed statement and D6 are also FS-002's, and D23 also FS-028's; D3, D10, D14 and D24 are FS-002's, and D7, D20 and D21 FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/001-text-inputs/spec.md (Clarifications: the questions on the pack's name, form-wide errors, the helper settings, a widget a later feature draws, and the CDN build; the question on date pickers and the session of 2026-10-11 are FS-002's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/002-choice-boolean-file-inputs/decisions.md (D17; the rest is FS-002's, and D21 FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/013-support-window/decisions.md (all of it, as history: the support window it decided was retired by ADR 0080)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/013-support-window/spec.md (Clarifications, all of them, as history)

Each section below keeps its own R-numbers and D-numbers. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specifications are named by their numbers: 001 (text inputs, now FS-001 and FS-002), 002 (choice, boolean and file inputs, now FS-002 and FS-012) and 013 (a stated support window, retired by ADR 0080; what is left of it, the tested versions and the daisyUI class lists, is FS-001's). A bare number such as 003 or 011 in these sections names the old specification of that number, as it was when the text was written. A section of 001 or 002 that is not in this file is in FS-001, FS-002 or FS-012, or in FS-028 (the demo project).

## Selecting the pack, and what it covers

From 001. Decisions taken while specifying this feature. The maintainer handed the specification over on 2026-10-03, so each reading below was settled from the repository's documents and the sibling feature requests without a question being put to him. Each one is open to veto on the pull request.

### Agreed statement

A host project that selects the pack gets every text-like field of a plain Django form drawn as a daisyUI input or textarea with no layout: text, email, URL, number, password, date, time and date-time inputs, and textareas. Each field is drawn with its label, a required marker, its help text and its errors, and these are tied to the input so assistive technology announces them. Form-wide errors and the form element are drawn too, through every way django-crispy-forms offers to draw a form. Every class in the output is one daisyUI's full CDN build defines, the templates are plain Django templates, and nothing depends on django-mvp. The feature adds one demo page and the README's installation, quickstart and first public-surface entry. Other widgets, layout objects, formsets and styling choices stay with their own feature requests.

### Clarifications (001, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and SC numbers in them refer to the old 001 files linked above.

- Q: Which name is the pack selected by? → A: `daisyui`. Crispy packs are named after the CSS framework they emit, and the package itself is described as a daisyUI template pack. The name is public interface from the first release. (FR-001)
- Q: The roadmap item lists form-wide errors, and neither this request nor [#6](https://github.com/django-mvp/django-mvp-forms/issues/6) names them. Who draws them? → A: This feature. It introduces error handling, and a form of text fields that fails form-wide would otherwise come back with nothing shown. (User Story 3, FR-020, FR-021)
- Q: Which django-crispy-forms helper settings does a form with no layout have to honour? → A: Those that govern the form element, the CSRF token, labels, errors, and the label and field classes. The settings that place help text and errors inline are a matter of appearance and change nothing. A horizontal form is left as an open question in [#14](https://github.com/django-mvp/django-mvp-forms/issues/14). (FR-022 to FR-025, Edge cases)
- Q: What happens to a field whose widget belongs to a later feature? → A: It is still drawn with the same frame, in place, and nothing raises. A form never loses a field because the pack is incomplete. (FR-009)

### D1. The pack is selected by the name `daisyui`

**Ambiguous:** no document names the pack, and the name is public interface under Article XI from the first release.

**Chosen:** `daisyui`.

**Why defensible:** crispy packs are named after the CSS framework they emit (`bootstrap5`, `tailwind`, `bulma`), and the README describes the package as a daisyUI template pack. A name tied to the package (`mvp_forms`) would suggest the pack needs django-mvp, which G6 rules out. A versioned name (`daisyui5`) would force a rename at each daisyUI major, while roadmap item R9 plans for one pack tested across the daisyUI versions it supports. The cost is that crispy-daisyui uses the same name, so a project cannot have both installed. That pack is the one this package replaces, so a project has no reason to install both.

**ADR:** docs/adr/0001-template-pack-name.md

### D2. Form-wide errors and the form element belong to this feature

**Ambiguous:** roadmap item R1 lists form-wide errors, and neither #5 nor #6 names them. Nothing says who draws the form element for the crispy tag.

**Chosen:** this feature draws both, along with the helper settings that govern the form element, the CSRF token, labels, errors, and the label and field classes.

**Why defensible:** #6 says it reuses "the label, help text and error handling" this feature introduces, so error handling as a whole starts here. Buttons and layouts are #7's, but a form with no layout still needs its element and token when drawn through the tag, and R1 names both the filter and the tag.

**ADR:** none. It is a boundary between two feature requests, and nothing later inherits it as a rule.

### D5. One field frame, shared by every later feature

**Ambiguous:** the request calls this feature "the base every other part of the pack draws through" without saying what is shared.

**Chosen:** the frame around a field (label, required marker, help text, errors and their links) is specified once here, and a field whose widget belongs to a later feature is already drawn inside it.

**Why defensible:** #6 depends on #5 for exactly this. Drawing uncovered widgets in the frame also means a form never loses a field while the pack is incomplete.

**ADR:** none. It follows directly from the dependency the feature requests already state.

### D6. Left out, and where each went

- Disabled and read-only drawing: #6 names it. This feature keeps the attributes Django emits.
- A field split across several inputs (split date and time): #8 lists the multi-widget field.
- Helper settings that place help text or errors inline: they choose an appearance, so the pack places each one way.
- Horizontal forms: not covered by any request. Filed as #14.
- Replacing a single template as a stable interface: roadmap item R6.

**ADR:** none. These are scope lines, each recorded in the specification.

### D8. No sketch before the build

**Chosen:** the feature is built without a prototype round.

**Why defensible:** the project's rule is that stock daisyUI markup wins over custom styling, so the look of each input is daisyUI's to decide. The demo page is a list of fields in their states and needs no design.

**ADR:** none — it settles whether this feature has a prototype round and nothing later inherits it.

## The field frame

From 001.

### D11. The ids around a field are Django's own

**Decision:** help text carries the id `<auto_id>_helptext`, and one element carrying
`<auto_id>_error` holds every error message. The pack invents no id for these.

**Why:** Django 5.2, 6.0 and 6.1 all put `aria-describedby` on the input naming exactly those two
ids. Per-message ids, as crispy-tailwind writes, would leave the input describing itself by an
element that is not on the page.

**Revisit if:** a supported Django version changes the ids it names.

**ADR:** docs/adr/0005-the-ids-around-a-field-are-djangos.md

### D12. Where the pack corrects what Django puts on the input

**Decision:** three cases, and no others. With errors turned off by the helper, the description
names the help text only, or is removed. With the browser's required attribute turned off on the
form, the input carries `aria-required`. With labels turned off, the input carries `aria-label`.
A developer's own `aria-describedby` or `aria-label` on the widget is never replaced.

**Why:** in each case Django's attributes and what the pack draws would otherwise disagree.
Removing a description is the one thing `as_widget` cannot be asked to do, so that case builds
the attributes and renders the widget directly.

**Revisit if:** Django lets a caller suppress the description it adds.

**ADR:** docs/adr/0005-the-ids-around-a-field-are-djangos.md

### D16. Help text and errors are in the frame from US1

**Decision:** `daisyui/field.html` writes the help text and error elements, with the ids of D11,
in the story that introduces the frame, not in US2.

**Why:** US1's acceptance for a field whose widget the pack does not cover is that it keeps its
label, help text and errors (FR-009), and a test can only show that if the frame draws them. US2
still owns the label's marker, the description and invalid attributes tied to the input, the error
modifier, escaping and prefixes, and tests them.

**Revisit if:** US2 splits the frame into smaller templates.

**ADR:** none — an ordering choice between two stories of this feature.

### D17. Error modifier and aria-required in US2

**Decision:** `FieldInput.css_class` adds `<component>-error` whenever the field has errors, and
`aria-required` is written as the string `"true"`.

**Why:** the helper's switch for turning errors off belongs to US3, which gives `FieldInput` its
`show_errors` argument and narrows the modifier then. A `True` attribute value would be drawn by
Django as a bare `aria-required`, which is not a valid ARIA value.

**Revisit if:** US3 finds the modifier wants a different condition from the error element.

**ADR:** none — an ordering choice between two stories; the lasting rule is in ADR 0005.

### D18. The helper's switches are off only when they are False

**Decision:** `daisyui/field.html`, `uni_form.html` and `display_form.html` test `form_show_labels != False` and `form_show_errors != False`, and the tag reads both from the context with a default of on. `errors.html` reads neither, so `|as_crispy_errors`, which passes only the form, draws the form's errors. `FieldInput` narrows the error modifier to `show_errors and errors` as D17 left for this story, and builds `aria-label` from `strip_tags(label).strip()`.

**Why:** a name missing from the context must mean on, as it does in the tag, so a bare `{% include "daisyui/field.html" %}` draws a label and errors. `strip_tags` returns a safe label unchanged when it holds no tag, so a label marked safe with a quote in it would break out of the attribute unless the value is made a plain string, which `strip()` does.

**Revisit if:** a later feature reads these names in a template where a missing name should mean off.

**ADR:** docs/adr/0006-the-field-frame.md

## Reviews of 001

From 001.

### D15. Review of the plan, 2026-10-03

One review of the plan at `375882c`, from three angles. Verdict: changes requested, one high
finding. Each was applied to the plan and tasks before any code.

- **DR-001 (high).** The frame took its element name from a context variable named `tag`, and
  through the crispy tag the whole page context reaches the field template. The frame's element
  is now a fixed `div` and reads neither `tag` nor `wrapper_class`.
- **DR-002.** The pack adds no ARIA attribute to a widget drawn as a group, and adds
  `aria-required` only when the form turns the browser's required attribute off.
- **DR-003.** The test that draws a form without django-mvp clears django-crispy-forms' cached
  templates going in and coming out, or it would pass on a template compiled by the full engine.
- **DR-004.** The README does not list the pack's own tag or its template paths. A documented
  template interface is roadmap item R6.
- **DR-005.** Help text and errors are written inside the frame, not in templates of their own.
- **DR-006.** A label copied into `aria-label` has its tags stripped.
- **DR-007.** The label's `for` is written only when there is an id to point at.
- **DR-008.** No wrapper class around BeautifulSoup in the tests.

**ADR:** none — a record of the review. Its lasting rulings are in ADR 0004, 0005 and 0006.

### D22. Corrections after the last story, 2026-10-03

**Decision:** two corrections after the last story. A label marked safe that holds an HTML entity
is named in `aria-label` by the character, not the entity's code. The tag reads the helper's
switches the way the templates do, so a switch is off only when it is `False`.

**Left as it is:** the one render that bypasses `as_widget` does not mark a localised field's
widget as localised. That path is reached only for a bound, invalid field, whose value is the
text that was submitted, and submitted text is printed back unformatted either way.

**Revisit if:** the direct render is ever reached for a field holding an unsubmitted value.

**ADR:** none — two corrections inside one class; the rules they serve are in ADR 0005 and 0006.

### D23. Code review, 2026-10-03

One review of the whole feature. Verdict: approve, nothing critical or high. Four of the six
findings were fixed anyway, because each was small.

- **CR-001, fixed.** The error modifiers `input-error` and `textarea-error` were built from the
  component's name at run time, so a host project's own Tailwind build would never find them.
  They are now written out in `FieldInput.error_modifiers`, and the README tells such a project
  to scan the whole package and not only its templates.
- **CR-002, resolved by amending the specification (D25).** The standalone demo page loads
  Tailwind's browser build beside daisyUI's stylesheet, and the specification said "the CDN
  build alone". The page was right and the wording was behind the ruling in D9.
- **CR-003, fixed.** With labels off, only a label marked safe has its tags stripped and its
  entities read as characters. Any other label is named exactly as written.
- **CR-004, fixed.** The tag reads the helper's switches with the same comparison the templates
  use, so a switch set to `0` hides the label and names the input.
- **CR-005, fixed.** The demo tests find the submit button by its type, no longer pin which
  script the standalone page loads, and the shared test class has no docstring.
- **CR-006, declined.** The demo pages' own headings and prose are not wrapped for translation.
  The demo project is not distributed and has no catalogue, and its overview page is written the
  same way. The package adds no text of its own.

**ADR:** none — a record of the review; the rules it touched are in ADR 0003, 0005 and 0006.

## Classes, and any daisyUI project

From 001.

### Clarifications (001, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and SC numbers in them refer to the old 001 files linked above.

- Q: Does "daisyUI's CDN build" mean the stylesheet alone? → A: No. It means daisyUI's documented CDN install: the stylesheet together with Tailwind's browser build. Components use daisyUI's classes, and a Tailwind utility is allowed for layout only where daisyUI has none. (User Story 4, FR-026, SC-005)

### D4. Only classes found in daisyUI's CDN build

**Superseded by D9**, the maintainer's ruling for the build.

**Ambiguous:** Article XIV allows "daisyUI's component classes and Tailwind utilities as documented", and the request asks for a form that works on a page loading only daisyUI's CDN build.

**Chosen:** the stricter reading, as the maintainer ruled when the repository was set up. Every class the pack emits is one that build defines.

**Why defensible:** it is the only reading under which the request's last sentence is true. The gap in the article's wording is filed as #16.

**ADR:** none — superseded by D9, which carries the record.

### D9. Class policy, as ruled for the build

**Ruled by the maintainer, 2026-10-03, and it replaces the reading in D4:** every input, button
and component is built from daisyUI component classes and modifiers. A plain Tailwind layout
utility is allowed only where daisyUI has no component for the job, such as laying columns side
by side. daisyUI's documented CDN install loads Tailwind's browser build beside the stylesheet,
so no build step is needed either way. The package ships no stylesheet and defines no class.

**In this feature:** no Tailwind utility is needed. The field frame is daisyUI's `fieldset`, and
a test compares every class the pack emits with the class names in daisyUI's CDN stylesheet.

**ADR:** docs/adr/0003-daisyui-classes-and-tailwind-for-layout-only.md

### D19. How the independence tests are set up

**Decision:** the bare-install fixture overrides `INSTALLED_APPS` to `crispy_forms` and `mvp_forms` and replaces the first template engine's context processors with none, so the engine is bare as well as the app list. It clears crispy's four cached loaders inside the override on the way in and after leaving it. Template libraries are checked against a denylist (`cotton`, `mvp`) rather than an allowlist, and an `extends` or `include` with a literal path must start with `daisyui/`; an include through a variable cannot be checked statically and is not.

**Why:** the demo's `mvp.context_processors.mvp_config` would fail a bare engine for a reason unrelated to the pack. With clearing disabled and a pack template loading `mvp`, the field-drawing tests stayed green on the cached compiled templates; with it, they failed.

**Revisit if:** the pack needs a library of another package that is not in the denylist, or crispy caches a fifth loader.

**ADR:** none — how one test module is set up; nothing outside the tests inherits it.

### D25. The specification says "daisyUI's documented CDN install"

**Decision:** User Story 4, User Story 5 scenario 4, FR-026, FR-033, SC-005 and the matching
assumption now say that a page is styled by daisyUI's documented CDN install, which is its
stylesheet together with Tailwind's browser build, with no build step in the host project.

**Why:** the specification was written to the stricter reading in D4, the stylesheet alone. The
maintainer's ruling in D9 replaced that reading, ADR 0003 records it, and inputs now carry
`w-full` (ADR 0007), which only the browser build styles. The review found the standalone page
and the specification disagreeing, and the specification was the one out of date.

**Revisit if:** daisyUI changes what its CDN install consists of.

**ADR:** none — it brings the specification into line with ADR 0003, which carries the rule.

## Text the package draws

From 001.

### D13. The pack adds no text of its own

**Decision:** the required marker is an asterisk hidden from assistive technology. The
requirement is carried by `required` or `aria-required`.

**Why:** with no string of its own the pack needs no translation catalogue, and Article VIII says
not to ship an empty one.

**Revisit if:** a later feature has to add wording, at which point the package gains a catalogue.

**ADR:** none — it follows from Article VIII and binds nothing until a feature adds wording.

From 002.

### D17. The pack ships a base English catalogue

**Decision:** The three date-part names are the pack's first text of its own, so
`mvp_forms/locale/en/LC_MESSAGES/django.po` is added with them.

**Why:** Article VIII requires a catalogue from a package with user-facing strings, and Django's
catalogues hold none of the three.

**Revisit if:** never; later strings join the same catalogue.

**ADR:** none — required by the constitution, nothing to decide

## Tested versions (once a support window)

From 013. Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
maintainer was not available for questions on this feature, so every reading of the issue below
was made without him and is his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (013, session 2026-10-03)

The coverage scan found five ambiguities. The maintainer was not available to answer, so each was
resolved from the issue, the roadmap item, the goals and the constitution. Longer rationale is below.

Questions taken from the old specification's clarifications. FR, US and SC numbers in them refer to the old 013 files linked above.

- **Q: Which versions are inside the window?**
  A: For Django, every release series the Django project itself still supports. For
  django-crispy-forms, every feature release of the current major series from a stated minimum
  upward. For daisyUI, the current major version from a stated minimum upward. Today that is
  Django 5.2, 6.0 and 6.1, django-crispy-forms 2.7, and daisyUI 5. Recorded as FR-003 to FR-005.

- **Q: daisyUI is not a Python dependency and the package ships no stylesheet. What does it mean
  to test against a daisyUI version?**
  A: Every daisyUI class the pack writes is defined by that version's CDN stylesheet. That is the
  check the suite already makes against one version, widened to each version the statement names.
  How a form looks under a version is not tested, because only a person looking at the page can
  judge it. Recorded as FR-011.

- **Q: "How quickly" needs a number. What is it?**
  A: Thirty days from the final release, for a new Django release series, a new feature release
  of django-crispy-forms in the current major series, and a new minor release of daisyUI in the
  current major version. A new major version of django-crispy-forms or daisyUI is a feature of its
  own with no period promised, and the statement says so. Recorded as FR-006 and FR-007.

- **Q: Does dropping a version count as a breaking change under Article XI?**
  A: No. A version leaves the window by a rule the statement publishes in advance, so the rule is
  the notice. A drop ships in a minor or major release of this package and never in a patch
  release. Recorded as FR-015 to FR-018.

- **Q: The versions the test workflow runs are set under `.github/`, which this feature may not
  change. What does "tests against every version it names" cover here?**
  A: Everything that can be delivered without a workflow change: one declaration of the window
  that the documentation, the package metadata and the suite are checked against, the daisyUI
  check for every named daisyUI version, and one documented command that runs the suite against
  any named Django and django-crispy-forms version. Having the test workflow read its versions
  from that declaration is a separate request for the maintainer, filed as #92.
  Recorded as FR-009 to FR-014.

### D1. The reading of the issue was confirmed without the maintainer

**Chosen:** the feature is read as follows. The README gains one section stating which versions of
Django, django-crispy-forms and daisyUI the package supports, how soon a new release of each is
supported, and what happens to a version that leaves. The window is declared once in the
repository, and the README, the package metadata and the test suite are checked against that
declaration, so the statement cannot drift from what is tested. A version that leaves is dropped
in a minor or major release, the package's minimum is raised so an installer on the old version
picks the last release that supported it, and the README and changelog name that release. A
maintainer has one command that reports a release the window does not yet name. The feature
serves G7 and sits in R9. It draws nothing, so the pack's templates, the choices of FS-006 and
FS-008 and the demo pages are untouched.

**Why:** the issue is three sentences and the roadmap deliverable is one, and neither conflicts
with this reading. Each gap it fills is recorded as its own decision below.

**ADR:** none. This is the record of how the specification was written.

### D2. What is inside the window

**Chosen:** Django: every release series the Django project still supports, which today is 5.2,
6.0 and 6.1. django-crispy-forms: every feature release of the current major series from a stated
minimum, which today is 2.7 alone. daisyUI: the current major version, 5, from a stated minimum
minor release (FR-003 to FR-005).

**Rejected:**

- Only the newest release of each. django-mvp projects sit on the long-term-support Django for
  years, and the package already declares and tests 5.2.
- A fixed number of Django releases, such as "the last three". It would name a release Django
  itself has abandoned, or drop one Django still patches, depending on the calendar.
- A lower django-crispy-forms minimum than 2.7. The package requires 2.7 today, 2.7 is the
  newest release, and nothing in 001 to 008 was tested on anything older.

**Why defensible:** it describes what the package already requires and what its tests already
run on, and it borrows Django's own published support schedule, which a host project already
plans around.

**ADR:** docs/adr/0038-the-support-window-is-declared-once.md

### D3. Testing against a daisyUI version means checking its classes

**Chosen:** a daisyUI version is supported when its CDN stylesheet defines every daisyUI class the
pack writes. The suite checks the minimum and the newest minor release the statement names, and
the statement says the releases between them are not checked one by one (FR-005, FR-011).

**Rejected:**

- Drawing the demo pages under each version and comparing them. Only a person looking at the page
  decides whether it is right, and the testing standard rules that out as a test.
- Checking every minor release from the minimum to the newest. daisyUI 5 has had eight minor
  releases so far. One list of some 3,500 class names for each would be
  kept in the repository for little gain, since daisyUI adds classes inside a major version and
  removes them at one.
- Naming only "daisyUI 5". A host project with its own Tailwind build chooses an exact version,
  and an early 5.x release may lack a class the pack writes.

**Why defensible:** the package ships markup and no stylesheet, so the only contract it has with
daisyUI is the class names. The suite already makes this check against one version. This widens
it to the versions the statement names.

**Open with the maintainer:** #16 asks whether the Tailwind layout utilities the pack writes
should be allowed at all. This specification leaves them outside the daisyUI check, as they are
today, and takes no side.

**ADR:** none of its own. It applies ADR 0003 to more than one version.

### D4. The period is thirty days, and a new major version has none

**Chosen:** a new Django release series, a new django-crispy-forms feature release in the current
major series and a new daisyUI minor release in the current major version are each supported
within thirty days of their final release. Where one cannot be, the statement says so and names
the issue tracking it. A new major version of django-crispy-forms or daisyUI carries no period
(FR-006, FR-007).

**Rejected:**

- No number, only "promptly". The issue asks how quickly, and a reader cannot plan around an
  adverb.
- Support on the day of release, by testing against pre-releases. It needs a scheduled workflow,
  which this feature may not add, and it promises more than one maintainer can be sure of.
- A period for a new major version. daisyUI 4 to 5 renamed and removed components. Supporting a
  major version is a feature with its own specification, and promising a date for work of unknown
  size would be a guess.

**Why defensible:** thirty days is short enough to mean something to a host project waiting to
upgrade and long enough for one maintainer to keep through a holiday. It is a number, so it can
be changed by changing a number.

**ADR:** docs/adr/0038-the-support-window-is-declared-once.md

### D5. Dropping a version is not a breaking change

**Chosen:** a version leaves by a rule the statement publishes: Django's own end of support, or a
raised minimum for django-crispy-forms and daisyUI. The drop ships in a minor or major release,
never a patch. The package's minimum is raised so an installer on the old version selects the
last release that supported it. The README lists the dropped version with that release, and
earlier releases get no fixes (FR-015 to FR-018).

**Rejected:**

- Treating a drop as a removal under Article XI, with a warning for one minor version first. A
  warning raised at import on an old Django would fire in every host project's test run, and the
  date is already public on Django's own schedule.
- A major version of this package for every drop. Django ends support for a series about every
  eight months, so the major number would stop meaning anything about the markup contract.
- Keeping a dropped version working "while it still happens to". Nobody could say whether a given
  release supports it, which is the question this feature exists to answer.
- A check that fails when a version is removed in a branch with a patch-level version number.
  The version is bumped by the release pull request after the change has merged, so the branch
  that makes the drop always carries the previous release's number.

**Why defensible:** it is the convention Django packages generally follow, and the installer does
the work: a host project on a dropped Django keeps getting the last release that supported it
without doing anything.

**ADR:** docs/adr/0038-the-support-window-is-declared-once.md

### D6. No upper limit on Django or django-crispy-forms

**Chosen:** the package metadata requires a minimum and no maximum (FR-008). A release newer than
any the statement names installs, and the statement simply does not vouch for it yet.

**Rejected:** capping at the newest named version. A cap stops a host project from trying a new
Django on the day it is released and turns every upstream release into an install failure until
this package publishes.

**Why defensible:** the statement says what is tested. The metadata says what cannot work. They
answer different questions, and only the lower bound is something the package knows cannot work.

**ADR:** none. It is the current behaviour, and D2's record covers it in a line.

### D7. One declaration, checked from the suite, and nothing under `.github/`

**Chosen:** the window is declared once in the repository. The suite fails when the README, the
metadata, the locked environment or the list of dropped versions disagrees with it. A contributor
runs the suite on any named Django and django-crispy-forms version with one documented command.
The test workflow is left alone, and the request to have it read its versions from the
declaration is #92 (FR-009 to FR-014).

**Rejected:**

- Leaving the workflow as the source of truth. Its versions are defaults of a shared workflow in
  another repository, so a check in this one cannot read them and they can move without a change
  here.
- Waiting for the workflow change before specifying anything. Today the workflow's Django and
  Python versions match the window, and the one django-crispy-forms release named is the locked
  one, so every named version is already run. The gap opens only when a second
  django-crispy-forms release is named.

**Why defensible:** it delivers the whole of "tests against every version it names" that can be
delivered without a workflow change, and names the one remaining part and where it is tracked.
Where the declaration lives and what form it takes is for the build.

**ADR:** none — the declaration is a file at the repository root named for what it holds (D12).

### D8. Python is stated and not promised

**Chosen:** the statement names the Python versions the suite runs on. There is no period for a
new Python version and this feature does not widen what is tested.

**Why:** the issue names three things and Python is not one of them, but a reader cannot install
the package without knowing it, and the metadata already declares it. Python 3.14 is not in the
test matrix. Whether it joins is part of #92, because the matrix is set under `.github/`.

**ADR:** none — the statement follows what the suite runs on and decides nothing a later feature inherits.

### D9. A command to notice a new release is in scope

**Chosen:** one command reports, for all three, a final release the window does not name. It
needs the network, so the suite never runs it (FR-019 to FR-021).

**Rejected:** leaving it out. The repository's dependency updates raise a new Django or
django-crispy-forms release as a pull request, but daisyUI is loaded from a CDN by the host page
and is a dependency of nothing here. Without something that looks, the thirty days for daisyUI
would be kept by luck.

**Why defensible:** it is the smallest thing that makes the period a promise the maintainer can
keep on purpose. Running it on a schedule would need a workflow, so that part is in #92.

**ADR:** none — a maintainer's command, outside the package.

### D10. No demo page and no sketch

**Chosen:** the feature adds no demo page and needs no sketch before the build.

**Why:** a feature adds a demo page where it changes what a person sees. This one changes a
README section, the package metadata and the test suite. Every form is drawn exactly as before
(FR-022).

**ADR:** none — local to this feature.

### D11. The daisyUI minimum is 5.0

**Chosen:** the window names daisyUI from 5.0 to 5.7. The suite checks 5.0 at its newest patch
release, 5.0.55, and 5.7 at 5.7.47.

**Why:** the specification leaves the minimum to the build. Every one of the 177 daisyUI classes
the pack writes is defined by the CDN stylesheet of 5.0.0 and of 5.0.55 (research R3), so no
later minor release is needed.

**Revisit if:** the pack starts writing a class a later minor release introduced. The check for
5.0 then fails, and the minimum is raised by the rule the statement gives.

**ADR:** none. It is a measurement, held in the declaration, and it moves whenever the pack does.

### D12. The declaration is a file at the repository root, read by a module beside it

**Chosen:** `support-window.toml` holds the window and `support_window.py` reads it, compares it
and is the commands. Both sit at the repository root, outside the package.

**Rejected:**

- A table in `pyproject.toml`. That file is the one the release workflow watches, and the window
  would sit two hundred lines into a build file.
- A module under `tests/`. Two of its three jobs are commands a maintainer runs.
- A management command of the demo project. The demo is for looking at forms.

**Why:** nothing outside `mvp_forms/` is distributed, so the wheel and the source distribution
are untouched with no build setting changed (FR-023).

**ADR:** none. A file at the root named for what it holds is where a reader looks, which is the
test D7 set.

### D13. Both class lists are written by one command, with CSS escapes undone

**Chosen:** `python support_window.py classes <version>` writes a class list. The list for 5.7
is written again by it, and the list for 5.0 is new.

**Why:** the list in the repository was made by a method nobody recorded. It leaves out names
with the `2xl:` prefix and holds one stray name cut from an escaped selector. Two lists made
two ways would differ for reasons that have nothing to do with daisyUI. The new list for 5.7.47
holds every name the old one did but the stray one, and 544 more that the stylesheet does
define, so no check gets weaker.

**ADR:** none. It applies ADR 0003 and changes nothing it decided.

### D14. `first` makes a version that is in neither list something a check can find

**Chosen:** the declaration records, for each of the three, the oldest version any release of
this package supported. Every version from there to the newest named must be in the window or
in the list of dropped versions, and never both. Django's series are walked as `A.0`, `A.1`,
`A.2`, `(A+1).0`.

**Rejected:** comparing only the window and the dropped list with each other. A version taken
out of the window and never recorded as dropped would be in neither, and nothing would notice,
which is the case scenario 5 of the third story names.

**Revisit if:** Django changes how it numbers a release series.

**ADR:** none. It is how one check is made.

### D15. The README's facts are read between marked comments

**Chosen:** the statement's tables and the period sit between `<!-- support-window -->` and
`<!-- /support-window -->`, and the dropped versions between a second pair. A row is found by
the package name in its first cell.

**Rejected:** finding the section by its heading. A heading is wording, and renaming it would
break a check that has nothing to do with the heading.

**ADR:** none. Local to one check.

### D16. One pair is run through `uv run --isolated --with`

**Chosen:** `python support_window.py test <django> <crispy>` runs the suite with the two
versions laid over the project's environment for that one command. The run says what it ran on
in its header and stops before any test when that is not what was asked for.

**Rejected:** tox and nox. Either is a new development dependency, and Article VII says the
tooling comes from the shared bundle. Installing into the development environment, as the test
workflow does into its own, would leave a contributor on the wrong Django afterwards.

**ADR:** none. A contributor's command, not something a host project inherits.

### D17. The `releases` command has three outcomes

**Chosen:** it ends with 0 when nothing is outstanding, 1 when a release under the period is
missing from the window, and 2 when it could not find out. A new major version of
django-crispy-forms or daisyUI is printed and does not change the outcome.

**Why:** FR-020 says a source that does not answer must never read as "the window is current".
A third outcome keeps "I could not look" apart from both of the others.

**ADR:** none — the behaviour of one command, described where it is documented.

### D18. What the review of the plan asked for

One review of the plan, before any code. Each finding and what was done:

- **Everything asked of the window is a method of `Window`** (high). The plan had eight functions
  that each took the window first, which Article X says belong on a class. Applied to the plan
  and to every task. The functions that take no window stay functions.
- **No test asserts the versions the repository declares today** (medium). Such a test fails
  only when someone changes the window on purpose. `TestWindow` builds its windows from
  mappings and files the test supplies.
- **The two calls that open an address carry their lint exemption on the line, with the
  reason** (medium). `pyproject.toml` gains no exemption, and `subprocess.run` is only ever
  called through a parameter.
- **A django-crispy-forms version that is not the one asked for is tested too** (low). Applied
  to the change that tests the command.
- **The period is prose** (low). It is not a version and no requirement asks for it to be
  compared, so it is not declared, not read out of the README and not turned into a due date.
- **Three pieces of work with no requirement behind them are dropped** (low): a test of an
  unknown subcommand, the commands named in the CHANGELOG, and leaving out yanked releases.

**ADR:** none. The record of one review.

### D19. Class names are read from selectors, so the lists hold 4,034 and 3,660 names

**Decision:** `class_names` reads only the text in front of each `{`, with comments, quoted
strings and unquoted `url()` values taken out first. The list for 5.7.47 holds 4,034 names and the
list for 5.0.55 holds 3,660.

**Why:** reading every `.name` in the file also returns `w3` and `org`, cut from the address
`http://www.w3.org` inside the stylesheet's inline SVG images. Those are the two names by which
the counts in research R3 (4,036 and 3,662) are larger. Neither is a class, and a name that is not
a class could hide a pack that writes it.

**Revisit if:** daisyUI ships a class named `w3` or `org`, which a selector read would find.

**ADR:** none — how one command reads a stylesheet.

### D20. The theme stylesheet follows the newest named daisyUI version

**Decision:** the legibility check, which arrived on main beside this feature, keeps its own copy
of daisyUI's themes in `tests/data/daisyui-themes.css`. Its test that the themes and the class
list name the same version now reads the class list of the newest version the window names. The
window is where the version is chosen, and the theme stylesheet is held to it.

**Why:** two files each pinning a daisyUI version could move apart. With this, raising the newest
version in the window fails the suite until both the class list and the theme stylesheet are
replaced.

**Revisit if:** the themes are ever wanted for the minimum version as well.

**ADR:** none. One test's choice of which file to read.

### D21. What the code review asked for

Two reviews of the whole change: one for correctness against the specification, one of the
module's requests, its subprocess and the file it writes. Both approved. Every finding was closed
by a change.

- **This feature's tests stood on the versions declared today** (medium). Naming Django 6.2 would
  have turned a dozen of them red with everything in agreement. They now build their windows,
  README, metadata and lock from values the test module supplies, and only the tests that say
  this repository agrees with its declaration read the real files.
- **`releases` called an unusable answer current** (medium). A source that listed no release, or
  none of the versions the window names, ended with 0. It now ends with 2, as does an answer cut
  short, a date that is not text and a version too long to read.
- **The README repeated the daisyUI ends outside the checked tables** (medium). The sentence now
  points at the table.
- **Smaller gaps in the comparisons** (low): a requirement written with an underscore or missing
  altogether, a patch release in a table cell, a daisyUI minimum above the newest, a `first`
  above the oldest named version, a lock with no entry for a package, reference-style links, a
  dotted name in an `@layer` rule read as a class. Each has a test with the failing input.
- **A hostile or broken stylesheet** (low): the class list is encoded before its file is opened,
  so a failure leaves the old list as it was, and selectors are read without a scan that took
  time quadratic in a run with no brace.
- **`django_series_from` is a method of `Window`** beside its twin. The three functions that read
  and write a class list stay functions: none takes a window, and a class of static methods
  would add a name and no state (low).

**ADR:** none — the record of one review.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

### Selecting the pack, and what it covers

- **The pack offers no horizontal form** (001's clarification on the helper settings: "A horizontal form is left as an open question in #14"; D6: "Horizontal forms: not covered by any request. Filed as #14."). https://github.com/django-mvp/django-mvp-forms/issues/14 is closed with the maintainer's answer: "No. If DaisyUI does not offer it or document it then I see no reason to."
- **What D6 left to others is built.** Disabled and read-only fields are drawn as FS-002 US-8 describes. The parts of a multi-widget are drawn by kind with no layout object, and joined when they read as one value (`FieldInput.decorate_part` and `FieldInput.joins_parts` in `mvp_forms/templatetags/daisyui.py`, ADR 0027, ADR 0063, FS-002 US-10); `MultiWidgetField` is FS-004's. Replacing one template is a documented interface: every pack template is on the README's template list, and `daisyui_field` and `daisyui_button` are the two public tags (ADR 0029, ADR 0058, FS-027).

### The field frame

- **The frame is no longer always a `div`, and it takes a wrapper class** (D15's DR-001: "The frame's element is now a fixed `div` and reads neither `tag` nor `wrapper_class`"; D16: "`daisyui/field.html` writes the help text and error elements"). `daisyui/field.html` asks `daisyui_field` for the drawn field and includes `daisyui/frame.html` (ADR 0023). A group is a `<fieldset>` with a `<legend>` (ADR 0011), chosen from Django's `use_fieldset` and not from a page variable. The frame reads `drawn.wrapper_class`, which a layout object gives the field through the tag (ADR 0024), and still never reads `tag`. The help text and the error element are written by `daisyui/field_messages.html`.
- **The README lists the pack's templates and two of its tags** (D15's DR-004: "The README does not list the pack's own tag or its template paths. A documented template interface is roadmap item R6."). The README's "Replacing one template" lists every template and the tags a replacement calls (ADR 0029, ADR 0058, FS-027). `daisyui_input` was replaced by `daisyui_field` in 002 (002's D16).
- **A required group is not announced as required** (001's US2 scenario 2: "the requirement is exposed to assistive technology and not only to sight"; edge case: "A form class that turns off the browser's required attribute still shows the required marker, and the requirement still reaches assistive technology"; D17 and DR-002). `FieldInput.requires_aria_required` writes `aria-required` on a single input only, and Django writes no `required` on a `CheckboxSelectMultiple`'s options, so a required checkbox group, and any group in a form with `use_required_attribute = False`, says nothing about being required. FS-002 US-5 holds it; https://github.com/django-mvp/django-mvp-forms/issues/346.
- **With errors off, an invalid input keeps Django's `aria-invalid="true"`** (D12 names three corrections, and this is not one; 001's US3 scenario 8: "no field error and no form-wide error is drawn"). The error element, the error modifier and the error id in the description are dropped, and the input is still announced as invalid. https://github.com/django-mvp/django-mvp-forms/issues/346.

### Reviews of 001

- **A host project's Tailwind build is fed by a source file the package ships** (D23's CR-001: "the README tells such a project to scan the whole package and not only its templates"). `mvp_forms/tailwind/index.css` scans the installed package, and `MvpFormsConfig.tailwind_css` names it for django-mvp's `mvp_tailwind`. Why: "Name a Tailwind source file on the app configuration" (a9af2a9, https://github.com/django-mvp/django-mvp-forms/pull/310). FS-001 US-7.

### Classes, and any daisyUI project

- **Tailwind utilities are no longer for layout only, and the package ships two stylesheets** (D9: "A plain Tailwind layout utility is allowed only where daisyUI has no component for the job, such as laying columns side by side … The package ships no stylesheet and defines no class"; the old FR-026, US4 scenario 2 and the assumption on the CDN install). Article XIV of the constitution now reads "Pack templates are built from daisyUI's component classes and Tailwind utilities as documented", and ADR 0066, ADR 0067 and ADR 0070 extend ADR 0003 with panel colours, `text-base` and the state utilities that show a checked choice. The class test still calls its list `LAYOUT_UTILITIES` (`tests/test_pack/test_independence.py`), and every utility the pack writes is named in it. The pack's own templates still need no stylesheet; the package ships `mvp_forms/tomselect.css` for Tom Select controls (ADR 0042, ADR 0055) and `mvp_forms/toolbar-dropdown.css` for its own interactive layout object (Article XIV, ADR 0076), with classes named `mvp-…`. https://github.com/django-mvp/django-mvp-forms/issues/16, on which the assumption rested, is closed. https://github.com/django-mvp/django-mvp-forms/issues/355 records the old wording.
- **Two class lists, written by a command** (R5: "`tests/data/daisyui-classes.txt` holds every class selector in that stylesheet … Refreshing it for a new daisyUI release is one download"). The lists are `tests/data/daisyui-classes-5.0.txt` (read at 5.0.55) and `tests/data/daisyui-classes-5.8.txt` (read at 5.8.3), written by `uv run python -m tests.daisyui_classes <minor version>` (`tests/daisyui_classes/`), which reads class names from selectors as 013's D13 and D19 decided. The session fixture `daisyui_classes` in `tests/conftest.py` runs every comparison once for each list. Why: 013's D11 and D13, then ADR 0080, which kept the lists for the oldest and newest tested minor version; "Test the pack against daisyUI 5.8.3" (be3648a, https://github.com/django-mvp/django-mvp-forms/pull/331).
- **Templates outside `daisyui/` are allowed in two places** (R8: "fails on … an `extends`/`include` of a path outside `daisyui/`"; D19). Components under `mvp_forms/templates/cotton/` (Article XIII, ADR 0079) and a supported package's own template path (ADR 0044) are allowed, each with its own test (`test_no_template_outside_the_cotton_components_uses_cotton`, `test_a_supported_packages_template_names_only_its_own_path`).
- **D25 cites an FR-033 the old specification did not carry.** Its demo and documentation requirements were numbered FR-031, FR-032 and FR-034.

### Text the package draws

- **The package has a catalogue** (001's R9 and D13: "None … FR-030 is met with no catalogue"). 002's D17 added `mvp_forms/locale/en/LC_MESSAGES/django.po` for the names of a date's three selects, and every later feature added its words there. It holds 58 messages, from `apps.py`, `fields.py`, `widgets.py`, `templatetags/daisyui.py` and the templates. Running `makemessages` over `mvp_forms/` on the source commit yields the same messages. No test checks that the catalogue holds every word the package draws.

### Tested versions (once a support window)

- **The support window is gone** (all of 013, and ADR 0038). ADR 0080 supersedes ADR 0038: the README's "Tested versions" says in one sentence which Python versions, Django release series, django-crispy-forms release and daisyUI major version the suite runs on, and promises nothing about any other. There is no period for a new release, no list of dropped versions with the last release that supported each, and no declaration file. `support-window.toml` and `support_window.py`, with its `test`, `releases` and `classes` commands and the checks that held the README, the metadata, the lock and the changelog to the declaration, were removed. Nothing fails when the README, the metadata and the test matrix disagree; a reviewer reads them together. The Django and Python range follows django-mvp's. Why: "Remove the support window and state the tested versions plainly" (6c4df1b, https://github.com/django-mvp/django-mvp-forms/pull/330), after daisyUI 5.8 went unnoticed past the thirty days with nothing failing.
- **The class lists stay, written by another command** (D13: "`python support_window.py classes <version>` writes a class list"; D11: "5.0 to 5.7"). `uv run python -m tests.daisyui_classes <minor version>` writes them, and the lists are for 5.0 and 5.8. The README's Contributing section ("The daisyUI class lists") says how.
- **The test matrix names its versions, and includes Python 3.14** (R1: "calls `django-mvp/shared` `tests.yml@v0.6.0` with no version inputs"; D7, D8 and FR-014: the request filed as #92). `.github/workflows/tests.yml` calls the shared workflow at v0.8.0 with `python-versions` 3.12, 3.13 and 3.14 and `django-versions` 5.2, 6.0 and 6.1, and the classifiers name the same. https://github.com/django-mvp/django-mvp-forms/issues/92 is closed. The comment above those inputs still says "The versions support-window.toml names. A test fails when the two differ.", which is no longer true (https://github.com/django-mvp/django-mvp-forms/issues/357).
- **The theme stylesheet still follows the newest list** (D20). `tests/test_legibility/test_themes.py` reads the version of the newest class list (`daisyui_lists.newest()`) and holds `tests/data/daisyui-themes.css` to it (FS-026).
