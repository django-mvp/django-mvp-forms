// The buttons that take a modal or an alert off the screen. An alert's
// dismiss button removes the alert. A modal's close button closes its dialog
// by itself, through command and commandfor, in a browser that has them; in
// one that does not, this script closes it instead. It listens on the
// document, so a modal or an alert drawn into the page later works with no
// start-up of its own. A page may hold this script once for each modal and
// alert on it. Only the first acts.
(function () {
  "use strict";

  const shared = (window.mvpForms = window.mvpForms || {});
  if (shared.dismiss) return;
  shared.dismiss = true;

  const commands = "command" in HTMLButtonElement.prototype;

  document.addEventListener("click", function (event) {
    if (!(event.target instanceof Element)) return;
    const dismiss = event.target.closest("[data-mvp-dismiss]");
    if (dismiss) {
      dismiss.parentElement.remove();
      return;
    }
    if (commands) return;
    const close = event.target.closest('button[command="close"][commandfor]');
    if (!close) return;
    const dialog = document.getElementById(close.getAttribute("commandfor"));
    if (dialog instanceof HTMLDialogElement) dialog.close();
  });
})();
