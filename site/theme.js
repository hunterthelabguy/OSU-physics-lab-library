// The light and dark switch (D-0226). Loaded in <head>, before anything is
// drawn, so a page first appears in the look the reader chose. Until they
// choose, the site follows the device. The choice is one word in this
// browser's own storage: no cookie, nothing sent. The button is in
// tools/brandheader.html, hidden until this runs; the colours each look
// sets are in themes/modern.css and site/site.css.
(function () {
  var KEY = "theme", root = document.documentElement, button = null;
  var device = window.matchMedia("(prefers-color-scheme: dark)");
  var choice = null;

  function isDark() { return choice ? choice === "dark" : device.matches; }
  function show() {
    if (choice) root.setAttribute("data-theme", choice);
    if (button) button.setAttribute("aria-checked", String(isDark()));
  }
  // Storage can be blocked; the switch then works for the page alone.
  function read() {
    try {
      var kept = window.localStorage.getItem(KEY);
      if (kept === "dark" || kept === "light") choice = kept;
    } catch (e) { /* blocked */ }
    show();
  }
  read();
  device.addEventListener("change", show);
  // A page the Back button restores as it was left.
  window.addEventListener("pageshow", function (e) { if (e.persisted) read(); });

  document.addEventListener("DOMContentLoaded", function () {
    button = document.querySelector(".theme-switch");
    if (!button) return;
    button.addEventListener("click", function () {
      choice = isDark() ? "light" : "dark";
      try { window.localStorage.setItem(KEY, choice); } catch (e) { /* blocked */ }
      show();
    });
    show();
    button.hidden = false;
  });
})();
