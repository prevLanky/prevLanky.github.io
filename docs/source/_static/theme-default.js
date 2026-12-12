(function () {
  var initialTheme = "dark";

  try {
    var savedTheme = localStorage.getItem("theme");
    if (!savedTheme) {
      localStorage.setItem("theme", "dark");
    } else {
      initialTheme = savedTheme === "light" ? "light" : "dark";
    }
  } catch (error) {
    // The page remains usable if storage is disabled.
  }

  if (document.body) {
    document.body.dataset.theme = initialTheme;
  }

  document.documentElement.dataset.theme = initialTheme;
})();
