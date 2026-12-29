// Starts a Tom Select control on every select a Tom Select widget draws, on
// the page as it loads and on each select added to it afterwards, and destroys
// the control of each select that leaves the page. A select htmx swaps in is
// started once the swap has settled. The widget writes its settings on the
// select as JSON in data-tom-select. The widget's media names the copy of Tom
// Select the package ships before this script. The control is started with
// whichever Tom Select the page holds once it has loaded, and on a page with
// none this script does nothing and each select stays a stock select. Once a
// control has started, the select sends mvp-forms:tomselect, which carries the
// Tom Select instance. The control of a select marked data-open-list keeps its
// list of options shown under the box.
(function () {
  "use strict";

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
  // until it is destroyed. A select moved within the page is back in it by the
  // time its records are read, so it keeps its control.
  function release(select) {
    if (select.tomselect && !select.isConnected) select.tomselect.destroy();
  }

  // The nodes Tom Select adds and removes as it draws a control hold no select
  // of ours, so each costs one match and one search of its own children.
  function each(node, act) {
    if (node.nodeType !== Node.ELEMENT_NODE) return;
    if (node.matches(SELECTOR)) act(node);
    node.querySelectorAll(SELECTOR).forEach(act);
  }

  // Until a swap settles, htmx gives a new select that shares its id with one
  // on the old page the old select's classes, and then takes them back. A
  // control started in between copies them to its wrapper and loses the class
  // that hides the select, so it waits for the settle.
  const unsettled = new Set();

  function added(select) {
    const htmx = window.htmx;
    if (htmx && select.closest("." + htmx.config.addedClass)) {
      unsettled.add(select);
    } else {
      apply(select);
    }
  }

  function settled() {
    unsettled.forEach(function (select) {
      if (select.isConnected) apply(select);
    });
    unsettled.clear();
  }

  function start() {
    if (typeof window.TomSelect !== "function") return;
    document.querySelectorAll(SELECTOR).forEach(apply);
    document.addEventListener("htmx:afterSettle", settled);
    new MutationObserver(function (records) {
      records.forEach(function (record) {
        record.addedNodes.forEach(function (node) {
          each(node, added);
        });
      });
      records.forEach(function (record) {
        record.removedNodes.forEach(function (node) {
          each(node, release);
        });
      });
    }).observe(document.documentElement, { childList: true, subtree: true });
  }

  if (document.readyState === "complete") {
    start();
  } else {
    window.addEventListener("load", start);
  }
})();
