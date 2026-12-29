### Changed

- The widget scripts share one start-up, `mvp_forms/controls.js`, which every widget's media lists before its own script, so a page with several widgets runs one observer in place of one for each script. A page that loads a widget script by hand with `{% static %}` must load `mvp_forms/controls.js` before it, and a script loaded without it logs one error to the console and does nothing.
- The package's scripts, including the Tom Select build it ships, are deferred, so a form's media written inside the form no longer stops the page being parsed. Django 5.2 is the first version to take a deferred script in media.

### Fixed

- Tom Select controls start when the page has been parsed, not when every image has loaded, so a select no longer shows as a stock select and then grows into a taller control. A Tom Select the page loads itself, or django-tomselect's, as a deferred script after the form's media is the copy the controls are built with.
- A page whose AMD loader hides Tom Select now gets one warning in the browser's console, where it had none.
- A masked input removed from the page now lets go of its mask and its form listener.
- The Apply and Clear buttons of a toolbar dropdown act on a click that comes with no press before it, and ignore only the click that follows the press that already acted.
