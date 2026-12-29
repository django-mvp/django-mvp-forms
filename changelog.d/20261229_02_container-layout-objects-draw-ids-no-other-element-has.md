### Fixed

- Tabs, accordion groups, accordions and modals that make up their own ids now start them with the form's prefix, so the forms of a formset no longer share an id. The radios of each tab holder form a group named from the form's prefix, so a row added by cloning the empty form no longer joins another row's group.
- Two collapsible fieldsets with the same legend, and fieldsets whose legend is not in Latin letters, now get toggles of their own.
- A modal is a native `<dialog>` and no longer carries `role` or `tabindex`, which made the box take focus in place of its first field.
