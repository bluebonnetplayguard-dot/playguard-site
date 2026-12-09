/* Bluebonnet PlayGuard: mobile menu and dropdown menus. Works with mouse, touch, keyboard and screen readers. */
(function () {
  var toggle = document.querySelector(".navtoggle");
  var nav = document.querySelector(".mainnav");
  var subs = Array.prototype.slice.call(document.querySelectorAll(".subtoggle"));
  var mobile = window.matchMedia("(max-width: 980px)");
  function closeSubs(except) {
    subs.forEach(function (b) { if (b !== except) b.setAttribute("aria-expanded", "false"); });
  }
  if (toggle) toggle.addEventListener("click", function () {
    var open = toggle.getAttribute("aria-expanded") === "true";
    toggle.setAttribute("aria-expanded", String(!open));
    if (open) closeSubs();
  });
  subs.forEach(function (b) {
    b.addEventListener("click", function (ev) {
      ev.stopPropagation();
      var open = b.getAttribute("aria-expanded") === "true";
      closeSubs(b);
      b.setAttribute("aria-expanded", String(!open));
    });
  });
  document.addEventListener("click", function (ev) {
    if (nav && !nav.contains(ev.target)) {
      closeSubs();
      if (toggle && mobile.matches) toggle.setAttribute("aria-expanded", "false");
    }
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    var openSub = subs.filter(function (b) { return b.getAttribute("aria-expanded") === "true"; })[0];
    if (openSub) { closeSubs(); openSub.focus(); return; }
    if (toggle && toggle.getAttribute("aria-expanded") === "true") { toggle.setAttribute("aria-expanded", "false"); toggle.focus(); }
  });
  /* close a desktop dropdown when keyboard focus leaves it */
  subs.forEach(function (b) {
    var li = b.parentNode;
    li.addEventListener("focusout", function (ev) {
      if (!mobile.matches && !li.contains(ev.relatedTarget)) b.setAttribute("aria-expanded", "false");
    });
  });
})();
