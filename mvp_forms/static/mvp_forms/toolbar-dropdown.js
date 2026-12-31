// What a toolbar dropdown does when its panel opens and closes and when Clear
// or Apply is pressed. It listens on the document, so a dropdown drawn into
// the page later, by htmx or any other script, works with no start-up of its
// own. A page may hold this script once for each render that drew a dropdown.
// Only the first acts.
(function () {
  "use strict";

  const shared = (window.mvpForms = window.mvpForms || {});
  if (shared.toolbarDropdown) return;
  shared.toolbarDropdown = true;

  const PANEL = "[data-mvp-toolbar-dropdown]";
  const CLEAR = "[data-mvp-toolbar-clear]";
  const APPLY = "[data-mvp-toolbar-apply]";

  function own(event, selector) {
    return event.target instanceof Element ? event.target.closest(selector) : null;
  }

  // The values of the panel's own fields, as the form would send them.
  function panelData(panel, form) {
    const names = Array.from(panel.querySelectorAll("[name]"), function (element) {
      return element.name;
    });
    return new URLSearchParams(
      Array.from(new FormData(form)).filter(function (entry) {
        return names.includes(entry[0]);
      }),
    ).toString();
  }

  function empty(panel) {
    panel.querySelectorAll("[name]").forEach(function (element) {
      if (/^(hidden|submit|button)$/.test(element.type)) return;
      if (element.tomselect) {
        element.tomselect.clear(true);
      } else if (/^(checkbox|radio)$/.test(element.type)) {
        element.checked = false;
      } else if (element.tagName === "SELECT") {
        element.selectedIndex = -1;
      } else {
        element.value = "";
      }
    });
  }

  // A pointer press acts as it goes down, since an open floating list closes on
  // the same press and moves the panel's foot from under the release. The click
  // that follows is let go; a click from a key or a script acts as usual.
  document.addEventListener("pointerdown", function (event) {
    const button = own(event, CLEAR + "," + APPLY);
    if (!button || event.button !== 0) return;
    event.preventDefault();
    button.click();
    button.dataset.pressed = "1";
  });

  document.addEventListener("click", function (event) {
    const button = own(event, CLEAR + "," + APPLY);
    if (!button) return;
    const pressed = button.dataset.pressed;
    delete button.dataset.pressed;
    if (event.isTrusted && pressed && event.detail) {
      event.preventDefault();
      return;
    }
    const panel = button.closest("[popover]");
    panel.dataset.sent = "1";
    if (button.matches(CLEAR)) {
      empty(panel);
      if (button.form) button.form.requestSubmit();
    }
  });

  // With apply_on_change, a single-choice field sends the form and closes the
  // panel as soon as it changes.
  document.addEventListener("change", function (event) {
    const panel = own(event, PANEL + "[data-mvp-apply-on-change]");
    if (!panel) return;
    const field = event.target;
    if (field.type !== "radio" && !(field.tagName === "SELECT" && !field.multiple)) {
      return;
    }
    panel.dataset.sent = "1";
    panel.hidePopover();
    const form = panel.closest("form");
    if (form) form.requestSubmit();
  });

  // Closing the panel after a change sends the form, unless something already
  // sent it. The data on opening is kept on the element, never in an attribute.
  // beforetoggle does not bubble, so it is heard on its way down.
  document.addEventListener(
    "beforetoggle",
    function (event) {
      const panel = event.target;
      if (!(panel instanceof Element) || !panel.matches(PANEL)) return;
      const form = panel.closest("form");
      if (!form) return;
      const data = panelData(panel, form);
      if (event.newState === "open") {
        panel.dataset.sent = "";
        panel.mvpOpened = data;
      } else {
        const opened = panel.mvpOpened;
        panel.mvpOpened = undefined;
        if (opened !== undefined && !panel.dataset.sent && data !== opened) {
          form.requestSubmit();
        }
      }
    },
    true,
  );
})();
