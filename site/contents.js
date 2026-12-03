// The page contents list (tools/filters/contents.lua; D-0210).
// The list is plain links and works without this file. This adds two
// things: the entry for the section in view is marked aria-current, and
// kept in sight when the list is taller than the window; and below 64rem,
// where the list sits above the page, it starts folded and folds again
// after a jump. A wide window always shows it open.
(function () {
  var nav = document.querySelector(".page-contents");
  if (!nav) return;
  var details = nav.querySelector("details");
  nav.classList.add("scripted");
  var wide = window.matchMedia("(min-width: 64rem)");
  function fit() { if (details) details.open = wide.matches; }
  fit();
  if (wide.addEventListener) wide.addEventListener("change", fit);
  if (details) details.addEventListener("toggle", function () {
    if (wide.matches && !details.open) details.open = true;
  });

  var links = Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]'));
  var targets = links.map(function (a) {
    return document.getElementById(decodeURIComponent(a.hash.slice(1)));
  });
  // The entry a reader jumps by, from the list or an address with its
  // #id, stays marked while its heading sits in the window's top half: a
  // short section near the end can never reach the line below, and the
  // bottom-of-page rule would mark the last entry instead (PH 211 Lab 3's
  // "Appendix – Error Bars", found by the owner 2026-12-03).
  // The pin holds while a smooth jump is still travelling (the heading is
  // not there yet) and is released once the heading has arrived and then
  // leaves the top half, or when the reader scrolls during the jump.
  var pinned = null, arrived = false;
  function pin(a) { pinned = a; arrived = false; }
  function pinHash() {
    for (var i = 0; i < links.length; i++) {
      if (links[i].hash === window.location.hash) pin(links[i]);
    }
  }
  function unpinUnlessArrived() { if (pinned && !arrived) pinned = null; }
  ["wheel", "touchstart", "keydown"].forEach(function (type) {
    window.addEventListener(type, unpinUnlessArrived, { passive: true });
  });
  links.forEach(function (a) {
    a.addEventListener("click", function () {
      pin(a);
      if (!wide.matches && details) details.open = false;
      // A jump that scrolls nothing fires no scroll event.
      window.setTimeout(update, 0);
    });
  });

  // The current section is the last heading whose top has passed a line a
  // little below the window's top; before the first, none is marked.
  var LINE = 96;
  var current = null;
  function update() {
    ticking = false;
    var found = null;
    for (var i = 0; i < targets.length; i++) {
      if (targets[i] && targets[i].getBoundingClientRect().top <= LINE) found = links[i];
    }
    // At the very bottom the last sections may never reach the line.
    if ((window.innerHeight + window.scrollY) >= document.documentElement.scrollHeight - 2) {
      found = links[links.length - 1];
    }
    if (pinned) {
      var target = targets[links.indexOf(pinned)];
      var top = target ? target.getBoundingClientRect().top : -1;
      if (top >= -2 && top <= Math.max(LINE, window.innerHeight / 2)) {
        found = pinned; arrived = true;
      } else if (arrived) {
        pinned = null;
      } else {
        found = pinned;     // still on its way
      }
    }
    if (found === current) return;
    if (current) current.removeAttribute("aria-current");
    var was = nav.querySelector("li.open");
    if (was) was.classList.remove("open");
    current = found;
    if (!current) return;
    current.setAttribute("aria-current", "location");
    // Open the top-level entry that holds the current one, so its
    // subsections show (site.css folds the others at wide widths).
    var holder = current.closest("details > ol > li");
    if (holder) holder.classList.add("open");
    if (wide.matches && nav.scrollHeight > nav.clientHeight) {
      var top = current.getBoundingClientRect().top - nav.getBoundingClientRect().top + nav.scrollTop;
      if (top < nav.scrollTop || top > nav.scrollTop + nav.clientHeight - current.offsetHeight) {
        nav.scrollTop = top - nav.clientHeight / 3;
      }
    }
  }
  var ticking = false;
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
  }, { passive: true });
  window.addEventListener("resize", update);
  window.addEventListener("hashchange", function () { pinHash(); update(); });
  pinHash();
  update();
})();
