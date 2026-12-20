// Light and dark mode for the blog. The page sets its theme before it paints
// (a small script in each page's head); this file wires up the toggle and
// remembers the reader's choice on their own device. No tracking.
(function () {
  var root = document.documentElement;
  var button = document.querySelector(".theme-toggle");
  var meta = document.querySelector('meta[name="theme-color"]');

  function apply(theme) {
    root.setAttribute("data-theme", theme);
    var dark = theme === "dark";
    if (meta) meta.setAttribute("content", dark ? "#08111e" : "#ffffff");
    if (button) {
      button.setAttribute("aria-pressed", dark ? "true" : "false");
      button.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
    }
  }

  apply(root.getAttribute("data-theme") === "dark" ? "dark" : "light");

  if (button) {
    button.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      apply(next);
      try { localStorage.setItem("blog-theme", next); } catch (e) {}
    });
  }
})();
