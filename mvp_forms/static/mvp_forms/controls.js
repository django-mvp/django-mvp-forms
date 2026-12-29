// The start-up the widget scripts share. A script that acts on elements the
// widgets draw asks for them here with mvpForms.whenAdded(selector, start, stop):
// start is called once the page is ready for each element that matches, on the
// page as it loads and on each one added to it afterwards, and stop for each
// one that leaves the page. One observer watches the page for all of them.
// Elements inside a swap htmx has not settled are started once it has, because
// until then htmx gives a new element the classes of an old one that shares its
// id. A page may hold this script once for each widget on it. Only the first
// acts.
(function () {
  "use strict";

  const shared = (window.mvpForms = window.mvpForms || {});
  if (shared.whenAdded) return;

  const watchers = [];
  const unsettled = [];
  let running = false;

  function each(node, selector, act) {
    if (node.nodeType !== Node.ELEMENT_NODE && node.nodeType !== Node.DOCUMENT_NODE) {
      return;
    }
    if (node.matches && node.matches(selector)) act(node);
    node.querySelectorAll(selector).forEach(act);
  }

  function call(act, element) {
    try {
      act(element);
    } catch (error) {
      // A script that fails on one element costs that element, and no other
      // script or element.
      console.error(element, error);
    }
  }

  function begin(watcher, element) {
    const htmx = window.htmx;
    if (htmx && element.closest("." + htmx.config.addedClass)) {
      unsettled.push([watcher, element]);
    } else {
      call(watcher.start, element);
    }
  }

  function settled() {
    unsettled.splice(0).forEach(function ([watcher, element]) {
      if (element.isConnected) call(watcher.start, element);
    });
  }

  function look(records) {
    records.forEach(function (record) {
      record.addedNodes.forEach(function (node) {
        watchers.forEach(function (watcher) {
          each(node, watcher.selector, function (element) {
            begin(watcher, element);
          });
        });
      });
    });
    // An element moved within the page is back in it by the time its records
    // are read, so it is not stopped.
    records.forEach(function (record) {
      record.removedNodes.forEach(function (node) {
        watchers.forEach(function (watcher) {
          if (!watcher.stop) return;
          each(node, watcher.selector, function (element) {
            if (!element.isConnected) call(watcher.stop, element);
          });
        });
      });
    });
  }

  function ready() {
    running = true;
    watchers.forEach(function (watcher) {
      each(document, watcher.selector, function (element) {
        begin(watcher, element);
      });
    });
    document.addEventListener("htmx:afterSettle", settled);
    new MutationObserver(look).observe(document.documentElement, {
      childList: true,
      subtree: true,
    });
  }

  shared.whenAdded = function (selector, start, stop) {
    const watcher = { selector: selector, start: start, stop: stop };
    watchers.push(watcher);
    if (running) {
      each(document, selector, function (element) {
        begin(watcher, element);
      });
    }
  };

  // The days a month has, in a year of the Gregorian calendar.
  shared.daysIn = function (year, month) {
    if (month === 2) {
      return (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0 ? 29 : 28;
    }
    return [4, 6, 9, 11].includes(month) ? 30 : 31;
  };

  // The first or last day a partial date written as text could be, as one
  // number. The first of a missing part is 1 and the last is 12 or 31.
  shared.limit = function (written, last) {
    const [year, month, day] = written.split("-").map(Number);
    return year * 10000 + (month || (last ? 12 : 1)) * 100 + (day || (last ? 31 : 1));
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", ready);
  } else {
    ready();
  }
})();
