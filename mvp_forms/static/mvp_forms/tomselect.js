// Starts a Tom Select control on every select a Tom Select widget draws, on
// the page as it loads and on each select added to it afterwards, and destroys
// the control of each select that leaves the page. A select htmx swaps in is
// started once the swap has settled. The widget writes its settings on the
// select as JSON in data-tom-select. The widget's media names the copy of Tom
// Select the package ships before this script. The control is started with
// whichever Tom Select the page holds once the page is parsed, and on a page
// with none this script warns in the console and each select stays a stock
// select. Once a
// control has started, the select sends mvp-forms:tomselect, which carries the
// Tom Select instance. The control of a select marked data-open-list keeps its
// list of options shown under the box.
(function () {
  "use strict";

  // The start-up this script shares with the others, which the widget's media
  // names before it.
  if (!window.mvpForms) {
    console.error("mvp-forms: load mvp_forms/controls.js before tomselect.js.");
    return;
  }

  // A page may hold this script once for each form on it. Only the first acts.
  if (window.mvpFormsTomselect) return;
  window.mvpFormsTomselect = true;

  const SELECTOR = "select[data-tom-select]";
  const EVENT = "mvp-forms:tomselect";
  // The only settings read from the attribute. Everything else is reached
  // through the control itself.
  const SETTINGS = ["placeholder", "maxItems", "plugins", "lockOptgroupOrder"];
  // The words a counted control shows, which the stylesheet reads from the box
  // that holds the chosen values.
  const WORDS = ["noneText", "countText"];

  // A template for an option or a chosen value, as the widget wrote it. Each
  // ${data.name} is replaced by that value of the option, escaped, which is
  // how django-tomselect reads its own templates.
  function template(text) {
    return function (data, escape) {
      return text.replace(/\$\{data\.(\w+)\}/g, function (match, name) {
        const value = data[name];
        return value === undefined || value === null ? "" : escape(String(value));
      });
    };
  }

  function settings(select) {
    const written = JSON.parse(select.dataset.tomSelect);
    const given = { maxOptions: null }; // Offer every option, however many there are.
    SETTINGS.forEach(function (name) {
      if (name in written) given[name] = written[name];
    });
    if (written.render) {
      given.render = {};
      ["option", "item"].forEach(function (name) {
        if (written.render[name]) given.render[name] = template(written.render[name]);
      });
    }
    return given;
  }

  // Moves the list of a control out of the control to sit directly under it, and
  // never hides it. close() still does what it does on any control, emptying
  // the search once an option is picked or the box is left, and then the whole
  // list is drawn again and shown. The list is first drawn without open(),
  // which would move focus into the box as the page loads.
  function keepOpen(control) {
    const close = control.close.bind(control);
    function show() {
      control.refreshOptions(false);
      control.dropdown.style.display = "block";
    }
    control.wrapper.after(control.dropdown);
    control.close = function (setTextboxValue) {
      close(setTextboxValue);
      show();
    };
    show();
  }

  function apply(select) {
    if (select.tomselect) return;
    let control;
    try {
      control = new window.TomSelect(select, settings(select));
    } catch (error) {
      // A select Tom Select refuses is left as it is, and no other select
      // loses its control for it.
      console.error(select, error);
      return;
    }
    // Help text, errors and whether the field is required or invalid stay tied
    // to the input that takes focus, as they are to the select it replaces.
    const input = control.control_input;
    const described = select.getAttribute("aria-describedby");
    if (described) input.setAttribute("aria-describedby", described);
    const invalid = select.getAttribute("aria-invalid");
    if (invalid) input.setAttribute("aria-invalid", invalid);
    if (control.isRequired) input.setAttribute("aria-required", "true");
    // The select stays in the page for the form, but the combobox is the
    // control a person works, and the label now names it. The select leaves the
    // accessibility tree, so a screen reader never lands on an unnamed copy.
    select.setAttribute("aria-hidden", "true");
    WORDS.forEach(function (name) {
      if (name in select.dataset) control.control.dataset[name] = select.dataset[name];
    });
    // In a frame that holds text before or after the control, a press on the
    // text opens the control, as a press on a label opens a stock select.
    const frame = select.parentElement;
    if (frame && frame.classList.contains("select")) {
      frame.addEventListener("mousedown", function (event) {
        if (control.wrapper.contains(event.target) || control.isDisabled) return;
        event.preventDefault();
        control.focus();
        control.open();
      });
    }
    // daisyUI pads the wrapper, and Tom Select listens for a press on the
    // control inside it alone. A press on the padding itself opens or closes the
    // control, as a press on the control does. A press on the control, a chosen
    // value or a button is left to Tom Select.
    control.wrapper.addEventListener("mousedown", function (event) {
      if (event.target !== control.wrapper || control.isDisabled) return;
      event.preventDefault();
      if (control.isOpen) {
        control.close();
      } else {
        control.focus();
        control.open();
      }
    });
    if ("openList" in select.dataset) keepOpen(control);
    select.dispatchEvent(
      new CustomEvent(EVENT, { bubbles: true, detail: { tomselect: control } }),
    );
  }

  // Tom Select keeps listeners on the document and the window for each control
  // until it is destroyed, so a select that leaves the page has its control
  // destroyed.
  function release(select) {
    if (select.tomselect) select.tomselect.destroy();
    select.removeAttribute("aria-hidden");
  }

  // The vendored build is a UMD module: with an AMD loader on the page, such as
  // RequireJS, it calls define() and never sets window.TomSelect.
  //
  // The scripts are deferred and run in order, so a Tom Select the page loads
  // itself, or django-tomselect's, may run after this one and replace the copy
  // the package ships. A select found before the page is parsed waits for it,
  // so it is started with the copy the page holds in the end. Until a copy
  // exists the select waits for the page to load, and then the page is warned.
  const waiting = [];
  let parsed = document.readyState === "complete";
  let warned = false;

  function warn(select) {
    if (warned) return;
    warned = true;
    console.warn(
      "mvp-forms: window.TomSelect is not defined, so each select that asks " +
        "for a Tom Select control stays a stock select. An AMD loader on the " +
        "page, such as RequireJS, hides the copy this package ships.",
      select,
    );
  }

  function flush(event) {
    parsed = true;
    if (typeof window.TomSelect === "function") {
      waiting.splice(0).forEach(function (select) {
        if (select.isConnected) apply(select);
      });
    } else if (event.type === "load" && waiting.length) {
      warn(waiting[0]);
    }
  }

  function start(select) {
    if (!parsed) {
      waiting.push(select);
    } else if (typeof window.TomSelect === "function") {
      apply(select);
    } else {
      warn(select);
    }
  }

  document.addEventListener("DOMContentLoaded", flush, { once: true });
  window.addEventListener("load", flush, { once: true });

  // The control starts with whichever Tom Select the page holds once the page
  // is parsed, which is after every classic and deferred script has run.
  window.mvpForms.whenAdded(SELECTOR, start, release);
})();
